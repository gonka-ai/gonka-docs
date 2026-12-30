# Announcements

!!! note "About this page"

    This page is maintained and updated by community members.
   
    To publish an announcement, for example, about a governance vote you started, please open a pull request in the gonka-docs repository: [https://github.com/gonka-ai/gonka-docs](https://github.com/gonka-ai/gonka-docs)
   
    This page is not guaranteed to be exhaustive. For the latest information, including governance vote launches and their current status, refer to on-chain data or check available explorers and dashboards.

## December 30, 2026

**PROPOSAL PASSED: Activate Decode PoC**

The on-chain vote for [proposal 127](https://node3.gonka.ai/dashboard/gonka/gov/127) has passed. Decode PoC is now active on the network for both regular PoC and Confirmation PoC, and the weight multiplier is set to 1.2 for all models.

The next PoC (epoch 506, block 7799201, estimated December 31, 2026 at ~00:25 UTC) already runs on decode, so every host needs to switch. Please have all your nodes ready by December 30, 2026 at 23:50 UTC. Nodes that can't run decode risk getting no weight in the next epoch.

**What hosts need to do**

1. Update all your MLNodes to sigma5:
    - NVIDIA driver 580 or newer: `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5`
    - NVIDIA driver older than 580: `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5-cu12`
2. Check your launch args. The new image alone is not enough: decode does not work with pipeline parallelism. If your node runs with `--pipeline-parallel-size` greater than 1 (the old MiniMax "prefill-max" configs), the engine hangs and the MLNode crashes as soon as decode PoC starts. Switch to the regular or "decode-max" config before the PoC.
3. Test your nodes before the PoC with [validate.py](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/mlnode/packages/benchmarks/scripts/poc_validation/validate.py). Run it from the repository root against an MLNode that already serves the model and is not serving the network:

    ```
    python3 mlnode/packages/benchmarks/scripts/poc_validation/validate.py \
      --mlnode-url http://<mlnode-host>:8080 --model <model-id> \
      --scheme decode --skip-download --skip-deploy
    ```

If something doesn't work, ask in Discord `#host-chat` and we'll help.

Final tally: yes 982880, no 0, no_with_veto 0, abstain 0.

## December 28, 2026

**Decode PoC: voting is open**

[Proposal 127, Activate Decode PoC](https://node3.gonka.ai/dashboard/gonka/gov/127)

Proposal 127 makes Decode PoC the main scheme for both regular PoC and Confirmation PoC. It also sets the weight multiplier to 1.2 for all models.

Decode PoC already runs as a trial in the first Confirmation PoC of every epoch, with no effect on weights. If the proposal passes, decode results count toward weight.

**Hosts, two things to do:**

1. Cast your vote (see **How to vote** below). Voting closes December 30, 2026 at 05:06 UTC.
2. Switch your MLNodes to sigma5 now, so you can use the remaining trials to check that your nodes pass. If the proposal passes, your MLNodes must run an image with Decode PoC support before the first regular PoC after approval.
    - NVIDIA driver 580 or newer: `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5`
    - NVIDIA driver older than 580: `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5-cu12`

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, see [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

```shell
# options: yes | no | no_with_veto | abstain
inferenced tx gov vote 127 yes \
  --from <COLD_KEY_NAME> \
  --keyring-backend file \
  --unordered --timeout-duration=60s \
  --gas=2000000 --gas-adjustment=5.0 \
  --node <NODE_URL>/chain-rpc/ \
  --chain-id gonka-mainnet \
  --yes
```

You can change your vote until voting closes, the last one counts.

**Deadlines**

- Voting ends: December 30, 2026 at 05:06 UTC / December 29, 2026 at 9:06 PM PST

## December 17, 2026

**UPGRADE EXECUTED: v0.2.17 is now live on mainnet**

The on-chain governance vote for [Upgrade Proposal v0.2.17](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/proposals/governance-artifacts/update-v0.2.17/README.md) (proposal id 124) has concluded.

The proposal was APPROVED, and the upgrade was successfully executed on the mainnet at block 7585000 on December 17, 2026 at ~13:38 UTC. Block production resumed at ~13:42 UTC, and the network is producing blocks normally.

**What changed**

- **Decode PoC trial.** The first Confirmation PoC of each epoch now also runs decode as a trial. Regular PoC and reward weights stay on prefill. A separate governance proposal will make decode the main scheme.
- **Security fixes** for the Cosmos SDK, CometBFT and CosmWasm, together with all fixes from v0.2.16-post4 and v0.2.16-post5, plus interim BLS/DKG and bridge fixes.
- **Contract and IBC fees.** Contract and IBC transactions now pay at least 1,000 ngonka per gas, with a gas limit of 10,000,000 per transaction.
- **Registration.** Unfunded registration is retired. A funded account registers with `MsgSubmitNewParticipant`.

**Action items**

**Hosts**

1. Make sure both `inferenced` and `decentralized-api` run v0.2.17.
2. Set up the latest MLNode image, `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5` (or `4.0.0-sigma5-cu12` for an NVIDIA driver older than 580), so your nodes are ready when Decode PoC becomes the main scheme.

**IBC relayer operators**

Use a Gonka gas price of at least 1,000 ngonka. Relay transactions with a lower gas price are rejected.

## December 17, 2026

**Upgrade v0.2.17: Pre-download binaries**

The v0.2.17 upgrade proposal has passed on-chain governance and the upgrade is now scheduled.

- Upgrade height: 7585000
- Estimated upgrade time: December 17, 2026 at ~13:40 UTC / December 17, 2026 at ~5:40 AM PST

At current block times, the upgrade height is expected to be reached earlier than in the voting announcement. Please plan for ~13:40 UTC.

The proposal is available on [GitHub](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/proposals/governance-artifacts/update-v0.2.17/README.md) and [on-chain](https://node3.gonka.ai/dashboard/gonka/gov/124).

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

**Before the upgrade:**

- Pre-download both binaries below. The API builds the new BLS proofs, so it has to run v0.2.17 before the first DKG after the upgrade.
- IBC relayer operators: raise the Gonka gas price to at least 1,000 ngonka before the upgrade height, or every relay transaction will be rejected.
- Cosmovisor creates a full state backup in the `.inference/data` directory during the upgrade; ensure sufficient disk space is available. Guidance on safely removing old backups is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- Please plan to be online during the upgrade window so that any follow-up steps can be applied promptly.

Run from the directory that already contains `.dapi` and `.inference`.
```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.17/bin \
              .inference/cosmovisor/upgrades/v0.2.17/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.17/decentralized-api-amd64.zip" && \
echo "cde958ee564c0cce3ec5f3ca113896575589e8ea862a54c80a87a1d037001a78 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.17/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.17/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.17/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.17/inferenced-amd64.zip" && \
echo "72d353f643c2c0638bc5fd367d9149802b979aca88f4029a3fb5279412fcf3ff inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.17/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.17/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.17/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.17/bin/inferenced && \
echo "221bb64fec6b5cee729b7ed9dd0b3180e5119ac8b948bd29560840b681ee555c .dapi/cosmovisor/upgrades/v0.2.17/bin/decentralized-api" | sudo sha256sum --check && \
echo "eacddd3fb4b1e53cd18c688b459cb2456ba929689d31f7473274e5079979f98d .inference/cosmovisor/upgrades/v0.2.17/bin/inferenced" | sudo sha256sum --check
```

## December 16, 2026

**Gonka v0.2.17 is ready for voting!**

[Proposal 124, Upgrade Proposal: v0.2.17](https://node3.gonka.ai/dashboard/gonka/gov/124)

**Main feature: Decode PoC**

Today, Proof of Compute measures only prefill, the phase where the model reads the prompt. Prefill can be tuned at the expense of decode, the phase where the response is generated. Decode PoC measures decode, so a node tuned for fast inference is also the node that scores well.

How it rolls out:

1. Hosts vote on the v0.2.17 upgrade.
2. After the upgrade, Decode PoC runs as a trial once per epoch. Weights stay on prefill.
3. A separate proposal makes Decode PoC the main scheme.
4. From then on, PoC runs only on MLNode images with Decode PoC support.

**Also in this upgrade**

Security fixes for Cosmos SDK, CometBFT and CosmWasm, interim BLS/DKG fixes, fees for contract and IBC transactions, and the end of unfunded registration.

**IBC relayer operators:** raise the Gonka gas price to at least 1,000 ngonka before the upgrade height, or every relay transaction will be rejected.

**Hosts:** set up the latest MLNode image, [ghcr.io/gonka-ai/mlnode:4.0.0-sigma5](https://github.com/orgs/gonka-ai/packages/container/package/mlnode) (or `4.0.0-sigma5-cu12` for an NVIDIA driver older than 580).

[Full details and the decode compatibility check](https://github.com/gonka-ai/gonka/pull/2036).

**Please cast your vote!**

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, see [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

```shell
# options: yes | no | no_with_veto | abstain
inferenced tx gov vote 124 yes \
  --from <COLD_KEY_NAME> \
  --keyring-backend file \
  --unordered --timeout-duration=60s \
  --gas=2000000 --gas-adjustment=5.0 \
  --node <NODE_URL>/chain-rpc/ \
  --chain-id gonka-mainnet \
  --yes
```

You can change your vote until voting closes, the last one counts.

**Deadlines**

- Voting ends: December 17, 2026 at 09:28 UTC / December 17, 2026 at 1:28 AM PST
- Proposed upgrade height: 7585000
- Estimated upgrade time: December 17, 2026 at ~14:10 UTC / December 17, 2026 at ~6:10 AM PST

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available. Guidance on safely removing old backups is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).

## December 9, 2026

**Gonka v0.2.17 is ready for [review](https://github.com/gonka-ai/gonka/pull/2036)!**

It goes to governance on Sunday evening (UTC).

**• Decode PoC**

Today, Proof of Compute measures only prefill, the phase where the model reads the prompt. Prefill can be tuned at the expense of decode, the phase where the response is generated. Decode PoC measures decode, so a node tuned for fast inference is also the node that scores well. In this upgrade it runs as a trial, and weights stay on prefill.

**• Security fixes**

- Cosmos SDK and CometBFT: vulnerability fixes, plus CosmWasm and IBC updates.
- BLS/DKG: interim fixes. Each DKG dealer now has to prove its commitments, and zero shares are rejected.
- PoC validation: the number of validations one participant can submit is capped, and only hosts with voting power for the model can submit them.

**• Registration**

Unfunded registration is retired. A funded account registers with `MsgSubmitNewParticipant`, which pays a one-time 500,000 gas surcharge (0.0005 GNK).

**• Fees for contracts and IBC**

Until now, these transactions paid no fee and could declare any gas limit. They now pay 1,000 ngonka per gas, with a 10M gas limit.

IBC relayer operators must raise the Gonka gas price to at least 1,000 ngonka before the upgrade height. Otherwise every relay transaction will be rejected.

How Decode PoC is rolled out:

1. On-chain proposal for the v0.2.17 upgrade.
2. Upgrade to v0.2.17. Decode PoC runs as a trial, once per epoch, with no effect on weights.
3. A separate proposal to make Decode PoC the main scheme.
4. From then on, PoC runs only on MLNode images with Decode PoC support.

**Actions required from hosts:**

- [Review](https://github.com/gonka-ai/gonka/pull/2036) the upgrade proposal on GitHub and leave your comments.

## November 11, 2026

**A new version of DevShard is now available, bringing** **improvements to network performance, stability, and security.**

**What's new in [v6](https://github.com/gonka-ai/gonka/releases/tag/devshard%2Fv6.0.0)**

**• 30–50% higher throughput:** sustained requests per second (RPS) compared to the previous version, measured in testnet load tests.

**• Memory usage:** lower steady-state memory, and catch-up no longer causes large memory spikes.

**• Improved peer communication:** authenticated peer gRPC over HTTP/2 with connection multiplexing and gzip compression.

**• Better security and reliability:** per-peer and per-connection rate limiting, security fixes, and expanded load-testing capabilities.

**What hosts need to do**

No immediate action is required. Following [governance approval](https://node3.gonka.ai/dashboard/gonka/gov/116), versiond will automatically download and verify the new DevShard runtime.

To take full advantage of HTTP/2 transport and the new connection-level protections, hosts are recommended to update their DevShard infrastructure components (proxy, proxy-router, versiond) separately, one host at a time and outside PoC/cPoC, following the [official upgrade guide](https://github.com/gonka-ai/gonka/blob/devshard-0.2.x-v6/devshard/docs/release-0.2.16-v6.md#switching-the-wrapping).

## October 17, 2026

**PROPOSAL PASSED: wider ranges for dynamic PoC coefficients**

The on-chain vote for [proposal #115](https://gonka.gg/network/proposals/115) has passed. The new allowed coefficient ranges are now recorded in the network parameters:

- `MiniMaxAI/MiniMax-M2.7`: fixed at **0.3024**
- `zai-org/GLM-5.3-Flash`: **0.558–1.556470588235**
- `deepseek-ai/DeepSeek-V4-Flash-0731`: **0.2214–1.2403125**

The new configuration applies from the first PoC start after the proposal executes. These are allowed limits; they do not set each model's active coefficient to the new maximum.

Base coefficients adjust once per epoch using the previous epoch's difficulty-normalized compute shares. The target shares remain **33.34% MiniMax, 33.33% GLM, and 33.33% DeepSeek**. Adjustments normally move a base coefficient by 0.5–5% of its current value per epoch; the protocol permits a larger bootstrap step when a model's share is very low.

When a model exceeds its target share, excess PoC weight is scored at its minimum coefficient. This reduces its effective coefficient and the incentive for further deployment to that model.

Hosts remain free to choose which models they deploy. [Monitor coefficients](./host/multi_model_poc.md) and [model allocation](https://gonka.gg/network) each epoch when planning changes.

[Specification and transition simulation](https://github.com/gonka-ai/gonka/blob/559e6fe376764acdf4c03246db7326a978e7431f/proposals/multi-model-poc/dynamic-coeff-init.md).

## October 15, 2026

A new governance proposal #115 is open for voting. 
It proposes expanding the dynamic PoC coefficient ranges for GLM-5.3-Flash and DeepSeek-V4-Flash.

**`zai-org/GLM-5.3-Flash`**
- `coeff_max`: 0.682 → 1.556470588235
- `relative_difficulty`: 2.668169014084 → 2.9
- `coeff_min`: 0.558 (unchanged)

**`deepseek-ai/DeepSeek-V4-Flash-0731`**
- `coeff_max`: 0.2706 → 1.2403125
- `relative_difficulty`: 1.541666666666 → 1.705882352941
- `coeff_min`: 0.2214 (unchanged)

**MiniMax M2.7 remains unchanged**, with a fixed coefficient of 0.3024.

[Calculations and simulations](https://github.com/gonka-ai/gonka/blob/559e6fe376764acdf4c03246db7326a978e7431f/proposals/multi-model-poc/dynamic-coeff-init.md).

Please [review the proposal](https://gonkascan.com/?page=governance&proposal_id=115) and cast your vote by **October 17, 2026, at 00:19 UTC**.

## October 14, 2026

PROPOSAL PASSED: DevShard v4.2

The on-chain governance vote for [proposal #114](https://gonka.gg/network/proposals/114) has concluded. The proposal was **APPROVED**.

DevShard v4.2 brings production fixes and performance improvements to the v4 runtime. The approved DevShard versions on chain are now:

```text
v4.1   release/devshard/v4.1.0
v4.2   devshard/v4.2.0
```

`v5` has been removed from the approved list.

**What is required from hosts**

Nothing. `versiond` automatically downloads the approved binary, verifies its SHA-256 against the on-chain value, and serves it under `/devshard/v4.2`. No full chain software upgrade is required.

**Gateway operators**

Continue using v4.1 and migrate to v4.2 when applicable.

**Main fixes and performance improvements**

- Fixes for streamed-token validation, timeouts, validation recovery, and gateway routing.
- Improved refusal handling and executor receipt verification.
- Lower CPU and memory usage, faster state updates, less repeated validation work, and more efficient gateway history catch-up.

Full technical scope: [DevShard v4.2 governance specification](https://github.com/gonka-ai/gonka/blob/b88062c9529389a61d4ba15b8b5603716a50909e/proposals/governance-artifacts/devshard/v4.2/README.md).

## October 11, 2026

**Proposal #114 is open for voting: DevShard v4.2**

This proposal stabilizes the v4 line with v4.2, removes v5 from the approved DevShard versions, and keeps v4.1 unchanged. The planned next step is to move from v4.* to a stable v6 release.

Voting ends October 14 at 04:46 UTC.

[https://gonka.gg/network/proposals/114](https://gonka.gg/network/proposals/114)

Please review the proposal and cast your vote before the deadline.

## October 7, 2026

**UPGRADE EXECUTED: v0.2.16 is now live on mainnet**

The on-chain governance vote for [Upgrade Proposal v0.2.16](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md) (proposal id 112) has concluded.

The proposal was APPROVED, and the upgrade was successfully executed on the mainnet at block 6449400.

**What changed**

**1. Trusted Weight.** Before v0.2.16, a sudden increase in claimed compute immediately increased a participant's power in governance, BLS, and PoC validation. This gave unconfirmed capacity influence over consensus and over validation of other participants. The upgrade limits that power to compute confirmed in the previous epoch. New or returning participants start at 0, and a failed confirmation sets the next baseline to 0. New compute still earns rewards immediately. Only trust-sensitive power waits one confirmed epoch.

**2. Dynamic Coefficients v1.** The network needs predictable throughput for each model so users can rely on its availability. The target throughput for each model should follow expected demand. With fixed coefficients, an entire hardware class tends to switch to the same model. This makes capacity per model difficult to balance and predict. This upgrade lets governance set a target percentage of network compute and a coefficient range for each model. The protocol dynamically adjusts the coefficient inside that range to move compute toward the target. Compute above the target is scored at the minimum coefficient, which discourages oversupply. Governance initially sets targets from demand estimates and data sources such as OpenRouter. Later versions can aggregate host estimates and eventually use on-chain model usage. This version changes incentives only. It does not automatically switch the models deployed by a host. At upgrade, the minimum and maximum both equal the current scale, so coefficients and rewards stay unchanged until governance opens the ranges.

**3. Fee.** The upgrade groups transaction types so each group can be priced separately. On mainnet the `epoch` and `cosmos` groups are enabled at 1 ngonka per gas. Other groups stay disabled. Bank sends, authz grants, and feegrant revoke/grant are in `cosmos` and need `--gas-prices 1ngonka`. Governance votes stay free. See [Fund your Account Key](https://gonka.ai/host/quickstart/#fund-account-fees).

**4. PoC Challenge.** PoC and random Confirmation PoC prove a host's claimed capacity. During the rest of the epoch, inference statistics check that this hardware is used for work assigned by the protocol. A high rate of missed or invalid inferences can remove a host. This provides a strong ongoing check, but its sensitivity depends on inference volume and may not reveal every gap between claimed and available capacity. PoC Challenge adds an additional security layer for these cases. An approved challenger can require one active host to leave inference and run PoC at full capacity until the next regular PoC. To open the challenge, the challenger locks a payment equal to a fraction of the target's remaining epoch reward. If the target passes, it receives the payment. If it fails, the challenger is refunded, and the target receives the same penalty as for a failed Confirmation PoC. Inference missed during the challenge does not count against the target. Only allowlisted devshard escrow creators can open a challenge. If the allowlist is empty, anyone can open one. More details and other changes are here: [https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535)

**Action items**

**Hosts**

1. Check fees before the next PoC. The cold account must hold spendable GNK, and the cold-to-warm feegrant must be valid. On the server:
```
curl -s http://127.0.0.1:9200/admin/v1/epoch-fee-budget | jq
```
`spendable_covers_budget` must be `true`. Vesting coins do not pay fees. A balance on the warm key does not pay fees while the node uses the cold account as `fee_granter`. If the cold spendable balance is 0, send liquid GNK to the cold account. If the feegrant allowance is used up or expired, revoke it and run `grant-ml-ops-permissions` again. Sending GNK does not raise that allowance cap. The v0.2.12 grant was 100 GNK. `grant-ml-ops-permissions` grants 10 GNK. See [Fund your Account Key.](https://gonka.ai/host/quickstart/#fund-account-fees)

2. Do not re-grant ML-ops permissions. The upgrade adds `MsgDeclarePoCIntent` to existing cold-to-warm grants. New grants from `grant-ml-ops-permissions` include it. `MsgSetPoCDelegation` and `MsgRefusePoCDelegation` are still separate. A warm key submits intent with `authz exec`, not with `--from` set to the warm key. See [How do I declare a PoC intent from a warm key?.](https://gonka.ai/FAQ/#how-do-i-declare-a-poc-intent-from-a-warm-key)

3. Read the reward coefficient from `effective_coefficient`. `poc_params.models[].weight_scale_factor` is empty. The same value is at `GET /chain-api/productscience/inference/inference/dynamic_coefficients/0` (`0` is the current epoch). Epochs formed before this upgrade still use `weight_scale_factor`. See [Multi-Model PoC.](https://gonka.ai/host/multi_model_poc/)
   
**Dashboard maintainers**

1. H100 equivalent stays on reward weight. Keep using `validation_weights[].weight`. Do not read `poc_params.models[].weight_scale_factor`. From this upgrade, chart `effective_coefficient`. The upgrade epoch already has it set to the old scale. The epoch after the upgrade is the first one on the new ranges. See the [H100 memo](https://gonka.ai/dashboard-maintainer-memo-v0.2.16-h100/).
   
2. Voting power and rewards are different fields. Rewards use `weight`. Governance, BLS, and PoC validation use `cap_weight` on epochs where `cap_weight_applied` is true. On earlier epochs, `cap_weight` is absent and voting power still follows `weight`. See [Voting Power](https://gonka.ai/governance/voting-power-eligibility/) and [What is the weight cap?](https://gonka.ai/FAQ/#what-is-the-weight-cap).
   
3. `/v1` integers are JSON numbers again on `/v1/epochs/latest`, `/v1/epochs/{epoch}/participants`, and `/v1/bls/*`. Enums are names. Keep accepting the v0.2.15 string shape until every host you query is on v0.2.16. `/v1/versions` is unchanged. See the [v0.2.15 memo](https://gonka.ai/dashboard-maintainer-memo-v0.2.15/).
   
4. Fee health is cold spendable balance and the remaining cold-to-warm allowance, not vesting and not the warm balance. The recurring paid messages are `MsgPoCV2StoreCommit` and `MsgSubmitHardwareDiff`. See [the fee memo.](https://gonka.ai/dashboard-maintainer-memo-v0.2.16-fee/)

## October 7, 2026

**Upgrade v0.2.16: Pre-download binaries**

The on-chain governance process for the v0.2.16 upgrade proposal is nearing its conclusion.

- Voting ends: October 8, 2026 at 02:40 AM UTC
- Proposed upgrade height: 6449400
- Estimated upgrade time: October 8, 2026 at ~ 05:48 AM UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md) and participate in the vote.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

**Before the upgrade, hosts must check that their cold-to-warm feegrant is valid. The cold account [must have](https://gonka.ai/docs/host/quickstart/#fund-account-fees) enough spendable GNK to cover fees.**

Run from the directory that already contains `.dapi` and `.inference`.
```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.16/bin \
              .inference/cosmovisor/upgrades/v0.2.16/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.16-post1/decentralized-api-amd64.zip" && \
echo "f64b9433cd27d9ee433f1aede89d6be910f6deb8df644d55e2dfe30b8f873802 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.16/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.16/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.16/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.16-post1/inferenced-amd64.zip" && \
echo "d2ef13374fb15518a02ae5fac83d139d66fb79a8c93d97f4e78b43ce30e14f98 inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.16/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.16/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.16/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.16/bin/inferenced && \
echo "332699b4ec760569f5670c6e1feb9d579c2a0c4ec6e0cc5095bf74ea1a37007f .dapi/cosmovisor/upgrades/v0.2.16/bin/decentralized-api" | sudo sha256sum --check && \
echo "2f6a31c3ecda063a84fcfd80782fe5b00908f9b678da9204d6c7acba602260de .inference/cosmovisor/upgrades/v0.2.16/bin/inferenced" | sudo sha256sum --check
```

## October 6, 2026

Two proposals are open for voting. From this release the upgrade and the bounty payments go as two separate proposals and are voted on separately.

**#112 Upgrade Proposal: v0.2.16**

[Proposal 112, Upgrade Proposal: v0.2.16](https://gonka.gg/network/proposals/112)

**Trusted Weight.** Before v0.2.16, a sudden increase in claimed compute immediately increased a participant's power in governance, BLS and PoC validation. The upgrade limits that power to compute confirmed in the previous epoch. New or returning participants start with zero voting power but still earn rewards.

**Dynamic Coefficients v1.** Governance can set a target percentage of network compute and a coefficient range for each model. The protocol adjusts the coefficient inside that range to move compute toward the target. Compute above the target is scored at the minimum coefficient.

**Fee.** Transaction types are grouped and per-message gas rules are added. The epoch and cosmos groups are enabled by default at 1 ngonka per gas, all other groups remain disabled. Before the upgrade, check that your cold-to-warm feegrant is valid and that the cold account has enough spendable GNK to cover fees.

**PoC Challenge.** An approved challenger can require an active host to leave inference and run PoC at full capacity. The challenger locks a payment, which goes to the host if it passes or is refunded if it fails. Failure carries the same penalty as failed Confirmation PoC. Only allowlisted devshard escrow creators can open a challenge.

**#113 Distribute v0.2.16 bounty rewards**

[Proposal 113, Distribute v0.2.16 bounty rewards](https://gonka.gg/network/proposals/113)

104,150 USDT from community funds for development, research, infrastructure, security reporting, and code review work on the Gonka protocol. It covers contributions to v0.2.16 and larger projects spanning several upgrade cycles: Decode-PoC, the gonka-poc vLLM plugin, model benchmarking and integration, a vulnerability report, trainshards, and security and upgrade reviews. The per-recipient breakdown is in the proposal.

**How to vote**

Vote on each proposal separately, once with `112` and once with `113`.

```shell
# options: yes | no | no_with_veto | abstain
inferenced tx gov vote 112 yes \
  --from <COLD_KEY_NAME> \
  --keyring-backend file \
  --unordered --timeout-duration=60s \
  --gas=2000000 --gas-adjustment=5.0 \
  --node <NODE_URL>/chain-rpc/ \
  --yes
```

You can change your vote until voting closes, the last one counts.

Voting on both closes October 8, 02:40 UTC.

[Full technical scope, contributor list and PR references](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md)

## October 2, 2026

**Proposal 109, Upgrade Proposal: v0.2.16, was rejected.**

The proposal put the v0.2.16 upgrade and 104,150 USDT in bounty payments from community funds to the network as a single vote. It received no votes against and no vetoes. It was rejected because the votes cast did not reach the 25% quorum.

## September 30, 2026

**v0.2.16 Upgrade Proposal Enters Governance**

[The v0.2.16 proposal](https://gonkascan.com/?page=governance&proposal_id=109) (proposal id 109) is now on-chain and open for voting.

The mainnet chain/API work focuses on trusted weight, dynamic coefficients, transaction fee groups, and PoC Challenge. If the proposal is approved, governance, BLS, and PoC validation power are limited to compute confirmed in the previous epoch, while new compute still earns rewards immediately. Governance can set a target share and a coefficient range per model. The proposal enables dynamic model coefficients with a minimal range: at upgrade each model starts from its existing coefficient, with a band of up to 10% above or below it. Message groups and gas rules are added, and every group stays disabled, so the protocol still charges no fees. An allowlisted challenger can pull one active host off inference onto full-capacity PoC until the next regular PoC.

**Key Changes**

1. **Trusted Weight.** Before v0.2.16, a sudden increase in claimed compute immediately increased a participant's power in governance, BLS, and PoC validation. This gave unconfirmed capacity influence over consensus and over validation of other participants. The upgrade limits that power to compute confirmed in the previous epoch. New or returning participants start at 0, and a failed confirmation sets the next baseline to 0. New compute still earns rewards immediately. Only trust-sensitive power waits one confirmed epoch.
2. **Dynamic Coefficients v1.** The network needs predictable throughput for each model so users can rely on its availability. The target throughput for each model should follow expected demand. With fixed coefficients, an entire hardware class tends to switch to the same model. This makes capacity per model difficult to balance and predict. This upgrade lets governance set a target percentage of network compute and a coefficient range for each model. The protocol dynamically adjusts the coefficient inside that range to move compute toward the target. Compute above the target is scored at the minimum coefficient, which discourages oversupply. Governance initially sets targets from demand estimates and data sources such as OpenRouter. Later versions can aggregate host estimates and eventually use on-chain model usage. This version changes incentives only. It does not automatically switch the models deployed by a host.
3. **Fee.** Historically, the protocol has charged no transaction fees. An attacker can therefore submit high-volume messages at little cost while every validator pays the processing and storage cost. The upgrade groups transaction types and adds per-message gas rules so each group can be priced separately. All groups are disabled by default and charge nothing. Governance can enable and price them later. The upgrade proposal info can also enable groups at upgrade height.
4. **PoC Challenge.** PoC and random Confirmation PoC prove a host's claimed capacity. During the rest of the epoch, inference statistics check that this hardware is used for work assigned by the protocol. A high rate of missed or invalid inferences can remove a host. This provides a strong ongoing check, but its sensitivity depends on inference volume and may not reveal every gap between claimed and available capacity. PoC Challenge adds an additional security layer for these cases. An approved challenger can require one active host to leave inference and run PoC at full capacity until the next regular PoC. To open the challenge, the challenger locks a payment equal to a fraction of the target's remaining epoch reward. If the target passes, it receives the payment. If it fails, the challenger is refunded, and the target receives the same penalty as for a failed Confirmation PoC. Inference missed during the challenge does not count against the target. Only allowlisted devshard escrow creators can open a challenge. If the allowlist is empty, anyone can open one.

**Proposal enables dynamic model coefficients with a minimal range**

The target configuration is defined in dynamic-coeff-init.md. The upgrade applies the initial configuration below. Each model starts from its existing coefficient, with a range of up to 10% above or below it, within the target bounds. Models not listed in that document use only the 10% limit.

Initial configuration at upgrade, using existing coefficients of 0.3024 (MiniMax), 0.62 (GLM), and 0.246 (DeepSeek):

| Model | Starting coefficient | Allowed range | Relative difficulty |
| --- | --- | --- | --- |
| MiniMax M2.7 | 0.3024 | Fixed at 0.3024 | 1 |
| GLM 5.3 Flash | 0.62 | 0.558 - 0.682 | 2.668169014084 |
| DeepSeek V4 Flash 0731 | 0.246 | 0.2214 - 0.2706 | 1.541666666666 |
| Other enabled models | Current scale | Current scale * [0.9, 1.1] | 1 |

Starting coefficients come from chain parameters at upgrade height. Current-epoch reward weights stay unchanged. Later epochs use the new ranges.

Target compute shares start equal across enabled models, with rounding to total 100%. Governance can later apply the target configuration without resetting coefficients. Hosts choose which models to deploy.

For more details, please see the release: [https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.16](https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.16)

**Upgrade Plan**

The node binary is upgraded through an on-chain software upgrade proposal. Existing hosts are not required to manually update their `api` or `node` containers as part of the upgrade. Do not re-grant keys or move models for this upgrade. Devshard binaries stay on the versions already approved.

If the governance vote passes, governance, BLS, and validation voting follow the capped weight. Rewards stay on real weight.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.12 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 109 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 109 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: October 2, 2026 at 02:40 UTC / October 1, 2026 at 7:40 PM PDT
- Proposed upgrade height: 6353400
- Estimated upgrade time: October 2, 2026 at ~07:05 UTC / October 2, 2026 at ~12:05 AM PDT

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available (the Cosmovisor backup of `application.db` on mainnet is typically tens of GB, so verify in advance). Guidance on safely removing old backups from the `.inference` directory is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.

## September 27, 2026

**PROPOSAL PASSED: DevShard v5.0.2**

The on-chain governance vote for proposal id 108 has concluded.

The proposal was APPROVED.

DevShard v5 is updated to v5.0.2, which caps the Postgres payload pools that were exhausting connections and taking nodes down. `approved_versions` on chain is now:

```
v4.1   release/devshard/v4.1.0
v5     devshard/v5.0.2
```

v3 and plain v4 have been removed.

**What is required from hosts**

Nothing. `versiond` downloads the new binary, verifies its sha256 and runs it.

**Gateway operators**

`/devshard/v3` and `/devshard/v4` are no longer served. Move to `/devshard/v4.1`. The current gateway release is v4.1.2, image `mainnet-v0.2.15-v4.1.2`; pin the digest rather than the tag.

Full technical scope: [PR 1840](https://github.com/gonka-ai/gonka/pull/1840)

## September 25, 2026

**Proposal 108 is open for voting: DevShard v5.0.2**

An important fix for DevShard node failures. It also retires v3 and v4.

Voting closes **27 September, 00:03 UTC**.

**What it fixes**

Each running DevShard version opened a Postgres pool sized to the host CPU count. A host running several versions on a multicore machine could consume every available connection, and the node failed. v5.0.2 caps payload pools at the session limit (`PG_POOL_MAX_CONNS`, default 4).

It also stops inference-timeout waits from stacking a timer on every heartbeat, opens the next heartbeat one interval after turnover, and records which process holds a validation lease so only that process can finish or release it.

**What changes on chain**

`approved_versions` becomes:

```
v4.1   release/devshard/v4.1.0     unchanged
v5     devshard/v5.0.2             updated
```

v3 and plain v4 are removed. Nothing is required from hosts: `versiond` picks up the new binary, verifies its sha256 and runs it.

No bounty is attached to this proposal.

**Voting**

Please cast your vote before the deadline.

```shell
# options: yes | no | no_with_veto | abstain
inferenced tx gov vote 108 yes \
  --from <COLD_KEY_NAME> \
  --keyring-backend file \
  --unordered --timeout-duration=60s \
  --gas=2000000 --gas-adjustment=5.0 \
  --node <NODE_URL>/chain-rpc/ \
  --yes
```

Full technical scope: [PR 1840](https://github.com/gonka-ai/gonka/pull/1840)

## September 22, 2026

**Pull Request Review for Upgrade v0.2.16**

The pull request for the next on-chain software upgrade, v0.2.16, is open for review [https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535). Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties during the next upgrade cycle.

The mainnet chain/API work focuses on trusted weight, dynamic coefficients, transaction fee groups, and PoC Challenge. If the proposal is approved, governance, BLS, and PoC validation power are limited to compute confirmed in the previous epoch, while new compute still earns rewards immediately. Governance can set a target share and a coefficient range per model. At upgrade those ranges stay closed, so coefficients and rewards do not move. Message groups and gas rules are added, and every group stays disabled, so the protocol still charges no fees. An allowlisted challenger can pull one active host off inference onto full-capacity PoC until the next regular PoC.

**Key Changes**

1. **Trusted Weight.** Before v0.2.16, a sudden increase in claimed compute immediately increased a participant's power in governance, BLS, and PoC validation. This gave unconfirmed capacity influence over consensus and over validation of other participants. The upgrade limits that power to compute confirmed in the previous epoch. New or returning participants start at 0, and a failed confirmation sets the next baseline to 0. New compute still earns rewards immediately. Only trust-sensitive power waits one confirmed epoch.
2. **Dynamic Coefficients v1.** The network needs predictable throughput for each model so users can rely on its availability. The target throughput for each model should follow expected demand. With fixed coefficients, an entire hardware class tends to switch to the same model. This makes capacity per model difficult to balance and predict. This upgrade lets governance set a target percentage of network compute and a coefficient range for each model. The protocol dynamically adjusts the coefficient inside that range to move compute toward the target. Compute above the target is scored at the minimum coefficient, which discourages oversupply. Governance initially sets targets from demand estimates and data sources such as OpenRouter. Later versions can aggregate host estimates and eventually use on-chain model usage. This version changes incentives only. It does not automatically switch the models deployed by a host. At upgrade, the minimum and maximum both equal the current scale, so coefficients and rewards stay unchanged until governance opens the ranges.
3. **Fee.** Historically, the protocol has charged no transaction fees. An attacker can therefore submit high-volume messages at little cost while every validator pays the processing and storage cost. The upgrade groups transaction types and adds per-message gas rules so each group can be priced separately. All groups are disabled by default and charge nothing. Governance can enable and price them later. The upgrade proposal info can also enable groups at upgrade height.
4. **PoC Challenge.** PoC and random Confirmation PoC prove a host's claimed capacity. During the rest of the epoch, inference statistics check that this hardware is used for work assigned by the protocol. A high rate of missed or invalid inferences can remove a host. This provides a strong ongoing check, but its sensitivity depends on inference volume and may not reveal every gap between claimed and available capacity. PoC Challenge adds an additional security layer for these cases. An approved challenger can require one active host to leave inference and run PoC at full capacity until the next regular PoC. To open the challenge, the challenger locks a payment equal to a fraction of the target's remaining epoch reward. If the target passes, it receives the payment. If it fails, the challenger is refunded, and the target receives the same penalty as for a failed Confirmation PoC. Inference missed during the challenge does not count against the target. Only allowlisted devshard escrow creators can open a challenge. If the allowlist is empty, anyone can open one.
More details and other changes are here: [https://github.com/gonka-ai/gonka/pull/1535 ](https://github.com/gonka-ai/gonka/pull/1535 )

**Action items**

1. **Everyone.** Now — review the PRs. Read [https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535) and leave comments on any findings, questions, suggested improvements, edge cases, or vulnerabilities.
2. **Hosts.** Nothing else before the vote. Do not update containers, re-grant keys, or move models for this upgrade.
3. **Dashboard maintainers.** If the governance vote passes, governance, BLS, and validation voting follow the capped weight. Rewards stay on real weight.


## September 18, 2026

**PROPOSAL PASSED: Approve devshard v5 and bounty payouts**

The on-chain governance vote for proposal id 105 has concluded.

The proposal was APPROVED with 123,754 yes and no votes against.

**What it changes**

DevShard v5 has been added to the approved devshard versions on chain:

```
name    v5
binary  https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.1/devshardd.zip
sha256  e4dcde3990a3af62efcf6af5da8557b05ed3a98ede4a343aab020986a68a2012
```

The main protocol addition is height-sync, which gives DevShard sessions a signed, replayable view of mainnet height and establishes protocol level logical time for future cPoC, timeout, dispute and QoS mechanisms. The release also includes high availability improvements, warm cutover and session recovery, Gateway updates, validation and settlement fixes, security hardening, observability improvements and expanded end to end testing.

**What is required from hosts**

Nothing. `versiond` downloads the new runtime, verifies the sha256 and starts serving it alongside the versions already running. `v3`, `v4` and `v4.1` remain approved, so existing sessions and route prefixes are unaffected. This is a runtime version, not a gateway release: any gateway move is announced separately with its own guide.

**Bounties**

The proposal also distributes 91,300 USDT from the community sale contract to core contributors who have worked across multiple development cycles: @a-kuprin, @qdanik, @Ryanchen911, @aikuznetsov, @snevolin, @shd and @redstartechno. All payouts have executed on chain.

Technical scope, individual contributions, PR references and the full bounty breakdown: [PR 1584](https://github.com/gonka-ai/gonka/pull/1584)

## September 16, 2026

**The devshard v5 proposal is back in governance (resubmission of 104)**

Proposal id 105 adds `v5` to the approved list of devshard versions and distributes 91,300 USDT in contributor bounties from the community-sale contract.

**Devshard v5**

This is a devshard-only change. Cosmovisor is not involved, the chain does not halt, and inference keeps serving. If approved, `versiond` downloads the binary, verifies its SHA-256 against the value stored on-chain, and starts the runtime. v5 runs alongside the existing v3, v4 and v4.1 runtimes, so nothing moves automatically and brokers can migrate their gateways progressively.

The main protocol addition is height-sync, which gives devshard sessions a signed, replayable view of mainnet height and establishes protocol-level logical time for future cPoC, timeout and dispute mechanisms, and protocol-level QoS. The release also includes high-availability improvements, warm cutover and session recovery, gateway updates, validation and settlement fixes, security hardening, observability improvements and expanded end-to-end testing.

The release was tested with the core test team and an external test lab.

```
https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.1/devshardd.zip
sha256 e4dcde3990a3af62efcf6af5da8557b05ed3a98ede4a343aab020986a68a2012
```

Technical scope, individual contributions, PR references and the full bounty breakdown: [gonka-ai/gonka#1584](https://github.com/gonka-ai/gonka/pull/1584)

Full description: [update-v0.2.15-devshard-v5/README.md](https://github.com/gonka-ai/gonka/blob/devshard-0.2.15-v5/proposals/governance-artifacts/update-v0.2.15-devshard-v5/README.md) (sha256 `7bba17188e4c3d15476f2c6330281b3908fc124e9eb26950acd6f9f927d89dc4`)

**Bounty payouts**

Recipients are Gonka core contributors active across multiple development cycles and releases: @akup / @a-kuprin, @qdanik, @Ryanchen911, @aikuznetsov, @snevolin, @shd and @redstartechno.

| Amount | Recipient |
| --- | --- |
| 36,000 USDT | gonka1ejkupq3cy6p8xd64ew2wlzveml86ckpzn9dl56 |
| 23,000 USDT | gonka1j3f2xkapx8cmczpjqcsrh7cc3peyj3ngkjv4p8 |
| 12,000 USDT | gonka1vnupswg7qz2w5k5ax6zrp02mxmln6arnvjc87h |
| 11,500 USDT | gonka1p2hjjf63dqhpf5qmyaaq6u73zrzsrf3ra3qxk2 |
| 6,500 USDT | gonka1frlfyz2wtltdy47dq3w9pwc8ruvjvlthp2lh53 |
| 2,000 USDT | gonka1zqss46r6jf6dhhyaa777kc2ppvjhn0ufkx4y57 |
| 300 USDT | gonka105ce4495mj0mwkxqeasgdzqfq5jjrfq32eza5l |

**Voting**

Voting ends **September 18, 2026 at 16:47 UTC**. To pass, the proposal needs a 25% quorum by weight, a majority in favor, and less than 33.4% voting no with veto.

Please vote. The previous attempt died on turnout with nobody opposing it, so participation is the only thing standing between this and approval.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 105 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 105 -o json --node $NODE_URL/chain-rpc/
```
If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to the guide on granting governance voting permission from a cold key to a warm key.

## September 18, 2026

**PROPOSAL REJECTED: Approve devshard v5 and bounty payouts**

The on-chain governance vote for proposal id 104 has concluded. The proposal was REJECTED with `failed_reason`: `proposal did not get enough votes to pass`.

Final tally: yes 25291, no 0, no_with_veto 0, abstain 0.

Nobody voted against it. Turnout was roughly 6% of network weight against a 25% quorum, so the proposal failed on participation alone.

## September 16, 2026

**GLM-5.3-Flash is live**

As of epoch 395, `zai-org/GLM-5.3-Flash` is an active model group and is serving inference on mainnet.

If you want to host it, you are welcome to join. Declare intent for the model and provision your MLNode during the deploy window, which opens 500 blocks before the next PoC start.

**Don't forget your participation choice**

The non-participation penalty for GLM-5.3-Flash has been in effect since epoch 394. For every governance-approved model you need an explicit choice: serve it yourself, delegate, or refuse. Doing nothing carries a 15% per-epoch penalty against your full weight, and it keeps applying every epoch until you choose.

**Please do not delegate to guardian nodes**

The genesis guardians are:

```
gonka1y2a9p56kv044327uycmqdexl7zs82fs5ryv5le
gonka1dkl4mah5erqggvhqkpc8j3qs5tyuetgdy552cp
gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5
```

## September 14, 2026

**The devshard v5 proposal has entered governance**

Proposal id 104 does two things: it adds `v5` to the approved list of devshard versions, and it distributes 91,300 USDT in contributor bounties from the community-sale contract.

**Devshard v5**

This is a devshard-only change. It goes through an on-chain params proposal, not a full chain software upgrade: Cosmovisor is not involved, the chain does not halt, and inference keeps serving. If approved, `versiond` downloads the binary, verifies its SHA-256 against the value stored on-chain, and starts the runtime.

v5 runs alongside the existing v3, v4 and v4.1 runtimes. Passing the proposal does not by itself move any traffic, so brokers can migrate their gateways progressively afterwards.

```
https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.0/devshardd.zip
sha256 ae2d1f90374b54efd4290b4df8b8c0ae339deb0d3b6e5b10936ea9f73155f564
```

The PoC model set is not affected: MiniMax-M2.7, DeepSeek-V4-Flash-0731 and GLM-5.3-Flash keep their current parameters and weights.

**Bounty payouts**

The proposal also pays out 91,300 USDT in contributor bounties, split across seven recipients:

| Amount | Recipient |
| --- | --- |
| 36,000 USDT | gonka1ejkupq3cy6p8xd64ew2wlzveml86ckpzn9dl56 |
| 23,000 USDT | gonka1j3f2xkapx8cmczpjqcsrh7cc3peyj3ngkjv4p8 |
| 12,000 USDT | gonka1vnupswg7qz2w5k5ax6zrp02mxmln6arnvjc87h |
| 11,500 USDT | gonka1p2hjjf63dqhpf5qmyaaq6u73zrzsrf3ra3qxk2 |
| 6,500 USDT | gonka1frlfyz2wtltdy47dq3w9pwc8ruvjvlthp2lh53 |
| 2,000 USDT | gonka1zqss46r6jf6dhhyaa777kc2ppvjhn0ufkx4y57 |
| 300 USDT | gonka105ce4495mj0mwkxqeasgdzqfq5jjrfq32eza5l |

**Voting**

Voting ends **September 16, 2026 at 01:23 UTC**. To pass, the proposal needs a 25% quorum by weight, a majority in favor, and less than 33.4% voting no with veto.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 104 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 104 -o json --node $NODE_URL/chain-rpc/
```

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to the guide on granting governance voting permission from a cold key to a warm key.

## September 12, 2026

**PROPOSAL PASSED: Reimbursement of Expenses for Daniil and David Liberman's Participation in All-In Summit 2026**

The on-chain governance vote for proposal id 103 has concluded.

The proposal was APPROVED. 15,500 USDT has been allocated from the Community Pool to reimburse two Attendee Passes for All-In Summit 2026 for Daniil and David Liberman, co-creators of the Gonka protocol.

The Summit took place on September 13-15, 2026 in Los Angeles. The standard Attendee Pass costs 7,500 USDT per person; the tickets had already been paid for. The reimbursement covers the two tickets plus transaction fees for withdrawing the funds. Flights, accommodation and other expenses were not requested from the Community Pool under this proposal.

Final tally: yes 184762, no 0, no_with_veto 0, abstain 0.

Nothing is required from hosts.

## September 11, 2026

**PROPOSAL PASSED: Ratify Quant Mesh Limited as the Ledger Integration Counterparty and Fund the Initial Ledger Integration Payment**

The on-chain governance vote for proposal id 102 has concluded.

The proposal was APPROVED. Quant Mesh Limited is ratified as the legal contracting counterparty for the Gonka-Ledger integration, and 350,350 USDT has been allocated from the Community Pool to `gonka1yqj5xf0wtqgpdmv5v68cus0tp2j5fv7lzcfd6g`.

The allocation covers 275,000 USDT in Phase 1 Launch Fees, 75,000 USDT for the first-year Annual Activation Fee, and 350 USDT for processing costs. The authorization and funding are strictly limited to the Ledger integration described in the full proposal.

The transfer has executed on chain.

Final tally: yes 146903, no 0, no_with_veto 0, abstain 5568.

Nothing is required from hosts.

## September 11, 2026 {#proposal-101}

**PROPOSAL PASSED: Add GLM-5.3-Flash, remove Kimi-K2.6 and GLM-5.2-FP8 from PoC models**

The on-chain governance vote for proposal id 101 has concluded.

The proposal was APPROVED. `zai-org/GLM-5.3-Flash` is now a governance-approved model and part of the PoC model set, while `moonshotai/Kimi-K2.6` and `zai-org/GLM-5.2-FP8` have been removed from `poc_params.models`. Those two ids remain in `GET /v1/governance/models` (inference catalog) but are not PoC models.

`MiniMaxAI/MiniMax-M2.7` and `deepseek-ai/DeepSeek-V4-Flash-0731` are unaffected: their PoC parameters and weights are unchanged.

The model and its parameters were proposed by the kaitaku.ai team, independently validated by vbgd0, and proposed jointly. Measurements and the reasoning behind the thresholds are in [gonka-ai/gonka#1734](https://github.com/gonka-ai/gonka/pull/1734).

**The PoC model set is now**

| Model | weight_scale_factor | penalty_start_epoch |
| --- | --- | --- |
| MiniMaxAI/MiniMax-M2.7 | 0.3024 | 278 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 0.246 | 360 |
| zai-org/GLM-5.3-Flash | 0.62 | 394 |

**What this means for hosts**

The activation epoch for GLM-5.3-Flash is **394**. From that epoch `penalty_start_epoch` is in effect, so hosts without an explicit choice risk the no-participation penalty. If you plan to serve it, declaring intent early gives the group the best chance of forming. Host guide: [GLM-5.3-Flash Bootstrap](./host/glm-bootstrap.md).

Final tally: yes 309308, no 0, no_with_veto 0, abstain 3168.

## September 11, 2026

**PROPOSAL PASSED: devshard v4.1**

The on-chain governance vote for proposal id 100 has concluded.

The proposal was APPROVED, and `v4.1` has been added to the approved list of devshard versions. `versiond` downloads the binary, verifies its SHA-256 against the value stored on-chain, and starts the runtime. No manual host action is required.

v4.1 now runs alongside the existing v3 and v4 runtimes, so current traffic keeps being served and brokers can migrate their gateways progressively.

Binary:

```
https://github.com/gonka-ai/gonka/releases/download/release%2Fdevshard%2Fv4.1.0/devshardd.zip
sha256 69e58e6b6c124fc218d3ed1e38d7853c0a8ce20df660d348fc28ccd249a1ccf1
```

Final tally: yes 312476, no 0, no_with_veto 0, abstain 0.

## September 9, 2026

**Proposal 101: add GLM-5.3-Flash, remove Kimi-K2.6 and GLM-5.2-FP8 from PoC models**

Proposal id 101 registers `zai-org/GLM-5.3-Flash` as a governance-approved model and adds it to the PoC model set. At the same time it removes `moonshotai/Kimi-K2.6` and `zai-org/GLM-5.2-FP8` from `poc_params.models`.

`MiniMaxAI/MiniMax-M2.7` and `deepseek-ai/DeepSeek-V4-Flash-0731` are not affected: their PoC parameters and weights stay as they are. All other chain parameters remain unchanged.

The model and its parameters were proposed by the kaitaku.ai team, independently validated by vbgd0, and are now proposed jointly. Release inputs, measurements and the reasoning behind the thresholds are in [gonka-ai/gonka#1734](https://github.com/gonka-ai/gonka/pull/1734).

**GLM-5.3-Flash parameters**

```
hf_repo                     zai-org/GLM-5.3-Flash
hf_commit                   04c4e9e95c5da8862dced7e5056455116f83a7e0
units_of_compute_per_token  10000
v_ram                       560
throughput_per_nonce        1500
validation_threshold        0.951

seq_len                     1024
dist_threshold              0.44
p_mismatch                  0.10
p_value_threshold           0.05
weight_scale_factor         0.62
penalty_start_epoch         394
```

Model args: `--max-model-len 400000 --kv-cache-dtype fp8 --enable-auto-tool-choice --tool-call-parser glm47 --reasoning-parser glm45 --trust-remote-code`

**What this means for hosts**

The activation epoch for GLM-5.3-Flash is **394**. From that epoch the `penalty_start_epoch` is in effect, so hosts without an explicit choice risk the no-participation penalty.

After this proposal the PoC model set is:

| Model | weight_scale_factor | penalty_start_epoch |
| --- | --- | --- |
| MiniMaxAI/MiniMax-M2.7 | 0.3024 | 278 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 0.246 | 360 |
| zai-org/GLM-5.3-Flash | 0.62 | 394 |

**Voting**

Voting ends **September 10, 2026 at 23:17 UTC**. To pass, the proposal needs a 25% quorum by weight, a majority in favor, and less than 33.4% voting no with veto.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 101 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 101 -o json --node $NODE_URL/chain-rpc/
```

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to the guide on granting governance voting permission from a cold key to a warm key.

## September 9, 2026

**The devshard v4.1 runtime proposal has entered governance**

Proposal id 100 adds `v4.1` to the approved list of devshard versions.

This is a devshard-only change. It goes through an on-chain params proposal, not a full chain software upgrade: Cosmovisor is not involved, the chain does not halt, and inference keeps serving. If approved, `versiond` downloads the binary, verifies its SHA-256 against the value stored on-chain, and starts the runtime.

v4.1 runs alongside the existing v3 and v4 runtimes. Passing the proposal does not by itself move any traffic, so brokers can migrate their gateways progressively afterwards.

**Binary**

```
https://github.com/gonka-ai/gonka/releases/download/release%2Fdevshard%2Fv4.1.0/devshardd.zip
sha256 69e58e6b6c124fc218d3ed1e38d7853c0a8ce20df660d348fc28ccd249a1ccf1
```

**Voting**

Voting ends **September 10, 2026 at 22:36 UTC**. To pass, the proposal needs a 25% quorum by weight, a majority in favor, and less than 33.4% voting no with veto.

Nothing is required from hosts.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 100 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 100 -o json --node $NODE_URL/chain-rpc/
```

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to the guide on granting governance voting permission from a cold key to a warm key.

## September 4, 2026

**PROPOSAL PASSED: Support Gonka's presence at TOKEN2049 Singapore**

The on-chain governance vote for proposal id 99 has concluded.

The proposal was APPROVED. It allocates 100,000 USDT from the Community Pool to support Gonka's participation at TOKEN2049 Singapore 2026, taking place on 7-8 October 2026 at Marina Bay Sands. The funds cover the Gold Sponsorship package and related logistics: travel, accommodation, local coordination, guest hosting, event operations, and supporting materials.

## September 4, 2026

**Devshard binary update: `v4.0.2`**

The `v4.0.2` devshard binary is available. Hosts can update the v4 binary manually using the instructions below. An automatic update is not scheduled yet.

**What changed**

On restart, `v4.0.1` restored every session from nonce 1. Nodes with many stored sessions took hours to become ready, `versiond` then killed the child on the 60 second ready timeout, and clients saw HTTP 502s.

`v4.0.2` loads the latest snapshot and restores only the diffs after it. This version is fully compatible with the previous v4 release.

Release: [devshard/v4.0.2](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v4.0.2)

**Update instructions**

Update one node at a time and confirm each one is back before moving to the next.

```shell
sudo mkdir -p ./devshards/bin/override/v4 && \
wget -q -O /tmp/devshardd-v4.0.2.zip 'https://github.com/gonka-ai/gonka/releases/download/release%2Fdevshard%2Fv4.0.2/devshardd.zip' && \
echo "38aea0a4f1658e85321d11149efa247e565e952c51db4d268a02e0a6f0734200  /tmp/devshardd-v4.0.2.zip" | sha256sum --check --status && echo checksum_ok && \
sudo unzip -qo -j /tmp/devshardd-v4.0.2.zip -d ./devshards/bin/override/v4/ && \
sudo chmod 755 ./devshards/bin/override/v4/devshardd && \
test -f ./devshards/bin/override/v4/devshardd && \
docker pull -q ghcr.io/product-science/versiond:0.2.15 >/dev/null && \
test "$(docker run --rm --entrypoint /devshardd -v ./devshards/bin/override/v4/devshardd:/devshardd:ro ghcr.io/product-science/versiond:0.2.15 --print-protocol-version)" = v4 && echo protocol_v4
```

Add this env to `docker-compose.yml`:

```yaml
  versiond:
    ...
    environment:
    ...
      - VERSIOND_FORCE=v4
      - VERSIOND_OVERRIDE_v4=/opt/versiond/bin/override/v4/devshardd
```

Then restart:

```shell
source config.env && docker compose up versiond -d --no-deps --force-recreate
```

**Check your deployed version**

```shell
curl <your_node_url>/devshard/v4/stats/shards | jq '.binary_version'
```
## August 29, 2026

**PROPOSAL PASSED: Increase DeepSeek V4 Flash weight_scale_factor to 0.246**

The on-chain governance vote for proposal id 98 has concluded.

The proposal was APPROVED. It increases the `weight_scale_factor` for `deepseek-ai/DeepSeek-V4-Flash-0731` from 0.214 to 0.246. All other model and chain parameters remain unchanged. This is a resubmission of proposal 97. On chain, proposal 97 ended as `PROPOSAL_STATUS_REJECTED` with `failed_reason`: `proposal did not get enough votes to pass` (25% quorum was not reached). Final tally: yes 15452, abstain 3093, no 0, no_with_veto 0.

The original 0.214 factor came from inflated nonce/min numbers. The measurement fix is in [gonka-ai/gonka#1640](https://github.com/gonka-ai/gonka/pull/1640). Nothing is required from hosts.

## August 25, 2026

**The PR for the devshard-only upgrade is now open for review**

Devshard upgrades update the devshard runtime independently from the main blockchain. They do not require a coordinated full-node upgrade through Cosmovisor, do not affect mainnet behavior, and are not expected to cause downtime for inference serving. If approved through the governance process, the new devshard v5 runtime will run in parallel with the existing v4 runtime.

**Key changes**

1. The main intent of v5 is height-sync: every host and the sequencer keep a signed, replayable view of mainnet height inside the escrow log, including when there is no inference traffic. With that clock, a devshard can now provably know when cPoC is running and treat a participant's skipped inference as a legal skip. The height-sync protocol design: [HEIGHT_SYNC_PROTOCOL_PROPOSAL.md](https://github.com/gonka-ai/gonka/blob/ak/height-sync-protocol/devshard/docs/proposals/HEIGHT_SYNC_PROTOCOL_PROPOSAL.md)

2. Diff heightstamping adds logical time to the protocol. `observed_height` / `observed_block_hash` stamps are already present on all messages that previously carried timestamp fields. Later releases can replace wall-clock fields such as `confirmed_at` and `started_at` with heightstamps. This closes time-in-the-future attack issues and opens the way to account for stream timeouts at the protocol level. This release carries the stamps; it does not yet switch timeout and seal decisions onto them.

3. Heartbeating by roundtrip over all slots was added, so a quiet session still syncs height on a regular cadence, while a busy session can discharge the same cadence through ordinary inference stamps.

**Action items**

Please review the PR [gonka-ai/gonka#1584](https://github.com/gonka-ai/gonka/pull/1584) and leave comments on any findings, questions, suggested improvements, edge cases, or potential vulnerabilities.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties in the next upgrade cycle.

This is a call for PR review only. It does not start formal voting.

## August 25, 2026

**Proposal 97 is open for voting: Increase DeepSeek V4 Flash weight_scale_factor to 0.246**

A new on-chain governance proposal (proposal id 97) is open for voting.

**What it does**

Increases the `weight_scale_factor` for `deepseek-ai/DeepSeek-V4-Flash-0731` from 0.214 to 0.246. All other model and chain parameters remain unchanged.

**Voting**

Voting ends **Aug 27, 03:47 UTC**. Please vote if you can.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 97 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 97 -o json --node $NODE_URL/chain-rpc/
```

## August 21, 2026

**PROPOSAL PASSED: Stabilize in-epoch invalid SPRT on small samples**

The on-chain governance vote for proposal id 96 has concluded.

The proposal was APPROVED. It adjusts how the invalid-inference check behaves on small samples so it doesn't misfire early in an epoch before there's enough data. Nothing is required from hosts.

## August 20, 2026

**Proposal 96 is open for voting: Stabilize in-epoch invalid SPRT on small samples**

A new on-chain governance proposal (proposal id 96) is open for voting.

**What it does**

Early in an epoch there isn't enough data yet, so the invalid-inference check (SPRT) can trip on just a few invalids before the sample is large enough. This proposal stabilizes it:

- Raises `invalidation_h_threshold` to 40 and sets `bad_participant_invalidation_rate` to 0.18.
- At large sample sizes the threshold sits near 10% invalid, so honest participants below that are not punished. Real offenders still trigger it (about 18% at ~360 samples, 12% at ~1650).
- Small samples cannot trigger it: at least 32 flagged invalids are required, and at 500 samples the observed rate must exceed 16%.
- The unused downtime SPRT is turned off. Epoch-end stats tests are unaffected.

**Voting**

This is an expedited proposal, so voting ends **Aug 21, 06:04 UTC** (about 12 hours). Please vote if you can. If it does not clear the expedited threshold in time, it is not rejected: it converts to a regular proposal and voting continues for the normal, longer period. If it converts, you will need to recast your vote on the regular proposal.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 96 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 96 -o json --node $NODE_URL/chain-rpc/
```
## August 18, 2026

As a major milestone in protocol development, the chain is ready to gradually enable devshard settlement, raising network security and reliability.

A stabilized gateway version is currently running on one gateway and will be used for the first settlement stage. Its statistics, representing a portion of total network traffic, are available here: [https://tracker.gonka.pro/?view=gateway&epoch=364](https://tracker.gonka.pro/?view=gateway&epoch=364)

**How to read the dashboard**

This dashboard shows the work each host performs from the gateway's perspective. The Misses and Invalid metrics will be used on-chain after settlement is enabled. Under current mainnet threshold configurations, error rates below 10% will not trigger any penalties or slashing for hosts, but they should be investigated as part of the protocol development process.

Hosts with critical error rates should resolve them before settlement starts. Hosts without significant issues do not need to take action.

The dashboard also shows internal gateway details, such as request failure reasons for specific hosts or invalid context lengths, which can help troubleshoot host-side issues. 
The overscheduling and quarantine sections are intended to provide insights for gateway development and are not actionable for hosts.  

**Next steps:**

**1) Next 24 hours.** Hosts should check their statistics and resolve any critical errors or misconfigurations. Contributors can help investigate issues if needed.

**2) In the first epoch after this 24-hour window.** Manually controlled settlement will begin on the current gateway, starting with smaller models. The process will be closely monitored to minimize false positive records. Kimi will follow later because its data is currently less reliable under load.

**3) Following 1-3 days.** Settlement results will be monitored

**4) Once this stage is stable.** Other brokers can deploy the stabilized gateway version and begin settlement in a controlled mode.

**5) After successful validation across brokers.** Settlement coverage will be progressively increased toward 100%.

The rollout is intentionally gradual so that any unexpected issues can be identified and addressed before settlement is expanded across the network.

## August 14, 2026

**DeepSeek V4 Flash is now active on Gonka network**

The bootstrap stage announced in [proposal 94](https://gonka.ai/docs/network-updates/#august-10-2026) is complete. As of chain epoch 360, `deepseek-ai/DeepSeek-V4-Flash-0731` joins MiniMax-M2.7 and Kimi K2.6 as an active model group, and PoC weight earned in the DeepSeek group is now being converted into consensus weight at the calibrated coefficient 0.214 (later raised to 0.246 by [proposal 98](#august-29-2026)).

Per-model participation enforcement for DeepSeek is now in effect. Hosts that have already chosen DIRECT, DELEGATE or REFUSE for DeepSeek do not need to do anything else — the same setup keeps working. Hosts that have not yet made a choice are encouraged to do so now to avoid the per-epoch penalty ([https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)).

## August 14, 2026

**MLNode 3.0.16 rollout**

If all your nodes are already on the new build (3.0.16), you're all set, nothing to do here.

If any are still on the old MLNode (the ones serving Kimi or MiniMax, since anything already on DeepSeek is on 3.0.16), please migrate those to 3.0.16 when you get a chance.

One ask: roll it out gradually. Please don't switch all your nodes at once. Update a few first, confirm they're stable, then move the rest. Keeping the rest of your fleet serving while you validate the new build is the safest way.

The MLNode image is pinned to 3.0.16 in [`docker-compose.mlnode.yml`](https://github.com/gonka-ai/gonka/blob/vllm-0.25.1-upgrade/deploy/join/docker-compose.mlnode.yml) on the `vllm-0.25.1-upgrade` branch.

The default MLNode image (3.0.16) is built on CUDA 13.0. If your host is still on CUDA 12.9, use the `3.0.16-cu129` tag instead. It's the same MLNode 3.0.16, just built for CUDA 12.9. Both tags are in the same compose file.

After updating, validate with `mlnode-validate`.

## August 13, 2026

**Migrate community-sale and wrapped-token contracts**

Migrate the live community-sale contract and all wrapped-token instances to newly stored CosmWasm code, and register that wrapped-token code for future instantiations. Contract addresses and balances are unchanged. No chain binary upgrade. This mitigates a theoretical risk identified in a security report and is not expected to affect normal operation.
Genesis guardians are expected to support the proposal.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.
Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.12 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 95 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 95 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: August 14, 2026, 12:01 UTC 
- Estimated migration time: August 14, 2026, 12:01 UTC

## August 13, 2026

**DeepSeek V4 Flash bootstrap: intent threshold met — don’t forget to delegate before the epoch 360 snapshot**

`deepseek-ai/DeepSeek-V4-Flash-0731` missed pre-eligibility at the epoch 359 snapshot. Since then, live intent and delegation weight already meet `V_min`, `W_threshold`, and **>2/3 reachability** (DeepSeek intent weight plus weight delegated to those hosts). The next **official** check is the epoch 360 bootstrap snapshot — keep diversified delegations in place until then so the snapshot holds.

**Hosts that will run DeepSeek**

1. Keep or submit `MsgDeclarePoCIntent` before block **5,551,615**:
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. If the model is pre-eligible, provision DeepSeek in the ~500-block deploy window before PoC start (block **5,552,115**). Use vLLM 0.25.1 + the release-candidate node config.

**Hosts keeping another model**

Before block **5,551,615**, submit a delegation (helps bootstrap reachability) or a refusal. From epoch **360**, DeepSeek `penalty_start_epoch` is active — hosts without an explicit choice risk the no-participation penalty.

```
./inferenced tx inference set-poc-delegation deepseek-ai/DeepSeek-V4-Flash-0731 <DELEGATEE>
```

or

```
./inferenced tx inference refuse-poc-delegation deepseek-ai/DeepSeek-V4-Flash-0731
```

Delegating hosts: pick **non-guardian** DeepSeek intent hosts and spread weight across independent targets — see the [Multi-Model PoC guide](https://gonka.ai/docs/host/multi_model_poc/).

**Key timings**

* Epoch 360 snapshot (`start_poc − deploy_window`): block **5,551,615** — around August 14, 2026 at 01:24 UTC
* Epoch 360 PoC start: block **5,552,115** — around August 14, 2026 at 02:09 UTC
* DeepSeek non-participation penalty starts at epoch **360**

More on how the bootstrap works: [https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)

## August 13, 2026

**Testing DeepSeek V4 Flash**

DeepSeek is through the vote and into bootstrap — if you're planning to serve it, validate your setup and submit your intent now.

Everything you need is on the [`vllm-0.25.1-upgrade` branch](https://github.com/gonka-ai/gonka/tree/vllm-0.25.1-upgrade/deploy/join).

**1) MLNode (vLLM 0.25.1)**

Take the MLNode stack from that branch — the default image is pinned in the [compose file](https://github.com/gonka-ai/gonka/blob/vllm-0.25.1-upgrade/deploy/join/docker-compose.mlnode.yml).

**2) Ready-made node configs**

Same folder — pick your GPU class:

- `node-config-deepseekv4flash0731-H100.json`
- `node-config-deepseekv4flash0731-H200.json`
- `node-config-deepseekv4flash0731-B200.json`
- `node-config-deepseekv4flash0731-B300.json`

For optimal performance on B* cards, you can use the model repackaged from fp8 + fp4 to fp8 + nvfp4:

- `node-config-deepseekv4flash0731-B200-nvfp4.json`
- `node-config-deepseekv4flash0731-B300-nvfp4.json`

Running the model in that format requires a new API version, v0.2.15-post5. To install it:
```bash
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.15-post5/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.15-post5/bin/
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.15-post5/decentralized-api-amd64.zip' && \
echo "f2b880371f782ff531510bf294b91b1f2945ee366780ef6f7583b91b3bc34ee7  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.15-post5/bin/ && \
sudo chmod 755 .dapi/cosmovisor/upgrades/v0.2.15-post5/bin/decentralized-api .dapi/cosmovisor/upgrades/v0.2.15-post5/bin/inferenced && \
echo "4546ddab1078931079932e5cd7eb56d22bc3d963fbc6f5f7955d3a37e1a15a6a  .dapi/cosmovisor/upgrades/v0.2.15-post5/bin/decentralized-api" | sudo sha256sum --check && \
echo "API Installed and Verified"  && \

docker stop api && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.15-post5 .dapi/cosmovisor/current && \
docker start api
```
Then use the new `model_override` field:
```json
        "model_override": {
          "hf_repo": "MJPansa/DeepSeek-V4-Flash-0731-NVFP4",
          "hf_commit": "64d64cd89bc63a66aa46506da89d7821f7491c62"
        },
```
[Full example](https://github.com/gonka-ai/gonka/blob/aaaa5854c1853696e59406d4d6546b6d6d526587/deploy/join/node-config-deepseekv4flash0731-B300-nvfp4.json#L10).

It is recommended to switch nodes to the new API gradually rather than the whole fleet at once.

**3) Validate with mlnode-validate**

The skill now covers DeepSeek. It lives in a standalone `./skills` folder, so it works without any agent-specific setup — symlink it into `.claude/skills` and run the [`mlnode-validate` skill](https://github.com/gonka-ai/gonka/tree/vllm-0.25.1-upgrade/skills/mlnode-validate):
```
/mlnode-validate how to use
/mlnode-validate <your-node-ip:port> @deploy/join/node-config-deepseekv4flash0731-B300.json
```
The skill deploys the model, measures PoC throughput, and checks your output vectors against the golden reference (`deepseek-ai-deepseek-v4-flash-0731.json`). If it passes, you're good.

If you want to serve DeepSeek, set it up using the steps above. If not, don't forget to delegate so you avoid the non-participation penalty.

Heads-up: another MLNode build with better logs lands tomorrow, so expect a short follow-up.

## August 12, 2026

**DeepSeek V4 Flash bootstrap (epoch 359)**

Proposal 94 has passed — DeepSeek V4 Flash is approved. Hosts that plan to serve it should declare intent now so the model can bootstrap at epoch 359.

[Full table with coefficients](https://docs.google.com/spreadsheets/d/1Tw4V7xEXR2p5MbCHqzqjS9vHXQ0eI1IHVXC6guEHnio/edit?gid=0#gid=0)

**Effect**

From epoch 359 (PoC start ~August 13, 2026 at 03:24 UTC / August 12 at 20:24 PDT), subject to the model meeting bootstrap eligibility:

- `deepseek-ai/DeepSeek-V4-Flash-0731` becomes an available PoC model.
- `MiniMaxAI/MiniMax-M2.7` remains the base model.
- `moonshotai/Kimi-K2.6` remains available and unchanged.

**Required actions for hosts**

1. Declare intent. Now that proposal 94 has passed, and before the bootstrap snapshot at block 5,536,224 (~August 13, ~02:40 UTC / August 12 ~19:40 PDT), submit:
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. Switch your MLNode. Provision and switch your MLNode to DeepSeek V4 Flash (vLLM 0.25.1 + release-candidate config) in the ~500-block safety window before PoC 359 starts (block 5,536,724, ~August 13, ~03:24 UTC / August 12 ~20:24 PDT). It is safe to switch during this window, as there is no cPoC in it.
Note: on Blackwell GPUs, for best performance you can use the model repacked as fp8 + nvfp4 instead of fp8 + fp4, e.g. `MJPansa/DeepSeek-V4-Flash-0731-NVFP4`. The model's precision is the same. To deploy it, an updated API binary will be released and shared prior to the bootstrap.
3. If you delegate. Do not delegate to guardian nodes; spread delegations across independent DeepSeek hosts. See the [Multi-Model PoC guide](https://gonka.ai/docs/host/multi_model_poc/).
4. To keep your current model. No action needed before epoch 360. From epoch 360, if you are not serving DeepSeek, submit `PoCDelegation` or `PoCRefusal` - otherwise the 15% non-participation penalty applies.

Block heights are exact; the times are estimates and will firm up closer to the epoch. [More detail on the DeepSeek bootstrap](https://gonka.ai/docs/host/deepseek-bootstrap/).
    
## August 10, 2026

**Governance vote (proposal 94): add DeepSeek V4 Flash**

The proposal to add `deepseek-ai/DeepSeek-V4-Flash-0731` to the PoC model lineup is now on-chain and open for voting.

**What the proposal does**

This proposal adds DeepSeek V4 Flash as a new PoC model on the network. No existing parameter or model is modified; the only change is the new model entry.

Details:

- Model: `deepseek-ai/DeepSeek-V4-Flash-0731` (pinned revision `7872f01b1d1fe23eabc4c98b48bffcef5a386062`)
- Requires an MLNode on vLLM 0.25.1 with the release-candidate node configuration (`node-config-release-candidate-*.json` for B300 / B200 / H200 / H100)
- Candidate chain parameters: PoC `weight_scale_factor = 0.214`, inference `validation_threshold = 0.90` (processed logprobs), `penalty_start_epoch = 360`

The 0.214 coefficient for DeepSeek gives a slight advantage to hosting DeepSeek on B300s. For the rest of the hardware, the models yielding the highest PoC weight remain unchanged.

Compared to an 8xH100 cluster running MiniMax M2.7:

- 8xH200 optimally yields 1.46x weight running MiniMax M2.7
- 8xB200 optimally yields 2.96x weight running Kimi K2.6
- 8xB300 optimally yields 3.37x weight running DeepSeek V4 Flash

Based on model usage, the community can later decide to gradually substitute Kimi or MiniMax with DeepSeek (for example, raising coefficients to incentivise moving all B-series GPUs to DeepSeek).

Full table with coefficients: [Google Sheet](https://docs.google.com/spreadsheets/d/1Tw4V7xEXR2p5MbCHqzqjS9vHXQ0eI1IHVXC6guEHnio/edit?gid=0#gid=0)

**How the bootstrap works**

The model enters through the standard bootstrap flow, so hosts can see its viability before committing hardware:

1. Declare intent: submit `MsgDeclarePoCIntent` before the snapshot at `start_poc - deploy_window`.
2. Pre-eligibility snapshot: the chain snapshots intents/delegations and emits advisory pre-eligibility events.
3. Deploy window: hosts that declared intent provision their MLNode.
4. PoC start: membership is set by who submits a PoC store commit at PoC start, not by who declared intent.

The final MLNode version and setup instructions will be posted after voting ends.

More on how the bootstrap works: [https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)

**Effect if approved**

Subject to bootstrap eligibility, from epoch 359 (PoC start ~August 13, 2026 at 03:24 UTC / August 12 at 20:24 PDT) `deepseek-ai/DeepSeek-V4-Flash-0731` becomes an available PoC model. Existing models remain unchanged. Non-participation penalty for DeepSeek starts at epoch `360` (`penalty_start_epoch = 360`).

**Required actions for hosts**

1. To serve it: declare intent after voting ends, then provision your MLNode (vLLM 0.25.1 + release-candidate config):
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. To keep your current model: no action needed before epoch 360; from epoch 360 onwards, submit `PoCDelegation` or `PoCRefusal` for DeepSeek if you are not serving it.
3. Vote on proposal 94 before the deadline.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 94 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 94 -o json --node $NODE_URL/chain-rpc/
```

**Deadline**

Voting runs for 48 hours; voting ends August 12, 2026 at 16:05 UTC / August 12 at 09:05 PDT.

## August 3, 2026

**UPGRADE EXECUTED: devshard runtime v4.0.1 is now live**

The on-chain governance vote for the `v0.2.15-devshard-v4.0.1` runtime upgrade proposal (proposal id 93) has concluded.

The proposal was APPROVED, and the devshard v4 runtime was upgraded to v4.0.1. `versiond` automatically downloaded and verified the replacement binary — no mainnet restart or manual host action was required.

**API Binary Update: `v0.2.15-post3`**

A new API binary, `v0.2.15-post3`, is available.

This release improves PoC seed reliability and includes several API and deployment fixes.

**What changed**

- PoC Seed Stability. Recover missed seed submissions after epoch-boundary lag and retry local seed restoration after transient failures (such as signer unavailability) to prevent validators from getting zeroed.
- API.
    - `/v1/versions` now returns enriched DAPI version information, including ML node details 
    - The default Node Manager gRPC port is now 9400, ensuring compatibility with custom configurations
- Deployments. The default join stack configuration has been updated to use the latest `v0.2.15-post2` API image 

Full pull request: [https://github.com/gonka-ai/gonka/pull/1528](https://github.com/gonka-ai/gonka/pull/1528)

**Update instructions**

Please update the binary used by the api container.
Before starting the update, make sure that neither CPoC nor PoC is currently running.
There is a 500-block window without CPoC before each PoC starts. Use this window for the update whenever possible.
Deploy the update on one machine at a time to reduce operational risk.

```
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.15-post3/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.15-post3/bin/
wget -q -O  decentralized-api.zip 'https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.15-post3/decentralized-api-amd64.zip' && \
echo "8cfa7345f5b7f968d5a1b765837b8319084c02d3dd2691b698c368774e20b55e  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.15-post3/bin/ && \
sudo chmod 755 .dapi/cosmovisor/upgrades/v0.2.15-post3/bin/decentralized-api .dapi/cosmovisor/upgrades/v0.2.15-post3/bin/inferenced && \
echo "e3ceb97d7bbe6f6703e56a3052ea85ad20d4a49113baedded405e908c19f5d11  .dapi/cosmovisor/upgrades/v0.2.15-post3/bin/decentralized-api" | sudo sha256sum --check && \
echo "API Installed and Verified"  && \

docker stop api && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.15-post3 .dapi/cosmovisor/current && \
docker start api
```
## August 1, 2026

**The `v0.2.15-devshard-v4.0.1` runtime upgrade proposal has entered governance**

This is a non-critical, devshard-only upgrade that runs independently of full chain software upgrades. It replaces the existing devshard v4 runtime with v4.0.1.

It's a performance and resource-management patch, nothing more. Protocol, inference, validation, and economic behavior stay untouched. The changes: epoch tracking moves from per-block chain queries to event-driven updates, and in-memory cleanup for host sessions and validation workers now lines up with epoch pruning.

**Upgrade Plan**

The devshard runtime is upgraded through an on-chain params proposal, not a full chain software upgrade. If approved, `versiond` automatically downloads and verifies the replacement binary. No mainnet restart or manual host action is required.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to the guide on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):

```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 93 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:

```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 93 -o json --node $NODE_URL/chain-rpc/
```

## July 30, 2026

**UPGRADE EXECUTED: v0.2.15 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.15 (proposal id 92) has concluded.

The proposal was APPROVED, and the upgrade was successfully executed on the mainnet at block 5316315. The same proposal also approved the devshard v4 runtime, which now runs alongside the existing v3 runtime.

## July 29, 2026

**Upgrade v0.2.15 and devshard v4: Pre-download binaries**

The on-chain governance process for the **devshard v4 and v0.2.15** upgrade proposal is nearing its conclusion.

- Voting ends: July 30, 2026 at 07:08 AM UTC / July 30, 2026 at 12:08 AM PDT
- Proposed upgrade height: 5316315
- Estimated upgrade time:  July 30, 2026 at 03:28 PM UTC / July 30, 2026 at 8:28 AM PDT

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/1497) and participate in the vote.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

```
#1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.15/bin \
              .inference/cosmovisor/upgrades/v0.2.15/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.15/decentralized-api-amd64.zip" && \
echo "c9cf1bfa2c994beca8a528d0ee3ad7197a582144769711600ec9df41faf4c9f7 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.15/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.15/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.15/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.15/inferenced-amd64.zip" && \
echo "91af67df9ef5c576a1695e5e85c8ee344f9f1a69d941bfc28fb339d9fd33617e inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.15/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.15/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.15/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.15/bin/inferenced && \
echo "aeddf6391f24f99963c3e9ed854779087700161f520e73fd9e9b52f394f7ba6d .dapi/cosmovisor/upgrades/v0.2.15/bin/decentralized-api" | sudo sha256sum --check && \
echo "2da687d5a2511c00891ea29b16face87ef7998f49d5b626d09f810db38deb046 .inference/cosmovisor/upgrades/v0.2.15/bin/inferenced" | sudo sha256sum --check
```



## July 28, 2026

**Devshard v4 and v0.2.15 Mainnet Upgrade Proposal Enters Governance**

The combined **devshard v4 and v0.2.15 mainnet upgrade proposal** is now on-chain and open for voting.

This proposal includes two parts:

1. The approval and registration of the new **devshard v4 runtime**.
2. A **v0.2.15 mainnet software upgrade** that removes a substantial amount of outdated code, legacy transaction-processing paths, and related components that are no longer required by the current architecture.

Although both changes are submitted for consideration in a single vote, they remain operationally separate:

- The **devshard v4 runtime** is distributed and started by `versiond` through the devshard version-management mechanism.
- The **mainnet v0.2.15 binary** is activated through the standard on-chain software upgrade process and Cosmovisor.

**Devshard v4 changes**

The main intent of v4 is high availability of devshard hosts on host failures and upgrades. It can keep serving new requests if one machine is down or restarting, and on version upgrades multiple machines replace versions one by one. This is the first update in a series of devshard and network-node changes that refactor the monolith toward a high-availability, fault-tolerant, scalable architecture.

v4 is the first version intended for multi-instance HA: N versiond / devshardd replicas behind versiond-router on shared Postgres, with sticky session routing and validation-lease exclusivity. The gateway talks to the chain over gRPC only. Public observability is versionless (/devshard/sessions|stats|metrics); only the escrow owner binds via signed chat. When governance publishes a new binary under the same version name (name unchanged, only sha256 changes), versiond can blue/green swap with drain so in-flight work (including SSE) finishes on the old generation.

v4 also lands bug and security fixes.

**Mainnet v0.2.15 changes**

The mainnet portion of the upgrade removes a substantial amount of outdated code, including legacy transaction-processing paths and related components that are no longer required by the current architecture.
This cleanup simplifies the codebase, reduces unnecessary complexity, and improves the overall stability and maintainability of the system. It also makes future development and upgrades easier by removing obsolete behavior and consolidating transaction processing around the currently supported architecture.


For more details, please review the pull request: [https://github.com/gonka-ai/gonka/pull/1497 ](https://github.com/gonka-ai/gonka/pull/1497 )

**Upgrade Plan**

**Mainnet v0.2.15**

If approved, the binary versions would be updated via the on-chain upgrade proposal. For more information on the upgrade process, refer to [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.15/docs/upgrades.md).

**Devshard v4**

The same proposal also registers devshard v4 in `DevshardEscrowParams.approved_versions`.

The registered entry will contain:

- name: `v4`
- binary: `https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.15/devshardd.zip`
- sha256: `bdc7ee5d08f0090711c60950c7f3ffdd0c7aef5a5badf6f19c2b075b08264ddf`

The release publishes the `devshardd` binary as a Gonka release artifact.

After the proposal is approved, `versiond` can automatically:

1. Download the approved binary.
2. Verify its SHA-256 hash against the value stored on-chain.
3. Start the v4 `devshardd` runtime.
4. Serve the runtime through the corresponding devshard routing configuration.

Devshard v4 will run alongside the existing v3 runtime. Existing v3 traffic can continue operating while brokers and host operators prepare and validate their v4 deployments.

The approval of v4 does not by itself require all traffic to switch immediately. Migration can be performed progressively after the runtime has been started and verified.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. 
Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.12 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 92 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 92 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: July 30, 2026 at 07:08 AM UTC / July 30, 2026 at 12:08 AM PDT
- Proposed upgrade height: 5316315
- Estimated upgrade time:  July 30, 2026 at 03:28 PM UTC / July 30, 2026 at 8:28 AM PDT

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available (the Cosmovisor backup of `application.db` on mainnet is typically tens of GB, so verify in advance). Guidance on safely removing old backups from the `.inference` directory is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- If approved, devshard storage could optionally be backed by a shared Postgres instance after the upgrade (same env vars as payload storage). Local SQLite would remain the default and would prune automatically (last 3 epochs retained).
  
## July 23, 2026

**UPGRADE EXECUTED: v0.2.14 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.14 (proposal id 89) has concluded.

The proposal was APPROVED, and the upgrade was successfully executed on the mainnet at block 5195700.

## July 22, 2026

**Upgrade v0.2.14: Pre-download binaries**

The on-chain governance process for the v0.2.14 upgrade proposal is nearing its conclusion.

- Voting ends: July 23rd, 2026, at 00:02 UTC
- Upgrade height: 5195700
- Estimated upgrade time: July 23rd, 2026, at ~03:45 UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/1267) and participate in the vote.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.
```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.14/bin \
              .inference/cosmovisor/upgrades/v0.2.14/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.14/decentralized-api-amd64.zip" && \
echo "4326a27913a05435e37cd5fa9e3d0cf5271351799f8b01b842e049a733976c87 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.14/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.14/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.14/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.14/inferenced-amd64.zip" && \
echo "ce857ef90deb899c03d78dee01493e544bf8b7ddf8b452e75b3b010b80a8b046 inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.14/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.14/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.14/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.14/bin/inferenced && \
echo "9f41f08d865041c9d1b43e28334528d8d542751af40841f9ddc34d64787e5286 .dapi/cosmovisor/upgrades/v0.2.14/bin/decentralized-api" | sudo sha256sum --check && \
echo "526755f37a0660e9ad9a38f01f99ac87920c7cee12554dc613b274e5e9e3d784 .inference/cosmovisor/upgrades/v0.2.14/bin/inferenced" | sudo sha256sum --check
```

## July 20, 2026

**v0.2.14 Upgrade Proposal Enters Governance**

[The v0.2.14 proposal](https://github.com/gonka-ai/gonka/pull/1267) is now on-chain and open for voting.

The mainnet chain/API work focuses on PoC duplicate-artifact protection, early share detection, classic inference API deprecation (disabling `/v1/chat/completions` billing on mainnet and removing embedded `/v1/devshard` from the API binary), reward recipient routing, and upgrade-time safety fixes.

The devshard part prepares the v3 runtime so brokers can serve inference during the chain upgrade without depending on the deprecated classic API path, improving RAM utilization and enabling safe switching between SQLite and Postgres storage.

For more details, please see the pull request: [https://github.com/gonka-ai/gonka/pull/1267](https://github.com/gonka-ai/gonka/pull/1267)

**Upgrade Plan**

The node binary is upgraded through an on-chain software upgrade proposal. Existing hosts are not required to manually update their `api` or `node` containers as part of the upgrade.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.12 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 89 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 89 -o json --node $NODE_URL/chain-rpc/
```

**Required actions in preparation for the upgrade**

In case the proposal is approved, the following preparation is recommended.

- Now / before the mainnet upgrade — update your API and bridge. To keep the Ethereum bridge stable during the mainnet upgrade, update the `api` binary and the bridge image to 0.2.14-post3 ahead of time, following [the guide](https://gonka.ai/docs/FAQ/#upgrade-v0214-pre-upgrade-api-and-bridge-update). If your `api` binary is already updated, you only need to update the bridge image and restart the bridge container. If you have already completed both steps, you do not need to repeat them. If you have multiple nodes, update them one by one, and perform this step outside of PoC or cPoC.

- Dashboard maintainers — no existing query endpoint was removed or reshaped in this upgrade. If your dashboard reads values from the chain and displays them, it keeps working. There is one semantic change you need to understand (delegation), and three small notes (read the full guide: [https://gonka.ai/docs/dashboard-maintainer-memo-v0.2.14/](https://gonka.ai/docs/dashboard-maintainer-memo-v0.2.14/))
  
**Deadlines**

- Voting ends: July 23, 2026 at 00:02 UTC / July 22, 2026 at 17:02 PDT
- Proposed upgrade height: 5195700 
- Estimated upgrade time: July 23, 2026 at 03:45 AM UTC / July 22, 2026 at 8:45 PM PDT 

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available (the Cosmovisor backup of `application.db` on mainnet is typically tens of GB, so verify in advance). Guidance on safely removing old backups from the `.inference` directory is available in [the documentation.](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- If approved, devshard storage could optionally be backed by a shared Postgres instance after the upgrade (same env vars as payload storage). Local SQLite would remain the default and would prune automatically (last 3 epochs retained).

## July 20, 2026

**[The PR for the devshard-only](https://github.com/gonka-ai/gonka/pull/1482) upgrade is now open for review**

Devshard upgrades update the devshard runtime independently from the main blockchain. They do not require a coordinated full-node upgrade through Cosmovisor, do not affect mainnet behavior, and are not expected to cause downtime for inference serving. If approved through the governance process, the new devshard version will run in parallel with the existing v3 runtime.

**Key changes**

- The main intent of v4 is high availability of devshard hosts on host failures and upgrades. It can keep serving new requests if one machine is down or restarting, and on version upgrades multiple machines replace versions one by one. This is the first update in a series of devshard and network-node changes that refactor the monolith toward a high-availability, fault-tolerant, scalable architecture.
- v4 is the first version intended for multi-instance HA: N versiond / devshardd replicas behind versiond-router on shared Postgres, with sticky session routing and validation-lease exclusivity. The gateway talks to the chain over gRPC only. Public observability is versionless (/devshard/sessions|stats|metrics); only the escrow owner binds via signed chat. When governance publishes a new binary under the same version name (name unchanged, only sha256 changes), versiond can blue/green swap with drain so in-flight work (including SSE) finishes on the old generation.
- v4 also lands bug and security fixes.
  
**Action items**

Please review the PR [https://github.com/gonka-ai/gonka/pull/1482](https://github.com/gonka-ai/gonka/pull/1482) and leave comments on any findings, questions, suggested improvements, edge cases, or potential vulnerabilities.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties in the next upgrade cycle.

This is a call for PR review only. It does not start formal voting. 

## July 16, 2026

**Proposal 88 has passed: Kimi-K2.6 re-registered, devshard v1/v2 removed**

The expedited proposal 88 was approved on-chain.

**Kimi-K2.6 bootstrap (epoch 331)**

`moonshotai/Kimi-K2.6` is back in the governance model list and enters the standard bootstrap flow.

* Declare intent before block **5,105,276** (July 17, ~12:05 UTC):
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
* Switch your MLNode to Kimi in the ~500-block window before epoch 331 PoC starts (block **5,105,776** — July 17, 12:50:53 UTC / 05:50 PDT).
* Delegating hosts: pick non-guardian Kimi hosts and spread weight across independent targets —  see the [Multi-Model PoC guide](https://gonka.ai/docs/host/multi_model_poc/).

**Devshard v1/v2 removed**

`versiond` has stopped the v1 and v2 `devshardd` processes. All gateway traffic must use `/devshard/v3`. If your gateway stopped serving inference after this change, you are still routing through a removed path — follow the v3 migration guide. 

## July 16, 2026

**Expedited governance vote (proposal 88): re-register Kimi-K2.6 and remove devshard v1/v2 runtimes**

This is the second step of the Kimi recovery plan announced on July 15. Proposal 87 removed `moonshotai/Kimi-K2.6` from the active set; proposal 88 re-registers it in the governance model list so it goes through the standard bootstrap starting at epoch 331.

The same proposal removes `approved_versions` v1 and v2 from `devshard_escrow_params`. Once approved, `versiond` stops the v1 and v2 `devshardd` processes and only the v3 runtime (`/devshard/v3`) keeps running. This removes the long-running RAM growth of the older runtime containers — the issue behind the network node OOM in the July 15 incident.

**This makes the v3 switch final.** Gateways still routing through v1/v2 prefixes or the classic `/v1/devshard` path will stop serving inference after the proposal passes.

**Required actions for hosts**

1. Vote on proposal 88 before the deadline — the expedited window is short.
2. Hosts serving Kimi: declare intent for `moonshotai/Kimi-K2.6` right **after the end of voting** and before block **5,105,276** (July 17, ~12:05 UTC), then switch your MLNode back in the ~500-block window before epoch 331 PoC starts (block **5,105,776**, July 17, ~12:50 UTC):
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
3. When delegating for the bootstrap: **do not delegate to guardian nodes**; spread delegations across independent Kimi hosts. See the  [Multi-Model PoC guide](https://gonka.ai/docs/host/multi_model_poc/) for updated delegation guidance.
4. Brokers / devshard creators: if any of your gateway traffic is still on v1/v2 or `/v1/devshard` — switch to `/devshard/v3` before the voting ends.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.13 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 88 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 88 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting Time: 2026-07-16 11:09 ~ 2026-07-16 23:09 (PDT) / 2026-07-16 18:09 ~ 2026-07-17 06:09 UTC (expedited, 0.667 yes-threshold; turnout matters, vote promptly).
- Intent deadline (epoch 330): block **5,105,276** — July 17, ~12:05 UTC (~05:05 PDT).
- Epoch 331 PoC starts: block **5,105,776** — July 17, 12:50 UTC (05:50 PDT).

More on how the bootstrap works: [https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## July 15, 2026

**Expedited governance vote (proposal 87): remove Kimi-K2.6 for a fast re-bootstrap**

`moonshotai/Kimi-K2.6` lost its PoC validation majority in epochs 328–329 (see the incident [details here](https://gonka.ai/docs/network-updates/#july-15-2026)). Removing Kimi from the active set now and re-bootstrapping it is the fastest way to bring it back with minimal downtime — the same recovery path as proposal 78 in June.

The proposal removes `moonshotai/Kimi-K2.6` from PoC params before the next PoC; a re-add follows immediately after, and Kimi goes through the standard bootstrap starting at epoch 331.

**Required actions for hosts**

1. Vote on proposal 87 before the deadline — the expedited window is short.
2. Hosts serving Kimi: keep your Kimi setup staged and be ready to switch your MLNode back at the bootstrap PoC.
3. When delegating for the bootstrap: do not delegate to guardian nodes; spread delegations across independent Kimi hosts.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.13 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 87 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 87 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

* Voting Time: 2026-07-15 17:01 ~ 2026-07-16 05:01 (PDT) / 2026-07-16 00:01 ~ 2026-07-16 12:01 UTC (expedited, 0.667 yes-threshold; turnout matters, vote promptly).
* Bootstrap intent deadline and epoch timings follow in the bootstrap instructions.

## July 15, 2026

**Kimi-K2.6 incident (epochs 328–329): what happened, recovery plan, and a change in delegation guidance**

In epoch 328, `moonshotai/Kimi-K2.6` lost its PoC validation majority. Hosts serving Kimi were knocked out of the group at the start of epoch 329. The rest of the network kept operating normally.

**What happened**

Two guardian-operated servers running Kimi failed at the same time:

* On one server, the MLNode running Kimi died due to a provider-side issue. A large share of Kimi delegations was concentrated on this host, so its failure removed those votes at once.
* The second server lost its network node to an out-of-memory condition.

Kimi's validation votes had been close to the 2/3 threshold the whole time, so this was enough to drop the group below the majority. The guardian tiebreaker did not engage: guardians without per-model voting weight are currently filtered out of the tiebreaker. This is a known issue, fixed in the upcoming v0.2.14 upgrade.

This situation is similar to the epoch 306–307 incident. Exact details of the votes at the start of epoch 329 are still being confirmed; minor corrections to this summary are possible.

**Recovery plan**

The safest way to restore Kimi is to re-add it through a fresh bootstrap (~1.5 epochs):

1. [Today] An expedited proposal removes Kimi before the next PoC and re-adds it immediately after. A separate announcement with the proposal ID, voting commands, and deadlines follows.
2. [Tomorrow] Kimi goes through the standard bootstrap flow again: declare intent, deploy window, PoC store commit. Instructions will be published before the intent deadline.

**Change in delegation guidance — please read**

Earlier guidance (including the June 27, 2026, bootstrap announcement) suggested the guardian node as a delegation target. This recommendation is now withdrawn:

* **Do not delegate to guardian nodes.** Guardians are the fallback mechanism for PoC validation. Concentrating delegations on them ties the main mechanism and the fallback to the same hardware — this incident is exactly that failure mode. A protocol-level restriction is under discussion.
* **Avoid concentrating delegations on any single host.** Until percentage-based multi-host delegation is supported, spread delegations across several independent hosts that run the model. If you operate multiple nodes, delegate to your own node running the model.
* **If you can run Kimi directly — this is the biggest help.** More direct hosts means more validation weight and no single point of failure.

**Fixes already in the pipeline**

* Guardian voting in PoC validation (guardians can always vote) — v0.2.14.
* Self-delegation issue — v0.2.14.
* Nonce duplicates — v0.2.14 (currently handled by the earlier API update).
* RAM growth on network nodes — fixed in devshard v3; requires migration off v1/v2. After full migration, v1/v2 will be removed and `/v1/devshard` closed. Set separate memory limits for the `api` and `versiond` containers.

**Required actions for hosts**

1. Vote on the expedited Kimi proposal once it is on-chain (announcement follows).
2. If you plan to serve Kimi: watch for the bootstrap instructions and be ready to declare intent.
3. If you delegate for Kimi: pick a non-guardian delegate; spread weight across independent hosts where possible.
4. Brokers: migrate devshard traffic to `/devshard/v3` now. This fixes the RAM growth issue and is required before v1/v2 removal.
5. Check RAM on network nodes and set container memory limits (`api`, `versiond`).

## July 11, 2026

**The v0.2.13-devshard-v3 runtime upgrade proposal has passed governance**

The devshard v3 runtime has been approved on-chain and added to `DevshardEscrowParams.approved_versions`.

This proposal covered [the devshard v3 release.](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.14/proposals/governance-artifacts/update-v0.2.13-devshard-v3)

This is a devshard-only runtime upgrade. It operates independently of full-chain software upgrades and does not require a chain binary upgrade.

With the proposal approved, v3 now runs in parallel with the existing devshard runtimes. The new process is served under the `/devshard/v3` prefix, while existing devshard traffic can continue on earlier runtime prefixes until brokers switch traffic to v3.

The release publishes the `devshardd` binary as a Gonka release artifact. `versiond` automatically downloads the binary, verifies the sha256 hash, and starts an additional `devshardd` process inside the existing `versiond` container.

No mainnet restart or manual host steps are expected for this type of devshard-only runtime upgrade.

**Action items**

Whitelisted devshard creators should switch inference traffic to `/devshard/v3` before the mainnet v0.2.14 chain upgrade. This lets them keep serving inference while the chain upgrade runs, without depending on the deprecated classic API path.

**Key Changes**

- Prepared brokers to keep serving inference during the v0.2.14 chain upgrade without depending on the deprecated classic API path.
- Improved RAM utilization.
- Fixed gateway runtime behavior.
- Enabled safe switching between SQLite and Postgres storage.

## July 8, 2026

**The v0.2.13-devshard-v3 runtime upgrade proposal has entered governance**

This proposal covers [the devshard v3 release.](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.14/proposals/governance-artifacts/update-v0.2.13-devshard-v3)

This is a devshard-only upgrade. It operates independently of full chain software upgrades. Once approved, v3 runs in parallel with the existing devshard runtimes.

The v3 runtime prepares brokers to keep serving inference during the v0.2.14 chain upgrade without depending on the deprecated classic API path. It also improves RAM utilization, fixes gateway runtime behavior, and enables safe switching between SQLite and Postgres storage.

**Upgrade Plan**

The devshard runtime is upgraded through an on-chain params proposal, not a full chain software upgrade.

The proposal registers a new entry in `DevshardEscrowParams.approved_versions`:

- `name`: `v3`
- `binary`: `https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.13-devshard-v3.0.0/devshardd.zip`
- `sha256`: `ca1294fc8db3f0907a01f362eb4b13665f66d0fd12cfc6f01468b1e27f0bab63`
  
The release publishes the `devshardd` binary as a Gonka release artifact. If the on-chain proposal is approved, `versiond` automatically downloads the binary, verifies the sha256 hash, and starts an additional `devshardd` process inside the existing `versiond` container.
The new process is served under the `/devshard/v3` prefix. Existing devshard traffic can continue using earlier runtime prefixes until brokers switch traffic to v3. No mainnet restart or manual host steps are expected during this type of upgrade.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.13 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 83 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 83 -o json --node $NODE_URL/chain-rpc/
```
**Deadlines**

Voting ends: July 11th, 2026, at 06:41:34 UTC

## July 8, 2026

**PR Review for Upgrade v0.2.14**

[The pull request](https://github.com/gonka-ai/gonka/pull/PR) for the next on-chain software upgrade, v0.2.14, is open for review.

The mainnet chain/API work focuses on PoC duplicate-artifact protection, early share detection, classic inference API deprecation (disabling `/v1/chat/completions` billing on mainnet and removing embedded `/v1/devshard` from the API binary), reward recipient routing, and upgrade-time safety fixes.

The devshard part prepares the v3 runtime so brokers can serve inference during the chain upgrade without depending on the deprecated classic API path, improving RAM utilization and enabling safe switching between SQLite and Postgres storage.

**Upgrade Plan**

The node binary is upgraded through an on-chain software upgrade proposal. Existing hosts are not required to manually update their `api` or `node` containers as part of the upgrade.
A separate devshard v3 release from this branch will be proposed and rolled out before the mainnet chain upgrade. Brokers who switch inference traffic to `/devshard/v3` ahead of time can keep serving inference while the chain upgrade runs.

**Proposed Process**

1. Active hosts review this proposal on [GitHub.](https://github.com/gonka-ai/gonka/pull/PR)
2. The devshard v3 release is proposed and rolled out before the mainnet chain upgrade.
3. Brokers switch inference traffic to `/devshard/v3`.
4. If the on-chain proposal is approved, this PR will be merged immediately after the upgrade is executed on-chain.
5. Please review the PR code directly and leave comments regarding any findings, questions, suggested improvements, edge cases, or vulnerabilities you identify.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties during the next upgrade cycle.

This is a call for review of the Pull Request only, and it does not initiate formal voting. The governance voting process will begin after the review period concludes.

**Devshard v3 governance vote**

The devshard v3 release is proposed and rolled out ahead of the mainnet chain upgrade so brokers can move inference traffic to `/devshard/v3` before the upgrade runs.  

**Action items for Hosts**

1. Now — review the PR. Read PR #1267 on GitHub and leave comments on any findings, questions, suggested improvements, edge cases, or vulnerabilities.
2. Now / before the mainnet upgrade — update your API and bridge. To keep the Ethereum bridge stable during the mainnet upgrade, update the `api` binary and the bridge image to 0.2.14 ahead of time, following the guide. If your `api` binary is already updated, you only need to update the bridge image and restart the bridge container. If you have already completed both steps, you do not need to repeat them. If you have multiple nodes, update them one by one, and perform this step outside of PoC or cPoC.
3. Vote on devshard v3.
4. Brokers — switch inference traffic to `/devshard/v3`. Once the devshard v3 release is rolled out, move inference traffic to `/devshard/v3` so you can keep serving inference during the chain upgrade.
5. Dashboard maintainers — be ready to adjust how metrics are counted. Detailed instructions will be published later, after the `devshard v3` vote has launched and is successfully approaching its conclusion.

## July 6, 2026

**Security update: PoC-v2 weight validation hardening — update your API container**

Last week, a vulnerability was reported on HackerOne in the PoC-v2 weight path. A participant could inflate its compute weight, which drives block rewards, consensus voting power, and governance voting power.

Based on historical data, this attack had not been observed previously. However, in the current epoch, its use by the host `gonka1w7s4pharl5qs2lupxkuw2c0gzcls8chehwafg3` was detected.

A fix has already been prepared for the upcoming v0.2.14 chain upgrade, which will permanently close this issue. Since the attack is already in use, an API-only hotfix is available ahead of the upgrade — it can be deployed asynchronously and blocks the attack by strengthening PoC-v2 validation so replicated compute can no longer pass the sampling check. 

Please update your API container. 
Make sure to perform this step outside of PoC or cPoC.
To deploy (one machine at a time to reduce risk):
```
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.13-post7/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.13-post7/bin/
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.13-post7/decentralized-api-amd64.zip' && \
echo "55de4023119d103683cdbfa41c204274d3189636e4119ea3a2d8afdfa0a6fa47  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.13-post7/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.13-post7/bin/decentralized-api && \
echo "API Installed and Verified"  && \

docker stop api && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.13-post7 .dapi/cosmovisor/current && \
echo "e97d89cfaca98547b5966a87bd99ec6faab9df9eda1782f584a36d49237c01e6  .dapi/cosmovisor/current/bin/decentralized-api" | sha256sum --check && \
docker start api
```

## June 27, 2026

**Kimi-K2.6 bootstrap: next attempt at epoch 311**

`moonshotai/Kimi-K2.6` runs another bootstrap attempt at epoch 311. Hosts that want to serve Kimi need to declare their intent during epoch 310 and get their node ready before the new epoch starts. A guardian node will also run Kimi, so hosts that prefer not to run it can delegate to it instead.

**Hosts that will run Kimi**

1. Declare PoC intent during epoch 310, before block **4,797,456** (around June 28, ~12:00 UTC):
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
2. If enough hosts declare intent, switch your node to Kimi in the ~500-block window before epoch 311 starts (PoC start around June 28, ~12:47 UTC).

**Hosts that will not run Kimi**

Delegate your weight to a host that runs Kimi (or send a refusal):
```
./inferenced tx inference set-poc-delegation moonshotai/Kimi-K2.6 <DELEGATEE>
```
~~The guardian node `gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5` will run Kimi and can be used as the delegation target.~~

> **Update (July 15, 2026): this recommendation is withdrawn — do not delegate to guardian nodes.** Guardians are the fallback mechanism for PoC validation and must stay independent from delegations. Pick a non-guardian host that runs the model, and avoid hosts that are already major delegation targets. See the [Multi-Model PoC guide](https://gonka.ai/docs/host/multi_model_poc/) for updated delegation guidance.

**Key timings**

* Intent deadline (epoch 310): block **4,797,456** — around June 28, ~12:00 UTC.
* Epoch 311 starts: block **4,797,956** — around June 28, ~12:47 UTC.

More on how the bootstrap works: [https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## June 26, 2026

**Expedited governance vote 79: restore `moonshotai/Kimi-K2.6` and add `GLM-5.2`**

**Key changes**

**1. Get back `Kimi-K2.6`**

`Kimi-K2.6` is added back with `weight_scale_factor=0.9`.This factor is chosen so that on an 8xB300 Kimi gives about the same consensus weight as the primary model MiniMax. It is not meant to favor any hardware — the same weight is already available on MiniMax. There is a  ~1% gain for 8xB300 hosts that run Kimi instead of MiniMax.
This approach makes Kimi a good fit for 8xB200 and 8xB300 servers.

Estimated consensus weight by hardware type: 
[https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing)

The usual bootstrap procedure starts from epoch 309. As the vote concludes ~1 hour before PoC,  submit `MsgDeclarePoCIntent` right after the voting ends.
More about bootstrap: https://gonka.ai/docs/host/kimi-bootstrap/

**2. Add `GLM-5.2`**

`GLM-5.2` is added with `weight_scale_factor=2.47` and `penalty_start_epoch=500` (this effectively turns off the non-participation penalty for this model). The factor is chosen so that on an 8xB300 GLM-5.2 gives about the same consensus weight as MiniMax. It is not meant to favor any hardware. There is a ~2% gain for 8xB300 hosts that run GLM-5.2 instead of MiniMax.
This approach makes it a good fit for 8xB300 servers.

Estimated consensus weight by hardware type: 
[https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing)

The MLNode version and instructions will be posted after the voting ends.

**How the bootstrap works**

Both models enter through the standard bootstrap flow, so hosts can see their viability before committing hardware:

1. **Declare intent.** Hosts that plan to serve Kimi or GLM-5.2 submit `MsgDeclarePoCIntent` for that model before the bootstrap snapshot at `start_poc - deploy_window`.
   
2. **Pre-eligibility snapshot.** At `start_poc - deploy_window`, the chain snapshots intents and delegations, and emits advisory pre-eligibility events (governance approval, weight threshold `W_threshold`, minimum members `V_min`, and >2/3 reachability). This lets operators confirm that a model looks viable before provisioning.
   
3. **Deploy window.** Hosts that declared intent provision their MLNode for the model during the deploy window.
   
4. **PoC start.** Membership is determined by who actually submits a PoC store commit at PoC start - not by who declared intent. A model becomes active only if it meets the eligibility conditions.

**Effect if approved**

From epoch 309 (PoC start ~June 26, 15:25 UTC; effective ~16:00 UTC), subject to each model meeting bootstrap eligibility:

* `moonshotai/Kimi-K2.6` is an active PoC model again.
* `zai-org/GLM-5.2-FP8` is available as an optional PoC model with no non-participation penalty.
* `MiniMaxAI/MiniMax-M2.7` remains the base model.

**Why expedited**

The proposal must conclude before epoch 308 ends so both models can bootstrap into epoch 309. At ~22.8h per epoch, the standard 48h voting period does not fit within a single epoch; the 12h expedited period does. Genesis guardians are expected to support the proposal.

**Required actions for hosts**

1. **To serve Kimi:** Declare intent for `moonshotai/Kimi-K2.6` right **after the end of voting**. Then, switch your MLNode to it for PoC 309. There is a ~500-block safety window before PoC starts, during which it is safe to switch, as there is no cPoC during that window.

2. **To serve GLM-5.2:** Declare intent for `zai-org/GLM-5.2-FP8` and provision your MLNode during the deploy window. Serving it is voluntary - hosts that do not opt in incur no penalty.

3. **To stay on MiniMax:** Keep serving `MiniMaxAI/MiniMax-M2.7` - no action needed.

4. **Vote on proposal 79 before the deadline.** The expedited window is short.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, refer to [the guide](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key. Proposal details and voting are available via `inferenced`. Any active node can be used:

* http://node1.gonka.ai:8000
* http://node2.gonka.ai:8000
* https://node3.gonka.ai

Cast a vote (`yes`, `no`, `abstain`, `no_with_veto`):
```
    export NODE_URL=https://node3.gonka.ai/
    ./inferenced tx gov vote 79 yes \
    --from <cold_key_name> \
    --keyring-backend file \
    --unordered \
    --timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
    --node $NODE_URL/chain-rpc/ \
    --chain-id gonka-mainnet \
    --yes
```
To check voting status:
```
    export NODE_URL=https://node3.gonka.ai/
    ./inferenced query gov votes 79 -o json --node $NODE_URL/chain-rpc/
```
**Deadlines**

* Proposal 79 voting ends: *June 26th, 2026, at 14:18:58 UTC* (expedited).
* Expedited proposals require a 0.667 yes-threshold; turnout matters, so please vote promptly.

## June 25, 2026

**Proposal 78 passed: `MiniMaxAI/MiniMax-M2.7` is now the sole PoC model; Kimi K2.6 and Qwen3-235B removed**

The expedited vote on proposal 78 has passed. The changes are live from epoch 308.

**What is now in effect**

1. The delegation `initial_model_id` is set to `MiniMaxAI/MiniMax-M2.7` — MiniMax is the base model.
2. `MiniMaxAI/MiniMax-M2.7` is the only model in PoC params.
3. `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and `moonshotai/Kimi-K2.6` are removed from PoC params.
4. `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and `moonshotai/Kimi-K2.6` are deleted from governance models.

As of epoch 308, `MiniMaxAI/MiniMax-M2.7` is the only active PoC model. Qwen3-235B and Kimi K2.6 are no longer active.

**Required actions for hosts**

* Make sure your MLNode is serving `MiniMaxAI/MiniMax-M2.7`. Any host still on Qwen or Kimi will not receive cPoC for this epoch until it switches.
* Hosts that intend to serve Kimi again should keep their Kimi setup staged and be ready to switch the MLNode back at PoC 309 — a vote to restore Kimi follows during epoch 308.

**Coming next**

A single expedited vote during epoch 308 will bundle two changes, both taking effect at epoch 309 (PoC start ~June 26, 15:25 UTC):

* **Restore Kimi K2.6** — re-add Kimi and restart its bootstrap.
* **Add GLM-5.2** — add GLM-5.2 **without a non-participation penalty**, so hosts can opt in and demand for the model can be measured in advance, with no penalty for hosts that choose not to serve it.

## June 25, 2026

**Expedited governance vote (proposal 78): MiniMax-M2.7 becomes the sole PoC model; Kimi K2.6 removed for a fast re-bootstrap; Qwen3-235B retired**

`moonshotai/Kimi-K2.6` currently does not have sufficient votes for PoC validation. As a result, the participants serving Kimi were knocked out of the group, and Kimi cannot enter the next epoch. Removing Kimi from the active set now and re-bootstrapping it is the fastest way to bring it back with minimal downtime.

An expedited proposal is now on-chain so these changes can take effect before the next epoch starts.
On-chain, the proposal does the following in a single vote:
1. Sets the delegation `initial_model_id` to `MiniMaxAI/MiniMax-M2.7`, making MiniMax the base model.
2. Keeps only `MiniMaxAI/MiniMax-M2.7` in PoC params.
3. Removes `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and `moonshotai/Kimi-K2.6` from PoC params.
4. Deletes `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and `moonshotai/Kimi-K2.6` from governance models.

**What each change is for**

* **Kimi K2.6 — removed to restore it quickly.** Because Kimi does not have sufficient votes for PoC validation, taking it out and re-bootstrapping it is the fastest path back with minimal downtime. A vote to restore Kimi follows in the next epoch.
* **Qwen3-235B — retired (separate, unrelated change).** Retiring the older Qwen3-235B is an independent, previously-requested lineup change. It is not related to the Kimi situation and is included here only because it is also a PoC lineup change.
* **MiniMax-M2.7 — promoted to the base model.**

The changes are bundled into one expedited vote because the reset must conclude before epoch 307 ends. At ~22.9h per epoch, the standard 48h voting period does not fit inside one epoch; the 12h expedited period does. Genesis guardians are expected to support the proposal.

**Effect if approved**

Starting at epoch 308 (~June 25, 17:25 UTC), `MiniMaxAI/MiniMax-M2.7` is the only active PoC model. Qwen3-235B and Kimi K2.6 are no longer active. Restoring Kimi is handled in a follow-up vote in the next epoch.

**Required actions for hosts**

1. **Switch your MLNode to `MiniMaxAI/MiniMax-M2.7` before PoC 308 starts.** Every host — including hosts currently on Qwen or Kimi — must switch their MLNode to MiniMax. There is a ~500-block window before PoC starts in which it is safe to switch, as there is no cPoC. Pre-download the FP8 weights now if they are not already staged, to avoid Hugging Face rate limits at the epoch boundary.
2. **Vote on proposal 78 before the deadline.** The expedited window is short.
3. Hosts that plan to serve Kimi again should still switch their MLNode to MiniMax now, but be ready to switch it back at PoC 309 — a vote to restore Kimi follows in epoch 308.


**Coming next**

* **Restore Kimi K2.6** — a follow-up vote in epoch 308 to re-add Kimi and restart its bootstrap.
* **GLM-5.2** — a follow-up proposal will add GLM-5.2 **without a non-participation penalty**, so hosts can opt in and demand for the model can be tested in advance, with no penalty for hosts that choose not to serve it.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, refer to the [guide](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key. Proposal details and voting are available via `inferenced`. Any active node can be used:

* http://node1.gonka.ai:8000
* http://node2.gonka.ai:8000
* https://node3.gonka.ai

Cast a vote (`yes`, `no`, `abstain`, `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 78 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 78 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

* Proposal 78 voting ends: **June 25, 2026, 15:39:53 UTC** (expedited).
* Epoch 308 forms shortly after: PoC start ~16:50 UTC, effective ~17:25 UTC.
* Expedited proposals require a 0.667 yes-threshold; turnout matters, vote promptly.

## June 22, 2026

**The v0.2.13-devshard-v2 runtime upgrade proposal has passed governance**

The devshard v2 runtime has been approved on-chain and added to `DevshardEscrowParams.approved_versions`.

This proposal covered the devshard v2 release: [https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0)

This was the first devshard-only runtime upgrade. It operates independently of full-chain software upgrades and does not require a chain binary upgrade.

With the proposal approved, v2 can now run in parallel with the existing v1 devshard runtime. The new process is served under the `/devshard/v2` prefix, while existing v1 traffic continues on `/devshard/v1` and `/v1/devshard`.

The release publishes the `devshardd` binary as a Gonka release artifact. `versiond` automatically downloads the binary, verifies the sha256 hash, and starts an additional `devshardd` process inside the existing `versiond` container.

No node container restart or manual host steps are expected for this type of devshard-only runtime upgrade.

**Key Changes**

- Removed the seed reveal round, sealed completed inference stats, and pruned payloads so long-running sessions do not keep all served inferences in RAM or state.
- Added internal devshard traces and metrics through OpenTelemetry and Prometheus.
- Added join-stack observability with Grafana, Jaeger, Prometheus, Loki, Promtail, and cAdvisor.
- Moved per-inference validation counters outside the state root into SQLite/Postgres and exposed per-slot totals through devshard stats endpoints after inference pruning.
- Pruned old epoch storage on epoch changes, moved SQLite/Postgres schema setup out of hot paths, and enforced selection of exactly one storage backend per process.

## June 15, 2026

**The v0.2.13-devshard-v2 runtime upgrade proposal has entered governance.**

This proposal covers the devshard v2 release: [https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0) 
This is the first devshard-only upgrade. It operates independently of full-chain software upgrades. If approved, v2 will run in parallel with the existing v1 devshard runtime.
See [the upgrade design doc](https://github.com/gonka-ai/gonka/blob/devshard-0.2.13-v2/devshard/docs/upgrade.md) and [the versioned package](https://github.com/gonka-ai/gonka/tree/devshard-0.2.13-v2/versioned) for details.

**Key Changes**

1. Remove the seed reveal round, seal completed inference stats, and prune payloads so long-running sessions do not keep all served inferences in RAM or state

2. Add internal devshard traces and metrics through OpenTelemetry and Prometheus

3. Add join-stack observability with Grafana, Jaeger, Prometheus, Loki, Promtail, and cAdvisor

4. Store per-inference validation counters outside the state root in SQLite/Postgres and expose per-slot totals through devshard stats endpoints after inference pruning

5. Prune old epoch storage on epoch changes, move SQLite/Postgres schema setup out of hot paths, and select exactly one storage backend per process

**Upgrade Plan**

The devshard runtime is upgraded through an on-chain params proposal, not a full chain software upgrade.

The proposal registers a new entry in `DevshardEscrowParams.approved_versions`.

The release publishes the `devshardd` binary as a Gonka release artifact. If the on-chain proposal is approved, `versiond` automatically downloads the binary, verifies the sha256 hash, and starts an additional `devshardd` process inside the existing `versiond` container.

The new process is served under the `/devshard/v2` prefix. Existing v1 devshard traffic continues on `/devshard/v1` and `/v1/devshard`. No node container restart or manual host steps are expected during this type of upgrade.

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.
Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.13 or later.
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 76 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 76 -o json --node $NODE_URL/chain-rpc/
```
**Deadlines**

Voting ends:  June 17th, 2026, at 23:39:02 UTC

## June 6, 2026

**[The PR for the devshard-only upgrade](https://github.com/gonka-ai/gonka/pull/1289) is now open for review.**

This is the first devshard-only upgrade, so the process is different from a standard chain upgrade. Devshard upgrades update the devshard runtime independently from the main blockchain. They do not require a coordinated full-node upgrade through Cosmovisor, do not affect mainnet behavior, and are not expected to cause downtime for inference serving.

If approved through the governance process, the new devshard version will run in parallel with the existing v1 runtime.

Please review the PR directly and leave comments on any findings, questions, suggested improvements, edge cases, or potential vulnerabilities.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties in the next upgrade cycle.

This is a call for PR review only. It does not start formal voting. The governance voting process will begin after the review period concludes.

## May 28, 2026

**MiniMax-M2.7 is now active on Gonka network**

The bootstrap stage announced in v0.2.13 is complete. As of chain epoch 278, MiniMaxAI/MiniMax-M2.7 joins Qwen3-235B and Kimi K2.6 as an active model group, and PoC weight earned in the MiniMax group is now being converted into consensus weight at the calibrated coefficient 0.3024.

Per-model participation enforcement for MiniMax is now in effect. Hosts that have already chosen DIRECT, DELEGATE or REFUSE for MiniMax do not need to do anything else — the same setup keeps working. Hosts that have not yet made a choice are encouraged to do so now to avoid the per-epoch penalty ([https://gonka.ai/docs/host/quickstart/#optional-poc-delegation-and-refusal](https://gonka.ai/docs/host/quickstart/#optional-poc-delegation-and-refusal)).

## May 26, 2026

**UPGRADE EXECUTED: v0.2.13 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.13 (proposal id 54) has concluded. 
The proposal was APPROVED, and the upgrade was successfully executed on the mainnet at block `4267300`.

## May 25, 2026 

**Upgrade v0.2.13: pre-download binaries and MiniMax-M2.7 weights**

The v0.2.13 upgrade proposal (proposal id [54](https://github.com/gonka-ai/gonka/pull/1143)) has passed on-chain governance and the upgrade is now scheduled.

- Upgrade height: 4267300
- Estimated upgrade time: May 26, 2026, 14:42 UTC (07:42 PDT)

Pre-downloading binaries and weights in advance helps avoid relying on GitHub / Hugging Face availability during the upgrade window.
```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.13/bin \
              .inference/cosmovisor/upgrades/v0.2.13/bin && \
# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.13/decentralized-api-amd64.zip" && \
echo "cf31fa4d715e721d1e17b7e2b46d628a0b66b6ef603d352d587abe1d57c40925 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.13/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.13/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \
# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.13/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.13/inferenced-amd64.zip" && \
echo "ea7dea6c4e8d96ed61005bed196768cc9f44e5fb17f0714cb64d1d00a485be0c inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.13/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.13/bin/inferenced && \
echo "Inference Installed and Verified" && \
# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.13/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.13/bin/inferenced && \
echo "f93d579ef9c46ade9f28c73c339df2f7ae73607115b7efeb849316984924f68d .dapi/cosmovisor/upgrades/v0.2.13/bin/decentralized-api" | sudo sha256sum --check && \
echo "e52b86c4f64a47f0ea9bdb3327feb321b8a4208a76b35d52a7e9ddd1b9d6eed5 .inference/cosmovisor/upgrades/v0.2.13/bin/inferenced" | sudo sha256sum --check
```


## May 22, 2026

**v0.2.13 voting concluded — preparing for upgrade at height 4267300** 

The on-chain governance vote for [Upgrade Proposal v0.2.13](https://github.com/gonka-ai/gonka/pull/1143) (proposal id `54`) has concluded. The proposal has been **APPROVED**.

The upgrade will execute automatically on mainnet at **block height 4267300** (≈ **Tue May 26, 14:42 UTC** / **07:42 PDT**).

**Reminders**

1. Make sure your bridge container is up to date and synced. The Ethereum mainnet bridge contract (`0x972a7a92d92796a98801a8818bcf91f1648f2f68`), USDC/USDT token metadata, and CW20 `wrapped_token` code id `105` are registered through the upgrade handler itself, so the bridge becomes active on mainnet at the upgrade height. Verification instructions: [https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026).
2. If you plan to serve `MiniMaxAI/MiniMax-M2.7`, pre-download the ~230 GB of FP8 weights now. Hugging Face rate limits and bandwidth saturation during the bootstrap window might lead to missing the first eligibility check.
3. Right after the upgrade lands, every host will need to declare a participation mode for **each** governance-approved model — `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, `moonshotai/Kimi-K2.6`, and `MiniMaxAI/MiniMax-M2.7`. Hosts who only run one or two of those models still need DELEGATE or REFUSE for the others. The MiniMax deadline is **chain epoch `278`**. Hosts who do nothing take a 15% per-epoch penalty against their full weight from epoch 278 onward.
4. Plan to be online during the upgrade window so any follow-up steps or mitigation instructions can be applied promptly. Make sure `.inference/data` has sufficient free space for the cosmovisor state backup; if `application.db` is large, consider applying [the cleanup techniques](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) from the cosmovisor backup guide before the upgrade.
5. The v0.2.13 calibration adjusts the Kimi K2.6 `WeightScaleFactor` from `1.26` to `0.78` to reflect the post-vLLM-0.20.1 throughput baseline of the Qwen-on-B200 reference. The adjustment applies **only to the Kimi-derived part of your consensus weight**; your Qwen-derived weight and Kimi internal PoC distribution are unchanged. On B200/B300 Kimi remains the highest-paying option; on H100/H200, MiniMax-M2.7 becomes a comparable-to-Qwen, higher-than-Kimi option.

- Proposal: [https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)
- Migration logic: [`upgrades.go`](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/inference-chain/app/upgrades/v0_2_13/upgrades.go)

## May 20, 2026

**v0.2.13 Upgrade Proposal Enters Governance**

[The v0.2.13 proposal](https://github.com/gonka-ai/gonka/pull/1143) is back on-chain and open for voting. This is a renewed vote on the proposal that was published earlier but did not pass, now resubmitted with several updates.

- Includes: Recalibrated weights for Kimi (`0.78`), new model `MiniMaxAI/MiniMax-M2.7`, validation thresholds update, devshard storage rework, plus several PoC/reward fixes.
- Activates the Ethereum bridge on mainnet (see dedicated section below).
- The proposal extends the post-upgrade grace window to 3000 blocks so hosts are not penalized while the new snapshot logic stabilizes.
- Governance: reduces genesis-guardian voting power to ~25% and sets the chain-wide quorum to 0.25. If guardians abstain, non-guardians need roughly ⅓ turnout among the remaining 75% to satisfy quorum (see inference-chain section).
- Required preparation: bridge container check, MiniMax decision, dashboard update, cast vote.
- Nothing on chain changes until and unless the proposal is approved.

The PR: [https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

**Key changes**

**Models**

- Adds `MiniMaxAI/MiniMax-M2.7` as a governance-approved model and PoC model.
- Updates inference validation thresholds:
    - Qwen 235B: `0.940`
    - Kimi K2.6: `0.900`
    - MiniMax-M2.7: `0.922`
- Recalibrates `WeightScaleFactor` values against the Qwen-on-B200 reference after the vLLM 0.20.1 release:
    - Qwen 235B: `0.359` (unchanged)
    - Kimi K2.6: `0.78` (down from 1.26, roughly a 38% reduction in per-epoch consensus weight from Kimi at the same PoC weight)
    - MiniMax-M2.7: `0.3024`

Reference data: [https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0)

**inference-chain**

- Raises the devshard nonce limit from `20_000` to `1_000_000`.
- Raises the max devshards per epoch from `100` to `500_000`.
- Fixes confirmation PoC reward accounting during new-model bootstrap.
- Disables confirmation PoC for the rest of the upgrade epoch so the new snapshot logic starts cleanly from the next epoch.
- Resets `ConsecutiveInvalidInferences` when a participant becomes active again.
- Backfills missing `MsgRespondDealerComplaints` authz grants for DAPIs that joined before v0.2.12.
- Fixes a wiring issue that could cause intermittent permission errors in bridge and liquidity-pool contract calls.
- Reduces genesis guardian adjusted voting power to about 25% and sets the chain-wide governance quorum to `0.25`. With guardians not voting, this gives an effective 1/3 quorum among the remaining 75% of voting power (`0.25 / 0.75 = 0.334`).
- Add 4 early hosts & brokers to `allowed_creator_addresses`.

**Ethereum bridge mainnet activation**

- Activates Ethereum mainnet bridge setup through the upgrade handler.
- Registers the Ethereum bridge contract address `0x972a7a92d92796a98801a8818bcf91f1648f2f68`, USDC and USDT token metadata, bridge trading approvals, and CW20 `wrapped_token` code ID `105`.
- Once activated, the bridge enables cross-chain transfers between Gonka mainnet and Ethereum (including wrapping GNK on Ethereum and bridging USDC/USDT). Wrap/unwrap scripts and operator workflows will be documented separately.

**decentralized-api & devshard**

- Enables `NodeManagerGrpcPort` by default on port `9400`.
- Adds Postgres support for devshard state.
- Adds pruning for SQLite and Postgres devshard databases.
- Adds state snapshots for faster devshard startup and recovery.
- Fixes OpenAI-compatible API response parsing.
- Fixes long startup behavior and devshard invalidation flow edge cases.

**Upgrade plan**

If approved, the binary versions would be updated via the on-chain upgrade proposal. For more information on the upgrade process, refer to [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/docs/upgrades.md)

**Required actions in preparation for the upgrade**

In case the proposal is approved, the following preparation is recommended.

**`MiniMaxAI/MiniMax-M2.7` participation choice by epoch 278 (penalty starts then)**

For each governance-approved model, multi-model PoC requires every host to explicitly choose participation (DIRECT / DELEGATE / REFUSE). Doing nothing after the model's `PenaltyStartEpoch` would result in a penalty. At this stage, you should decide your preferred option in advance so you are ready to act quickly if the proposal passes and the upgrade is successfully applied on mainnet.   

**Bridge container update / verification**

All hosts are asked to verify that their bridge container is deployed, running the latest version, and synced correctly. Some hosts may already have the bridge container deployed. In that case, please first check that you are running the current version before taking any further action.
Please follow the instructions: [https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026)

**Dashboard / explorer update (before or after upgrade)**

Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory. If you do not have the `gonka` repository cloned locally, follow the join-network guide first. This dashboard update is just a container pull and is safe to run before or after the vote concludes, regardless of the outcome.
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.
Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`): The `--unordered` and `--timeout-duration` flags require `inferenced` from v0.2.12 or later.

```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 54 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 54 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: May 22, 2026, 22:12:25 UTC
- Proposed upgrade height: 4267300
- Estimated upgrade time: May 26, 2026, 14:42:02 UTC
- Timeline for operators: voting ends May 22, 22:12 UTC → upgrade height ~May 26 14:42 UTC → rest of the upgrade epoch runs with confirmation PoC skipped (≤ 10000-block grace window) → MiniMax bootstrap snapshot at start_poc − 500 blocks (~43 min before) → first MiniMax PoC stage at the next epoch boundary after the upgrade → MiniMax penalty enforcement at chain epoch 278.

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available (the Cosmovisor backup of `application.db` on mainnet is typically tens of GB, so verify in advance). Guidance on safely removing old backups from the `.inference` directory is available in [the documentation.](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- The proposal would intentionally skip Confirmation PoC from the upgrade height through the end of the upgrade epoch (10000-block grace window). If approved, this skip is expected and not a malfunction; the new snapshot logic would start from the next epoch.
- If approved, devshard storage could optionally be backed by a shared Postgres instance after the upgrade (same env vars as payload storage). Local SQLite would remain the default and would prune automatically (last 3 epochs retained).
- If the proposal fails (quorum not met, or `no_with_veto` exceeds ⅓), nothing on chain changes and the upgrade simply does not occur. Operators may see a `PROPOSAL_FAILED` status; this is expected and does not require action.

## May 18, 2026

The proxy container might limit the amount of parallel connections to devshards globally instead of per client

The PR with fix: [https://github.com/gonka-ai/gonka/pull/1183](https://github.com/gonka-ai/gonka/pull/1183)

To apply the fix, please:

1. Set container version in docker-compose.yml
```
...
  proxy:
    container_name: proxy
    image: ghcr.io/product-science/proxy:0.2.12-post5
...
```

2. Restart container:
```
source config.env && docker compose up -d proxy --force-recreate --no-deps
```

It's safer to update the container outside the PoC/Confirmation PoC phase. To check if there is a Confirmation PoC:
```
curl "https://node3.gonka.ai/v1/epochs/latest" | jq '.is_confirmation_poc_active'
```

## May 17, 2026

**Epoch #267: PoC Validation Recovered**

PoC validation completed successfully in epoch #267, and affected hosts were able to return to the active set.

The issue in epoch #266 was caused by an attack that affected hosts running the Kimi model. The network continued operating, but the attack, combined with several related conditions, prevented many participants from entering epoch #266.

Inference may be temporarily unavailable while additional protections are applied. Access is expected to return gradually, starting through several community proxy and broker endpoints.

**What happened**

In epoch #266, the network experienced a significant drop in active weight.

The issue has been traced to inference requests with non-standard semantics. This attack vector affected hosts running the Kimi model and disrupted PoC participation for many of them.

In epoch #267, hosts were able to return, and PoC validation completed successfully.

**Inference availability**

Requests using the affected non-standard semantics should no longer be accepted by the network.

While the relevant protections are being applied, inference may be temporarily unavailable. Access is expected to resume gradually, first through several community proxy and broker endpoints.

**Kimi weight in epoch #267**

Kimi’s active weight is lower in epoch #267 because of an existing protocol rule: the total weight of one model cannot exceed 75% of the total weight of all models in the previous epoch.

Since total active weight was significantly lower in epoch #266, this rule also limits Kimi’s weight in epoch #267.

It may take several days for the weight to stabilize as normal PoC participation continues across future epochs.

**Required actions for hosts**

1. Keep your API nodes online and accessible where possible. This helps preserve visibility into host participation and supports any follow-up review.
2. Monitor PoC participation in the next epochs. Check that your node enters PoC as expected and that active weight is reflected correctly.
3. Use only supported inference request formats. Do not send or route inference traffic with non-standard request semantics.
4. Expect temporary inference disruption. Access may not be available everywhere immediately and is expected to return gradually through community proxy and broker endpoints.
5. Share relevant logs or observations in the community channels or this thread. This is especially important if your host was affected in epoch #266 or behaves unexpectedly in the following epochs.

## May 16, 2026

**Epoch #266: PoC weight drop investigation**

During the current epoch (#266), the network saw a significant drop in active weight.
It appears that PoC voting did not collect the required votes for this epoch. The exact cause has not yet been confirmed, and the community is actively investigating the situation.

**For affected participants**

If your node did not make it into this epoch, please keep your API nodes online and accessible where possible.
This may help the Restitution Committee collect evidence of PoC participation and account for affected contributions more accurately.

**Investigation in progress**

Community members are currently reviewing what happened during epoch #266. Updates will be shared once there is more clarity on the root cause.
If you have relevant observations, logs, hypotheses, or other technical context that could help the investigation, please share them here. 

## May 15, 2026

**v0.2.13 Upgrade Proposal Enters Governance**

[v0.2.13 proposal](https://github.com/gonka-ai/gonka/pull/1143) is now on chain and open for voting.

- Includes: Recalibrated weights for Kimi (`0.78`), new model `MiniMaxAI/MiniMax-M2.7`, validation thresholds update, devshard storage rework, plus several PoC/reward fixes, Ethereum bridge mainnet activation.
- Proposal increases grace window after the upgrade to not punish hosts 3000 blocks after upgrade happens.
- Required preparation: bridge container check, MiniMax decision, dashboard update, cast vote.
- Nothing on chain changes until and unless the proposal is approved.

The PR: [https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

**Key changes**

**Models**

- Adds `MiniMaxAI/MiniMax-M2.7` as a governance-approved model and PoC model.
- Recalibrates `WeightScaleFactor` values against the Qwen-on-B200 reference after the vLLM 0.20.1 release:
    - Qwen 235B: `0.359`
    - Kimi K2.6: `0.78`
    - MiniMax-M2.7: `0.3024`
    - Reference data: [https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0)
- Updates inference validation thresholds

**inference-chain**
  
- Raises the devshard nonce limit from `20_000` to `1_000_000`.
- Raises the max devshards per epoch from `100` to `500_000`.
- Fixes confirmation PoC reward accounting during new-model bootstrap.
- Disables confirmation PoC for the rest of the upgrade epoch so the new snapshot logic starts cleanly from the next epoch.
- Resets `ConsecutiveInvalidInferences` when a participant becomes active again.
- Backfills missing `MsgRespondDealerComplaints` authz grants for DAPIs that joined before v0.2.12.
- Fixes Wasm keeper access for bridge and liquidity-pool contract permission checks.
- Reduces genesis guardian adjusted voting power to about 25% and sets the chain-wide governance quorum to `0.25`. With guardians not voting, this gives an effective 1/3 quorum among the remaining 75% of voting power (`0.25 / 0.75 = 0.334`).

**Ethereum bridge mainnet activation**

- Activates Ethereum mainnet bridge setup through the upgrade handler.
- Registers the Ethereum bridge contract address `0x972a7a92d92796a98801a8818bcf91f1648f2f68`, USDC and USDT token metadata, bridge trading approvals, and CW20 `wrapped_token` code ID `105`.
  
**decentralized-api & devshard**

- Enables `NodeManagerGrpcPort` by default on port `9400`.
- Adds Postgres support for devshard state.
- Adds pruning for SQLite and Postgres devshard databases.
- Adds state snapshots for faster devshard startup and recovery.
- Fixes OpenAI-compatible API response parsing.
- Fixes long startup behavior and devshard invalidation flow edge cases.

**Upgrade plan**

If approved, the binary versions would be updated via the on-chain upgrade proposal. For more information on the upgrade process, refer to [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/docs/upgrades.md)

**Required actions in preparation for the upgrade**

In case the proposal is approved, the following preparation is recommended.

**`MiniMaxAI/MiniMax-M2.7` participation choice by epoch 278**

For each governance-approved model, multi-model PoC requires every host to explicitly choose participation (DIRECT / DELEGATE / REFUSE). Doing nothing after the model's `PenaltyStartEpoch` would result in a penalty. At this stage, you should decide your preferred option in advance so you are ready to act quickly if the proposal passes and the upgrade is successfully applied on mainnet.   

**Bridge container update / verification**

All hosts are asked to verify that their bridge container is deployed, running the latest version, and synced correctly. Some hosts may already have the bridge container deployed. In that case, please first check that you are running the current version before taking any further action.
Please follow the instructions: [https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026)

**Dashboard / explorer update (before or after upgrade)**

Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory:
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key.

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

Cast your vote (`yes`, `no`, `abstain`, `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 52 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 52 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: May 17, 2026, 07:58:37 UTC
- Proposed upgrade height: 4133422
- Estimated upgrade time: May 18, 2026, 13:03:17 UTC

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available. Guidance on safely removing old backups from the `.inference` directory is available in [the documentation.](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- The proposal would intentionally skip Confirmation PoC from the upgrade height through the end of the upgrade epoch (3000-block grace window). If approved, this skip is expected and not a malfunction; the new snapshot logic would start from the next epoch.
- If approved, devshard storage could optionally be backed by a shared Postgres instance after the upgrade (same env vars as payload storage). Local SQLite would remain the default and would prune automatically (last 3 epochs retained).

## May 7, 2026

**Bridge container update/verification required**

As part of preparations for the upcoming v0.2.13 upgrade, which may include Ethereum-side contract activation, all hosts are asked to verify that their bridge container is deployed, running the latest version, and synced correctly.

Some hosts may already have the bridge container deployed. In that case, please first check that you are running the current version before taking any further action.

Latest bridge image:
```
ghcr.io/product-science/bridge:0.2.5-post5@sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371
```
Check whether your bridge is already running the correct version:
```
docker inspect --format='{{.Image}}' bridge \
    | xargs docker inspect --format='{{range .RepoDigests}}{{.}}{{end}}' \
    | grep -q 'sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371' \
    && echo "BRIDGE v0.2.5-post5 is running" || echo "WARNING: OLD BRIDGE"
```
If the command returns:
```
BRIDGE v0.2.5-post5 is running
```
your bridge container is running the expected image.

Please also verify that the bridge is synced:
```
docker logs bridge --tail 10000 | grep "Skeleton sync bounds" | tail -1
```
The output should point to a recent finalized Ethereum block and should not be significantly behind.

If the command returns a warning, please deploy or update the bridge container from the `gonka/deploy/join` directory:
```
git checkout release/v0.2.5-post5
docker compose down bridge && sudo rm -rf .inference-eth
source config.env && docker compose pull bridge
source config.env && docker compose up bridge -d --force-recreate --no-deps
```
After deployment, verify the version again:
```
docker inspect --format='{{.Image}}' bridge \
    | xargs docker inspect --format='{{range .RepoDigests}}{{.}}{{end}}' \
    | grep -q 'sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371' \
    && echo "BRIDGE v0.2.5-post5 is running" || echo "WARNING: OLD BRIDGE"
```
If the bridge fails to synchronize, the Ethereum checkpoint sync endpoint may be unavailable. In that case, update `BEACON_STATE_URL` and restart the bridge:
```
sudo sed -i 's|- BEACON_STATE_URL=.*|- BEACON_STATE_URL=https://beaconstate.info/|' docker-compose.yml

source config.env && docker compose up bridge -d --force-recreate --no-deps
```
After updating or restarting the bridge, please also verify that it is synced, as described above.

## May 6, 2026

**PR Review for Upgrade v0.2.13**

[The pull request](https://github.com/gonka-ai/gonka/pull/1143) for the next on-chain software upgrade, v0.2.13, is open for review. 

Please review the PR code directly and leave comments regarding any findings, questions, suggested improvements, edge cases, or vulnerabilities you identify.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties during the next upgrade cycle.

This is a call for review of the Pull Request only, and it does not initiate formal voting. The governance voting process will begin after the review period concludes, most likely tomorrow.

**Key changes**

**inference-chain**

- Confirmation PoC used different model sets for measured weight, preserved weight, and reward rescaling. During new-model bootstrap, this could slash honest miners that served both an eligible model and a not-yet-eligible model. The fix stores one epoch snapshot of confirmable models and weight-scale factors, then uses that snapshot for all confirmation and reward-weight calculations.
- `ConsecutiveInvalidInferences` was not reset when a participant became ACTIVE again. One new bad inference could immediately invalidate them again. The counter is now reset on reactivation and upcoming promotion.
- DAPIs that joined before v0.2.12 did not have `MsgRespondDealerComplaints` in their cold-to-warm authz grants. The upgrade backfills that permission so they can respond to dealer complaints.
- Devshard settlement used a hardcoded `20_000` nonce limit. The limit is now `DevshardEscrowParams.MaxNonce`, and the v0.2.13 upgrade sets it to `1_000_000`. The upgrade also raises `MaxEscrowsPerEpoch` to `500_000`.
- The upgrade installs a grace-epoch entry for the current epoch with an extended `UpgradeProtectionWindow` (3000 blocks). Confirmation PoC triggers are skipped from the upgrade height through the end of the upgrade epoch, so the new snapshot logic only starts running from the next epoch. Reuses the v0.2.10 grace-epoch primitive.
- Wasm keeper access is resolved after app wiring, so contract permission checks work for bridge and liquidity-pool operations.

**decentralized-api**

- Some OpenAI-compatible upstreams return numeric `stop_reason` values. `Choice.StopReason` now accepts any JSON type, so those responses no longer fail unmarshalling.
- Internal devshard storage migration no longer blocks dapi startup. Devshard routes stay unavailable until migration and recovery finish.

**devshard**
  
- Devshard storage could grow forever because old escrow data stayed in one SQLite store. Storage is now epoch-scoped and prunes old epochs in the background, keeping the latest 3 epochs.
- Devshard needed a shared storage option for larger deployments. It can now use Postgres as the primary store, with SQLite kept as the local fallback.
- Postgres data is partitioned by `epoch_id` for sessions, diffs, and signatures, so pruning can drop old epoch data cleanly.
- State snapshots reduce recovery work for long-running sessions.
- Payload lookup is pinned to the escrow epoch with fallback for epoch-boundary and legacy epoch-0 requests.
- Current-epoch shard stats expose nonce, version, group, and per-host counters.

**bridge**

- Bridge tooling handles Sepolia flags and converts Gonka BLS keys/signatures to the EIP-2537 format expected by the Ethereum contract.
- Adds scripts for GNK and wrapped-token bridge operations.

Reviewers can find the full upgrade proposal, migration details, testing summary, and proposed process here: 

- [https://github.com/gonka-ai/gonka/blob/347d947596aba754e453e58d5f82ae6054233a9a/proposals/governance-artifacts/update-v0.2.13/README.md ](https://github.com/gonka-ai/gonka/blob/347d947596aba754e453e58d5f82ae6054233a9a/proposals/governance-artifacts/update-v0.2.13/README.md )

- [https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

## May 6, 2026

There was a potential issue in api container versions v0.2.11, v0.2.12, and v0.2.12-api-post2. After a container restart, servers on ports 9100, 9200, and 9400 could start with a long delay. This delayed api activation, and some miners skipped Confirmation PoC because of it

The fix removes that blocker by loading devshards in parallel and restoring existing devshard sessions from snapshots.

[https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

Please update the binary for the api container. There is a 500 block window without CPoC (`confirmation_poc_safety_window`) before each PoC starts, so this might be the safest version to deploy.

Before updating, make sure no CPoC or PoC is running.

To deploy (one machine at a time to reduce risk):
```
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.12-api-post3/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.12-api-post3/bin/
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.12-api-post3/decentralized-api-amd64.zip' && \
echo "3f2bc481b8320c53f0abe428dc262eaac5a86e8f38b8d796c409bd7116ba5017  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.12-api-post3/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.12-api-post3/bin/decentralized-api && \
echo "API Installed and Verified"

docker stop api && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.12-api-post3 .dapi/cosmovisor/current && \
echo "da495bc4c414ac9a0d416f85c30dd8dfbbcc76883fd71f6c1e969d37fa184b20 .dapi/cosmovisor/current/bin/decentralized-api" && \
docker start api
```
After the deploy, double-check that the servers on ports 9100 and 9200 are running:
```
curl http://localhost:9200/admin/v1/nodes # may not be bound to localhost
```

```
curl http://localhost:9100/versions # may not be bound to localhost
```

## May 6, 2026

A minor bug was found in parsing certain responses of Kimi-K2.6 during the last epoch.

Fix: [https://github.com/gonka-ai/gonka/pull/1143/changes#diff-4c44fd18f746bca1c63d9bcbb9a73f06bc0172bfb8a33152854920d4dffff0e8](https://github.com/gonka-ai/gonka/pull/1143/changes#diff-4c44fd18f746bca1c63d9bcbb9a73f06bc0172bfb8a33152854920d4dffff0e8)

We recommend replacing the binary for the api container. Besides the fix, the new version also enables pruning for devshard DBs and adds Postgres support for devshard state.

To deploy:
```
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.12-api-post2/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.12-api-post2/bin/
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.12-api-post2/decentralized-api-amd64.zip' && \
echo "7bef88106fc3464d0141a2d14245cc06c341be186250f5d096e27e901deb185e  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.12-api-post2/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.12-api-post2/bin/decentralized-api && \
echo "API Installed and Verified"

docker stop api && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.12-api-post2 .dapi/cosmovisor/current && \
echo "9882b36ac6e5546fc18e3dd34da293cd5255f311f19e14ace74d3b9190c8ca1d .dapi/cosmovisor/current/bin/decentralized-api" && \
docker start api
```
Besides that, if you have an MLNode hosting Kimi-K2.6, please add the deploy arg "--enable-auto-tool-choice" to the deploy params. To do that, you can repeat the command (example for B200):
```
curl -X POST http://localhost:9200/admin/v1/nodes \
     -H "Content-Type: application/json" \
     -d '{
       "id": "<NODE_ID>",
       "host": "<NODE_IP>",
       "inference_port": 5050,
       "poc_port": 8080,
       "max_concurrent": 500,
       "models": {
         "moonshotai/Kimi-K2.6": {
           "args": [
             "--enable-auto-tool-choice",  #  new parameter
             "--tensor-parallel-size", "4",
             "--enable-expert-parallel",
             "--trust-remote-code",
             "--mm-encoder-tp-mode", "data",
             "--tool-call-parser", "kimi_k2",
             "--reasoning-parser", "kimi_k2",
             "--attention-backend", "FLASHINFER_MLA",
             "--disable-custom-all-reduce",
             "--gpu-memory-utilization", "0.95",
             "--max-num-seqs", "128",
             "--max-model-len", "240000"
           ]
         }
       }
     }'
```

And then restart the MLNode container with docker restart join-mlnode-308-1.

These actions should be applied when PoC / Confirmation PoC is not going through.

## May 5, 2026 

Hosts observed during the Kimi-K2.6 bootstrap that the 30% minimum direct participation threshold is hard to meet in practice. To avoid the risk that Kimi-K2.6 becomes ineligible in a future epoch, and to simplify onboarding further models, the proposal is to lower the threshold to 10%.

The security model is preserved: PoC validation itself is unchanged and still requires a supermajority of validation power to accept results.

The proposal is expedited so the change can take effect before the next PoC. The voting will be active for 12 hours.

To vote (`yes`, `no`, `abstain`, `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 48 yes \
  --from <cold_key_name> \
  --keyring-backend file \
  --unordered \
  --timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
  --node $NODE_URL/chain-rpc/ \
  --chain-id gonka-mainnet \
  --yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 48 -o json --node $NODE_URL/chain-rpc/
```

**Voting ends**: 2026-05-05 19:00:54 UTC

## May 4, 2026

**Kimi K2.6 is now active on Gonka network**

`moonshotai/Kimi-K2.6` has passed bootstrap and joined PoC participation on Gonka network.

The process was coordinated by hosts across the network: infrastructure was prepared, intents were submitted, delegations and refusals were set, and deployments were tested.

For multi-model PoC, this means Kimi now has its own participation and reward tracking as an active model group.

Hosts running Kimi should continue monitoring their MLNodes and PoC participation as usual.    

## May 4, 2026

**Action required for hosts who submitted PoCIntent: deploy `Kimi K2.6`**

Today’s pre-evaluation check passed for `moonshotai/Kimi-K2.6`.

Hosts who submitted PoCIntent should now switch at least one MLNode from `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` to `moonshotai/Kimi-K2.6` before PoC starts at block `3874496`.

There is a 500-block window between pre-evaluation and PoC start. During this window, there are no CPoC tasks, so hosts who declared intent can safely switch their model node to `Kimi K2.6`.

Please follow the guide and complete the required deployment steps: [https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## May 4, 2026

Transfer agents `node1`, `node2`, and `node3` have been disabled. All mainnet inference is now routed through `node4`, which operates on the new `devshard`-based billing approach.

This marks a milestone for the network that `devshard` is live and production-ready. `node4` is the recommended public gateway going forward.

**Action required:** update your endpoint to `node4`.

## May 2, 2026

Today's pre-eligibility validations don't pass, with a minimal weight for hosts whose `PoCIntent` is <30%. Please leave your MLNodes with `Qwen235B` and send your intent for the next epoch tomorrow.

## April 30, 2026

**UPGRADE EXECUTED: v0.2.12 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.12 has concluded. The proposal has been APPROVED, and the upgrade was successfully executed on the mainnet.

**Key changes now active**

- **Multi-model PoC (the largest change)** ([#1039](https://github.com/gonka-ai/gonka/pull/1039)). Transition Proof of Compute from a single fixed model to per-model PoC groups. Each governance-approved model generates its own local PoC weight, which is then aggregated into a total consensus weight via model-specific coefficients. Each host must participate in each model group (either directly or by delegating PoC voting weight).
- **`moonshotai/Kimi-K2.6` is introduced as the second model:** The model group will be activated two epochs after the upgrade. The coefficient for this model is 3.51x the coefficient of Qwen235B, based on compute complexity of models on the same hardware (8xH200, 8xB200).
- **Devshard standalone runtime** ([#1045](https://github.com/gonka-ai/gonka/pull/1045)). Decouples devshard releases from the DAPI / mainnet release cycle. 
- **Certik audit fixes** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789)). Audit findings have been addressed.
- **Protocol hardening.** Preserved nodes (`POC_SLOT=true` are randomly sampled for single PoC / CPoC time. Other updates include propagating the `mlnode` version to the on-chain `HardwareNode`, fixing DKG dealer consensus, aligning legacy validator slashing with required-collateral semantics, ensuring atomicity of the devshard escrow fund, and adding zero-timestamp tolerance to `inference_finished` event parsing.

**Guidance for Hosts**

- Deploy, delegate, or explicitly refuse the new governance-approved model (the included model will be activated 2 epochs after the upgrade). Refer to [the guide.](https://gonka.ai/docs/host/multi_model_poc/)

- Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory:

```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

- Binary Versions: Updated via the on-chain upgrade process.

- Migration: Testing and migration details are documented in [the v0.2.12 documentation.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

Additional details for these changes are available in the governance artifacts: [https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.12/proposals/](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.12/proposals/) 

## April 29, 2026

**Upgrade v0.2.12: Pre-download binaries**

The on-chain governance process for the v0.2.12 upgrade proposal is nearing its conclusion.

- Voting ends: April 30th, 2026, at 00:12 UTC
- Upgrade height: 3834200
- Estimated upgrade time: April 30th, 2026, at 6:00 am UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/948) and participate in the vote.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.12/bin \
              .inference/cosmovisor/upgrades/v0.2.12/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.12/decentralized-api-amd64.zip" && \
echo "d0143a95e12e1ada06cfea5e4d3deab13534c3523c967e9a6b87ac9f9bf3247d decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.12/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.12/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.12/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.12/inferenced-amd64.zip" && \
echo "df7656503d39f6703767d32d5578d1291e32cb114844d8c1cd0f134d1bf4babd inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.12/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.12/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.12/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.12/bin/inferenced && \
echo "94ce943338d12844028e84fe770106c9d28d866cf0af99f27da30f56d69efa34 .dapi/cosmovisor/upgrades/v0.2.12/bin/decentralized-api" | sudo sha256sum --check && \
echo "642eb9858cd77d182f3e1c4d44553f5379d615983430e1fd8e85f09632af4271 .inference/cosmovisor/upgrades/v0.2.12/bin/inferenced" | sudo sha256sum --check
```

## April 28, 2026

**Upgrade v0.2.12: Pre-Upgrade Model Cleanup**

The v0.2.12 upgrade proposal is now halfway through its on-chain voting period.

- Voting ends: April 30th, 2026, at 00:12 UTC
- Upgrade height: 3834200
- Estimated upgrade time: April 30th, 2026, at 6:00 am UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/948) and vote.

**Action required before the upgrade**

As the network approaches the upgrade window, hosts should prepare their nodes in advance in case the proposal passes.

This cleanup process **must be completed before the upgrade happens**. If, at the time of the upgrade, your node’s configuration includes unsupported models, **it will be rejected and go offline.**

Version 0.2.12 removes every governance model that is not on the post-upgrade approved list. On mainnet, only the previously enforced model and Kimi will remain.
Each DAPI persists its MLNode configurations locally. On startup, it validates every configured model against the on-chain governance list. If a configuration includes at least one unsupported model, the entire node is rejected, and the host goes offline. 

Version 0.2.11 masked this problem by trimming the runtime view down to the enforced model, so `/admin/v1/nodes` appeared clean even when the persisted config still contained extra models. Version 0.2.12 stops this trimming, meaning the persisted config is loaded directly.

To fix this, the script below finds each node with extra models in `/admin/v1/config` and sends a `PUT` request with a cleaned config to `/admin/v1/nodes/<id>`. These changes are persisted within 60 seconds. The remaining model's arguments, hardware, and ports are preserved exactly. Nodes that do not list the enforced model are skipped and will require manual fixing.

Paste the following script into the host's shell. By default, it will apply the changes. To preview the changes without applying them, set `APPLY=dry` (or any value other than `--apply`).

Script in the repository: 

- [Bash](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/proposals/governance-artifacts/update-v0.2.12/cleanup/cleanup_models.sh)
- [Python](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/proposals/governance-artifacts/update-v0.2.12/cleanup/cleanup_models.py).

```bash
ADMIN=${ADMIN:-http://127.0.0.1:9200}
KEEP=${KEEP:-Qwen/Qwen3-235B-A22B-Instruct-2507-FP8}
APPLY=${APPLY:-"--apply"}

curl -sS "$ADMIN/admin/v1/config" | jq -r --arg k "$KEEP" '
  .nodes[] | "\(.id): " + (
    if (.models | has($k) | not) then "skip (\(.models | keys))"
    elif (.models | length) == 1 then "ok"
    else "\(.models | keys) -> [\($k)]" end)'

if [[ "$APPLY" == "--apply" ]]; then
  curl -sS "$ADMIN/admin/v1/config" \
    | jq -c --arg k "$KEEP" \
        '.nodes[] | select((.models | has($k)) and (.models | length > 1)) | .models = {($k): .models[$k]}' \
    | while IFS= read -r p; do
        id=$(jq -r .id <<<"$p")
        curl -sS -f -X PUT -H 'Content-Type: application/json' -d "$p" \
          "$ADMIN/admin/v1/nodes/$id" >/dev/null && echo "$id: updated"
      done
  echo "done; persisted within 60s"
else
  echo "preview only; rerun without APPLY=dry to commit"
fi
```


Wait 60 seconds after running the script to ensure the changes are persisted before triggering the upgrade. Then, verify the configuration:

```bash
curl -sS http://127.0.0.1:9200/admin/v1/config \
  | jq '.nodes[] | {id, models: (.models | keys)}'
```

Expected output:
```json
{
  "id": "<nodeId>",
  "models": [
    "Qwen/Qwen3-235B-A22B-Instruct-2507-FP8"
  ]
}
```
*(Additional nodes will follow the same format)*

## April 27, 2026

**v0.2.12 Upgrade Proposal Enters Governance**

[The upgrade proposal](https://github.com/gonka-ai/gonka/pull/948) for the next on-chain software version v0.2.12 has now been published on-chain and is open for voting.  

**Key changes**

- **Multi-model PoC (the largest change)** ([#1039](https://github.com/gonka-ai/gonka/pull/1039)). Transition Proof of Compute from a single fixed model to per-model PoC groups. Each governance-approved model generates its own local PoC weight, which is then aggregated into a total consensus weight via model-specific coefficients. Each host must participate in each model group (either directly or by delegating PoC voting weight).
- **`moonshotai/Kimi-K2.6` is introduced as the second model:** The model group will be activated two epochs after the upgrade. The coefficient for this model is 3.51x the coefficient of Qwen235B, based on compute complexity of models on the same hardware (8xH200, 8xB200).
- **Devshard standalone runtime** ([#1045](https://github.com/gonka-ai/gonka/pull/1045)). Decouples devshard releases from the DAPI / mainnet release cycle. 
- **Certik audit fixes** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789)). Audit findings have been addressed.
- **Protocol hardening.** Preserved nodes (`POC_SLOT=true` are randomly sampled for single PoC / CPoC time. Other updates include propagating the `mlnode` version to the on-chain `HardwareNode`, fixing DKG dealer consensus, aligning legacy validator slashing with required-collateral semantics, ensuring atomicity of the devshard escrow fund, and adding zero-timestamp tolerance to `inference_finished` event parsing.

**Upgrade plan**

The binary versions will be updated via an on-chain upgrade proposal. For more information on the upgrade process, refer to [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

**Required actions**

**Before the upgrade**
   
Deploy latest versions of `versiond` and `proxy` services from `docker-compose.yml` (using the repo at tag release/v0.2.12):
```
git checkout release/v0.2.12
```
Deploy (important to use `--no-deps`):
```
source config.env && \
docker compose -f docker-compose.yml up versiond proxy -d --no-deps
```
That will activate `devshard` working independently from `api` service.

**Post-upgrade**

Deploy, delegate, or explicitly refuse the new governance-approved model(the included model will be activated 2 epochs after the upgrade). Refer to [the guide](https://gonka.ai/docs/host/multi_model_poc/).

**Before or after the upgrade**
   
Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory:
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key. 

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai)
  
Cast your vote ( `yes`, `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 44 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 44 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: April 30th, 2026, at 00:12 UTC
- Upgrade height: 3834200
- Estimated upgrade time: April 30th, 2026, at 6:00 UTC

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly. 
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available. Guidance on safely removing old backups from the `.inference` directory is available in [the documentation.](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described in the cosmovisor backup [guide](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- After the upgrade, Postgres is available as an option for local payload storage.

## April 15, 2025

**PR Review for Upgrade v0.2.12**

[The pull request](https://github.com/gonka-ai/gonka/pull/948) for the next on-chain software upgrade, v0.2.12, is open for review. 

Please review the PR code directly and leave comments regarding any findings, questions, suggested improvements, edge cases, or vulnerabilities you identify.

Meaningful review contributions, including important comments, bug findings, and security issues, may be eligible for community bounties during the next upgrade cycle.

This is a call for review of the Pull Request only, and it does not initiate formal voting. The governance voting process will begin after the review period concludes.

**Key changes**

- **Multi-model PoC (the largest change)** ([#1039](https://github.com/gonka-ai/gonka/pull/1039)). Transition Proof of Compute from a single fixed model to per-model PoC groups. Each governance-approved model generates its own local PoC weight, which is then aggregated into total consensus weight via model-specific coefficients
- **Consensus-level transaction fees with automatic migration** ([#937](https://github.com/gonka-ai/gonka/pull/937), [#981](https://github.com/gonka-ai/gonka/pull/981)). Introduces a governance-controlled gas price. Protocol-duty messages (PoC, validations, inference, BLS DKG) are exempt via `NetworkDutyFeeBypassDecorator`. `MsgPoCV2StoreCommit` charges a two-component fee (base validation + count-linear) as the primary Sybil defense. See [docs/host_onboarding.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/host_onboarding.md) for details.
- **Devshard standalone runtime** ([#1045](https://github.com/gonka-ai/gonka/pull/1045)). Decouples devshard releases from the DAPI / mainnet release cycle.
- **Certik audit fixes** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789)). All known audit findings have been addressed.
- **Protocol hardening.** Implements a stronger PoC v2 RNG (full 256-bit entropy vs. previous 32-bit), which will activate via a separate governance vote. Other updates include propagating the `mlnode` version to the on-chain `HardwareNode`, fixing DKG dealer consensus, aligning legacy validator slashing with required-collateral semantics, ensuring atomicity of the devshard escrow fund, and adding zero-timestamp tolerance to `inference_finished` event parsing.

**Upgrade plan**

The binary versions will be updated via an on-chain upgrade proposal. For more information on the upgrade process, refer to [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

**Required actions post-upgrade**

Existing Hosts:

- Ensure cold account holds sufficient (e.g., 100 GNK) to cover the auto-granted fee allowance spend limit.
- Deploy, delegate, or explicitly refuse each governance-approved model for the new model once it’s approved by governance (the included model will be activated 3 epochs after the upgrade)
- Deploy `versiond` service from `docker-compose.yml` (using the last commit in the main branch)
- Recreate `proxy` container using new version and parameters. The documentation will provide the exact command.

## April 1, 2026

ML Node `3.0.12-post6` available 

A new mlnode version is now available: `ghcr.io/gonka-ai/mlnode:3.0.12-post6`

- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6-blackwell
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6-blackwell-sm120

This version is now set as the default in the main branch: [https://github.com/gonka-ai/gonka/commit/ec8f45573149ce5686e8e5fc29f1a8f49a295689](https://github.com/gonka-ai/gonka/commit/ec8f45573149ce5686e8e5fc29f1a8f49a295689)

**What changed**

This version has already been used by some miners over recent epochs.
Initial observations indicate improved stability for nodes operating close to PoC start.

The update includes a fix for an edge case near PoC start that could previously lead to degraded performance under certain conditions.

Full changes in vLLM: [https://github.com/gonka-ai/vllm/compare/release/v0.9.1-pocv2-post5...release/v0.9.1-pocv2-post6](https://github.com/gonka-ai/vllm/compare/release/v0.9.1-pocv2-post5...release/v0.9.1-pocv2-post6)

**Guidance**

- Upgrading to this version is recommended
- The release is fully compatible with previous versions

## March 20, 2026

**UPGRADE EXECUTED: v0.2.11 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.11 has concluded. The proposal has been APPROVED, and the upgrade was successfully executed on the mainnet.

**Key changes now active**

**[Initial scaling architecture: `devshards`-based inference sessions](https://github.com/gonka-ai/gonka/pull/877)**

This upgrade introduces an initial version of `devshards`-based inference sessions intended to improve inference scalability.

**[`StartInference` and `FinishInference` performance improvements](https://github.com/gonka-ai/gonka/pull/812)**

These performance improvements enable up to 100x more inferences per block, depending on workload and network conditions.
Additional details for these and other changes are available here: [https://github.com/gonka-ai/gonka/pull/813](https://github.com/gonka-ai/gonka/pull/813)

**Guidance for Hosts**

- **Binary Versions:** Updated via the on-chain upgrade process.
- **Migration:** Testing and migration details are documented in the [v0.2.11 documentation](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.11/docs/upgrades.md).

Additional details for these changes are available in the governance artifacts: [https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.11/proposals/](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.11/proposals/) 

## March 19, 2026

**Upgrade v0.2.11: Pre-download binaries**

The on-chain governance process for the v0.2.11 upgrade proposal is nearing its conclusion.

- Voting ends: March 20th, 2026, at 05:59:52 UTC
- Upgrade height: 3186100
- Estimated upgrade time: March 20th, 2026, at 14:30 UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/813) and vote.
Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.11/bin \
              .inference/cosmovisor/upgrades/v0.2.11/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.11/decentralized-api-amd64.zip" && \
echo "e574c3d86189daf325cc7008603ee8e952efb028afda5bcd4a154dcd334192d4 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.11/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.11/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.11/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.11/inferenced-amd64.zip" && \
echo "c77528bd2e31e86355a6eefddb50e0db7f9600ebf2940ca440a61ea36e7ef7ca inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.11/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.11/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.11/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.11/bin/inferenced && \
echo "8b99e550ddd117a0cb4293b4ae74e0e5dff961a1986f23b58ec7ae6c3f0478f1 .dapi/cosmovisor/upgrades/v0.2.11/bin/decentralized-api" | sudo sha256sum --check && \
echo "6cf186a75782da07156d4d03b4266cefcb36656de89e4a378ae96d8df89ad003 .inference/cosmovisor/upgrades/v0.2.11/bin/inferenced" | sudo sha256sum --check
```

## March 18, 2026

**v0.2.11 Upgrade Proposal Enters Governance**

The upgrade proposal for the next on-chain software version v0.2.11 has now been published on-chain and is open for voting. If approved, the proposal introduces an initial version of `devshards`-based inference sessions intended to improve inference scalability, and significantly `Start`/`FinishInference` performance improvements.

**Key changes**

**[Initial scaling architecture: `devshards`-based inference sessions](https://github.com/gonka-ai/gonka/pull/877)**

This upgrade introduces an initial version of `devshards`-based inference sessions intended to improve inference scalability.

Today, handling inference through per-inference on-chain transactions limits throughput. This design moves inference execution and validation into an assigned off-chain subgroup, while the chain only handles session creation and final settlement.

This is intentionally an early and constrained version of the design. It is being proposed for mainnet review and limited production testing, not because it is considered finished, but because this type of system needs exposure to real network conditions early. Some classes of issues are difficult to surface through local testing alone. Current implementation has been designed to avoid negatively affecting miners’ rewards.

**[`StartInference` and `FinishInference` performance improvements](https://github.com/gonka-ai/gonka/pull/812)**

- Reduces unnecessary state writes and query overhead for `MsgStartInference` and `MsgFinishInference`.
- Simplifies stats handling and cuts work done during the inference lifecycle for better block execution stability.

On mainnet-like conditions, this also makes it possible to fit up to 100x more inferences per block, depending on workload and network conditions.  ￼
Additional details for these and other changes are available here: [https://github.com/gonka-ai/gonka/pull/813](https://github.com/gonka-ai/gonka/pull/813) 

**Recommended action before the upgrade**

**`application.db` pruning**

Hosts are strongly encouraged to prune `application.db` before the upgrade, following the provided instructions.

Doing this in advance is important. If many nodes defer pruning until after the upgrade, pruning activity may begin across the network at roughly the same time, creating avoidable operational pressure.
Pruning instructions are documented here: [https://gonka.ai/FAQ/#__tabbed_7_4](https://gonka.ai/FAQ/#__tabbed_7_4)

**Explorer update**

Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory:
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**How to vote**

If you do not have direct access to the key that holds voting power, or want another key to vote on your behalf, please refer to [the guide](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) on granting governance voting permission from a cold key to a warm key. 

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai) 

Cast your vote ( `yes`, `no` , `abstain` , `no_with_veto` ):

```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 31 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 31 -o json --node $NODE_URL/chain-rpc/
```

**Deadlines**

- Voting ends: March 20th, 2026, at 05:59:52 UTC
- Upgrade height: 3186100
- Estimated upgrade time: March 20th, 2026, at 14:30 UTC

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available. Guidance on safely removing old backups from the `.inference` directory is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described [here](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- After the upgrade, Postgres is available as an option for local payload storage.

## March 17, 2026

**PR Review for Upgrade v0.2.11**

[The Pull Request](https://github.com/gonka-ai/gonka/pull/813) for the next on-chain software upgrade, v0.2.11, is open for review. Feedback and suggested improvements are welcome. 

Bounties for meaningful contributions to this PR review may be proposed in the next upgrade. 

This is a call for review of the Pull Request only, and not the start of formal voting. The governance voting process will begin after the review period concludes.

**Key changes**

[Initial scaling architecture: `devshards`-based inference sessions](https://github.com/gonka-ai/gonka/pull/877)

This upgrade introduces an initial version of `devshards`-based inference sessions intended to improve inference scalability.

Today, handling inference through per-inference on-chain transactions limits throughput. This design moves inference execution and validation into an assigned off-chain subgroup, while the chain only handles session creation and final settlement.

This is intentionally an early and constrained version of the design. It is being proposed for mainnet review and limited production testing, not because it is considered finished, but because this type of system needs exposure to real network conditions early. Some classes of issues are difficult to surface through local testing alone. Current implementation has been designed to avoid negatively affecting miners’ rewards.

[`StartInference` and `FinishInference` performance improvements](https://github.com/gonka-ai/gonka/pull/812)

- Reduces unnecessary state writes and query overhead for `MsgStartInference` and `MsgFinishInference`.
- Simplifies stats handling and cuts work done during the inference lifecycle for better block execution stability.

On mainnet-like conditions, this also makes it possible to fit up to 100x more inferences per block, depending on workload and network conditions.  ￼

**Recommended action before the upgrade**

**`application.db` pruning**

Hosts are strongly encouraged to prune `application.db` before the upgrade, following the provided instructions.
Doing this in advance is important. If many nodes defer pruning until after the upgrade, pruning activity may begin across the network at roughly the same time, creating avoidable operational pressure.
Pruning instructions are documented [here](https://gonka.ai/FAQ/#__tabbed_7_4).

**Explorer update**

Hosts are asked to update the dashboard/explorer. Please run the following commands from the `gonka/deploy/join` directory:
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```
Reviewers can find the full upgrade proposal, migration details, testing summary, and proposed process [here](https://github.com/gonka-ai/gonka/pull/813).

## March 16, 2026

**API binary `v0.2.10-post7` is available**

A potential vulnerability has been identified in `v0.2.10`. To reduce risk during the current pre-upgrade period, it is recommended to upgrade the api binary to `v0.2.10-post7` before the next PoC starts.

Full changes: [https://github.com/gonka-ai/gonka/compare/main…release/v0.2.10-post7](https://github.com/gonka-ai/gonka/compare/main…release/v0.2.10-post7)

Apply update:
```
# Pre-check: Ensure no confirmation PoC is active (fails entire script if not false)
echo "--- Pre-flight Check: Confirmation PoC Status ---" && \
CONFIRMATION_POC_ACTIVE=$(curl -sf "https://node3.gonka.ai/v1/epochs/latest" | jq -r '.is_confirmation_poc_active') && \
[ "$CONFIRMATION_POC_ACTIVE" = "false" ] && \
echo "OK: No confirmation PoC active" && \

# Download Binary
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.10-post7/ .dapi/data/upgrade-info.json && \
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.10-post7/bin/ && \
wget -q -O decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post7/decentralized-api-amd64.zip' && \
echo "71481e6f2c5f9a355ed283a0896833bcc8397e8bcda134a796a46467bd2ff3b0  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.10-post7/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.10-post7/bin/decentralized-api && \
echo "API Installed and Verified" && \

# Link Binary
echo "--- Final Verification ---" && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.10-post7 .dapi/cosmovisor/current && \
echo "313df0747e090518ac052918ad23f9d6e70bb60dede2013375e322c23605f3e0  .dapi/cosmovisor/current/bin/decentralized-api" | sudo sha256sum --check && \
# Restart 
source config.env && docker compose up api --no-deps --force-recreate -d
```

## March 11, 2026

**Tool calling**

[Tool calling](https://gonka.ai/developer/quickstart/#4-tool-calling) is now available through the standard function-calling pattern (`type: “function”`).

The integration flow is simple: 

- functions are defined by the developer
- the model returns structured call arguments when a request matches
- execution is handled on the application side.

For teams already using proxy layers, this may be a good opportunity to simplify the stack and rely on native behavior instead. In practice, that should lead to a cleaner integration pattern and easier maintenance.

## March 6, 2026

**Heads up: v0.2.11 upgrade is expected to enter review and governance voting early next week.**

Please keep an eye out and plan to participate. Voting is one of the simplest ways to support network development and keep upgrades aligned with what participants actually need.
If you do not have access to the cold key that holds your voting power, it makes sense to arrange vote delegation in advance. Please contact the owner of that key and ask them to grant permission for you to vote on their behalf. Without that authorization, a vote cannot be submitted from another account.

In this setup:

- Granter = account that owns voting power (cold key)
- Grantee = account that will submit votes on the granter’s behalf (warm key)

The grantee can still vote for their own account as well. The granter can revoke this permission at any time.

Below are copy-paste commands for granting, checking, using, and revoking vote delegation.

1) Grant voting permission (run from the granter key)
=== "Command"

    ```
    ./inferenced tx authz grant <GRANTEE_GONKA_ADDRESS> generic \
      --msg-type=/cosmos.gov.v1beta1.MsgVote \
      --from=<GRANTER_KEY_NAME> \
      --chain-id=gonka-mainnet \
      --expiration=<UNIX_TIMESTAMP> \
      --home .inference \
      --keyring-backend file
    ```
    
=== "Example response"

    ```
    {
        "height": "0",
        "txhash": "8D96FB6FC06FFB928FBC89FE950689CD040C7F338C197BA856175EC7462A3FFA",
        "codespace": "",
        "code": 0,
        "data": "",
        "raw_log": "",
        "logs": [],
        "info": "",
        "gas_wanted": "0",
        "gas_used": "0",
        "tx": null,
        "timestamp": "",
        "events": []
    }
    ```
    
2) Verify the grant exists (run from any node)
=== "Command"
    ```
    ./inferenced query authz grants <GRANTER_GONKA_ADDRESS> <GRANTEE_GONKA_ADDRESS> \
      --node="http://<MAINNET_NODE_URL>:26657" \
      --output=json | jq .
    ```
    
=== "Example response"

    ```
    {
        "grants": [
            {
                "authorization": {
                    "type": "cosmos-sdk/GenericAuthorization",
                    "value": {
                        "msg": "/cosmos.gov.v1beta1.MsgVote"
                    }
                },
                "expiration": "2026-12-03T18:38:18Z"
            }
        ],
        "pagination": {
            "total": "1"
        }
    }
    ```
    
3) Vote using the grantee
=== "Command"
    ```
    # Find the proposal ID which you are voting for - use it as <VOTE_PROPOSAL_ID> in the voting body 
    ./inferenced query gov proposals --output json
    
    # Prepare the file with the voting body
    cat > /tmp/authz-vote.json << 'EOF'
    {
      "body": {
        "messages": [
          {
            "@type": "/cosmos.authz.v1beta1.MsgExec",
            "grantee": "<GRANTEE_GONKA_ADDRESS>",
            "msgs": [
              {
                "@type": "/cosmos.gov.v1beta1.MsgVote",
                "proposal_id": "<VOTE_PROPOSAL_ID>",
                "voter": "<GRANTER_GONKA_ADDRESS>",
                "option": "VOTE_OPTION_YES"
              }
            ]
          }
        ]
      }
    }
    EOF
    
    
    # Vote using the file 
    ./inferenced tx authz exec /tmp/authz-vote.json \  --from=<GRANTEE_KEY_NAME> \ 
    --chain-id=gonka-mainnet \
    --home .inference \
    --keyring-backend file \
    --node="http://<MAINNET_NODE_URL>:26657" -y
    ```
    
=== "Example response"

    ```
    {
        "pagination": {
            "total": "1"
        },
        "proposals": [
            {
                "deposit_end_time": "2026-03-06T10:40:07.016920026Z",
                "final_tally_result": {
                    "abstain_count": "0",
                    "no_count": "0",
                    "no_with_veto_count": "0",
                    "yes_count": "0"
                },
                "id": "1",
                "messages": [
                    {
                        "type": "cosmos-sdk/MsgSoftwareUpgrade",
                        "value": {
                            "authority": "gonka10d07y265gmmuvt4z0w9aw880jnsr700j2h5m33",
                            "plan": {
                                "height": "406062",
                                "info": "{\n \"binaries\":{\n \"linux/amd64\":\"https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-testnet1/inferenced-amd64.zip?checksum=sha256:fb71310427436aebac32813735231882fca420cf0d94b036f8cacd055d0e1c78\"\n },\n \"api_binaries\":{\n \"linux/amd64\":\"https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-testnet1/decentralized-api-amd64.zip?checksum=sha256:6fe214f4bb2d831c02ce407682820d95d01e6ae94a33fe9c4617b80e0ca716ce\"\n }\n }",
                                "name": "v0.2.10",
                                "time": "0001-01-01T00:00:00Z"
                            }
                        }
                    }
                ],
                "proposer": "gonka1xfvr8mywcrxrcrryvj8c5d2grvyjdj5c90fd88",
                "status": 2,
                "submit_time": "2026-03-04T10:40:07.016920026Z",
                "summary": "Upgrade Proposal v0.2.10",
                "title": "Upgrade Proposal v0.2.10",
                "total_deposit": [
                    {
                        "amount": "50000000",
                        "denom": "ngonka"
                    }
                ],
                "voting_end_time": "2026-03-04T10:50:07.016920026Z",
                "voting_start_time": "2026-03-04T10:40:07.016920026Z"
            }
        ]
    }
    ```
    
Voting options:

- `VOTE_OPTION_YES`
- `VOTE_OPTION_ABSTAIN`
- `VOTE_OPTION_NO`
- `VOTE_OPTION_NO_WITH_VETO`

4) Revoke delegation (run from the granter key)
=== "Command"

    ```
    ./inferenced tx authz revoke <GRANTEE_GONKA_ADDRESS> /cosmos.gov.v1beta1.MsgVote \
      --from=<GRANTER_KEY_NAME> \
      --chain-id=gonka-mainnet \
      --home .inference \
      --keyring-backend file \
      --gas auto \
      --gas-adjustment 1.6 \
      --gas-prices 1ngonka
    ```
=== "Example response"

    ```
    {
        code: 0
        codespace: ""
        data: ""
        events: []
        gas_used: "0"
        gas_wanted: "0"
        height: "0"
        info: ""
        logs: []
        raw_log: ""
        timestamp: ""
        tx: null
        txhash: A2C3CDA9E95DCF143C0D8981A4F573F1E68879ECF4903B25BA97383C3F2FDFBA
    }
    ```

## February 21, 2026

**API binary v0.2.10-post3 is available**

A new version of the API binary has been released. It updates connection timeout handling and introduces additional checks in the PoC validation pipeline.

1. Upgrade v0.2.10 introduced a strict 5-minute timeout for Executor → MLNode connections, while some requests may take considerably longer. The new API version returns this value back instead of enforcing the strict limit.
2. The request retry system previously retried inference even if it failed due to a processing timeout (not a TLS timeout).
Server-side retry for long requests is typically ineffective, as it leads to the same timeout scenario. At the same time, the client may receive inconsistent output.
The new API version does not retry inference in such cases.
3. MLNodes that are currently preserved and not participating in PoC generation were still used for PoC validation. This could lead to missed inferences. The new version excludes such nodes from PoC validation.
4. Extra safeguards have been added to the PoC validation pipeline.

PR: [https://github.com/gonka-ai/gonka/pull/785](https://github.com/gonka-ai/gonka/pull/785)

Build: [https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post3/decentralized-api-amd64.zip](https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post3/decentralized-api-amd64.zip)

Apply update:
```
# Pre-check: Ensure no confirmation PoC is active (fails entire script if not false)
echo "--- Pre-flight Check: Confirmation PoC Status ---" && \
CONFIRMATION_POC_ACTIVE=$(curl -sf "https://node3.gonka.ai/v1/epochs/latest" | jq -r '.is_confirmation_poc_active') && \
[ "$CONFIRMATION_POC_ACTIVE" = "false" ] && \
echo "OK: No confirmation PoC active" && \

# Download Binary
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.10-post3/ .dapi/data/upgrade-info.json && \
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.10-post3/bin/ && \
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post3/decentralized-api-amd64.zip' && \
echo "1b75f2785c7884dc24f3c1e39d5ed10f4afcbe5fc677f5569d90d75c752ec150 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.10-post3/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.10-post3/bin/decentralized-api && \
echo "API Installed and Verified"  && \

# Link Binary
echo "--- Final Verification ---" && \
sudo rm -rf .dapi/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.10-post3 .dapi/cosmovisor/current && \
echo "de72c665ff71de904210c5472cebb248d163c1398141868e1a1fe198055b5886 .dapi/cosmovisor/current/bin/decentralized-api" | sudo sha256sum --check && \
# Restart 
source config.env && docker compose up api --no-deps --force-recreate -d
```

## February 20, 2026

**Recommendation (optional): vLLM / mlnode build to interrupt in-flight requests at PoC start**

A new vLLM / mlnode build is available that interrupts in-flight inference requests at the start of PoC, to reduce the risk of potential weight decreases caused by requests that remain active when PoC begins.

Source: [https://github.com/gonka-ai/vllm/tree/release/v0.9.1-pocv2-post5/vllm](https://github.com/gonka-ai/vllm/tree/release/v0.9.1-pocv2-post5/vllm)

**Recommended images to try:**

- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5-blackwell
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5-blackwell-sm120

**Notes:**

- This build is intended to be backward compatible with the previous version.
- It has already been switched on for a small number of nodes, but it’s still recommended to review the changes before deploying.  

## February 19, 2026

**Collateral parameter update proposal — Voting result**

The collateral parameter update proposal has concluded without reaching quorum. As a result, the proposal has been rejected under the current governance rules. This means the updated parameters will not be activated.

As previously stated, collateral activation at Epoch 180 is independent of this vote.

Because the proposal did not pass, the collateral parameters defined in Genesis will automatically take effect at Epoch 180.

Participants should:

- Review the Genesis-defined collateral parameters.
- Prepare and deposit the required GNK before Epoch 180.
- Ensure [collateral](https://gonka.ai/host/collateral/) is properly set, otherwise PoC-derived rewards will be reduced 5× starting from Epoch 180.

Collateral activation is part of the protocol’s transition from the Grace Period to a fully collateralized PoC-weight model. Governance remains the mechanism for adjusting parameters, but default rules apply if no alternative is approved.

!!! note "Important: deposit with a buffer"

    Participants are strongly encouraged **not** to deposit the exact minimum amount. PoC weight may fluctuate between epochs due to normalization effects and network-level adjustments. Smaller weights may experience proportionally larger relative fluctuations. To avoid temporary under-collateralization at the epoch boundary, it is recommended to deposit up to 2× the calculated minimum requirement while collateral levels remain relatively small. This provides operational safety and prevents unintended weight reduction due to minor parameter shifts. The protocol does not auto-top-up collateral.

Further proposals may be introduced if the community wishes to revise the parameters again.

## February 19, 2026

**PoC weight normalization update**

Following the recent upgrade, node weights have adjusted due to PoC duration normalization.
To normalize PoC weight against actual block generation time, calibration parameters were selected based on observed block intervals. As implemented, the effective PoC reference window turned out to be approximately 5 blocks longer than the prior nominal assumption.

As a result:

- Mean node weights decreased (normalization effect)
- The displayed total H100-equivalent capacity appears proportionally lower
- Relative GPU ratios remain unchanged

**Why this happened**

Previously, PoC weight calculations relied on a nominal epoch duration assumption. After introducing real-time normalization:

- PoC duration is aligned with the actual block production time
- Weight reflects real compute time more accurately

Because the effective normalization window is ~5 blocks longer than the earlier nominal model, the recalculated weight per epoch is proportionally lower.

**Observed GPU weight changes (Epoch 175 → 176)**

| GPU Type            | Epoch 175 | Epoch 176 | Change  |
|---------------------|----------:|----------:|--------:|
| A100-PCIE-40GB      | 11.8      | 10.0      | -15.4%  |
| A100-SXM4-80GB      | 132.2     | 107.8     | -18.5%  |
| H100 80GB HBM3      | 305.1     | 254.5     | -16.6%  |
| H100 PCIe           | 178.9     | 155.7     | -12.9%  |
| H200                | 319.6     | 281.3     | -12.0%  |

**Action for tracker (dashboard) maintainers**

With PoC duration normalization in effect and the effective reference window now ~5 blocks longer than the previous nominal assumption, weight values from Epoch 176 onward reflect the updated calculation model.
Trackers and dashboards that derive H100-equivalent capacity or reward projections from PoC weight should verify their conversion coefficients starting from Epoch 176.
If pre-normalization assumptions are still used, displayed hardware equivalents and projected rewards may appear overstated.

## February 18, 2026

**UPGRADE EXECUTED: v0.2.10 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.10 has concluded. The proposal has been APPROVED, and the upgrade was successfully executed on the mainnet. This upgrade introduces a significant optimization to PoC validation and implements real-time weight normalization to improve network fairness and scalability.

**Attention**

ML Node containers must be restarted to trigger re-deploy of the model. Run:
```
docker restart join-mlnode-1
```
The transition to `mlnode:3.0.12-post4-*` should be completed within the 3000-block grace period introduced in the upgrade. 

!!! note "Compatibility Note"
    This upgrade includes a migration to IBC stack v8.7.0. Check any scripts parsing `inferenced` CLI output. Enums and int64/uint64 values are now encoded as strings.

**Key changes now active**

**PoC Validation Sampling Optimization**

This upgrade introduces a new PoC validation mechanism that reduces complexity from O(N^2) to O(N x N_SLOTS) by assigning each participant a fixed sampled set of validators.

**PoC Weight Normalization by Real Time**

This upgrade normalizes PoC participant weights by actual PoC elapsed time to reduce block-time drift effects and keep weight outcomes consistent with real execution duration.

**Enable tools for Qwen235B**

This upgrade adds tool calling args ( `--enable-auto-tool-choice` , `--tool-call-parser hermes` ) for `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and sets validation threshold 0.958.
To enable tools, vLLM inside the MLNode container must be restarted.

**Additional Protocol Updates**

- Fix: PoC and CPoC intersection bug (PR #752).
- IBC Upgrade: Upgrades IBC stack to v8.7.0.
- Punishment: Thresholds are now derived from on-chain data (PR #688).
- Vesting: Support for streamvesting transfers with active vesting (PR #641).
- MLNode: More reliable version of MLNode containers ghcr.io/product-science/mlnode:3.0.12-post4 / ghcr.io/product-science/mlnode:3.0.12-post4-blackwell.

**Grace Period:** The upgrade introduces a grace period with no Confirmation PoC for 3000 blocks after the upgrade, and less strict miss rate and invalidation rate threshold for the epoch of the upgrade.

Additional details for these changes are available in the governance artifacts: [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md)

## February 18, 2026

**Collateral parameter update proposal is now open for voting**

The proposal for updated collateral parameters has been published for community vote.

Proposed parameters:

- 0.032 GNK per 1 unit of power (~10 GNK per H100)
- 0.01% slashing for miss rate or jail
- 0.5% slashing for invalid inference

This means that within a single epoch, even if penalized, a miner cannot lose more than 0.5% of their collateral. And the required collateral represents only ~24% of daily rewards.

**Warning:** Collateral will take effect regardless of the outcome of the vote. If this proposal does not pass, the collateral parameters defined in Genesis will automatically activate at Epoch 180 instead of the ones listed above.

After the vote concludes and before Epoch 180, every miner must follow [the instructions](https://gonka.ai/host/collateral/#slashing) to transfer the required funds into collateral. Otherwise, their rewards will be reduced by 5x starting from Epoch 180.

To get the updated parameters:
```
export NODE_URL=https://node3.gonka.ai/
diff -u \
  <(./inferenced query inference params -o json --node $NODE_URL/chain-rpc/ | jq '.params') \
  <(./inferenced query gov proposal 28 -o json --node $NODE_URL/chain-rpc/ | jq '.proposal.messages[] | select(."type"=="inference/x/inference/MsgUpdateParams") | .value.params') \
  || true

```

To cast your vote (`yes`, `no` , `abstain` , `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 28 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 28 -o json --node $NODE_URL/chain-rpc/
```
**Deadline:**

Voting ends on February 19th, 2026, at 07:27:06 UTC.

## February 17, 2026

**v0.2.10 Upgrade Proposal Enters Governance**

The upgrade proposal for the next on-chain software version v0.2.10 has now been published on-chain and is open for voting. If approved, the proposal introduces a significant optimization to PoC validation (disabled by default) and implements real-time weight normalization to improve network fairness and scalability.

**Key changes**

**PoC Validation Sampling Optimization**

This upgrade introduces a new PoC validation mechanism that reduces complexity from O(N^2) to O(N x N_SLOTS) by assigning each participant a fixed sampled set of validators.

**PoC Weight Normalization by Real Time**

This upgrade normalizes PoC participant weights by actual PoC elapsed time to reduce block-time drift effects and keep weight outcomes consistent with real execution duration.

**Enable tools for Qwen235B**

This upgrade adds tool calling args (`--enable-auto-tool-choice` , `--tool-call-parser hermes`) for `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and set validation threshold `0.958`.
To enable tools, vLLM inside the MLNode container must be restarted. The upgrade introduces a grace period with no Confirmation PoC for 3000 blocks after the upgrade, and less strict miss rate and invalidation rate threshold for the epoch of the upgrade.

**Additional Protocol Updates**

- Fix PoC and CPoC intersection bug (PR #752)
- Upgrades IBC stack to v8.7.0.
- Punishment thresholds are now derived from on-chain data (PR #688)
- Support for streamvesting transfers with active vesting (PR #641)
- More reliable version of MLNode containers `ghcr.io/product-science/mlnode:3.0.12-post4` / `ghcr.io/product-science/mlnode:3.0.12-post4-blackwell`. 

Additional details for these and other changes are available in the governance artifacts [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md ](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md)

**Required host actions after upgrade execution**

If the proposal is approved and the upgrade executed, ML Node containers must be restarted to trigger re-deploy of the model. Run:
```
docker restart join-mlnode-1
```
The transition to `mlnode:3.0.12-post4-*` should be completed within the 3000-block grace period introduced in the upgrade. 

**How to vote**

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai) 

Cast your vote (`yes`, `no` , `abstain` , `no_with_veto`):
```
export NODE_URL=https://node3.gonka.ai/
./inferenced tx gov vote 27 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

To check the voting status:
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 27 -o json --node $NODE_URL/chain-rpc/
```
**Deadlines**

- Voting ends: February 18th, 2026, at 09:26:26 UTC
- Upgrade height: 2712600
- Estimated upgrade time: February 18th, 2026, at 15:30:00 UTC

**Attention**

- Check any scripts parsing `inferenced` CLI output. Enums and int64/uint64 values are now encoded as strings due to the IBC stack to v8.7.0 upgrade.
- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory; ensure sufficient disk space is available. Guidance on safely removing old backups from the `.inference` directory is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described [here](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- After the upgrade, Postgres is available as an option for local payload storage.

## February 16, 2026

**Collateral activation and proposed initial parameters**

Less than 7 days remain until Epoch 180 - it’s time to prepare.

As discussed during the AMA and based on the argument presented by the community members, the proposal is to start with a small collateral requirement and minimal slashing.

Parameters to be submitted for community vote:

- 0.032 GNK per 1 unit of power (~10 GNK per H100)
- 0.01% slashing for miss rate or jail
- 0.5% slashing for invalid inference

This means that within a single epoch, even if penalized, a miner cannot lose more than 0.5% of their collateral. And the required collateral represents only ~24% of daily rewards.

A separate announcement will be shared once the proposal is submitted for voting.

Warning: Collateral will take effect regardless of the outcome of the proposal vote. If this proposal does not pass, the collateral parameters defined in Genesis will automatically activate at Epoch 180 instead of the ones listed above.

Any future increase of collateral will be proposed through a separate vote. The goal is to observe network stability and ensure that unjustified punishments are rare and applied only for valid reasons. If stability is demonstrated, increasing the collateral gradually to the level described in the Tokenomics White Paper (e.g., ~100 GNK per H100) will support the network’s long-term success.

## February 13, 2026

**Upcoming upgrade v0.2.10 voting and execution schedule**

The on-chain voting period for the upcoming software upgrade v0.2.10 is expected to begin Sunday evening (Los Angeles time) / Monday morning (UTC).
If the proposal is approved through governance, the upgrade is scheduled to be executed on Tuesday.

**Approximate timeline:**

- Sunday evening (LA time) — Voting period begins
- Monday (UTC morning) — Voting active
- Tuesday — Upgrade execution (if approved)
  
Please review the v0.2.10 upgrade PR on GitHub and leave your feedback. Bounties for meaningful review contributions may be proposed in the next upgrade.  

[https://github.com/gonka-ai/gonka/pull/695](https://github.com/gonka-ai/gonka/pull/695)

## February 13, 2026

If your node did not apply the latest upgrade in time, it may halt with a consensus failure at block 2628371. This happens because the node is running an outdated binary that is no longer compatible with the network. To recover, follow this guide [https://gonka.ai/FAQ/#recovery-guide-consensus-failure-after-missing-patch](https://gonka.ai/FAQ/#recovery-guide-consensus-failure-after-missing-patch)

## February 12, 2026

**Network update: Patch available (PoC / cPoC overlap)**

A patch is now available to address the incident observed in the current epoch (169/170).

**Action required**

Hosts are requested to apply the patch as soon as possible to ensure correct PoC validation behavior and allow block production to resume safely.
```
# Download Binary
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.9-post3/ .inference/data/upgrade-info.json
sudo mkdir -p  .inference/cosmovisor/upgrades/v0.2.9-post3/bin/
wget -q -O  inferenced.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.9-post3/inferenced-amd64.zip' && \
echo "59896da31f4e42564fc0a2f63a9e0bf4f25f240428f21c0d5191b491847553df  inferenced.zip" | sha256sum --check && \
sudo unzip -o -j  inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.9-post3/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.9-post3/bin/inferenced && \
echo "Inference Installed and Verified"

# Link Binary
echo "--- Final Verification ---" && \
sudo rm -rf .inference/cosmovisor/current
sudo ln -sf upgrades/v0.2.9-post3 .inference/cosmovisor/current
echo "aaffbbdc446fbe6832edee8cb7205097b2e5618a8322be4c6de85191c51aca1d .inference/cosmovisor/current/bin/inferenced" | sudo sha256sum --check && \

# Restart 
source config.env && docker compose up node --no-deps --force-recreate -d
```

[https://github.com/gonka-ai/gonka/pull/748](https://github.com/gonka-ai/gonka/pull/748)

## February 12, 2026

**Network incident: PoC / cPoC overlap (block production paused)**

An overlap between cPoC (confirmation PoC) and PoC has been observed in the current epoch. Up to the final block of the epoch, `is_confirmation_poc_active` was observed as `true`.

The impact of this overlap is currently being assessed. Initial observations indicate that no node recorded PoC commits, resulting in zero weight accumulated for the epoch.

As a precautionary measure, block production was temporarily halted through coordinated action by miners.

The issue is being localized.

Please remain available in case a patch needs to be applied on short notice. Additional details and the patch instructions will be shared once ready.

## February 12, 2026 

**Inference is now available**

On-chain inference access is currently open and is not restricted to developers. Inference requests can be sent via Allowed Transfer Agents, which were introduced in the previous update. The current allowlist can be queried on-chain:
```
curl "http://node2.gonka.ai:8000/chain-api/productscience/inference/inference/params" | jq '.params.transfer_agent_access_params.allowed_transfer_addresses'
```
Allowed Transfer Agents (current):
```
 gonka1y2a9p56kv044327uycmqdexl7zs82fs5ryv5le
 gonka1dkl4mah5erqggvhqkpc8j3qs5tyuetgdy552cp
 gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5
 gonka1ddswmmmn38esxegjf6qw36mt4aqyw6etvysy5x
 gonka10fynmy2npvdvew0vj2288gz8ljfvmjs35lat8n
 gonka1v8gk5z7gcv72447yfcd2y8g78qk05yc4f3nk4w
 gonka1gndhek2h2y5849wf6tmw6gnw9qn4vysgljed0u
```
A new library version is available here: [https://gonka.ai/developer/quickstart/#3-inference-using-modified-openai-sdk](https://gonka.ai/developer/quickstart/#3-inference-using-modified-openai-sdk) 

**Note:** If an address is not included in the allowlist, inference requests routed through that address will not be accepted under the current configuration.

## February 10, 2026 

**PR Review for Upgrade v0.2.10**

[The Pull Request](https://github.com/gonka-ai/gonka/pull/695) for the next on-chain software upgrade, v0.2.10, is open for review. Feedback and suggested improvements are welcome. The current plan is to keep the review window open for about 2 days.

Bounties for meaningful contributions to this PR review may be proposed in the next upgrade. 

This is a call for review of the Pull Request only, and not the start of formal voting. The governance voting process will begin after the review period concludes.

**Key changes**

**[PR #710](https://github.com/gonka-ai/gonka/pull/710) PoC Validation Sampling Optimization**

This upgrade introduces a new PoC validation mechanism that reduces complexity from O(N^2) to O(N x N_SLOTS) by assigning each participant a fixed sampled set of validators. Reference design and analysis: [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/poc/optimize.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/poc/optimize.md)  

**[PR #725](https://github.com/gonka-ai/gonka/pull/725) PR PoC Weight Normalization by Real PoC Time**

This upgrade normalizes PoC participant weights by actual PoC elapsed time to reduce block-time drift effects and keep weight outcomes consistent with real execution duration.

**Other key changes:**

- **[PR #708](https://github.com/gonka-ai/gonka/pull/708)** IBC Upgrade to v8.7.0
- **[PR #723](https://github.com/gonka-ai/gonka/pull/723)** Testnet bridge setup scripts
- **[PR #666](https://github.com/gonka-ai/gonka/pull/666)** Artifact storage throughput optimization
- **[PR #688](https://github.com/gonka-ai/gonka/pull/688)** Punishment statistics from on-chain data
- **[PR #697](https://github.com/gonka-ai/gonka/pull/697)** Portable BLST build for macOS test builds
- **[PR #712](https://github.com/gonka-ai/gonka/pull/712)** Require proto-go generation matches committed code
- **[PR #711](https://github.com/gonka-ai/gonka/pull/711)** PoC test params from chain state
- **[PR #641](https://github.com/gonka-ai/gonka/pull/641)** Streamvesting transfer with vesting
- **[PR #659](https://github.com/gonka-ai/gonka/pull/659)** model assignment checks previous-epoch rewards.
- **[PR #716](https://github.com/gonka-ai/gonka/pull/716)** rename PoC weight function for clarity and correctness.

**API hardening and reliability fixes:**

- **[PR #634](https://github.com/gonka-ai/gonka/pull/634)**: add request body size limits to reduce DoS risk.
- **[PR #727](https://github.com/gonka-ai/gonka/pull/727)**: follow-up for #634, pass response writer to `http.MaxBytesReader` and align tests.
- **[PR #638](https://github.com/gonka-ai/gonka/pull/638)**: fix unsafe type assertions in request processing.
- **[PR #644](https://github.com/gonka-ai/gonka/pull/644)**: avoid rewriting static config on each startup.
- **[PR #661](https://github.com/gonka-ai/gonka/pull/661)**: prevent API crash on short network drops.
- **[PR #640](https://github.com/gonka-ai/gonka/pull/640)**: add unit tests for node version endpoint behavior.
- **[PR #622](https://github.com/gonka-ai/gonka/pull/622)**: propagate refund errors in `InvalidateInference`.
- **[PR #639](https://github.com/gonka-ai/gonka/pull/639)**: add missing return after error in task claiming path.
- **[PR #643](https://github.com/gonka-ai/gonka/pull/643)**: sanitize nil participants in executor selection.
- **[PR #545](https://github.com/gonka-ai/gonka/pull/545)**: minor bug fixes in API flow.

**Upgrade plan**

Binary versions are expected to be updated via an on-chain upgrade proposal. For more information on the upgrade process, refer to [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/docs/upgrades.md.)

Existing hosts don’t need to upgrade their `api` and `node` containers. The updated container versions are intended for new hosts who join after the on-chain upgrade is complete.

**Proposed process**

1. Active hosts review this proposal on GitHub and leave feedback.
2. After the PR is reviewed by community, a v0.2.10 release is expected to be created from this branch, and an on-chain upgrade proposal for this version can be submitted, starting the formal governance voting process.
3. If the on-chain proposal passes, this PR is expected to be merged after the upgrade is executed on-chain.

Creating the release from [upgrade-v0.2.10](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.10) branch (instead of `main`) minimizes the time that the `/deploy/join/` directory on the `main` branch contains container versions that do not match the on-chain binary versions, ensuring a smoother onboarding experience for new hosts.

**Testing and migration**

Testing guidance and migration details for v0.2.10 are documented [here](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10). Please review carefully.

**Compatibility notes**

If you have any scripts that parse JSON output from the `inferenced` CLI, please re-check them after this upgrade. Due to the ibc-go upgrade to v8.7.0, enums are now encoded as strings instead of numbers, and int64/uint64 values are now also encoded as strings.

## February 4, 2026

**CLI update reminder**

For granting permissions to warm keys created after the v0.2.9 upgrade, the [CLI version v0.2.9](https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.9) should be used.

## February 3, 2026

**PoC v2 inference-based weight adjustments**

With PoC v2 active, weight assignment is now based on measured inference performance on the current model `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`. As a result, both median GPU weights and relative weight ratios between GPU types have been adjusted.

**Observed GPU weight changes (Epoch 158 → 159)**

| GPU Type         | Epoch 158 | Epoch 159 | Change |
|------------------|-----------|-----------|--------|
| A100-PCIE-40GB   | 129.05    | 17.31     | -86.6% |
| A100-SXM4-80GB   | 204.12    | 127.75    | -37.4% |
| B200             | 739.81    | 300.75    | -59.3% |
| H100 80GB HBM3   | 424.73    | 292.88    | -31.0% |
| H100 PCIe        | 307.03    | 144.53    | -52.9% |
| H200             | 512.38    | 303.88    | -40.7% |

**Context**

- Observed changes indicate that GPU weight differences now reflect model-specific inference throughput rather than nominal hardware specifications. For example, the H100 PCIe weight decreased more than the H100 HBM3 weight, consistent with observed inference behavior for `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`.
- Under the current model configuration, B200 GPUs do not demonstrate higher inference performance compared to H100-class GPUs, based on observed inference traces.
- Different performance characteristics may be observed if and when larger or more demanding models are introduced through governance in future epochs (for example, DeepSeek V3.2).
- Control inference benchmark measurements performed outside of PoC, using standard vLLM-based inference on the same model `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, showed the same relative performance differences between GPU types as observed in PoC v2.

**Action for tracker (dashboard) maintainers**

With the updated weight assignments in effect, tracker (dashboard) maintainers may wish to review their coefficients for epoch 159 and later to ensure consistency with the current PoC v2 weight assignment.

## February 2, 2026

**Network Update — Patch Available**

A patch is now available to address the issue that caused the recent pause in block validation during the PoC cycle. Hosts are encouraged to apply the patch as soon as possible to ensure correct PoC validation behavior and allow block production to resume safely.

**Action required**

Hosts are requested to apply the patch as soon as possible to ensure correct PoC validation behavior and allow block production to resume safely.
```
# Download Binary
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.9-post2/ .inference/data/upgrade-info.json
sudo mkdir -p  .inference/cosmovisor/upgrades/v0.2.9-post2/bin/
wget -q -O  inferenced.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.9-post2/inferenced-amd64.zip' && \
echo "8de51bdd1d2c0af5f1da242e10b39ae0ceefd215f94953b9d95e9276f7aa70c7  inferenced.zip" | sha256sum --check && \
sudo unzip -o -j  inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.9-post2/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.9-post2/bin/inferenced && \
echo "Inference Installed and Verified"

# Link Binary
echo "--- Final Verification ---" && \
sudo rm -rf .inference/cosmovisor/current
sudo ln -sf upgrades/v0.2.9-post2 .inference/cosmovisor/current
echo "75410178a4c3b867c0047d0425b48f590f39b9e9bc0f3cf371d08670d54e8afe .inference/cosmovisor/current/bin/inferenced" | sudo sha256sum --check && \

# Restart 
source config.env && docker compose up node --no-deps --force-recreate -d
```
Further instructions, including any required coordination steps for resuming block validation, will be shared separately.

## February 2, 2026

**Block validation has been paused as a precautionary measure**

Block validation has been paused through the collective action of hosts as a precaution due to a high risk that validation thresholds may not be met during the current PoC cycle.
Based on the current assessment, the mechanism intended to handle this scenario may not operate as expected. To prevent validator finalization under uncertain or unsafe conditions, the network was halted prior to validator selection.

**Next steps**

The following actions are currently in progress:

- Verifying that no validator set is able to reach the required validation thresholds
- Confirming the network state prior to validator finalization
- Preparing a patch to address the identified issue

**Action required**

All hosts must be prepared to install a patch on short notice.
Please remain online and monitor announcements closely. Further instructions will be shared as soon as the patch is ready.

## February 1, 2026

**UPGRADE EXECUTED: v0.2.9 is now live on mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.9 has concluded. The proposal has been APPROVED, and the upgrade was successfully executed on the mainnet at block 2451000. This upgrade implemented PoC v2 for weight assignment and completed the transition away from the legacy PoC mechanism.

**Attention**

- The next PoC cycle (the transition from epoch 158 to 159) is critical. Please plan to be online so that any follow-up steps or mitigation instructions can be applied promptly, if needed.
- Only ML Nodes serving `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` will be eligible to enter the next (159) epoch and participate in PoC v2 weight assignment. ML Nodes running other models will not be included in the participant set for the upcoming epoch.
  
**Host preparation**

Hosts are encouraged to verify that all ML Nodes:

- are configured to serve the supported model `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` only
- images are updated to a PoC v2–compatible version

Guidance on switching ML Nodes to `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, upgrading ML Node images, and removing other models is available in [the FAQ](https://gonka.ai/FAQ/#how-to-switch-to-qwenqwen3-235b-a22b-instruct-2507-fp8-upgrade-ml-nodes-and-remove-other-models).

**Key changes now active**

**PoC v2 activation**

- PoC v2 is used as the active mechanism for weight assignment
- Confirmation PoC (V2 tracking) is used as the canonical source of results
- Legacy PoC logic is no longer used for weight calculation

**Model configuration**

- The network operates in a single-model configuration
- The model used for PoC v2 and weight assignment is `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 
- ML Nodes serving other models are not included in PoC v2 weight assignment. Where supported, an automatic model switch to `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` may occur 

**Eligibility criteria**

For an ML Node to be eligible for PoC v2 weight assignment, both conditions must be met:

- The node serves `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- The node runs a PoC v2–compatible image:
    - ghcr.io/product-science/mlnode:3.0.12-post1 
    - ghcr.io/product-science/mlnode:3.0.12-post1-blackwell 

**Reward flow correction for cPoC cases**

In cases where rewards are reduced or excluded due to cPoC penalties, the unaccounted portion is transferred to the Community pool. Previously, such rewards were redistributed among other participants.

**Additional protocol updates**

- Transfer Agent roles are restricted to a [defined](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#transfer-agent-whitelist) `allowlist` for the initial phase
- Nodes that participated in PoC generation while ignoring PoC validation have been removed from the [participant's](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#suspicious-participant-removal) `allowlist` 
- [Guardian weights](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#guardian-tiebreaker-for-poc-v2-voting) are applied as a deterministic fallback when PoC v2 validation vote thresholds are not reached 

Additional details for these changes are available in the governance artifacts: [https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9 ](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9 )

## February 1, 2026 

The on-chain governance process for the v0.2.9 upgrade proposal is nearing its conclusion.

- Voting ends: February 1st, 2026, at 22:02:58 UTC
- Upgrade height: 2451000.
- Estimated upgrade time: February 2nd, 2026, at 05:10:00 UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/668) and participate in the vote.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.
```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.9/bin \
              .inference/cosmovisor/upgrades/v0.2.9/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.9/decentralized-api-amd64.zip" && \
echo "ac1ad369052a8c3d01af4d463c49cdd16fcbecc365d201232e7a2d08af8501c0 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.9/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.9/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.9/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.9/inferenced-amd64.zip" && \
echo "fc628d77aa516896924fbd8f60b8aa6a14161de4582aaef634de62382ea482eb inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.9/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.9/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.9/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.9/bin/inferenced && \
echo "52c79f06a8fc175ca6b3819523bb36afbf601d8a8320b1bb5a3cc089ceef62c4 .dapi/cosmovisor/upgrades/v0.2.9/bin/decentralized-api" | sudo sha256sum --check && \
echo "ae20517e4bb38293202f7f5d52439d5315cb32c8f3c34a02fa65feaefadd6193 .inference/cosmovisor/upgrades/v0.2.9/bin/inferenced" | sudo sha256sum --check
```

## January 31, 2026

**v0.2.9 Upgrade Proposal Enters Governance**

The upgrade proposal for the next on-chain software version v0.2.9 has now been published on-chain and is open for voting. If approved, the proposal enables PoC v2 for weight assignment and completes the transition away from the legacy PoC mechanism via on-chain governance.

**Key changes**

**PoC v2 activation**

- PoC v2 is used as the active mechanism for weight assignment
- Confirmation PoC (V2 tracking) is used as the canonical source of results
- Legacy PoC logic is no longer used for weight calculation

**Model configuration**

- The network operates in a single-model configuration
- The model used for PoC v2 and weight assignment is `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 
- ML Nodes serving other models are not included in PoC v2 weight assignment. Where supported, an automatic model switch to `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` may occur 

**Eligibility criteria**

For an ML Node to be eligible for PoC v2 weight assignment, both conditions must be met:

- The node serves `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- The node runs a PoC v2–compatible image:
    - ghcr.io/product-science/mlnode:3.0.12-post1 
    - ghcr.io/product-science/mlnode:3.0.12-post1-blackwell 

**Reward flow correction for cPoC cases**

In cases where rewards are reduced or excluded due to cPoC penalties, the unaccounted portion is transferred to the Community pool. Previously, such rewards were redistributed among other participants.

**Additional protocol updates**

- Transfer Agent roles are restricted to a [defined](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#transfer-agent-whitelist) `allowlist` for the initial phase
- Nodes that participated in PoC generation while ignoring PoC validation have been removed from [the participant](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#suspicious-participant-removal) `allowlist` 
- [Guardian weights](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#guardian-tiebreaker-for-poc-v2-voting) are applied as a deterministic fallback when PoC v2 validation vote thresholds are not reached 

Additional details for these changes are available in the governance artifacts: [https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9) 

**Host preparation**

Hosts are encouraged to verify that all ML Nodes:

- are configured to serve the supported model `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` only
- images are updated to a PoC v2–compatible version

Guidance on switching ML Nodes to `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, upgrading ML Node images, and removing other models is available in [the FAQ](https://gonka.ai/FAQ/#how-to-switch-to-qwenqwen3-235b-a22b-instruct-2507-fp8-upgrade-ml-nodes-and-remove-other-models).

**How to vote**

Proposal details and voting are available via `inferenced`. Any active node can be used. Available nodes include:

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [http://node3.gonka.ai:8000](http://node3.gonka.ai:8000)
- [https://node4.gonka.ai](https://node4.gonka.ai)

Cast your vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=https://node4.gonka.ai/
./inferenced tx gov vote 26 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
To check the voting status:
```
export NODE_URL=https://node4.gonka.ai/
./inferenced query gov votes 26 -o json --node $NODE_URL/chain-rpc/
```
**Deadlines**

- Voting ends: February 1st, 2026, at 22:02:58 UTC
- Upgrade height: 2451000.
- Estimated upgrade time: February 2nd, 2026, at 05:10:00 UTC

Hosts are encouraged to review the proposal on [GitHub](https://github.com/gonka-ai/gonka/pull/668) and participate in the vote.

**Attention**

- Please plan to be online during the upgrade window so that any follow-up steps or mitigation instructions can be applied promptly, if needed.
- During upgrades, Cosmovisor creates a full state backup in the `.inference/data` directory. Ensure sufficient disk space is available before the upgrade. Guidance on safely removing old backups from the `.inference` directory is available in [the documentation](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory).
- If `application.db` occupies a significant amount of disk space, the cleanup techniques described [here](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) may be applied.
- After the upgrade, Postgres is available as an option for local payload storage.

## January 29, 2026

**PoC validation participation notice**

During the latest epoch, a large number of ML Nodes did not receive PoC weight.
Analysis shows that this was caused by insufficient participation in PoC validation. In multiple cases, participants published nonces, but validation was either not performed or performed at a level significantly below protocol requirements.
The following table shows participants who had a weight in the previous epoch, submitted PoC nonces in the current epoch, but either missed PoC validation phase or insufficiently participated in it: [https://docs.google.com/spreadsheets/d/17agQXP77lATT2bNK12OEOzek5wNSptN2ktiSag3QXB0/](https://docs.google.com/spreadsheets/d/17agQXP77lATT2bNK12OEOzek5wNSptN2ktiSag3QXB0/)

Their total weight was about 36%. Together with participants who did not participate in PoC at all, the total weight of those with no or low participation in PoC validation reached about 48%, which is critically high.
If your node appears in this table with 0 in `validated`, please review your PoC validation logs and configuration to ensure validation is running as expected.

This notebook shows the process that was used to assemble the table above: [https://github.com/gonka-ai/gonka/blob/gm/debug-155-1/debug-validation.ipynb](https://github.com/gonka-ai/gonka/blob/gm/debug-155-1/debug-validation.ipynb).

## January 29, 2026 

**UPGRADE EXECUTED: v0.2.8 is Now Live on Mainnet**

The on-chain governance vote for Upgrade Proposal v0.2.8 has concluded. The proposal has been APPROVED and successfully executed on the mainnet. 
This upgrade implements the PoC v2 architecture, streamlines model support, and applies critical security and reliability fixes.

**Key Changes Now Active**

**PoC v2 Core Integration**

- vLLM Integration: PoC is integrated directly into vLLM, enabling an immediate switch from inference to PoC without offloading the model.
- MMR Commitments: Artifact storage is migrated off-chain using Merkle Mountain Range commitments; only `root_hash` and `count` are recorded on-chain.,
- Dual-Mode Migration: Support for V1 (regular PoC) and V2 (Confirmation PoC) tracking is active.

**Model Availability Updates**

The supported model set is now restricted. All previously supported models are removed from the active set except:

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`

**Security & Reliability Improvements**

- SSRF & DoS: Validation of `InferenceUrl` to reject internal IPs and addition of timeouts to prevent request hangs.
- Vote Flipping: Rejection of duplicate PoC validations to prevent overwriting.
- Auth Bypass: Binding of `epochId` to signatures for validation against the correct epoch.

**Host Requirements for PoC v2 Eligibility**

Eligibility for PoC v2 participation requires Hosts to complete the following:

- Model Configuration: Configure the ML node to serve `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- ML Node Upgrade: Utilize a version supporting PoC v2:
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

!!! note 
    Nodes failing to meet both conditions will be ineligible for PoC v2 participation once the network transitions to a single-model configuration. Transition to PoC v2 for weight assignment remains subject to observational adoption thresholds and subsequent governance.

**Maintenance & Operations**

- Cosmovisor: Node and API binary updates are handled automatically. Existing Hosts do not need to perform manual updates on running containers.
- Disk Space: Cosmovisor creates a full state backup in the `.inference/data` directory. Ensure 250+ GB of free space is available.
- Postgres: Local payload storage via Postgres is now available for configuration post-upgrade.

Monitoring node status and Discord communication is advised during the post-upgrade window to ensure stability.

## January 28, 2026

**How to switch to `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, upgrade ML Nodes, and remove other models?**

This guide explains how Hosts should update their ML Nodes in response to changes in v0.2.8 model availability and the upcoming PoC v2 update. ML Node configuration compliance with PoC v2 is observed starting Epoch 155. Hosts are encouraged to review and prepare their ML Node configuration before that point. Migration to PoC v2 can be scheduled after epoch 155. After the migration phase, weights from ML Nodes that do not meet the configuration requirements may not be counted. 

**1. Background: model availability changes (upgrade v0.2.8)**

As part of the v0.2.8 upgrade, the active model set has been updated.

**Supported models (active set)**

Only the following models remain supported:

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`
  
`Qwen/Qwen3-32B-FP8` is supported during the migration period, but does not contribute to PoC v2 readiness or weight assignment. Participation in PoC v2 requires serving `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`.

**Removed models**

All previously supported models are removed from the active set and must not be served.

**3. PoC v2 readiness criteria (Important)**

Successful participation in the PoC v2 transition requires both of the following:

- All your ML Nodes serve Qwen/Qwen3-235B-A22B-Instruct-2507-FP8. This is the only model that contributes to PoC v2  weight.
- All your ML Nodes are upgraded to a PoC v2–compatible image:
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

!!! note "Important"

    - Serving the correct model without upgrading the ML Node is not sufficient.
    - Nodes that do not meet both conditions will not be eligible once the network switches to a single-model configuration.
    - The ML Node upgrade must be completed before the migration is finished and PoC v2 is activated through a separate governance proposal following the v0.2.8 upgrade.
    - The v0.2.8 upgrade itself does not enable PoC v2.

**3. Check ML Node allocation status (recommended safety step)**

Before changing models, you should inspect the current ML Node allocation. Query your Network Node admin API:
```
curl http://127.0.0.1:9200/admin/v1/nodes
```
Look for the field:
```
"timeslot_allocation": [
  true,
  false
]
```
Interpretation:

- First boolean: Whether the node is serving inference in the current epoch
- Second boolean: Whether the node is scheduled to serve inference in the next PoC

**Recommended behavior**

- Prefer changing the model only on nodes where the second value is `false`
- This reduces risk while PoC v2 behavior is still being observed
- Gradual rollout across epochs is encouraged

**4. Update models for ML Nodes: keep the supported model only**

Pre-download model weights (recommended). To avoid startup delays, pre-download weights into `HF_HOME`:
```
mkdir -p $HF_HOME
huggingface-cli download Qwen/Qwen3-235B-A22B-Instruct-2507-FP8
```
Use ML Node Management API to switch ML Node to a supported model (`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`).

For example:
```
curl -X PUT "http://localhost:9200/admin/v1/nodes/node1" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "node1",
    "host": "inference",
    "inference_port": 5000,
    "poc_port": 8080,
    "max_concurrent": 800,
    "models": {
      "Qwen/Qwen3-235B-A22B-Instruct-2507-FP8": {
        "args": [
          "--tensor-parallel-size",
          "4",
          "--max-model-len",
          "240000"
        ]
      }
    }
  }'
```
Changes applied via the Admin API will replace model for the next epoch [https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode)

!!! note 

    `node-config.json` is used only on the first launch of the Network Node API or when the local state/database is removed. Edit it for a fresh restart. For existing nodes, model updates should be performed via the Admin API. 

**5. Upgrade the ML Node image (required for PoC v2)**

Edit `docker-compose.mlnode.yml` and update the ML Node image:

Standard GPUs
```
image: ghcr.io/product-science/mlnode:3.0.12
```
NVIDIA Blackwell GPUs
```
image: ghcr.io/product-science/mlnode:3.0.12-blackwell
```
Apply changes and restart services. From `gonka/deploy/join`:
```
source config.env
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml pull
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml up -d
```

**6. Verify model serving (applied at the next epoch)**

Confirm the ML Node is serving `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` only, which is the only model used for PoC v2 weights and future weight assignment:
```
curl http://127.0.0.1:8080/v1/models | jq
```
Optionally re-check node allocation:
```
curl http://127.0.0.1:9200/admin/v1/nodes
```

!!! note "Governance and PoC v2 activation notes"
    PoC v2 is introduced in stages, not activated all at once.

    **Stage 1. Observation (current state after v0.2.8)**
    
    After the v0.2.8 upgrade, PoC v2 logic is available but not active for weight assignment.
    
    During this stage:
    
    - Hosts are able to serve `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` or `Qwen/Qwen3-32B-FP8`
    - Hosts must switch their ML Nodes to serve `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` and upgrade them to PoC v2-compatible versions in order to contribute to PoC v2 weight.
    - The network observes adoption to assess Host readiness for moving to PoC v2 weights.
    
    **Stage 2. Governance proposal (optional, future)**
    
    Once a sufficient level of adoption among active Hosts is observed (approximately 50%):
    
    - A separate governance proposal may be submitted
    - This proposal may request approval to activate PoC v2 and use PoC v2 for weight assignment
    
    The adoption threshold is observational only and does not trigger any automatic changes.
    
    **Stage 3. Activation (only after governance approval)**
    
    PoC v2 becomes the active method of weight assignment only if and when the governance proposal is approved by the chain.
    Until this proposal is approved:
    
    - PoC v2 remains inactive for weight assignment
    - The existing PoC mechanism continues to be used to determine weight

**Summary checklist**

Before PoC v2 activation, ensure that:

- ML Node serves `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- All other models are removed from the configuration
- ML Node image is 3.0.12 (or 3.0.12-blackwell)

## January 28, 2026

The on-chain governance process for the v0.2.8 upgrade proposal is nearing its conclusion.

**Upgrade details**

- Upgrade height: block 2387000
- Estimated time: January 29th, 2026, at 06:30:00 UTC

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.8/bin \
              .inference/cosmovisor/upgrades/v0.2.8/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.8-post1/decentralized-api-amd64.zip" && \
echo "45f28afba4758e54988f61cc358f0ad683e7832ab121ccd54b684fe4c9381a75 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.8/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.8/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.8/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.8-post1/inferenced-amd64.zip" && \
echo "f0f2e3ee8760e40a78087c98c639a7518bf062138141ed4aec2120f5bc622a67 inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.8/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.8/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.8/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.8/bin/inferenced && \
echo "421a761f3a7037d72ee0bd8b3f50a744349f717439c7e0fee28c55948dae9a7c .dapi/cosmovisor/upgrades/v0.2.8/bin/decentralized-api" | sudo sha256sum --check && \
echo "308c63c7bda4fb668632ac3e13f3f6cccacf54c563c8e9fd473bcb48c7389fe0 .inference/cosmovisor/upgrades/v0.2.8/bin/inferenced" | sudo sha256sum --check
```

## January 27, 2026

**v0.2.8 Upgrade Proposal Enters Governance**

The upgrade proposal for the next on-chain software version v0.2.8 has now been published on-chain and is open for voting!
Your review and vote are critical to ensuring the network's stability and future capabilities.

**Key changes in v0.2.8**

**PoC v2 (Core upgrade)**

- Integrates PoC directly into vLLM, enabling an immediate switch from inference to PoC without offloading the model or loading a separate PoC model.
- Migrates artifact storage off-chain using MMR (Merkle Mountain Range) commitments - only root_hash and count are recorded on-chain.
- Includes dual-mode migration strategy: V1 for regular PoC, V2 tracking for Confirmation PoC during rollout.

**Model availability changes**

As part of the v0.2.8 upgrade, the set of supported models is updated. All previously supported models are removed from the active set, except for:

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`
  
Successful participation in the PoC v2 using `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`, together with the required ML Node version, is used to assess readiness for the PoC v2 transition. Once a sufficient level of adoption (~50%) among active Hosts is observed, a separate governance proposal may be submitted to approve and activate the PoC v2 for assigning weights. This threshold is observational and does not trigger any automatic network changes.

After the next network step is approved through governance, the network will temporarily support only `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`.

**Security, correctness, and reliability improvements**

- SSRF & DoS: Validates InferenceUrl to reject internal IPs and adds timeouts to prevent request hangs.
- Vote Flipping: Prevents overwriting of PoC validations by rejecting duplicates.
- PoC Exclusion: Fixes getInferenceServingNodeIds to correctly exclude inference-serving nodes.
- Auth Bypass & Replay: Binds epochId to signatures and validates authorization against the correct epoch.

Due to the volume of changes, only selected items are highlighted here. A comprehensive list of additional updates and fixes is available in the [GitHub pull request.](https://github.com/gonka-ai/gonka/pull/539)

**Host action required**

To participate in the PoC v2 transition, Hosts must complete both of the following steps:

- Verify that your ML node is configured to serve `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- Upgrade the ML Node to a version that supports PoC v2:
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

Serving `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` without upgrading the ML node is not sufficient for PoC v2 participation. Nodes that do not meet both conditions will not be considered eligible for PoC v2 participation once the network switches to the single-model configuration. The ML Node upgrade must be completed before PoC v2 is fully enabled through governance.

**How to vote**

You can fetch the proposal details and cast your vote using the `inferenced` command. Please note that any active node can be used to query or cast a vote. Currently available nodes include:

- [http://node1.gonka.ai:8000/](http://node1.gonka.ai:8000/)
- [http://node2.gonka.ai:8000/](http://node2.gonka.ai:8000/)
- [http://node3.gonka.ai:8000/](http://node3.gonka.ai:8000/)
- [https://node4.gonka.ai/](https://node4.gonka.ai/)
  
To check the voting status:
```
export NODE_URL=https://node4.gonka.ai/
./inferenced query gov votes 25 -o json --node $NODE_URL/chain-rpc/
```

To vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=https://node4.gonka.ai/
./inferenced tx gov vote 25 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

**Deadlines**

- Voting ends at January 29th, 2026, at 03:02:20 UTC.
- Upgrade is proposed on block 2387000. The estimated time of this block is January 29th, 2026, at 06:30:00 UTC.

Please take a look and vote if you're a host.

**ATTENTION 1:** Please plan to be online during the upgrade window, so any follow-up steps or mitigation instructions can be applied promptly if needed.

**ATTENTION 2:** During upgrades, Cosmovisor creates a full state backup in the `.inference/data directory`. Please ensure sufficient disk space is available. Instructions on safely removing old backups from the `.inference` directory are available [here](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory). If `application.db` occupies a significant amount of disk space, the cleanup techniques described [here](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) can be used.

**Note:** After the upgrade, Postgres can be configured as storage for local payloads.

## January 19, 2026

**Proposal Update: Stabilization Period Extension Approved**

The recent governance vote regarding the Stabilization Period Extension has successfully passed. The stabilization period is now officially extended to allow for additional testing and network upgrades.

**ACTION ITEM FOR HOSTS**

With the extension confirmed, please use this time to prepare your setups for the new PoC requirements.

- Model Update: Please switch your ML Nodes to the `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` model.
- Gradual Rollout: If you operate multiple ML Nodes, you are encouraged to perform these updates gradually across multiple epochs.

**How to update**

Instructions for updating an existing ML Node can be found here: [https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode)

## January 16, 2026

**Stabilization Period Extension**

A new governance vote is currently active.

The proposal extends the current stabilization period by approximately two weeks. The extended period is intended for additional testing related to upcoming PoC changes and associated network upgrades. More details about new PoC development progress are available here: [https://github.com/gonka-ai/gonka/blob/gm/poc-status/proposals/governance-artifacts/poc-update-status.md](https://github.com/gonka-ai/gonka/blob/gm/poc-status/proposals/governance-artifacts/poc-update-status.md).

The extension also provides time for Hosts to prepare their setups for the new PoC requirements, including switching their ML Nodes to the `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` model. Instructions for updating an existing ML Node are available here: [https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode). Hosts who operate multiple ML Nodes are encouraged to perform updates gradually across multiple epochs.

**Scope of the Vote**

If approved, the network will continue to operate temporarily under the existing `allowlist` (comprising Hosts who have not demonstrated non-standard hardware behaviour). 

The Developers `allowlist` is extended by the same offset and will remain in effect until block 2459375.

Hosts not included in the `allowlist` will remain unable to participate in PoC during the extended stabilization period, which will conclude at block 2443558.

**Reproducibility and methodology**

The `allowlist` is:

- available here: [https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)
- derived from publicly observable on-chain data using a predefined set of hardware configuration patterns. These patterns are evaluated using open-source scripts available here:[https://github.com/product-science/filter](https://github.com/product-science/filter)

**Execution characteristics**

- The `allowlist` extends automatically if the proposal is approved.
- No software upgrade is needed.
- Further adjustments, if needed, remain subject to governance.

**After the stabilization window**

The `allowlist` has a fixed expiration and does not persist beyond the extended stabilization window. Once the `allowlist` expires at block 2443558:

- The network reverts to the standard participation rules in effect prior to the stabilization period, or
- Any alternative configuration must be defined through a separate governance decision.

**How to vote**

You can fetch the proposal details and cast your vote using the `inferenced` command.

Please note that any active node can be used to query or cast a vote. Currently available nodes include:

- http://node1.gonka.ai:8000/ 
- http://node2.gonka.ai:8000/
- http://node3.gonka.ai:8000/ 
- https://node4.gonka.ai/ 

To check the voting status:
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 22 -o json --node $NODE_URL/chain-rpc/
```

To vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced tx gov vote 22 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

**Next steps after the vote**

This process is handled entirely through governance and does not require a software upgrade.

**Timeline and deadlines**

Voting ends: January 18th, 2026, at 05:28:01 UTC.

`Allowlist` expiration: Automatically at block 2443558.

## January 10, 2026

**Temporary participant `allowlist` correction**

A new governance vote is currently active. It corrects a filtration edge case by adding several addresses to the [allowlist](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv) that were previously filtered out due to empty hardware names while having zero ML Node weight. The proposal also adds a small number of developer accounts to the allowed developers list and aligns the expiration of the `allowlist` with the participant registration cut-off at block 2,222,222.
All participation logic remains unchanged. This proposal only resolves a minor issue in the existing filtration logic.

**Reproducibility and methodology**

The `allowlist` is derived from publicly observable on-chain data using a predefined set of hardware configuration patterns. These patterns are evaluated using open-source scripts available here: [https://github.com/product-science/filter](https://github.com/product-science/filter) 

The `allowlist` is available here: [https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv) 

**How to vote**

You can fetch the proposal details and cast your vote using the `inferenced` command.

Please note that any active node can be used to query or cast a vote. Currently available nodes include:

- http://node1.gonka.ai:8000/
- http://node3.gonka.ai:8000/
- https://node4.gonka.ai/
  
To check the voting status:
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 21 -o json --node $NODE_URL/chain-rpc/
```

To vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced tx gov vote 21 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

**Next steps after the vote**

This process is handled entirely through governance and does not require a software upgrade.

**Timelines and deadlines**

Voting ends: January 12th, 2026, at 06:04:14 UTC.

`Allowlist` expiration: Automatically at block 2,222,222.

## January 10, 2026

**Temporary participant `allowlist` approved. Activates in Epoch 135**

The on-chain governance vote for the temporary participant `allowlist` for the stabilization period has concluded.

The proposal has been approved. This proposal defines a temporary `allowlist` reflecting participants whose behavior has remained consistent across recent epochs.

**Key changes now active**

1) The network will operate with an `allowlist` composed of participants who, across multiple epochs:
   
- Reported hardware characteristics matching commonly observed configuration patterns (the list of filtered non-standard configuration strings is available here: [https://github.com/product-science/filter/blob/main/filter_strings.txt](https://github.com/product-science/filter/blob/main/filter_strings.txt))
- Demonstrated PoC weight not exceeding 150% of the weight observed for comparable hardware
  
2) Participants that previously exhibited consistent deviations from these patterns are excluded from the `allowlist` until the stabilization window concludes at block 2,222,222.

**Execution characteristics**

- The `allowlist` becomes active starting from the next epoch (Epoch 135)
- The activation occurs during the first PoC of Epoch 135
- No software upgrade is required
- From that point, the `allowlist` remains in effect up to and including block 2,222,222

**Reproducibility and methodology**

- The `allowlist` is derived exclusively from publicly observable on-chain data
- Hardware descriptors are evaluated against a predefined set of configuration patterns using open-source scripts: [https://github.com/product-science/filter](https://github.com/product-science/filter) 
- The resulting `allowlist` is published here: [https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)

**Next Steps**

No action is required from hosts.

## January 8, 2026

**TIME IS NOW: Temporary Participant `Allowlist` for Stabilization Period**

A new governance vote is currently active following the successful adoption of the patch that resolved the PoC-related consensus failure.

With normal block production restored, the network is entering a short stabilization period ahead of further growth.

This vote defines a participant's `allowlist` ([https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)) for the stabilization window, reflecting the set of participants whose behavior has remained consistent with network expectations.

**Scope of the Vote**

If approved, the network will temporarily operate with an `allowlist` comprising participants who have not demonstrated non-standard hardware behavior in previous epochs. In practice, the `allowlist` corresponds to participants for whom, across multiple epochs:

- Reported hardware characteristics were evaluated against a predefined set of commonly observed hardware configuration patterns, used to identify deviations and inconsistencies (the exact list of non-standard configuration strings is available here: [https://github.com/product-science/filter/blob/main/filter_strings.txt](https://github.com/product-science/filter/blob/main/filter_strings.txt)), and
- Observed PoC weight stayed below 150% of the weight demonstrated by other participants using comparable hardware.
Participants that previously exhibited persistent deviations from these patterns are not part of the `allowlist` until the stabilization window concludes at block 2222222.

**Reproducibility and methodology**

The `allowlist` is derived from publicly observable on-chain data using a predefined set of hardware configuration patterns. These patterns are evaluated using open-source scripts available here: [https://github.com/product-science/filter](https://github.com/product-science/filter)

The `allowlist` is available here: [https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)

**Execution characteristics**

- The `allowlist` takes effect automatically if the proposal is approved.
- No software upgrade is needed.
- The `allowlist` becomes active during the next PoC following a successful vote, expected at block: 2089140.
- From that point, the `allowlist` remains in effect up to and including block ​​2222222.
- Further adjustments, if needed, remain subject to governance.

**After the stabilization window**

The `allowlist` is defined with a fixed expiration and does not persist beyond the stabilization window. Once the `allowlist` expires at block 2222222:

- The network reverts to the standard participation rules in effect prior to the stabilization period, or
- Any alternative configuration must be defined through a separate governance decision.

**How to Vote**

You can fetch the proposal details and cast your vote using the `inferenced` command.
Please note that any active node can be used to query or cast a vote. Currently available nodes include:

- http://node1.gonka.ai:8000/
- http://node2.gonka.ai:8000/
- https://node4.gonka.ai/

To check the voting status:
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 20 -o json --node $NODE_URL/chain-rpc/
```

To vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced tx gov vote 20 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```
**Next steps after the vote**

This process is handled entirely through governance and does not require a software upgrade.

**Timelines and Deadlines**

- Voting ends: January 10th, 2026, at 06:46:52 UTC.
- `Allowlist` activation: After the next PoC execution at block 2089140.
- `Allowlist` expiration: Automatically at block 2222222.
  
Please take a look and vote if you're a host.

## January 8, 2026

**Network Update — Consensus Restored**

Following the deployment of the patch, network consensus has stabilized and is now operating within normal parameters.

## January 8, 2026

**Network Update — Patch Ready for Deployment**

The patch addressing the recent consensus failure observed during PoC is now available.

[GUIDE](https://gonka.ai/FAQ/#upgrade-v027)

To restore reliable consensus progress, installation of the patch by **at least 67%** of active network power is required.

Until this threshold is reached, consensus advancement may remain unstable.

**Hosts are encouraged to apply the patch promptly and remain online after upgrading.
Further instructions will be shared if necessary.**

## January 8, 2026

**Network Update — Follow-Up**

The patch addressing the recent consensus issue is ready, and detailed instructions will be shared shortly.
Participation from every active Host is critical for the network to move forward and restore normal operation. Please stay online and be ready to apply the update once the instructions are published.

## January 8, 2026

**Network Update — Consensus Failure During PoC**

During the Proof-of-Compute (PoC), a consensus failure was observed on the network.
The issue has been identified, and a patch is being prepared to address the root cause. Further instructions and technical details will be shared shortly.
Hosts are advised to stay online and monitor updates, as follow-up actions may be required once the patch is released.

## January 8, 2026

**v0.2.7 Upgrade Proposal: Genesis Validator Enhancement Live on Mainnet**

The on-chain governance vote for the v0.2.7 Upgrade Proposal: Genesis Validator Enhancement has concluded; the proposal has been APPROVED and successfully deployed on the mainnet.

**Key Changes Now Active:**


**Genesis Validator Enhancement (temporary)**

- Temporary reactivation of the Genesis Validator Enhancement — a previously used limited in duration defensive mechanism proposed to be reactivated.
- Consensus protection during network growth. During its prior operation:
    - Three Guardian validators collectively held approximately 34% of consensus voting power
    - No additional rewards were granted to Guardian validators
    - This configuration helped prevent consensus stalls in edge cases
- The Genesis Validator Enhancement will be deactivated automatically when both of the following conditions are satisfied:
    - total network power reaches 15.000.000.
    - block 3.000.000 is reached

**Protocol stability fixes (network-wide)**

This upgrade formalizes critical fixes that were previously distributed via a manual API update and are already in use on the network. These fixes:

- address incorrect accounting of failed inference requests (including cases where requests in unsupported formats were processed but not marked as completed) 
- improve resilience around failed inference handling
- introduce batching for `PoCBatch` and `PoCValidation` transactions. 

By including them here, the behavior becomes a protocol-level rule applied consistently across the network.

**Temporary participation and execution limitations**

- Host-level registration: Registration of new Hosts will be halted until block 2.222.222 (approximately two weeks from now). This measure is intended to stabilize the network and prepare it for further growth. 
- Developer-lever registration. Registration of new developer addresses will be paused during the stabilization period.  A predefined `allowlist` of developer addresses becomes effective immediately. Developer addresses included in the allowlist will be able to perform inference execution during this period. All limitations applicable to developer addresses, including developer-level registration and inference execution, will remain in effect until block 2.294.222 (approximately 19 days).

**Governance-controlled mechanism** 

Preparatory changes included in this upgrade enable future governance-based control over participant onboarding and inference execution without requiring an additional software upgrade. No such governance-activated constraints are enabled as part of this proposal, subject to additional governance vote.

**Epoch 117 rewards distribution**

This proposal covers two reward distributions related to chain halt (epoch 117):

- Nodes that were active during Epoch 117 but did not receive their epoch reward will receive the missed reward for that epoch.
- All nodes that were active during Epoch 117 will receive an additional payout equal to 1.083× the Epoch 117 reward, applied uniformly across all eligible nodes, including those that received the original reward.

**Note on duration and enforcement**

All protections reactivated or introduced by this upgrade are temporary and do not require manual governance intervention for removal.

**Next Steps:**

- No further actions are required by hosts.
- Cosmovisor creates a full backup in the `.inference` state folder whenever it performs an update. To safely run the update, it is recommended to have 250+ GB of free disk space. [Read here](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory) how to safely remove old backups from the `.inference` directory.

**Notes:**

- Full technical details of the Genesis Validator Enhancement are available here:
[https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection](https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection)
- Full Technical Review (GitHub PR): [https://github.com/gonka-ai/gonka/pull/503](https://github.com/gonka-ai/gonka/pull/503)  

## January 7, 2026

The upgrade proposal for version **v0.2.7** has been approved through on-chain governance.

**Upgrade Details**

- Upgrade height: block 2.054.000
- Estimated time: January 8, 2026, at 08:10:00 UTC.

Pre-downloading binaries in advance may help avoid relying on GitHub availability during the upgrade window.

```
# 1. Create Directories
sudo mkdir -p .dapi/cosmovisor/upgrades/v0.2.7/bin \
              .inference/cosmovisor/upgrades/v0.2.7/bin && \

# 2. DAPI: Download -> Verify -> Unzip directly to bin -> Make Executable
wget -q -O decentralized-api.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.7/decentralized-api-amd64.zip" && \
echo "03555ba60431e72bd01fe1fb1812a211828331f5767ad78316fdd1bcca0e2d52 decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.7/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api && \
echo "DAPI Installed and Verified" && \

# 3. Inference: Download -> Verify -> Unzip directly to bin -> Make Executable
sudo rm -rf inferenced.zip .inference/cosmovisor/upgrades/v0.2.7/bin/ && \
wget -q -O inferenced.zip "https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.7/inferenced-amd64.zip" && \
echo "b7c9034a2a4e1b2fdd525bd45aa32540129c55176fd7a223a1e13a7e177b3246 inferenced.zip" | sha256sum --check && \
sudo unzip -o -j inferenced.zip -d .inference/cosmovisor/upgrades/v0.2.7/bin/ && \
sudo chmod +x .inference/cosmovisor/upgrades/v0.2.7/bin/inferenced && \
echo "Inference Installed and Verified" && \

# 4. Cleanup and Final Check
rm decentralized-api.zip inferenced.zip && \
echo "--- Final Verification ---" && \
sudo ls -l .dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api && \
sudo ls -l .inference/cosmovisor/upgrades/v0.2.7/bin/inferenced && \
echo "d07e97c946ba00194dfabeaf0098219031664dace999416658c57b760b470a74 .dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api" | sudo sha256sum --check && \
echo "09c0e06f7971be87ab00fb08fc10e21ff86f9dff6fc80d82529991aa631cd0a9 .inference/cosmovisor/upgrades/v0.2.7/bin/inferenced" | sudo sha256sum --check
```
Binaries can be considered successfully installed once all commands complete without errors and the confirmation message is displayed.
```
Inference Installed and Verified
--- Final Verification ---
-rwxr-xr-x 1 root root 224376384 Jan  1  2000 .dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api
-rwxr-xr-x 1 root root 215172352 Jan  1  2000 .inference/cosmovisor/upgrades/v0.2.7/bin/inferenced
.dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api: OK
.inference/cosmovisor/upgrades/v0.2.7/bin/inferenced: OK
```

**ATTENTION**

- Please be online around the upgrade window to follow instructions if issues arise.
- Cosmovisor creates a full backup of the `.inference/data` directory during upgrades. Make sure sufficient disk space is available. If disk usage is high, older backups in `.inference` [can be safely removed. ](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- Large `application.db` files can be reduced using [these techniques.](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)

**Optional: skipping Cosmovisor backup**

Cosmovisor supports skipping the automatic state backup during upgrades by setting the environment variable `UNSAFE_SKIP_BACKUP=true` for the `node` container.

This may reduce disk usage and upgrade time. However, if the upgrade fails, no backup will be available to restore the previous state.

## January 7, 2026

**Important note for Hosts**

There is an option to skip the automatic backup during Cosmovisor upgrades by setting the environment variable `UNSAFE_SKIP_BACKUP=true` for `node` container.
This option is risky - if the upgrade fails, you will not have a backup to restore the state.

## January 6, 2026

**v0.2.7 Upgrade Proposal: Genesis Validator Enhancement Enters Governance**

An on-chain governance proposal related to the Genesis Validator Enhancement has been published and is now open for voting.

Recent network growth has introduced several challenges. Over the past days, the network has experienced multiple issues, some of which appear to be caused by deliberate attempts to disrupt or stress the system. This proposal aims to strengthen network resilience under increased load and adverse conditions through a set of temporary measures.

The Genesis Validator Enhancement was originally introduced during the early stage of the network as a temporary defensive mechanism and was active during the first two months of operation. The proposal now under governance is to temporarily reactivate this existing mechanism in response to current network conditions and activate some additional protective measures.

**Key Changes**

**Genesis Validator Enhancement (temporary)**

- Temporary reactivation of the Genesis Validator Enhancement — a previously used limited in duration defensive mechanism proposed to be reactivated.
- Consensus protection during network growth. During its prior operation:
    - Three Guardian validators collectively held approximately 34% of consensus voting power
    - No additional rewards were granted to Guardian validators
    - This configuration helped prevent consensus stalls in edge cases
- The Genesis Validator Enhancement will be deactivated automatically when both of the following conditions are satisfied:
    - total network power reaches 15.000.000.
    - block 3.000.000 is reached

**Protocol stability fixes (network-wide)**

This upgrade formalizes critical fixes that were previously distributed via a manual API update and are already in use on the network. These fixes:

- address incorrect accounting of failed inference requests (including cases where requests in unsupported formats were processed but not marked as completed) 
- improve resilience around failed inference handling
- introduce batching for `PoCBatch` and `PoCValidation` transactions. 

By including them here, the behavior becomes a protocol-level rule applied consistently across the network.

**Temporary participation and execution limitations**

- Host-level registration: Registration of new Hosts will be halted until block 2.222.222 (approximately two weeks from now). This measure is intended to stabilize the network and prepare it for further growth. 
- Developer-lever registration. Registration of new developer addresses will be paused during the stabilization period.  A predefined `allowlist` of developer addresses becomes effective immediately. Developer addresses included in the allowlist will be able to perform inference execution during this period. All limitations applicable to developer addresses, including developer-level registration and inference execution, will remain in effect until block 2.294.222 (approximately 19 days).

**Governance-controlled mechanism** 

Preparatory changes included in this upgrade enable future governance-based control over participant onboarding and inference execution without requiring an additional software upgrade. No such governance-activated constraints are enabled as part of this proposal, subject to additional governance vote.

**Epoch 117 rewards distribution**

This proposal covers two reward distributions related to chain halt (epoch 117):

- Nodes that were active during Epoch 117 but did not receive their epoch reward will receive the missed reward for that epoch.
- All nodes that were active during Epoch 117 will receive an additional payout equal to 1.083× the Epoch 117 reward, applied uniformly across all eligible nodes, including those that received the original reward.

**Note on duration and enforcement**

All protections reactivated or introduced by this upgrade are temporary and do not require manual governance intervention for removal.

**How to Vote**

You can fetch the proposal details and cast your vote using the `inferenced` command.

To check the voting status:
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 19 -o json --node $NODE_URL/chain-rpc/
```

To vote ( `yes` , `no` , `abstain` , `no_with_veto` ):
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced tx gov vote 19 yes \
--from <cold_key_name> \
--keyring-backend file \
--unordered \
--timeout-duration=60s --gas=2000000 --gas-adjustment=5.0 \
--node $NODE_URL/chain-rpc/ \
--chain-id gonka-mainnet \
--yes
```

**Timelines and Deadlines**

- Voting ends: January 8th, 2026, at 04:23:14 UTC.
- Upgrade proposed at block: 2.054.000.
- Estimated upgrade time: January 8, 2026, at 08:10:00 UTC.

**ATTENTION HOSTS**

**Attention 1**

Please review the proposal and vote if you are a host.
Be online around the upgrade window to follow instructions if issues arise.

**Attention 2**

Cosmovisor creates a full backup in the `.inference/data` state folder whenever it performs an update, please make sure your disk has enough space. Read [here](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory) how to safely remove old backups from the `.inference` directory.
If your `application.db` takes a lot of space you can use techniques from [here](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) to clean it up.

**Reference**

Full technical details of the Genesis Validator Enhancement are available here:
[https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection](https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection)

Full Technical Review (GitHub PR): [https://github.com/gonka-ai/gonka/pull/503](https://github.com/gonka-ai/gonka/pull/503)  

## January 5, 2026
A higher-than-usual missed inference rate is currently observed on the network.
In many cases, this is caused by a bug where inference requests in an unsupported format were not marked as completed, even though the request itself was processed. The following update addresses this behavior.

Reference: [https://github.com/gonka-ai/gonka/pull/517](https://github.com/gonka-ai/gonka/pull/517) 

This `API` version improves resilience around failed inference handling and reduces missed inference accounting issues. It also introduces batching for PoCBatch and PoCValidation transactions.

**Upgrade timing**

Applying the update is safe when Confirmation PoC is not active.

To verify the current state:
```
curl "http://136.243.34.19:8000/v1/epochs/latest" | jq '.is_confirmation_poc_active'
```
Outside of Confirmation PoC, this value should return `false` .

**Installation**

Download and install the new binary, then restart the `API` container:
```
# Download Binary
sudo rm -rf decentralized-api.zip .dapi/cosmovisor/upgrades/v0.2.6-post12/ .dapi/data/upgrade-info.json
sudo mkdir -p  .dapi/cosmovisor/upgrades/v0.2.6-post12/bin/
wget -q -O  decentralized-api.zip 'https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.6-post12/decentralized-api-amd64.zip' && \
echo "f0d1172a90ca4653035e964abe4045f049d03d6060d6519742110e181b1b2257  decentralized-api.zip" | sha256sum --check && \
sudo unzip -o -j  decentralized-api.zip -d .dapi/cosmovisor/upgrades/v0.2.6-post12/bin/ && \
sudo chmod +x .dapi/cosmovisor/upgrades/v0.2.6-post12/bin/decentralized-api && \
echo "API Installed and Verified"


# Link Binary
echo "--- Final Verification ---" && \
sudo rm -rf .dapi/cosmovisor/current
sudo ln -sf upgrades/v0.2.6-post12 .dapi/cosmovisor/current
echo "4672a39c3a3a0a2c21464c227a3f36e9ebf096ecc872bf9584ad3ea632752a3e .dapi/cosmovisor/current/bin/decentralized-api" | sudo sha256sum --check && \


# Restart 
source config.env && docker compose up api --no-deps --force-recreate -d
```
