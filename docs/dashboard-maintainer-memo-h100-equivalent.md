# H100 equivalent for Gonka dashboards

The H100 equivalent should answer a practical question. How many H100 GPUs would it take to match the computing power of the Gonka network?

## Why change the current calculation?

The dashboard maintainer memo for v0.2.16 describes a method that divides the network’s total reward weight by the median reward weight per H100. For each qualifying node, it multiplies the node’s PoC weight by the model’s coefficient and divides by the number of H100s the node reports.

Unusually high or low reward weights per H100 can move the median. With similar total network reward weight, a higher median makes the network look smaller in H100 terms, and a lower median makes it look larger.

For example, between epochs 467 and 468, the GPU count rose from 1,625 to 1,633, and total reward weight fell by 2%. The H100 equivalent more than quadrupled, from 1,163 to 4,753. 

## How to calculate H100 equivalent 

For each model, divide the network’s total raw Proof of Compute (PoC) weight for the epoch by the benchmark value per H100 for that model. Add the results to get the network’s H100 equivalent.

```text
H100 equivalent for a model = Raw PoC weight for that model / Reference PoC per H100 for that model

Network H100 equivalent = Sum of the model H100 equivalents

Reference PoC per H100 = (Nonces per minute per eight H100 / 8) × (Expected PoC duration in seconds / 60)
```

- **Raw PoC weight for a model** is the sum of the on-chain `poc_weight` values recorded for that model and epoch.
- **Reference nonces per minute per eight H100** comes from `nonces_per_min_8gpu` in the benchmarks. Dividing by eight gives the per-GPU share of the benchmarked setup's throughput. [Benchmark data](https://github.com/gonka-ai/gonka/blob/7359540a39097e1c31d0aefc217a792b22f22f4e/proposals/multi-model-poc/data/snapshot-2026-09-23/benchmarks_8gpu.csv)
- **Expected PoC duration** is the window used by the chain to normalize `poc_weight`. In seconds, it is `(poc_stage_duration + poc_exchange_duration) × 5.41`. 

## What the historical comparison shows

Across 30 epochs (447–476), the median change in either direction from one epoch to the next was 27.2% on old method and 12.8% under the new method. Changes greater than 50% occurred in 10 of 29 transitions on old method and 0 of 29 with the new method.

| Epochs | GPU count | Total reward weight | Old H100 equivalent | New H100 equivalent |
| --- | ---: | ---: | ---: | ---: |
| 453 → 454 | 1,545 → 1,722 | 1,807,272 → 2,190,006 | 5,006 → 4,084 | 2,469 → 3,180 |
| 467 → 468 | 1,625 → 1,633 | 1,773,646 → 1,738,339  | 1,163 → 4,753 | 3,010 → 2,819 |
| 473 → 474 | 1,739 → 1,625 | 1,894,681 → 1,356,109  | 5,857 → 10,036 | 3,488 → 2,093 |

GPU count, total reward weight, and old H100 equivalent are historical values from the Gonka.gg dashboard. The new H100 equivalent is calculated from on-chain PoC weights and H100 benchmarks for each model.

![H100 equivalents by epoch from 447 to 476 under the median and the proposed per-model PoC method.](./images/h100-comparison.png)

## Implementation notes

Update the headline once per epoch, when that epoch’s weights appear in `current_epoch_group_data`. Use that endpoint to identify the effective epoch during PoC.

1. **Find the epoch and its models.** Query `GET /chain-api/productscience/inference/inference/current_epoch_group_data`. Read `epoch_group_data.epoch_index` and `epoch_group_data.sub_group_models`.
2. **Sum the raw PoC weights for each model.** For each model ID, query `GET /chain-api/productscience/inference/inference/epoch_group_data/{epoch_index}?model_id={model_id}`. Sum `validation_weights[].ml_nodes[].poc_weight` in that model’s `epoch_group_data`. The recorded values can include PoC weight carried forward for preserved nodes.
3. **Convert to H100 equivalents.** Use the H100 benchmark for each model and the regular PoC scheme that produced the epoch’s weights. Scale the benchmark to the expected PoC duration for that epoch. Divide each model’s raw PoC total by its H100 reference and add the results. Round only for display. [Prefill PoC benchmarks](https://github.com/gonka-ai/gonka/blob/7359540a39097e1c31d0aefc217a792b22f22f4e/proposals/multi-model-poc/data/snapshot-2026-09-23/benchmarks_8gpu.csv)

Publish the H100 equivalent once all model subgroups are available and each model with positive PoC weight has a matching benchmark. A model with a recorded sum of zero contributes zero.

### Epoch 476 check

This check uses the September 2026 Prefill benchmarks and the 189.35-second reference window used in the historical comparison. For GLM, the H100 reference is `(1,775 ÷ 8) × (189.35 ÷ 60) ≈ 700.20`.

| Model | Raw PoC weight | Reference PoC per H100 | H100 equivalent |
| --- | ---: | ---: | ---: |
| GLM 5.3 Flash | 872,489 | 700.20 | 1,246.06 |
| MiniMax M2.7 | 1,700,642 | 1,868.25 | 910.28 |
| DeepSeek V4 Flash | 798,627 | 1,211.84 | 659.02 |

The total is 2,815.36 H100 equivalents. Display 2,815 H100 in the headline.

### Decode PoC

Under the v0.2.17 plan, regular PoC stays on Prefill during the Decode confirmation trial. The dashboard switches to matching Decode benchmarks when the epoch’s weights come from regular Decode PoC.
