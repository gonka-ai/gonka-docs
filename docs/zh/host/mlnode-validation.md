# 验证 ML 节点部署

仓库 [`gonka`](https://github.com/gonka-ai/gonka) 提供了一个名为 `mlnode-validate` 的代理技能，用于将已部署的 ML 节点与特定模型的预计算诚实 PoC 向量进行验证。该技能完全包含在仓库内（无外部代码，无回调接收器）。

该技能即为合同；本页仅为指引。唯一真实来源是 [`skills/mlnode-validate/SKILL.md`](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md) —— 包含必需/可选输入、部署配置规则、黄金参考列表、通过标准、失败模式和报告模板。

该技能由 `mlnode/packages/benchmarks/scripts/poc_validation/` 下的两个 Python 脚本实现：

- `validate.py` —— 主入口点（下载 → 部署 → 吞吐量 → 验证）。
- `make_artifact.py` —— 从已服务目标模型的可信 MLNode 生成新工件。当请求的模型不存在已提交的黄金参考时使用。

## 脚本的作用

`validate.py` 针对运行中的 ML 节点执行四个阶段，并在进展过程中打印 `[i/4]` 标题：

1. **`[1/4] download`** —— 确保请求的 HuggingFace 仓库已缓存在 ML 节点上。使用 `POST /api/v1/models/status`，然后 `POST /api/v1/models/download` 并轮询 `/models/status` 直到 `DOWNLOADED`。
2. **`[2/4] deploy`** —— 如果 vLLM 尚未运行则启动它。`POST /api/v1/inference/up/async {model, dtype, additional_args}`，轮询 `GET /api/v1/inference/up/status` 直到 `is_running == true`。
3. **`[3/4] throughput`** —— 测量全系统 PoC 吞吐量。`POST /api/v1/inference/pow/init/generate`（来自参考的参数）；代理将请求分发到每个健康的 vLLM 副本，使用不同的 `group_id`。每 `--sample-interval` 采样 `GET /api/v1/inference/pow/status` 持续 `--measure-seconds`。报告每个副本的 `nonces_per_second` 及副本总和，然后 `POST /api/v1/inference/pow/stop`。
4. **`[4/4] validate`** —— 使用 `POST /api/v1/inference/pow/generate`、`wait=true`、`nonces=[...]`、`validation.artifacts=<artifact>` 和完整的 `stat_test` 块（`dist_threshold`、`p_mismatch`、`fraud_threshold`）。ML 节点重新计算相同的非随机数，执行每非随机数的 L2 不匹配测试，然后执行二项式欺诈测试。返回 `{n_total, n_mismatch, mismatch_nonces, p_value, fraud_detected}`。若有解码参考（`--scheme decode`），ML 节点将教师强制每个非随机数的记录轨迹，并在其声称的边际超过 `dist_threshold`（解码 tau）时计为不匹配。

每个阶段均可通过 `--skip-download`、`--skip-deploy`、`--skip-throughput`、`--skip-validate` 跳过。

四个阶段完成后，脚本会将三个文件写入 `mlnode/packages/benchmarks/data/experiments/<exp_name>_<ts>/`：

- `validate_config.json` —— 仅解析的输入（ML 节点 URL、模型、参考路径 + 元数据、部署配置、PoC 参数、`stat_test` 及其来源、原始 CLI 参数）。
- `validate_report.json` —— 完整结构化报告（配置 + 每阶段结果 + 判定）。这是审计追踪。
- `validate_report.txt` —— 简洁的人类可读摘要；横幅后第一行是 `verdict: <PASS|FAIL|...>`。

## 必需输入

根据 [SKILL.md → 必需输入](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md#required-inputs)，调用者必须提供以下两项：

- `MLNODE_URL` —— 待测 ML 节点的基础 URL（例如 `http://1.2.3.4:8080`）。无默认值。
- `MODEL` —— 目标 HuggingFace 模型 ID，使用完整 `org/repo` 格式（例如 `MiniMaxAI/MiniMax-M2.7`、`deepseek-ai/DeepSeek-V4-Flash-0731`、`zai-org/GLM-5.3-Flash`）。无默认值。

## 部署配置：来自调用者，而非黄金参考

这是来自 [SKILL.md → 部署配置：来自调用者，而非黄金参考](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md#deploy-config-from-the-caller-not-the-golden) 的关键规则：

黄金工件仅提供 **向量、PoC 参数 和 `stat_test`** —— 除此之外无其他内容。其 `additional_args` 字段记录生成向量的服务器所使用的标志，**仅作参考**。不得将其用作不同服务器的部署默认值。

调用者传入与待测服务器 GPU 类型匹配的部署配置（通常为 `deploy/join/node-config-<model>-<gpu>.json`）。标准流程是**生成自定义参考**，将黄金的向量 + 参数 + `stat_test` 与调用者的 `args` 结合，然后通过 `--reference` 传递：

```python
import json, pathlib
src = pathlib.Path('mlnode/packages/benchmarks/scripts/poc_validation/artifacts/<golden>.json')
node_cfg = json.loads(pathlib.Path('deploy/join/node-config-<model>-<gpu>.json').read_text())

d = json.loads(src.read_text())
d['additional_args'] = list(node_cfg[0]['models']['<HF model id>']['args'])
d['source'] = f"vectors from {src.name}; additional_args from deploy/join/node-config-<model>-<gpu>.json"
dst = src.with_name(src.stem + '-<gpu>.json')
dst.write_text(json.dumps(d, indent=2))
```

```bash
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
    --mlnode-url "$MLNODE_URL" --model "$MODEL" --reference <dst>
```

该自定义参考是按部署生成的，不提交。仅当待测服务器与黄金参考生成服务器属于相同硬件类别时，方可直接传递黄金参考（无需生成）—— 这是例外，而非默认情况。

CLI 标志 `--tp-size`、`--max-model-len`、`--extra-arg`、`--dtype` 用于在参考基础上进行小规模临时调整，但无法移除参考中已包含的标志——因此当部署形态与黄金参考不同时，它们不能替代生成自定义参考。

## 可用的黄金参考

根据 [SKILL.md → 可用黄金参考](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md#available-golden-references)，仓库在 `mlnode/packages/benchmarks/scripts/poc_validation/artifacts/` 下提供以下内容。自动查找 `<sanitized model>.json` 会为每个模型选择默认文件名；超出默认的变体需显式指定 `--reference <path>`。

“记录上下文”列描述了生成向量的服务器（仅作参考——这些标志不作为您验证的部署默认值；参见上文 [部署配置：来自调用者，而非黄金参考](#deploy-config-from-the-caller-not-the-golden)）。

!!! note “Qwen 黄金参考不是主网模型”
    `Qwen/Qwen3-0.6B` 是本地开发的测试用例。`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 已由 [提案 78](../network-updates.md#june-25-2026)（第 308 个周期）从主网移除。这些工件保留在仓库中用于历史记录或本地检查。加入主网的主机应验证其实际部署的模型。

| 模型 | 文件名 | 向量 | 记录上下文 |
|-------|----------|---------|-------------------|
| `Qwen/Qwen3-0.6B` | `qwen-qwen3-0.6b.json` | 32 | 本地开发 / 单 GPU |
| `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`（默认查找） | `qwen-qwen3-235b-a22b-instruct-2507-fp8.json` | 32 | tp=4, FlashInfer baseline. Quick smoke test. |
| `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` (extended) | `qwen-qwen3-235b-a22b-instruct-2507-fp8-deepgemm.json` | 2000 | tp=2, DeepGEMM MoE backend (`VLLM_USE_DEEP_GEMM=1`, `VLLM_MOE_USE_DEEP_GEMM=1`), recorded on 4xB200. Pass with `--reference`. |
| `moonshotai/Kimi-K2.6` (default lookup) | `moonshotai-kimi-k2.6.json` | 200 | Historical. tp=4 + expert-parallel, FLASHINFER_MLA attention, gpu-mem 0.95, max-model-len 240000, kimi_k2 tool/reasoning parsers, `--disable-custom-all-reduce`, `--trust-remote-code`. Recorded on 4xB200. Kimi is not a PoC model after [proposal 101](../network-updates.md#proposal-101). |
| `deepseek-ai/DeepSeek-V4-Flash-0731` (default lookup) | `deepseek-ai-deepseek-v4-flash-0731.json` | 1000 | tp=1, fp8 kv-cache, max-model-len 400000, `--tokenizer-mode deepseek_v4`, deepseek_v4 tool/reasoning parsers, `--trust-remote-code`. Recorded on 1xB300 (vLLM 0.25.1). On the [`vllm-0.25.1-upgrade`](https://github.com/gonka-ai/gonka/tree/vllm-0.25.1-upgrade/mlnode/packages/benchmarks/scripts/poc_validation/artifacts) branch. |
| `deepseek-ai/DeepSeek-V4-Flash-0731` (decode) | `deepseek-ai-deepseek-v4-flash-0731-decode.json` | 200 | Decode scheme, run with `--scheme decode`. tp=2, FP8, recorded on 2×B200 with MLNode `4.0.0-sigma5`; tau 0.05. |
| `MiniMaxAI/MiniMax-M2.7` (decode) | `minimaxai-minimax-m2.7-decode.json` | 200 | Decode scheme. tp=2, triton MoE, recorded on 2×B200 with MLNode `4.0.0-sigma5`; tau 0.05. |
| `zai-org/GLM-5.3-Flash` (decode) | `zai-org-glm-5.3-flash-decode.json` | 200 | Decode scheme. tp=4, recorded on 4×B200 with MLNode `4.0.0-sigma5`; tau 0.025. |

For Qwen3-235B the same model id has multiple references, exercising different code paths (tp-size, MoE backend) — see SKILL.md for the recommended multi-run pattern. That model is not on mainnet; use this only if you are reproducing a historical or local validation.

## Ready-made deploy configs in `deploy/join/`

The repo ships `node-config-*.json` files matching common GPU classes. The current set, together with MLNode `4.0.0-sigma5`, is on the [`main`](https://github.com/gonka-ai/gonka/tree/main/deploy/join) branch:

- `deploy/join/node-config-qwen235B-B200.json` (historical Qwen3-235B layout; that model is not on mainnet)
- `deploy/join/node-config-kimik26-B200.json` (Kimi K2.6; not a PoC model)
- `deploy/join/node-config-kimik26-H200.json` (Kimi K2.6; not a PoC model)
- `deploy/join/node-config-minimaxm27-A100.json`
- `deploy/join/node-config-minimaxm27-H100.json`
- `deploy/join/node-config-minimaxm27-H200.json`
- `deploy/join/node-config-minimaxm27-B200.json`
- `deploy/join/node-config-minimaxm27-B300.json`
- `deploy/join/node-config-deepseekv4flash0731-H100.json`
- `deploy/join/node-config-deepseekv4flash0731-H200.json`
- `deploy/join/node-config-deepseekv4flash0731-B200.json`
- `deploy/join/node-config-deepseekv4flash0731-B300.json`
- `deploy/join/node-config-deepseekv4flash0731-B200-nvfp4.json`
- `deploy/join/node-config-deepseekv4flash0731-B300-nvfp4.json`
- `deploy/join/node-config-glm53flash-H100.json`
- `deploy/join/node-config-glm53flash-H200.json`
- `deploy/join/node-config-glm53flash-8xH200.json`
- `deploy/join/node-config-glm53flash-B200.json`
- `deploy/join/node-config-glm53flash-B300.json`

同一分支还提供这些文件的 `decode-max` 和 `prefill-max` 变体；参见 [`docs/mlnode-configs.md`](https://github.com/gonka-ai/gonka/blob/main/docs/mlnode-configs.md)。

这些配置也内联复现于 [Host Quickstart](./quickstart.md) 中。

## 通过标准

根据 [SKILL.md → 通过标准](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md#pass-criteria):

- **干净通过** — `validation.passed == true`, `validation.has_mismatches == false`, `n_mismatch == 0`, `fraud_detected == false`。
- **在统计测试容差内存在不匹配时通过** — `validation.passed == true`, `validation.has_mismatches == true`, `n_mismatch > 0`, `fraud_detected == false`。欺诈测试允许每个 `p_mismatch` 最多出现几个不匹配，这仍视为通过。
- **失败** — `validation.passed == false`, `fraud_detected == true`。

退出码：

- `0` — 通过（无论是否在容差内存在不匹配），或验证阶段被跳过。
- `2` — 验证已运行且欺诈测试触发。
- `1` — 验证运行前发生严重错误（下载失败、部署超时等）。

## 当请求的模型不存在工件时

`validate.py` 在 `mlnode/packages/benchmarks/scripts/poc_validation/artifacts/` 下查找工件。如果 `MODEL` 的文件缺失，脚本将退出 `1` 并打印预期文件名以及用于基于已服务该模型的可信 MLNode 构建该文件的确切 `make_artifact.py` 命令。代理不得自行生成向量或替换为其他模型 — 请参阅 [SKILL.md → 当请求的模型不存在工件时](https://github.com/gonka-ai/gonka/blob/main/skills/mlnode-validate/SKILL.md#when-no-artifact-exists-for-the-requested-model)。

## 相关指南

- [Host Quickstart](./quickstart.md) — 每种支持的模型和 GPU 类型的初始部署和 `node-config.json` 示例。
- [ML Node 管理](./mlnode-management.md) — 通过管理 API 添加/更新/启用/禁用 ML Node。
- [基准测试以选择 LLM 最优部署配置](./benchmark-to-choose-optimal-deployment-config-for-llms.md) — 通过 `compressa-perf` 进行性能调优（TP / PP）。
- [Kimi K2.6 启动](./kimi-bootstrap.md) / [MiniMax-M2.7 启动](./minimax-bootstrap.md) / [DeepSeek V4 Flash 启动](./deepseek-bootstrap.md) / [GLM-5.3-Flash 启动](./glm-bootstrap.md) — 链上启动时间线和 `PoCIntent` / 委托交易。
