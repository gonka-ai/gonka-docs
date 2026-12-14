# Releasing a model on the chain: required experiments

This guide is for a team that wants hosts of the network to serve a model that is not on the chain yet. It
lists the experiments the model needs before it is activated, in the order they are run: why each one is
needed, the tool for it, what to record, the gate it has to pass, and the parameter it produces.

File paths in this guide are in the [`gonka-ai/gonka`](https://github.com/gonka-ai/gonka) repository unless another repository is named.

## Background

The network needs four things from a model, and every experiment below serves one of them.

- **Every host runs the same model.** The chain pins the Hugging Face repository, the revision and the
  startup arguments. Hosts start the model through MLNode, a service around the Gonka fork of vLLM with the
  PoC plugin `gonka-poc`.
- **Hosts prove their compute on the model.** Once per epoch a host runs Proof of Compute (PoC) in the
  decode scheme: one *nonce* is 256 synthetic prompt tokens and 256 decode steps through the model, with
  seeded reflections after every layer and seeded expert routing; after each step the hidden state is
  snapped to one of 16 points and the sequence of points is the artifact. Other hosts recompute a sample of
  200 nonces. A nonce is a *mismatch* when the validator disagrees with a claimed point by a *margin* above
  the model's tolerance τ; a binomial test with the expected honest rate `p_mismatch` decides between
  honest and fraud. τ has to be loose enough for honest hosts on different GPUs and tight enough to catch a
  cheaper substitute of the model. See
  [`docs/gonka_poc_decode.md`](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.17/docs/gonka_poc_decode.md) on `upgrade-v0.2.17` and
  [`binom-stattest.md`](https://github.com/gonka-ai/gonka/blob/main/docs/binom-stattest.md).
- **Served inference is spot-checked.** Another host replays a response through its own model with the
  response's tokens enforced. Since devshard v6.1 the vote is cast by the seeded-sampling check, "the
  tape": devshard pins the sampling seed of every request, the validator recomputes the sampling noise of
  that seed and counts the *flips*, the positions where the response's token is not the winner of
  log-probability plus noise. An honest host flips at a few percent of positions; the count is tested
  against the model's expected share `flip_rate`, and the token that ends the response is judged on its own
  against `end_gap_limit`. The earlier check, the distance between stored and replayed log-probabilities
  against `validation_threshold`, casts the vote where the tape cannot judge. See
  [`devshard/docs/proposals/tape-validation.md`](https://github.com/gonka-ai/gonka/blob/devshard-0.2.x-v6.1.0/devshard/docs/proposals/tape-validation.md)
  on `devshard-0.2.x-v6.1.0`.
- **Work on different models is comparable.** A host's weight is its number of valid nonces times the
  model's coefficient, and the coefficient is derived from measured throughput. See
  [`proposals/multi-model-poc/dynamic-coeff-init.md`](https://github.com/gonka-ai/gonka/blob/main/proposals/multi-model-poc/dynamic-coeff-init.md).

Terms used below. *GPU profile*: a GPU type with the number of GPUs per vLLM instance and its settings,
for example 4× H100. *Consensus arguments*: the vLLM arguments every host must use, as opposed to the
per-profile ones. *Directed pair*: artifacts or responses produced on A and checked on B; A on B and B on A
are two pairs. *Honest pair*: both sides run the released model. *Fraud arm*: one side runs something
cheaper. *Golden reference*: nonces computed on a trusted host and committed to the repository, against
which any host can be checked.

## Before the experiments

- The weights are public on Hugging Face at a fixed revision.
- The model runs in the vLLM version of the current MLNode image (`VLLM_BASE_IMAGE` in
  `mlnode/packages/api/Dockerfile`). If it needs a newer vLLM or new model code, that is engine work and
  comes first.
- The model fits the GPU profiles hosts have, with the context length it is meant to be served with.
- The idea has been raised in a GitHub Discussion ([`CONTRIBUTING.md`](https://github.com/gonka-ai/gonka/blob/main/CONTRIBUTING.md)). Activation is a
  governance decision; the experiments are its evidence.

No single team has to run everything. Past releases combined campaigns of several teams and credited them
in the pull request.

## What a release sets

| Artifact | Where | From |
|---|---|---|
| Model id, repository, pinned revision | `Model.id`, `hf_repo`, `hf_commit` | E1 |
| Consensus arguments | `Model.model_args`; `additional_args` of the golden reference | E1, E2 |
| Seeded-sampling check: `flip_rate`, `end_gap_limit` | devshard v6.1 takes them per model from the operator's `DEVSHARD_TAPE_MODELS`, then from the model record on chain (`tape_flip_rate`, `tape_end_gap_limit`, added by gonka-ai/gonka#2408), then from its built-in table | E7, E8 |
| Threshold of the earlier log-probability comparison | `Model.validation_threshold` | E7, E8 |
| PoC parameters: `seq_len` 256, `decode_steps` 256, τ as `stat_test.dist_threshold`, `p_mismatch` | the decode block of `PoCModelConfig.schemes` | E5, E6 |
| Coefficient bounds and relative difficulty | `DynamicCoefficientModelConfig`: `coeff_min`, `coeff_max`, `relative_difficulty`; `target_share_bps` is a governance choice | E11 |
| First epoch with penalties | `PoCModelConfig.penalty_start_epoch` | release schedule |
| Node config per GPU profile | `deploy/join/node-config-<model>-<GPU>.json` | E1, E3, E4 |
| MLNode image, by digest | `deploy/join/docker-compose.mlnode.yml` | E10 |
| Golden reference | `mlnode/packages/benchmarks/scripts/poc_validation/artifacts/<model>-decode.json` | E10 |
| Evidence | `docs/release-candidate-gpu-profile.md` and the pull request description | all |
| Host instructions | a bootstrap page on this site, like [DeepSeek V4 Flash bootstrap](../host/deepseek-bootstrap.md) | E1 |

`Model.units_of_compute_per_token`, `v_ram`, `throughput_per_nonce` and `context_window` are set with the
release manager; MiniMax M2.7 was registered with 10000, 320 and 5000.

Code to copy from: the model record and its PoC block in `inference-chain/app/upgrades/v0_2_13/upgrades.go`
(`minimaxGovernanceModel`, `minimaxPoCModelConfig`); the decode parameters of the three current models in
`v0_2_17/poc_decode.go` on `upgrade-v0.2.17` (`decodePoCTemplates`).

## Hardware

- Every GPU profile that will be advertised to hosts. Past releases covered 1× B300, 2× B200, 2× H200 and
  4× H100.
- The four classes the coefficients are derived from, eight GPUs each: H100, H200, B200, B300.
- For honest comparisons at least two GPU families and two servers of one family.
- One host trusted to be honest, to compute the golden reference.

## Experiments

### E0. PoC attaches to the model

Why: the proof is only worth something if it runs through the whole model. On a new architecture the
plugin may find no layers to reflect or no routers to seed, and PoC still returns artifacts.

How: start the model with `--worker-extension-cls gonka_poc.worker.PoCWorkerExtension` and read the
plugin's line in the log, `PoC native attach: N layers, ..., M MoE routers seeded`.

Gate: N is the number of decoder layers and M the number of MoE layers of the model; a model whose
routers choose experts by token id is rejected by the plugin until it is added to its list on purpose.
The host validates its own nonces with no mismatch; with another block hash the trajectories differ.

### E1. Startup settings per GPU profile

Why: hosts need settings that start and serve on their hardware, and the chain needs the arguments common
to all of them.

How: for each profile find tensor parallelism, GPU memory share, `--max-model-len`,
`--max-num-batched-tokens`, `--max-num-seqs`, KV cache dtype and the model's tokenizer, tool and reasoning
parsers. Pin the revision.

Record: the full argument list, driver and CUDA versions, cold start time, the number of instances MLNode
starts on the server. Gate: every profile starts within the cold start allowance (3600 s so far).

### E2. Functional checks

Why: the consensus arguments are frozen at activation; a broken template or parser cannot be fixed by a
host.

How, on every profile through MLNode: chat with the model's own template, tool calling, reasoning returned
in `message.reasoning`, reasoning switched off, structured output with a JSON schema, a request at the full
context length, streamed and non-streamed responses.

Gate: all pass on every profile with the same consensus arguments.

### E3. Serving capacity and soak

Why: a profile that drops requests under load loses its host reward and the network a response.

How: output tokens per second at several concurrencies and on a load with long shared prefixes; one
request at the full context; long prompts under concurrency. Calibrate `--max-num-seqs`. If speculative
decoding is considered, compare it off and on against the expected traffic and record the KV capacity it
costs.

Gate: no lost request, no GPU error, out-of-memory or engine restart during the soak.

### E4. PoC throughput

Why: it sets the PoC batch of every profile and is the input of the coefficient.

How: nonces per minute over PoC batches up to what the KV cache holds, after a warm-up, per vLLM instance
and with all instances of a server running at once. The script reads the PoC parameters from a reference,
so compute a first reference on one host with the command of E10 before measuring. The decode option of
the scripts is on `upgrade-v0.2.17`.

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode>:8080 --model <model id> --scheme decode \
  --reference <first reference> --skip-validate --batch-size <PoC batch>
```

Record: the table per profile and the rate per 8 GPUs of each class. Gate: the batch chosen for the node
config completes on every profile.

### E5. PoC, honest margins

Why: this chooses τ. Two honest hosts on different GPUs disagree on some steps because of rounding; τ has
to cover that.

How: compute a reference on one GPU family (the `make_artifact.py` command of E10) and validate it on
another, for every directed pair of families and for two servers of one family, 200 nonces per pair at
least. The response lists for every nonce the number of disagreeing steps and the largest margin.

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode on family B>:8080 --model <model id> --scheme decode \
  --reference <reference computed on family A> --threshold <candidate tau> --skip-throughput
```

Record: the share of steps that disagree, the largest margin per nonce (median, p90, maximum), and the
number of mismatching nonces out of 200 at each candidate τ. Gate: at the chosen τ every honest pair is far
below 31 mismatches of 200, the count at which the test reports fraud (`p_mismatch` 0.1, significance
0.01). τ so far: 0.0395 MiniMax M2.7, 0.027 DeepSeek-V4-Flash, 0.017 GLM-5.3-Flash.

### E6. PoC, fraud arms

Why: this checks that the chosen τ still catches a cheaper substitute.

How: validate against the honest model nonces computed with another quantization of the same checkpoint,
with a different model, with trajectories in which points are replaced, and with trajectories produced
without the full computation. Measure how much faster each cheaper variant computes nonces: it is the size
of the incentive.

Gate: every arm is reported as fraud at the chosen τ on every validating GPU family. An arm that is not
separable is named in the evidence with the decision taken for it: allowed as a variant of the model (then
E11 uses the fastest allowed variant per class) or left to a separate policy.

### E7. Inference validation, honest side

Why: this chooses `flip_rate` and confirms `end_gap_limit` for the seeded-sampling check, and
`validation_threshold` for the earlier comparison. All three read the same replay.

How: count flips on the honest model. Serve requests with a pinned seed on each GPU family and replay
every answer on every family, the source included. A position is a flip when the answer's token is not the
winner of log-probability plus noise among the candidates the replay returns; the measure is flips over
positions. For the end of the answer, take answers that end with their real end token and record how far
that token is behind the winner of its position. Cover temperatures 0 to 1, top-p and top-k, a frequency
penalty, `json_object`, tool calls, stop strings, reasoning off, long answers and long prompts.

devshard computes these numbers from a stored answer and its replay (`TapeOfReplay` in
`common/validation/tape.go`) and writes them as `steps`, `count`, `end` and `end_gap` in its
`tape validation` log line; a model that has no share yet gets a provisional one in
`DEVSHARD_TAPE_MODELS='{"<model id>":{"flip_rate":0.05}}'`. The comparison alone runs without devshard:

```text
python3 mlnode/packages/benchmarks/scripts/inference_validation/inference.py \
  --exp-name <name> --url http://<serving host>:<port> --n-prompts 1000
python3 mlnode/packages/benchmarks/scripts/inference_validation/validation.py \
  --inference-artifact <experiment dir>/inference_results.jsonl --validation-url http://<validating host>:<port>
```

Record: per directed pair the share of flips; the gap of real end tokens; the similarity of the comparison,
its minimum and its dependence on output length
(`mlnode/packages/benchmarks/scripts/analysis/inference_length_vs_distance.py`).

Gate: `flip_rate` is the largest honest share measured plus two points of margin, and at that value about
one honest answer in a hundred is rejected or fewer. So far: 0.08 DeepSeek-V4-Flash (honest 3.4–6.0 %),
0.08 MiniMax M2.7 (1.7–4.6 %), 0.09 GLM-5.3-Flash. Real end tokens sit far inside `end_gap_limit`, 10
logits so far (honest end tokens were at most 0.10 behind). `validation_threshold` is strictly below every
honest pair with a margin; so far 0.94 Qwen, 0.90 Kimi K2.6, 0.922 MiniMax M2.7.

### E8. Inference validation, fraud side

Why: this checks that the values of E7 separate fraud from honest.

How: the same two counts on fraud, validated on the honest model.

- Flips: answers sampled under another seed or without one, and answers of a pruned or more heavily
  quantized checkpoint.
- End of the answer: answers cut short, with the end token forced at the cut. Its gap is compared with the
  gap of the real end tokens of E7.

Record: per arm the share of flips and the share of answers rejected; the gap of forced end tokens and the
share of cut answers rejected. For scale, DeepSeek-V4-Flash at 0.08: another seed is 20 % off the winner
and about three answers in four are rejected; a checkpoint with half the experts pruned is 18 % off and
four in five are rejected. Forced end tokens were 9 to 48 logits behind where real ones were at most 0.10.

Gate: at the values of E7 each arm is rejected often enough to be unprofitable, or is named in the evidence
as not caught. Very short answers are not caught by construction.

### E9. Isolation and lifecycle

Why: PoC and chat share one engine, and a host switches between them every epoch.

How, on the final image: inference, PoC, stop, inference, twice in a row; a PoC round under chat load; a
chat request sharing a prefix with an earlier one right after a PoC round; validation while chat is being
served; several instances on one server under simultaneous load; a restart of MLNode.

Gate: every request after PoC returns 200, nonces computed under load validate, no GPU error,
out-of-memory or engine restart.

### E10. Golden reference and the final image

Why: the reference is what hosts and reviewers check an installation against.

How: on the trusted host compute the reference with the chosen τ, then check the published image against
it on every advertised profile (`skills/mlnode-validate`).

```text
python3 mlnode/packages/benchmarks/scripts/poc_validation/make_artifact.py \
  --mlnode-url http://<trusted mlnode>:8080 --model <model id> --scheme decode \
  --num-nonces 200 --dist-threshold <tau> --out artifacts/<model>-decode.json
python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
  --mlnode-url http://<mlnode>:8080 --model <model id> --scheme decode
```

Gate: PASS on every profile; the image digest in the compose file is the one that was tested.

### E11. Coefficients

Why: without a coefficient, hosts would all move to the model that yields most nonces per GPU.

How: from E4 take nonces per minute per 8 GPUs of H100, H200, B200 and B300, for the fastest allowed
variant on each class, and apply the formulas of `proposals/multi-model-poc/dynamic-coeff-init.md`: the
parity coefficient against the base model per class, `coeff_min` and `coeff_max` 5 % outside the extreme
parities, `relative_difficulty` as the throughput ratio on 8× H100.

Record: the measurement table and the three derived values.

### E12. Network rehearsal

Why: it is the only test of the chain side together with the hosts.

How, on a test network with the model registered: hosts on the old and on the new image through a full
epoch, PoC and confirmation PoC, inference validation between them, a host switching to the model, and the
tests of the upgrade handler.

Gate: no honest host loses weight or is reported during the rehearsal.

## Order

E0 to E3 decide whether the model is worth the rest and fix the consensus arguments; nothing after them is
valid if those arguments change. E4 to E6 and E7 to E8 can run in parallel on the same servers. E9 and E10
need the final image, E11 needs E4 on all four classes, E12 needs everything.

A change of the vLLM fork, of the plugin or of the consensus arguments after E5 repeats E5, E7 and E10 at
the least: the thresholds describe one build.

## What the pull requests carry

- MLNode side, to `main`: node configs, compose file with the image digest, the golden reference and the
  evidence document. The description lists what the pull request carries, the startup settings, the table
  of hardware profiles and the verification results; `docs/release-candidate-gpu-profile.md` is the
  evidence of a past release in the expected form.
- Chain side, to the upgrade branch: the model record, its `PoCModelConfig`, the coefficient configuration
  and the handler tests, with every activation candidate stated once together with the experiment it comes
  from.

Running a model on a new class of hardware is a separate task, described in
[Integrating a new accelerator](hardware-integration.md).
