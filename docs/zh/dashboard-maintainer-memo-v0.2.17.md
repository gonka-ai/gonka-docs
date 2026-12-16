# 仪表板维护者备忘录 — Gonka v0.2.17

本备忘录涵盖 Gonka v0.2.17 中影响仪表板、探索器以及其他收集和显示网络数据的应用的变更。

## 交易费用报告

要报告支付的网络费用，请读取 `fee` 事件的 `tx` 属性。`tx.auth_info.fee` 中的金额是签名者授权的费用。在升级前，DevShard 押金结算即使链未收费，也可能携带正的签名费用。

例如，[区块 7,570,763 的结算](https://node3.gonka.ai/chain-api/cosmos/tx/v1beta1/txs/CEBDDA095131095F4C4ED663B05853530B67EE4B4649C1F32AA005FD10A4F3D1) 指定为 0.001 GNK。`fee` 属性为空，该结算免费。请为此交易报告 0 GNK。

从升级高度起，即使押金在之前开启，链也会对结算收费。请对历史和新交易均使用事件数据。

## PoC 模型参数

升级将 `seq_len`、`stat_test` 和 `dynamic_coefficient` 移至 [`model.schemes[]`](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/app/upgrades/v0_2_17/upgrades.go#L502-L539)。选择与阶段 `recipe.scheme` 匹配的条目。在数值响应中，`0` 表示 Prefill，`1` 表示 Decode。升级在将值迁移到 `model.schemes[]` 后清除旧字段。

## PoC 验证与投票

在 v0.2.17 之前，链可能存储了无权对特定模型投票的验证者投票。这些投票在计算最终结果时被忽略。

从 v0.2.17 开始，链在存储投票前会检查 [每个模型的投票资格](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/proto/inference/inference/poc_validation_snapshot.proto#L6-L33)。包含多个投票的交易即使 [仅部分投票被记录](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/keeper/msg_server_poc_validations_v2.go#L122-L241) 仍可成功。

如果您的仪表板从交易数据中统计投票，请改用 `poc_v2_validations_for_stage/{block_height}`。每个阶段、参与者和模型中，对每个验证者的已记录投票仅计一次。

## Decode PoC 试验

在过渡期间，每个纪元的第一个确认 PoC (cPoC) 会运行 Decode 试验。后续 cPoC 使用 Prefill。链会记录试验的提交和投票，但不减少已确认权重。

从 `confirmation_poc_events/{epoch_index}` 中的每个事件读取 `recipe.scheme` 和 `recipe.tracking`。带有 `tracking = true` 的 Decode 事件即为试验。

从 v0.2.17 开始，链在配置的保留期（当前为一个纪元）后 [删除已完成 cPoC 的验证记录](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/keeper/confirmation_poc_cleanup.go#L80-L100)：一旦下一个纪元开始，投票即被移除。此规则也适用于过去的 cPoC。链将在升级高度（7585000）后立即开始删除现有历史记录，因此请在此之前导出您希望保留的投票。使用事件的 [`trigger_height`](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/module/confirmation_poc.go#L581-L588) 作为 `block_height` 查询 `poc_v2_validations_for_stage/{block_height}`。

将常规 PoC 切换为 Decode 需要单独的治理投票。

## RPC 和 API 查询

如果您的索引器通过 ABCI 调用 `GetTxsEvent` 或 `GetBlockWithTxs`，请将这些调用切换至 [gRPC 或 REST](https://github.com/gonka-ai/cosmos-sdk/blob/v0.53.3-ps23/baseapp/abci.go#L1156-L1166)。现有的 gRPC 和 REST 客户端可继续使用这些方法。

v0.2.17 引入了新的 RPC 限制。以下值为 [默认值](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L491-L495)，可能因节点而异。

| 限制 | 默认值 | 建议操作 |
| --- | --- | --- |
| [并发搜索请求](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/rpc/core/heavy_requests.go#L11-L44) | 8 | 降低并发度，并在请求繁忙时使用退避重试。 |
| [并发单区块请求](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L419-L426) | 8 | 降低并发度，并在请求繁忙时使用退避重试。 |
| [每页搜索的区块数据](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/rpc/core/search_budget.go#L5-L30) | 32 MiB | 为 `block_search` 和 `tx_search` 减少 `per_page` 并使用 `prove=true`。 |
| [每个 `tx_search` 条件的索引匹配数](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L437-L495) | 100,000 | 缩小搜索查询或将其拆分为更小的区块范围。 |
