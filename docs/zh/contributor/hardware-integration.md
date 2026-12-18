# 集成新的加速器

本指南适用于尚未被Gonka主机支持的加速器的所有者或供应商。它说明了在具备该硬件的主机加入网络之前必须具备哪些条件、构建的顺序以及如何检查每一步。本指南基于Intel Gaudi 2的集成过程编写，具体示例见[附录A](#appendix-a-worked-example-intel-gaudi-2)。

本指南中的文件路径均位于[`gonka-ai/gonka`](https://github.com/gonka-ai/gonka)仓库中，除非另有说明其他仓库。

## 背景

Gonka是一个由提供LLM推理服务的主机组成的网络。以下三个事实决定了集成方式：

- **主机运行MLNode。** MLNode是围绕Gonka对vLLM的分支构建的服务
([`gonka-ai/vllm`](https://github.com/gonka-ai/vllm))，并集成了PoC插件 `gonka-poc`
  ([`gonka-ai/gonka-vllm-plugins`](https://github.com/gonka-ai/gonka-vllm-plugins))。主机可提供的模型、其固定权重和启动参数均由链上决定。
- **主机通过模型本身证明其算力。** 每个周期，每个主机运行一次算力证明（PoC）
。在解码方案中，一个工作单位，即一个*nonce*，由256个合成提示词元后接256步模型解码组成；每一步后，隐藏状态被量化为16个点之一，这些点的序列即为产物。其他主机重新计算200个nonce的样本。当验证者与声称的点的差异超过模型容差τ时，该nonce即为*不匹配*，通过对样本进行二项式检验判断主机是否诚实。主机在网络中的权重随其在PoC窗口内计算的有效nonce数量增长。该方案详见
  [`docs/gonka_poc_decode.md`](https://github.com/gonka-ai/gonka/blob/main/docs/gonka_poc_decode.md)。
- **推理服务会被随机抽查。** 另一台主机会用自己的模型重放响应，
response 的 token 已强制执行。自 devshard v6.1 起，投票由种子采样检查决定，"the
  tape"：devshard 为每个请求固定采样种子，验证器重新计算该种子的采样噪声，并统计响应的 token 在对数概率加噪声中未胜出的位置数量。此类位置的占比必须低于模型的 `flip_rate`，且结束响应的 token 单独判断。较早的检查，即存储与重放的对数概率与模型 `validation_threshold` 的差距，仍保留于 tape 无法判断的场景。参见
  [`devshard/docs/proposals/tape-validation.md`](https://github.com/gonka-ai/gonka/blob/devshard-0.2.x-v6.1.0/devshard/docs/proposals/tape-validation.md)
  了解 `devshard-0.2.x-v6.1.0`。

链不了解硬件。阈值按模型划分，而非按设备划分，nonce 的验证器可在任意硬件上运行。当设备的结果在这些阈值内与 CUDA 一致时，设备即可参与，并根据其计算 nonce 的速度按比例获得奖励。因此，集成是软件和证据：无需为设备添加链参数。

其中一部分与模型的算术无关。tape 的噪声是 PyTorch 在 CUDA 上为种子请求所生成的：固定布局下来自 Philox4x32-10 生成器的指数值。若某设备的种子采样器使用其他生成器，则其生成的 token 在多个位置会偏离 tape，如同在其他种子下生成的响应一样，会因正确模型而检查失败。在此类设备上，采样器必须自行计算该流。

## 必须存在的内容

1. vLLM 分支使用该模型的发布参数在设备上提供网络模型服务。
2. 在设备上计算的 Decode PoC 工件被 CUDA 验证器接受，且设备接受
在链的 τ 下由 CUDA 计算的工件。
3. 在设备上提供的推理通过 devshard v6.1 在 CUDA 验证器上的种子采样检查，
且设备提供验证 CUDA 主机的重放。
4. 测得的吞吐量：每分钟 nonce 数和每秒 token 数，以及产生它们的设置。
5. 一个MLNode镜像和设备的节点配置。

## 开始之前

- **设备。** 它必须可从PyTorch访问，并且一个vLLM实例使用的设备组必须
持有一个网络模型。DeepSeek-V4-Flash-0731的FP8格式是一个156 GB的检查点，其发布配置支持
  400 000个token的上下文（`deploy/join/node-config-deepseekv4flash0731-*.json`）。
- **工作。** 这是Python和PyTorch中的引擎工作，而非配置。对于Gaudi 2，大约是2 400
vLLM 分支中的 12 个文件包含 12 行代码（一个设备工作进程、一个注意力后端、一个设备变体模型）以及插件中的 10 个文件包含 500 行代码。
- **版本。** 基于当前 MLNode 镜像使用的版本构建，而非最新分支：
`mlnode/packages/api/Dockerfile` 在发布分支上将叉构建命名为 `VLLM_BASE_IMAGE`，并将
  插件命名为 `GONKA_POC_REF`。
- **CUDA 端。** 运行 `Qwen/Qwen3-0.6B` 的任意单个 CUDA GPU 足以完成第 2 和第 3 阶段。对于
网络模型，PoC 参考已提交至 `gonka-ai/gonka`，因此第 5 阶段无需 CUDA 服务器。第 7
  阶段需要一个提供网络模型的 CUDA 主机；如果没有，请与维护者协调。
- **在哪里提问。** 在投入移植工作之前，请在 `gonka-ai/gonka` 中打开一个 GitHub 讨论
([`CONTRIBUTING.md`](https://github.com/gonka-ai/gonka/blob/main/CONTRIBUTING.md)).

## 工作流程

每个阶段都以一个不依赖于下一阶段的检查结束。在继续之前完成检查：否则后续的失败将无法区分是设备、引擎、模型移植还是 PoC 的问题。

### 第一阶段：主机

通过厂商支持的路径安装厂商的驱动程序、容器运行时和 PyTorch 容器。
在节点上下载模型权重，并根据 Hugging Face 列表通过 sha256 校验每个文件；部分写入的分片会加载并产生看似合理的垃圾数据。使用厂商自己的服务栈在小型模型上运行一次：这能展示平台的能力，并帮助判断后续的慢速步骤是否由你引起。

检查：厂商栈在 `Qwen/Qwen3-0.6B` 上响应聊天请求。

### 第二阶段：设备上的引擎

将分支的默认模型运行器移植到设备上。不要从厂商的运行器开始：PoC 插件和推理验证钩子都接入默认运行器，若改用其他运行器则需重新移植。

- 一个选择设备并弥补设备缺失功能（CUDA 图、Triton 内核）的工作类
CUDA 流和事件）。
- 一个基于引擎的分页 KV 缓存的纯 PyTorch 注意力后端，所有索引均在
设备上构建，步骤内无任何数据读回主机。
- 使用设备自身的通信后端实现张量并行。
- 如果设备仅针对固定形状编译图，请将每一步填充为少数几种尺寸之一。

```text
# in a checkout of the fork, inside the vendor's PyTorch container; builds no CUDA extension
VLLM_TARGET_DEVICE=empty pip install --no-build-isolation -e .
python -m vllm.entrypoints.openai.api_server --model Qwen/Qwen3-0.6B \
  --worker-cls <your worker class> --enforce-eager
```

检查：聊天请求通过标准运行器响应，张量并行度为 2 时的贪婪输出等于并行度为 1 时的输出。将几个贪婪输出与 CUDA GPU 进行比较。

### 第三阶段：设备上的概念验证算术

该概念验证通过整数哈希从种子推导出每层的反射、专家路由和坐标选择，并依赖 CUDA 的一些行为。每个主机必须推导出相同的值，因此在运行概念验证前需探测设备：

| 探测 | 为何重要 | 在 Gaudi 2 上发现 |
|---|---|---|
| 整数宽度和溢出 | 种子是作为 uint32 值存储在 int64 张量中的 murmur3 哈希。 | int64 以 32 位有符号方式计算，加法会饱和：每个哈希均不同。 |
| `torch.topk(sorted=False)` 返回的顺序 | 坐标选择使用该顺序。网络的顺序是 CUDA 的：按升序索引的前 k − 1 个最佳值，然后是第 k 个。 | 不同的顺序。 |
| 类型转换和编译算术的舍入 | 量化激活必须逐位匹配参考值。 | 转换为 FP8 时，对中间值向远离零的方向舍入；同一公式的两个图可能在最后一位上不同。 |
| 缺少的操作和数据类型 | 它们在远离调用的地方表现为错误。 | 没有 bool `index_fill_`，没有 int64 `gather`，没有 uint64 张量。 |
| 种子采样器背后的生成器 | 推理验证会根据固定种子重新计算 CUDA 的 Philox 噪声（第 7 阶段）。 | 另一个流：在与 CUDA 匹配的种子下未采样任何标记。 |
| 图编译器接受的形状 | 在动态图和填充之间做出选择。 | 仅支持固定形状。 |

在独立模块中修复插件内部的探针发现的问题，这些模块不修改参考代码，并在服务器启动时与 CPU 进行自我验证。然后安装插件并使用它启动服务器：

```text
pip install --no-deps -e .                         # in a checkout of the plugin
python -m vllm.entrypoints.openai.api_server ... \
  --worker-extension-cls gonka_poc.worker.PoCWorkerExtension --scheduling-policy priority
```

检查：在`Qwen/Qwen3-0.6B`上，设备验证了在CUDA GPU上计算的32个随机数，且CUDA GPU验证了在设备上计算的32个随机数，无任何不匹配。[附录B](#appendix-b-checking-a-reference-without-mlnode)显示了请求。

### 阶段4。网络模型

- 以纯PyTorch编写模型的参考数学公式，并在CPU上与参考实现逐元素验证
检查点的实现，逐元素验证量化器。
- 将繁重部分替换为设备原生支持的功能，并对剩余的单个操作进行编译
在设备上开销很大。
- 将 KV 缓存保留在引擎的块管理器中，以确保前缀缓存正常工作。
- 在梯级中逐级验证：设备上的每个操作与 CPU 对比；
每个编译的图与它所编译的函数对比；引擎与参考在
 提示上的对比；缓存的重复和前缀共享提示。

检查：参考提示通过引擎返回参考令牌，使用张量并行性和
 发布配置的参数。

### 第五阶段：网络模型的原型验证

在设备上验证模型的已提交解码参考：在CUDA上计算了200个nonce
(`mlnode/packages/benchmarks/scripts/poc_validation/artifacts/<model>-decode.json`)。
计算模型在链的τ处的不匹配数（`decodePoCTemplates`在
`inference-chain/app/upgrades/v0_2_17/poc_decode.go`中），而不仅限于参考中存储的容差。
使用200个nonce时，测试报告了31个不匹配的欺诈行为；诚实的设备应远低于此数值。

检查：参考通过。保留完整响应；阶段6将在每次更改后重复此检查。

### 第六阶段：速度

设备上的主机通过每分钟的nonce数量获得收益，因此在更改任何内容之前进行测量：

- 每个引擎步骤的时间及其包含的行数——一个PoC轮次包括预填充阶段
后跟解码步骤，且它们的成本无关；
- 通过在热服务器上关闭各部分，统计每个步骤各部分的占比；
- 在真实尺寸下单独在单个设备上运行每个编译图，以比较重写效果。

然后按规模顺序依次调整参数，并在每次调整后重复阶段5：将解码批次增加到KV缓存所能容纳的大小、每步的提示词数量、保持结果逐位一致的慢速图重写，以及从主机移至设备的派生计算。从热服务器读取速率；在首次使用时编译图的设备上，前几轮会较慢。

检查：第5阶段通过最终构建；速率使用产生它们的设置进行记录。

### 第7阶段。推理验证

该检查由devshard执行，并在验证器上运行；`devshard/docs/proposals/tape-validation.md`描述了它并列出了每个模型测量的诚实份额。设备在双方均参与。

作为执行者，设备必须在CUDA的噪声上采样一个带种子的请求：

- vLLM采样一个请求，该请求在每个指数抽样上将`seed`作为概率的最大值
token. 使设备上的采样器按照磁带文档提供的布局，从 Philox4x32-10 流中提取这些采样，而不是使用设备自身的生成器。
- 首先在小模型上进行比较：在多个请求中，每次生成一个 token（`max_tokens` 1），使用相同的提示词
和种子，温度为 1，设备和 CUDA GPU 在几乎每次请求中返回相同的 token。较长的响应在首次接近平局时开始分叉，因此由磁带进行比较，而非逐 token 比较。

作为验证器，设备仅提供带有强制 token 的重放以及响应 token 和前五个最可能 token 的处理后对数概率；devshard 计算噪声。

然后统计网络模型上的翻转次数，双向统计：设备上提供并在 CUDA 上重放的答案，以及 CUDA 上提供并在设备上重放的答案。当答案的 token 不是重放返回的候选集中对数概率加噪声后的最高分时，该位置即为一次翻转；衡量标准是翻转位置的数量。对于答案结尾，记录真实结束 token 落后于该位置最高分 token 的距离。devshard 从存储的答案及其重放（`TapeOfReplay` 在 `common/validation/tape.go` 中）计算这两项，并将其作为 `steps`、`count`、`end` 和 `end_gap` 写入其 `tape validation` 日志行。覆盖磁带文档涵盖的内容：温度 0 到 1、top-p 和 top-k、工具调用、`json_object`、推理关闭、长答案和长提示。

早期的比较可以在不使用 devshard 的情况下运行，适用于磁带不进行判断的情况：

```text
python3 mlnode/packages/benchmarks/scripts/inference_validation/inference.py \
  --exp-name device_to_cuda --url http://<device host>:<port>
python3 mlnode/packages/benchmarks/scripts/inference_validation/validation.py \
  --inference-artifact <experiment dir>/inference_results.jsonl --validation-url http://<cuda host>:<port>
```

检查：在两个方向上，翻转的比例均在磁带文档为模型提供的诚实范围内，且在其 `flip_rate` 下，真实结束标记位于 `end_gap_limit` 内，之前的比较始终高于 `validation_threshold`。

### 阶段 8. 服务基准测试

在多种并发度下测量每秒输出标记数、首标记延迟，以及具有长共享前缀的负载，使用发布配置文件的上下文长度。记录每个请求持有的 KV 缓存大小：它可能在计算能力之前限制并发量。

### 阶段 9. MLNode 镜像与节点配置

- 基于供应商基础镜像的 MLNode 镜像，包含指定提交的分叉和插件，遵循
`mlnode/packages/api/Dockerfile`。
- `deploy/join/node-config-<model>-<device>.json` 使用阶段 6 的设置。
- 驱动程序和供应商软件版本、冷启动时间。
- 通过 MLNode 的端到端检查，`skills/mlnode-validate`：

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode>:8080 --model <model id> --scheme decode
```

- 镜像上的生命周期：推理、PoC、停止、推理，连续两次；在聊天负载下进行 PoC；一次重启。

### 阶段 10. 发布

| 步骤 | 负责人 |
|---|---|
| 将设备分支变基到当前发布版本；重复阶段 5 和 7。 | 集成者 |
| 向分叉和插件提交拉取请求，优先提交不依赖模型的部分。 | 集成者；维护者审核 |
| 向 `gonka-ai/gonka` 提交拉取请求：节点配置、镜像，以及阶段 5 至 9 的证据，格式为 [`release-candidate-gpu-profile.md`](https://github.com/gonka-ai/gonka/blob/main/docs/release-candidate-gpu-profile.md)。 | 集成者；维护者审核 |
| 构建并发布 MLNode 镜像。 | 维护者 |
| 在测试网络上进行完整一轮，设备主机与 CUDA 主机并行运行。 | 维护者与集成者 |

设备无需治理投票。其每 8 台设备的吞吐量可与 GPU 类别一同列在 [`proposals/multi-model-poc/dynamic-coeff-init.md`](https://github.com/gonka-ai/gonka/blob/main/proposals/multi-model-poc/dynamic-coeff-init.md) 中；是否纳入模型系数属于治理决策。新模型所需的实验见 [在链上发布模型](model-release-experiments.md)。

## 附录 A. 实例：Intel Gaudi 2

Intel Gaudi 2（HL-225，96 GB，每服务器 8 张卡），Intel Gaudi 软件 1.24.2，仅用于设备注册的 `vllm-gaudi` 平台插件 0.30.0。模型：DeepSeek-V4-Flash-0731 FP8，张量并行度为 4，每服务器两个实例。

### 代码

这些分支均未合并，也尚未提交拉取请求。它们从分叉的 `release/v0.30-decode-int` 在 `92aa868134` 处分叉，从插件的 `decode/vlm030` 在 `gonka-poc` 0.2.1 处分叉。

| 仓库 | 分支 | 头部 | 内容 |
|---|---|---|---|
| `gonka-ai/vllm` | [`feat/gaudi2`](https://github.com/gonka-ai/vllm/tree/feat/gaudi2) | `0c991914e0` | 阶段 2：`vllm/v1/worker/hpu_torch_worker.py`，`vllm/v1/attention/backends/torch_paged_attn.py`，张量并行，批处理桶。 |
| `gonka-ai/vllm` | [`feat/gaudi2-deepseek`](https://github.com/gonka-ai/vllm/tree/feat/gaudi2-deepseek) | `0e4cdf7ee0` | 阶段 4 和 6：`vllm/models/deepseek_v4/hpu/`。用于运行的分支。 |
| `gonka-ai/vllm` | [`feat/gaudi2-deepseek-async`](https://github.com/gonka-ai/vllm/tree/feat/gaudi2-deepseek-async) | `7a21d1d118` | 设备上的异步调度。它可行，但 PoC 轮次在启用后更慢，因此不包含在运行分支中。 |
| `gonka-ai/gonka-vllm-plugins` | [`feat/gaudi2`](https://github.com/gonka-ai/gonka-vllm-plugins/tree/feat/gaudi2) | `86107fd` | 阶段 3：`host_random.py`，`int32_random.py`。 |
| `gonka-ai/gonka-vllm-plugins` | [`feat/gaudi2-deepseek`](https://github.com/gonka-ai/gonka-vllm-plugins/tree/feat/gaudi2-deepseek) | `88b8594` | 在 `feat/gaudi2` 基础上的第5和第6阶段。用于运行的分支。 |

### 状态

| 阶段 | 状态 |
|---|---|
| 1–3 | 完成。Qwen3-0.6B：张量并行度2等于1；在CUDA GPU上双向验证了32个nonce，无任何不匹配。 |
| 4 | 使用16384个token的上下文完成：参考提示返回了全部17/17个参考token。400000个token的上下文和发布配置的解析器参数未被测试。 |
| 5 | 完成。解码参考，200个nonce：0个超过参考的容忍阈值0.05；5个超过链的τ阈值0.027（来自31个欺诈）。6.8–7.0%的步骤存在差异；每个nonce的最大偏差：中位数0.013，最大值0.038–0.046。 |
| 6 | 完成。每个4卡实例每分钟225–228个nonce。 |
| 7 | 未开始。该卡的生成器产生与CUDA不同的流，因此受种子控制的采样器必须自行计算Philox采样后，检查才能通过。 |
| 8 | 仅在第6阶段前测量：512个并发请求下，每卡每秒输出207.7个token；在具有长共享前缀的负载下为24.7–34.8。 |
| 9, 10 | 未开始。 |

### 速度

| 杠杆 | 每4卡每分钟nonce数 |
|---|---|
| 起点，解码批次256 | 87 |
| 解码批次1024，KV缓存限制 | 173 |
| 激活舍入和RoPE的逐位精确重写 | 198 |
| 每步16384个提示token而非4096 | 225–228 |

解码步骤的一半是厂商的MoE内核，其耗时取决于所触及的专家数量，而非行数，因此批次是最大的杠杆。作为对比，相同模型在CUDA上的发布配置见[`release-candidate-gpu-profile.md`](https://github.com/gonka-ai/gonka/blob/main/docs/release-candidate-gpu-profile.md)。这些测量值来自测试服务器，非准入限制或校准权重。

### 服务器命令

```text
VLLM_SKIP_WARMUP=true GONKA_POC_FUSED=0 OMP_NUM_THREADS=8 PT_HPU_ENABLE_EAGER_CACHE=true \
python -m vllm.entrypoints.openai.api_server \
  --model <path to DeepSeek-V4-Flash-0731> --served-model-name deepseek \
  --worker-cls vllm.v1.worker.hpu_torch_worker.HPUTorchWorker --enforce-eager --no-async-scheduling \
  --tensor-parallel-size 4 --gpu-memory-utilization 0.9 --block-size 256 --max-model-len 16384 \
  --max-num-seqs 1024 --max-num-batched-tokens 16384 \
  --worker-extension-cls gonka_poc.worker.PoCWorkerExtension --scheduling-policy priority
```

## 附录B. 不使用MLNode检查参考

在设备的MLNode镜像可用前，将参考发送至vLLM服务器的PoC路由。这是`validate.py`通过MLNode发出的请求。

```python
import json, sys, urllib.request

url, served_model, reference = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
entries = reference["artifacts"][:200]
artifacts = [{"nonce": int(a["nonce"]), "vector_b64": "",
              "k_points_steps": [int(c, 16) for c in a["k_points"]]} for a in entries]
body = {
    "block_hash": reference["block_hash"], "block_height": int(reference.get("block_height", 100)),
    "public_key": reference["public_key"],
    "node_id": int(reference.get("node_id", 0)), "node_count": int(reference.get("node_count", 1)),
    "nonces": [a["nonce"] for a in artifacts], "batch_size": 100, "wait": True,
    "params": {"model": served_model, "seq_len": int(reference["seq_len"]), "k_dim": int(reference["k_dim"]),
               "decode": True, "max_tokens": int(reference["max_tokens"])},
    "validation": {"artifacts": artifacts},
    # the chain's tau for the model and the chain's significance level
    "stat_test": dict(reference["stat_test"], dist_threshold=float(sys.argv[4]), fraud_threshold=0.01),
}
request = urllib.request.Request(url + "/api/v1/pow/generate", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
result = json.loads(urllib.request.urlopen(request, timeout=7200).read())
print({k: result[k] for k in ("n_total", "n_mismatch", "p_value", "fraud_detected")})
```

```text
python3 check_reference.py http://127.0.0.1:8000 deepseek deepseek-ai-deepseek-v4-flash-0731-decode.json 0.027
```

要计算nonce而非验证它们，请发送相同的请求体，但去掉`validation`和`stat_test`；响应将包含生成的工件。
