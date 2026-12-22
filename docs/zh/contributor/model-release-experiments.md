# 在链上发布模型：必需的实验

本指南面向希望让网络主机服务尚未上链的模型的团队。它按执行顺序列出模型激活前所需的实验：每个实验的必要性、使用的工具、需记录的内容、必须通过的门槛以及产生的参数。

本指南中的文件路径均位于 [`gonka-ai/gonka`](https://github.com/gonka-ai/gonka) 仓库，除非另有指定其他仓库。

## 背景

网络对模型有四项要求，以下每一项实验均服务于其中一项。

- **所有主机运行相同的模型。** 链上固定了 Hugging Face 仓库、修订版本和
启动参数。主机通过 MLNode 服务启动模型，该服务基于 Gonka 对 vLLM 的分叉并集成 PoC 插件 `gonka-poc`。
- **主机需证明其在模型上的计算能力。** 每个周期，主机以解码模式运行计算证明（PoC）：一个 *nonce* 包含 256 个合成提示词元和 256 步模型解码，每层后进行种子反射和种子专家路由；每步后隐藏状态被量化为 16 个点之一，点序列即为产物。其他主机重新计算 200 个 nonce 的样本。当验证者与声称的点之间的*偏差*超过模型容差 τ 时，该 nonce 为*不匹配*；通过以期望诚实率 ⟦MDKEEP0⟧ 为基准的二项检验，判断诚实或欺诈。τ 需足够宽松以适应不同 GPU 上的诚实主机，同时足够严格以识别模型的廉价替代品。参见
[`docs/gonka_poc_decode.md`](https://github.com/gonka-ai/gonka/blob/main/docs/gonka_poc_decode.md) 和
- [⟦MDKEEP2⟧](https://github.com/gonka-ai/gonka/blob/main/docs/binom-stattest.md)。
**服务的推理结果会被随机抽查。** 另一主机使用响应的词元强制重放响应。自 devshard v6.1 起，投票由种子采样检查“磁带”完成：devshard 为每个请求固定采样种子，验证者重新计算该种子的采样噪声并统计*翻转*次数——即响应词元并非 log-probability 加噪声后最大值的位置。诚实主机在少数百分比位置发生翻转；该计数与模型的预期比例 `flip_rate` 进行检验，响应末尾的词元单独与 `end_gap_limit` 比较。更早的检查方法——存储与重放 log-probability 之间的距离与 `validation_threshold` 比较——在磁带无法判断时投票。参见
- [⟦MDKEEP3⟧](https://github.com/gonka-ai/gonka/blob/devshard-0.2.x-v6.1.0/devshard/docs/proposals/tape-validation.md) 关于 ⟦MDKEEP4⟧。
**不同模型的工作可比较。** 主机权重为其有效 nonce 数量乘以模型系数，系数由实测吞吐量推导得出。参见

[⟦MDKEEP0⟧](https://github.com/gonka-ai/gonka/blob/main/proposals/multi-model-poc/dynamic-coeff-init.md)。

## 下文使用的术语。*GPU 配置*：GPU 类型、每个 vLLM 实例的 GPU 数量及其设置，例如 4× H100。*共识参数*：所有主机必须使用的 vLLM 参数，区别于每种配置的参数。*定向对*：在 A 上生成并在 B 上验证的产物或响应；A 对 B 和 B 对 A 是两对。*诚实对*：双方均运行已发布模型。*欺诈端*：一方运行更廉价的替代品。*黄金参考*：在可信主机上计算并提交至仓库的 nonce，用于验证任何主机。

- 实验前准备
- 权重在 Hugging Face 上以固定修订版本公开。
模型运行在当前 MLNode 镜像的 vLLM 版本中（`mlnode/packages/api/Dockerfile` 在
- ⟦MDKEEP0⟧）。若需更新 vLLM 或新增模型代码，则属于引擎工作，需优先完成。
- 模型适配主机所用的 GPU 配置，以及其预期服务的上下文长度。
该想法已在 GitHub 讨论中提出（[⟦MDKEEP0⟧](https://github.com/gonka-ai/gonka/blob/main/CONTRIBUTING.md)）。激活是治理决策；实验是其证据。

无需单一团队运行全部内容。以往发布结合了多个团队的协作，并在拉取请求中注明贡献。

## 发布所设定的内容

| 产物 | 位置 | 来源 |
|---|---|---|
| 模型 ID、仓库、固定修订版本 | `Model.id`、`hf_repo`、`hf_commit` | E1 |
| 共识参数 | `Model.model_args`；`additional_args` 的黄金参考 | E1、E2 |
| 种子采样检查：`flip_rate`、`end_gap_limit` | devshard v6.1 从操作员的 `DEVSHARD_TAPE_MODELS` 获取，然后从链上模型记录（`tape_flip_rate`、`tape_end_gap_limit`，由 gonka-ai/gonka#2408 添加）获取，最后从内置表获取 | E7、E8 |
| 早期 log-probability 比较的阈值 | `Model.validation_threshold` | E7、E8 |
| PoC 参数：`seq_len` 256、`decode_steps` 256、τ 为 `stat_test.dist_threshold`、`p_mismatch` | `PoCModelConfig.schemes` 的解码块 | E5、E6 |
| 系数界限与相对难度 | `DynamicCoefficientModelConfig`：`coeff_min`、`coeff_max`、`relative_difficulty`；`target_share_bps` 是治理选择 | E11 |
| 首次产生惩罚的周期 | `PoCModelConfig.penalty_start_epoch` | 发布计划 |
| 每种 GPU 配置的节点配置 | `deploy/join/node-config-<model>-<GPU>.json` | E1、E3、E4 |
| MLNode 镜像，按摘要 | `deploy/join/docker-compose.mlnode.yml` | E10 |
| 黄金参考 | `mlnode/packages/benchmarks/scripts/poc_validation/artifacts/<model>-decode.json` | E10 |
| 证据 | `docs/release-candidate-gpu-profile.md` 和拉取请求描述 | 全部 |
| 主机指令 | 此网站上的一个引导页面，例如 [DeepSeek V4 Flash 引导](../host/deepseek-bootstrap.md) | E1 |

`Model.units_of_compute_per_token`、`v_ram`、`throughput_per_nonce` 和 `context_window` 由发布经理设置；MiniMax M2.7 注册为 10000、320 和 5000。

从以下位置复制代码：模型记录及其在 `inference-chain/app/upgrades/v0_2_13/upgrades.go` 中的 PoC 块（`minimaxGovernanceModel`、`minimaxPoCModelConfig`）；`v0_2_17/poc_decode.go` 中三个当前模型的解码参数（`decodePoCTemplates`）。

## 硬件

- 将向主机宣传的每种 GPU 配置。以往发布涵盖 1× B300、2× B200、2× H200 和
4× H100。
- 系数所源自的四类，每类八种 GPU：H100、H200、B200、B300。
- 为进行公正比较，至少需要两种 GPU 家族和每种家族的两台服务器。
- 一台被信任为诚实的主机，用于计算黄金参考。

## 实验

### E0. PoC 附加到模型

原因：只有当证明贯穿整个模型时，它才有意义。在新架构上，插件可能找不到可反射的层或可播种的路由器，但 PoC 仍会返回工件。

方法：使用 `--worker-extension-cls gonka_poc.worker.PoCWorkerExtension` 启动模型，并读取日志中插件的行 `PoC native attach: N layers, ..., M MoE routers seeded`。

网关：N 是解码器层数，M 是 MoE 层数；若模型的路由器按 token ID 选择专家，则插件会拒绝，除非主动将其添加到列表中。主机验证自身的随机数，无不匹配；使用另一个区块哈希时，轨迹会不同。

### E1. 每种 GPU 配置的启动设置

原因：主机需要能在其硬件上启动和运行的设置，而链需要所有主机共用的参数。

方法：为每种配置查找张量并行度、GPU 内存份额、`--max-model-len`、`--max-num-batched-tokens`、`--max-num-seqs`、KV 缓存数据类型以及模型的分词器、工具和推理解析器。锁定修订版本。

记录：完整的参数列表、驱动和 CUDA 版本、冷启动时间、MLNode 在服务器上启动的实例数量。网关：所有配置均在冷启动允许时间（目前为 3600 秒）内启动。

### E2. 功能检查

原因：共识参数在激活时即冻结；损坏的模板或解析器无法由主机修复。

方法：在每种配置上通过 MLNode 进行：使用模型自身的模板进行聊天、工具调用、以 `message.reasoning` 返回推理、关闭推理、使用 JSON 模式进行结构化输出、在完整上下文长度下发送请求、流式和非流式响应。

网关：所有配置均使用相同的共识参数通过所有检查。

### E3. 服务能力与压力测试

原因：在负载下丢弃请求的配置将失去主机奖励，网络也将失去响应能力。

如何：在多种并发量和具有长共享前缀的负载下，测量每秒输出的token数；一个请求使用完整上下文；在并发下处理长提示。校准 `--max-num-seqs`。如果考虑推测解码，请对比开启和关闭推测解码时的预期流量，并记录其消耗的KV容量。

网关：在持续运行期间，无请求丢失、无GPU错误、无内存溢出或引擎重启。

### E4. PoC吞吐量

为什么：它为每个配置文件设置PoC批次，并作为系数的输入。

如何：在预热后，每个vLLM实例以及服务器上所有实例同时运行时，测量每分钟的nonce数，直至达到KV缓存容量上限。脚本从参考值读取PoC参数，因此在测量前，需先使用E10命令在一台主机上生成参考值。

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode>:8080 --model <model id> --scheme decode \
  --reference <first reference> --skip-validate --batch-size <PoC batch>
```

记录：每个配置文件的表格以及每8张GPU的速率。网关：为节点配置选择的批次在每个配置文件上均能完成。

### E5. PoC，诚实边界

为什么：这用于选择τ。两个位于不同GPU上的诚实主机由于四舍五入在某些步骤上存在分歧；τ必须覆盖这种差异。

如何：在一个GPU家族上计算参考值（E10的`make_artifact.py`命令），并在另一个家族上验证，对每一对家族以及同一家族的两台服务器，每对至少进行200个nonce的测试。响应中列出每个nonce的分歧步骤数和最大偏差。

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode on family B>:8080 --model <model id> --scheme decode \
  --reference <reference computed on family A> --threshold <candidate tau> --skip-throughput
```

记录：每候选τ下，步骤不一致的比例、每个nonce的最大差距（中位数、p90、最大值）以及200个nonce中不匹配的数量。网关：在选定的τ下，每个诚实对的不匹配数远低于200中的31个（测试报告欺诈的阈值）（`p_mismatch` 0.1，显著性0.01）。截至目前的τ：0.0395 MiniMax M2.7，0.027 DeepSeek-V4-Flash，0.017 GLM-5.3-Flash。

### E6. 证明概念，欺诈手段

原因：此检查用于确认所选τ仍能捕获更便宜的替代方案。

方法：使用同一检查点的另一种量化方式、不同模型、点被替换的轨迹，以及无需完整计算生成的轨迹，验证诚实模型的nonce。测量每种更便宜的变体计算nonce的速度提升：这即是激励的大小。

网关：在选定的τ下，每个手段在每个验证GPU系列上均被报告为欺诈。无法区分的手段将在证据中注明其决策：允许作为模型的变体（此时E11使用每类中最快的允许变体）或交由独立策略处理。

### E7. 推理验证，诚实端

原因：此步骤选择`flip_rate`并确认`end_gap_limit`用于种子采样检查，以及`validation_threshold`用于先前的比较。三者均读取相同的回放数据。

方法：统计诚实模型的翻转次数。在每个GPU系列上使用固定种子提供请求，并在所有系列（包括源）上回放每个回答。当回放返回的候选中，回答的token不是log概率加噪声后的胜出者时，该位置即为一次翻转；度量为翻转数/位置数。对于回答结尾，取以真实结束token结尾的回答，并记录该token落后于其位置胜出者的距离。覆盖温度0至1、top-p和top-k、频率惩罚、`json_object`、工具调用、停止字符串、推理关闭、长回答和长提示。

devshard从存储的回答及其回放（`TapeOfReplay`在`common/validation/tape.go`中）计算这些数值，并将其写入其`tape validation`日志行中的`steps`、`count`、`end`和`end_gap`；尚无份额的模型将获得临时份额在`DEVSHARD_TAPE_MODELS='{"<model id>":{"flip_rate":0.05}}'`中。仅进行比较时无需devshard：

```text
python3 mlnode/packages/benchmarks/scripts/inference_validation/inference.py \
  --exp-name <name> --url http://<serving host>:<port> --n-prompts 1000
python3 mlnode/packages/benchmarks/scripts/inference_validation/validation.py \
  --inference-artifact <experiment dir>/inference_results.jsonl --validation-url http://<validating host>:<port>
```

记录：每定向对的翻转比例；真实结束token的差距；比较的相似性、最小值及其对输出长度的依赖性（`mlnode/packages/benchmarks/scripts/analysis/inference_length_vs_distance.py`）。

门：`flip_rate` 是测得的最大诚实比例加两个点的余量，在该值下大约每一百个诚实回答中被拒绝的不超过一个。截至目前：0.08 DeepSeek-V4-Flash（诚实 3.4–6.0%），0.08 MiniMax M2.7（1.7–4.6%），0.09 GLM-5.3-Flash。真实的结束标记远在 `end_gap_limit` 内部，目前已观察到 10 个 logits（诚实结束标记最多落后 0.10）。`validation_threshold` 严格低于所有诚实对并留有余量；截至目前：0.94 Qwen，0.90 Kimi K2.6，0.922 MiniMax M2.7。

### E8. 推理验证，欺诈侧

原因：此检查确保 E7 的值能区分欺诈与诚实。

方法：对欺诈样本使用相同的两个计数，并在诚实模型上验证。

- 翻转：在另一个种子或无种子下采样的回答，以及经过剪枝或更重度处理的回答
量化检查点。
- 答案结束：答案被截断，并强制在截断处插入结束标记。其间隔与E7的真实结束标记的
间隔进行比较。

记录：每条分支的翻转比例和被拒绝答案的比例；强制结束标记的间隔以及被拒绝的截断答案比例。以规模而言，DeepSeek-V4-Flash在0.08时：另一个种子偏离冠军20%，约四分之三的答案被拒绝；剪枝后专家数量减半的检查点偏离18%，五分之四的答案被拒绝。强制结束标记的logits比真实标记低9至48，而真实标记最多仅差0.10。

门控：在E7的取值下，每条分支被拒绝的频率足以使其无利可图，或在证据中被指出未被捕捉。极短的答案因设计原因未被捕捉。

### E9. 隔离与生命周期

为什么：PoC 和聊天共享同一个引擎，主机在每个周期间切换它们。

如何，在最终镜像上：推理、PoC、停止、推理，连续两次；在聊天负载下进行一轮 PoC；在 PoC 轮次后立即有一个与之前请求共享前缀的聊天请求；在提供聊天服务时进行验证；在一台服务器上多个实例同时负载；MLNode 重启。

网关：PoC 之后的每个请求返回 200，负载下计算的 nonce 验证通过，无 GPU 错误、内存溢出或引擎重启。

### E10. 黄金参考与最终镜像

为什么：参考值是主机和评审者检查安装的依据。

如何：在可信主机上使用选定的 τ 计算参考值，然后在每个公布的配置文件（`skills/mlnode-validate`）上检查发布的镜像是否匹配。

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/make_artifact.py \
  --mlnode-url http://<trusted mlnode>:8080 --model <model id> --scheme decode \
  --num-nonces 200 --dist-threshold <tau> --out artifacts/<model>-decode.json
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode>:8080 --model <model id> --scheme decode
```

网关：每个配置文件均通过；compose 文件中的镜像摘要即为已测试的摘要。

### E11. 系数

为什么：若无系数，主机都将转向每 GPU 生成最多 nonce 的模型。

如何：从 E4 获取 H100、H200、B200 和 B300 每 8 张 GPU 每分钟的 nonce 数，针对每类中允许的最快变体，应用 `proposals/multi-model-poc/dynamic-coeff-init.md` 中的公式：每类相对于基准模型的奇偶系数，`coeff_min` 和 `coeff_max` 在极端奇偶性外 5% 范围内，`relative_difficulty` 为 8×H100 的吞吐量比率。

记录：测量表及三个派生值。

### E12. 网络预演

为什么：这是唯一一个与主机共同测试链侧的环节。

如何：在已注册模型的测试网络上，旧镜像和新镜像的主机完成一个完整周期，包括 PoC 和确认 PoC，其间进行推理验证，主机切换模型，并测试升级处理器。

网关：预演期间无诚实主机丢失权重或被报告。

## 顺序

E0 至 E3 决定模型是否值得继续，并确定共识参数；若这些参数改变，其后所有内容均无效。E4 至 E6 与 E7 至 E8 可在相同服务器上并行运行。E9 和 E10 需要最终镜像，E11 需要 E4 在四类上的结果，E12 需要全部内容。

在 E5 之后更改 vLLM 分支、插件或共识参数，至少需重复 E5、E7 和 E10：阈值描述的是一个构建版本。

## 拉取请求所包含的内容

- MLNode 端，向 `main`：节点配置、包含镜像摘要、黄金参考和
证据文档的 compose 文件。描述列出了拉取请求的内容、启动设置、硬件配置表和验证结果；`docs/release-candidate-gpu-profile.md` 是以往发布以预期形式的证据。
- 链端，向升级分支：模型记录、其 `PoCModelConfig`、系数配置
和处理程序测试，每个激活候选仅列出一次，并附上其来源实验。

在新的硬件类别上运行模型是一个独立任务，详见
[Integrating a new accelerator](hardware-integration.md)。
