# Dashboard Maintainer Memo — Gonka v0.2.17

This memo covers the changes in Gonka v0.2.17 that affect dashboards, explorers, and other applications that collect and display network data.

## 1. Transaction fee reporting

To report the network fee paid, read the `fee` attribute of the `tx` event. The amount in `tx.auth_info.fee` is the fee the signer authorized. Before the upgrade, a DevShard escrow settlement could carry a positive signed fee even when the chain charged nothing.

For example, the [settlement at block 7,570,763](https://node3.gonka.ai/chain-api/cosmos/tx/v1beta1/txs/CEBDDA095131095F4C4ED663B05853530B67EE4B4649C1F32AA005FD10A4F3D1) specified 0.001 GNK. The `fee` attribute was empty, and the settlement was free. Report 0 GNK for that transaction.

From the upgrade height, the chain charges for settlement even if the escrow opened earlier. Use the event data for both historical and new transactions.

## 2. PoC model parameters

The upgrade moves `seq_len`, `stat_test` and `dynamic_coefficient` into [`model.schemes[]`](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/app/upgrades/v0_2_17/upgrades.go#L502-L539). Select the entry matching the stage’s `recipe.scheme`. In numeric responses, `0` means Prefill and `1` means Decode. The upgrade clears the old fields after migrating their values to `model.schemes[]`.

## 3. PoC validation and voting

Before v0.2.17, the chain could store votes from validators who were not eligible to vote on a particular model. These votes were ignored when calculating the final result.

Starting with v0.2.17, the chain checks [voting eligibility for each model](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/proto/inference/inference/poc_validation_snapshot.proto#L6-L33) before storing a vote. A transaction containing multiple votes can succeed even if [only some of them are recorded](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/keeper/msg_server_poc_validations_v2.go#L122-L241).

If your dashboard counts votes from transaction data, use `poc_v2_validations_for_stage/{block_height}` instead. Count each validator’s recorded vote once per stage, participant and model.

## 4. Decode PoC trial

During the transition, the first Confirmation PoC (cPoC) of each epoch runs a Decode trial. Later cPoCs use Prefill. The chain records commits and votes for the trial without reducing confirmed weight.

Read `recipe.scheme` and `recipe.tracking` from each event in `confirmation_poc_events/{epoch_index}`. A Decode event with `tracking = true` is a trial.

Starting with v0.2.17, the chain [deletes validation records for completed cPoCs](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/keeper/confirmation_poc_cleanup.go#L80-L100) after the configured retention period, currently one epoch: votes are removed once the next epoch starts. This also applies to past cPoCs. The chain starts deleting the existing history right after the upgrade height (7585000), so export any votes you want to keep before then. Query `poc_v2_validations_for_stage/{block_height}` using the event’s [`trigger_height`](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/inference-chain/x/inference/module/confirmation_poc.go#L581-L588) as `block_height`.

Switching regular PoC to Decode requires a separate governance vote.

## 5. RPC and API queries

If your indexer calls `GetTxsEvent` or `GetBlockWithTxs` through ABCI, switch those calls to [gRPC or REST](https://github.com/gonka-ai/cosmos-sdk/blob/v0.53.3-ps23/baseapp/abci.go#L1156-L1166). Existing gRPC and REST clients can keep using those methods.

v0.2.17 introduces new RPC limits. The following values are [defaults](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L491-L495) and may vary by node.

| Limit | Default | Recommended action |
| --- | --- | --- |
| [Concurrent search requests](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/rpc/core/heavy_requests.go#L11-L44) | 8 | Reduce concurrency and retry busy requests with backoff. |
| [Concurrent single-block requests](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L419-L426) | 8 | Reduce concurrency and retry busy requests with backoff. |
| [Block data per search page](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/rpc/core/search_budget.go#L5-L30) | 32 MiB | Reduce `per_page` for `block_search` and `tx_search` with `prove=true`. |
| [Index matches per `tx_search` condition](https://github.com/gonka-ai/cometbft/blob/v0.38.27-gonka.3/config/config.go#L437-L495) | 100,000 | Narrow the search query or split it into smaller block ranges. |
