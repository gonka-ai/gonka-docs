# Gonka仪表板的H100等效值

H100等效值应回答一个实际问题：需要多少张H100 GPU才能匹配Gonka网络的计算能力？

## 为什么要更改当前的计算方法？

[v0.2.16的仪表板维护者备忘录](dashboard-maintainer-memo-v0.2.16-h100.md)描述了一种方法：将网络的总奖励权重除以每张H100的中位奖励权重。对于每个合格节点，将节点的PoC权重乘以模型的系数，再除以该节点报告的H100数量。

每张H100的奖励权重过高或过低会移动中位数。在总网络奖励权重相似的情况下，较高的中位数会使网络在H100术语下显得更小，而较低的中位数则会使网络显得更大。

例如，在第467和468个周期之间，总奖励权重下降了2.3%，但H100等效值却增加了四倍以上，从1,163增至4,753。

## 如何计算H100等效值

对于每个模型，将该模型在周期内的网络总原始Proof of Compute（PoC）权重除以该模型的每张H100基准值，然后将结果相加，得到网络的H100等效值。

```text
H100 equivalent for a model = Raw PoC weight for that model / Reference PoC per H100 for that model

Network H100 equivalent = Sum of the model H100 equivalents

Reference PoC per H100 = (Nonces per minute per eight H100 / 8) × (Expected PoC duration in seconds / 60)
```

- **某模型的原始PoC权重** 是该模型和周期内链上记录的 `poc_weight` 值的总和。
- **每八张H100每分钟的参考Nonce** 来自基准数据中的 `nonces_per_min_8gpu`。除以八即为基准设置中每张GPU的吞吐量份额。[基准数据](https://github.com/gonka-ai/gonka/blob/7359540a39097e1c31d0aefc217a792b22f22f4e/proposals/multi-model-poc/data/snapshot-2026-09-23/benchmarks_8gpu.csv)
- **预期PoC持续时间** 是链上用于标准化 `poc_weight` 的窗口，单位为秒，即 `(poc_stage_duration + poc_exchange_duration) × 5.41`。

## 历史比较显示

在30个周期（447–476）中，旧方法下相邻周期间任一方向的中位变化为40.6%，而新方法下为12.8%。旧方法中有12次转换的变化超过50%，而新方法下29次转换中无一次超过50%。

| 周期 | 总奖励权重 | 旧H100等效值 | 新H100等效值 |
| --- | ---: | ---: | ---: |
| 467 → 468 | 1,773,646 → 1,732,082 | 1,163 → 4,753 | 3,010 → 2,819 |
| 469 → 470 | 1,829,306 → 1,834,171 | 5,091 → 1,319 | 2,835 → 3,119 |
| 473 → 474 | 1,894,681 → 1,215,479 | 5,857 → 10,036 | 3,488 → 2,093 |

![从447到476周期，基于中位数和建议的每模型PoC方法的H100等效值。](./images/h100-comparison.png)

## 实现说明

每个周期更新一次标题，当该周期的权重出现在 `current_epoch_group_data` 中时。使用该端点识别PoC期间的有效周期。

1. **查找周期及其模型。** 查询 `GET /chain-api/productscience/inference/inference/current_epoch_group_data`。读取 `epoch_group_data.epoch_index` 和 `epoch_group_data.sub_group_models`。
2. **对每个模型的原始PoC权重求和。** 对每个模型ID，查询 `GET /chain-api/productscience/inference/inference/epoch_group_data/{epoch_index}?model_id={model_id}`。在该模型的 `epoch_group_data` 中求和 `validation_weights[].ml_nodes[].poc_weight`。记录的值可能包括为保留节点向前传递的PoC权重。
3. **转换为H100等效值。** 使用每个模型的H100基准和生成该周期权重的常规PoC方案。将基准按该周期的预期PoC持续时间缩放。将每个模型的原始PoC总量除以其H100参考值，然后相加。仅在显示时进行四舍五入。[预填充PoC基准](https://github.com/gonka-ai/gonka/blob/7359540a39097e1c31d0aefc217a792b22f22f4e/proposals/multi-model-poc/data/snapshot-2026-09-23/benchmarks_8gpu.csv)

在所有模型子组可用且每个具有正PoC权重的模型都有匹配基准时发布H100等效值。记录总和为零的模型贡献为零。

### 第476周期检查

此检查使用2026年9月的预填充基准和历史比较中使用的189.35秒参考窗口。对于GLM，H100参考值为 `(1,775 ÷ 8) × (189.35 ÷ 60) ≈ 700.20`。

| 模型 | 原始PoC权重 | 每块H100的参考PoC | H100等效 |
| --- | ---: | ---: | ---: |
| GLM 5.3 Flash | 872,489 | 700.20 | 1,246.06 |
| MiniMax M2.7 | 1,700,642 | 1,868.25 | 910.28 |
| DeepSeek V4 Flash | 798,627 | 1,211.84 | 659.02 |

总计为2,815.36个H100等效。在标题中显示2,815个H100。

### 解码PoC

在v0.2.17计划下，常规PoC在解码确认试验期间保持预填充状态。当周期权重来自常规解码PoC时，仪表板切换为匹配解码基准。
