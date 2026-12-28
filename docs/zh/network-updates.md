# 公告

!!! note "关于本页面"

    本页面由社区成员维护和更新。

    要发布公告，例如您发起的治理投票，请在 gonka-docs 仓库中打开一个拉取请求：[https://github.com/gonka-ai/gonka-docs](https://github.com/gonka-ai/gonka-docs)

    本页面内容不保证完整。如需最新信息，包括治理投票的启动及其当前状态，请参考链上数据或查看可用的浏览器和仪表板。

## 2026年12月28日

**Decode PoC：投票已开放**

[提案 127，激活 Decode PoC](https://node3.gonka.ai/dashboard/gonka/gov/127)

提案 127 将 Decode PoC 设为常规 PoC 和确认 PoC 的主要方案，并将所有模型的权重乘数设为 1.2。

Decode PoC 目前已在每个纪元的首个确认 PoC 中作为试验运行，且不影响权重。若提案通过，解码结果将计入权重。

**主机，需完成两项操作：**

1. 投出您的选票（参见下方 **如何投票**）。投票将于 2026 年 12 月 30 日 05:06 UTC 关闭。
2. 现在将您的 MLNode 切换至 sigma5，以便利用剩余的试验机会检查您的节点是否通过。若提案通过，您的 MLNode 必须在批准后首个常规 PoC 之前运行支持 Decode PoC 的镜像。
    - NVIDIA 驱动 580 或更高版本：`ghcr.io/gonka-ai/mlnode:4.0.0-sigma5`
    - NVIDIA 驱动低于 580：`ghcr.io/gonka-ai/mlnode:4.0.0-sigma5-cu12`

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅 [指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将治理投票权限从冷密钥授予热密钥。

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

您可以在投票关闭前更改投票，以最后一次投票为准。

**截止日期**

- 投票结束：2026 年 12 月 30 日 05:06 UTC / 2026 年 12 月 29 日 21:06 PST

## 2026年12月17日

**升级已执行：v0.2.17 已上线主网**

关于 [升级提案 v0.2.17](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/proposals/governance-artifacts/update-v0.2.17/README.md)（提案编号 124）的链上治理投票已结束。

该提案已获批准，并于 2026 年 12 月 17 日 UTC 时间约 13:38 在区块 7585000 成功执行升级。区块生产于约 13:42 UTC 恢复，网络现已正常出块。

**变更内容**

- **Decode PoC 试验。** 每个纪元的首个确认 PoC 现在也会运行解码作为试验。常规 PoC 和奖励权重仍保持为预填充。另一项独立的治理提案将使解码成为主要方案。
- **安全修复**：修复了 Cosmos SDK、CometBFT 和 CosmWasm 的安全问题，以及 v0.2.16-post4 和 v0.2.16-post5 的所有修复，还包括临时的 BLS/DKG 和桥接修复。
- **合约与 IBC 费用。** 合约和 IBC 交易现在每单位 gas 至少支付 1,000 ngonka，每笔交易的 gas 限额为 10,000,000。
- **注册。** 无资金注册已被弃用。有资金的账户使用 `MsgSubmitNewParticipant` 进行注册。

**操作事项****主机**

1. 确保 `inferenced` 和 `decentralized-api` 均运行 v0.2.17。
2. 设置最新的 MLNode 镜像 `ghcr.io/gonka-ai/mlnode:4.0.0-sigma5`（或 NVIDIA 驱动低于 580 时使用 `4.0.0-sigma5-cu12`），以便您的节点在 Decode PoC 成为主方案时已准备就绪。

**IBC 中继器操作员**

使用至少 1,000 ngonka 的 Gonka gas 价格。低于该 gas 价格的中继交易将被拒绝。

## 2026年12月17日

**升级 v0.2.17：提前下载二进制文件**

v0.2.17 升级提案已通过链上治理，升级现已安排。

- 升级高度：7585000
- 预计升级时间：2026 年 12 月 17 日 UTC 时间约 13:40 / 2026 年 12 月 17 日 PST 时间约 5:40 AM

在当前的区块时间下，升级高度预计将在投票公告之前达到。请为大约UTC时间13:40做好准备。

该提案可在[GitHub](https://github.com/gonka-ai/gonka/blob/f808d831f2d44520f74a4952d7790f5ae259850a/proposals/governance-artifacts/update-v0.2.17/README.md)和[链上](https://node3.gonka.ai/dashboard/gonka/gov/124)查看。

提前预下载二进制文件有助于避免在升级窗口期间依赖GitHub的可用性。

**升级前：**

- 请提前预下载以下两个二进制文件。API将生成新的BLS证明，因此它必须在升级后的首次DKG之前运行v0.2.17版本。
- IBC中继器操作员：请在升级高度之前将Gonka的燃气价格提高到至少1,000 ngonka，否则所有中继交易都将被拒绝。
- Cosmovisor在升级期间会在`.inference/data`目录中创建完整的状态备份；请确保有足够的磁盘空间。有关如何安全删除旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 请确保在升级窗口期间保持在线，以便及时执行任何后续步骤。

请从已包含`.dapi`和`.inference`的目录中运行。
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

## 2026年12月16日

**Gonka v0.2.17 已准备好投票！**

[提案124，升级提案：v0.2.17](https://node3.gonka.ai/dashboard/gonka/gov/124)

**主要功能：解码PoC**

目前，计算证明（PoC）仅衡量预填充阶段，即模型读取提示的阶段。预填充可在牺牲解码阶段（生成响应的阶段）的前提下进行调优。解码PoC衡量解码阶段，因此为快速推理优化的节点也将获得高分。

部署流程：

1. 主机对v0.2.17升级进行投票。
2. 升级后，解码PoC将在每个周期内作为试验运行一次，权重仍保留在预填充上。
3. 一个独立提案将使解码PoC成为主要方案。
4. 从那时起，PoC仅在支持解码PoC的MLNode镜像上运行。

**本升级中的其他内容**

Cosmos SDK、CometBFT和CosmWasm的安全修复，临时的BLS/DKG修复，合约和IBC交易的费用，以及无资金注册的终止。

**IBC中继器操作员：**请在升级高度之前将Gonka的燃气价格提高到至少1,000 ngonka，否则所有中继交易都将被拒绝。

**主机：**设置最新的MLNode镜像，[ghcr.io/gonka-ai/mlnode:4.0.0-sigma5](https://github.com/orgs/gonka-ai/packages/container/package/mlnode)（或`4.0.0-sigma5-cu12`用于NVIDIA驱动程序版本低于580的情况）。

[完整详情及解码兼容性检查](https://github.com/gonka-ai/gonka/pull/2036)。

**请投出您的选票！****如何投票**

如果您无法直接访问拥有投票权的密钥，或希望由其他密钥代表您投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何从冷密钥向热密钥授予治理投票权限。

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

您可以在投票截止前更改您的投票，以最后一次投票为准。

**截止日期**

- 投票结束：2026年12月17日 09:28 UTC / 2026年12月17日 01:28 AM PST
- 提议的升级高度：7585000
- 预计升级时间：2026年12月17日 ~14:10 UTC / 2026年12月17日 ~06:10 AM PST

**注意**

- 请在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解指令。
- 升级期间，Cosmovisor会在`.inference/data`目录中创建完整的状态备份；请确保有足够的磁盘空间。有关安全删除旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。

## 2026年12月9日

**Gonka v0.2.17 已准备好接受[审查](https://github.com/gonka-ai/gonka/pull/2036)！**

它将于周日晚上（UTC）进入治理流程。

**• 解码 PoC**

目前，计算证明仅衡量预填充阶段，即模型读取提示的阶段。预填充可在牺牲解码阶段（生成响应的阶段）的情况下进行调优。解码 PoC 衡量解码，因此针对快速推理进行调优的节点也将获得高分。此次升级中，它作为试验运行，权重仍保留在预填充上。

**• 安全修复**

- Cosmos SDK 和 CometBFT：漏洞修复，以及 CosmWasm 和 IBC 更新。
- BLS/DKG：临时修复。每个 DKG 交易商现在必须证明其承诺，且零份额将被拒绝。
- PoC 验证：单个参与者可提交的验证次数受到限制，且仅限拥有模型投票权的主机提交。

**• 注册**

无资金注册已被弃用。有资金的账户通过 `MsgSubmitNewParticipant` 注册，需支付一次性 500,000 gas 附加费（0.0005 GNK）。

**• 合约和 IBC 费用**

迄今为止，这些交易无需支付费用，且可声明任意 gas 限制。现在，它们每 gas 支付 1,000 ngonka，gas 限制为 10M。

IBC 中继运营商必须在升级高度之前将 Gonka gas 价格提高至至少 1,000 ngonka。否则，所有中继交易将被拒绝。

解码 PoC 的部署方式：

1. 关于 v0.2.17 升级的链上提案。
2. 升级至 v0.2.17。解码 PoC 作为试验运行，每个周期一次，不影响权重。
3. 一个独立提案，将解码 PoC 设为主要方案。
4. 此后，PoC 仅在支持解码 PoC 的 MLNode 镜像上运行。

**主机需要采取的措施：**

- [审查](https://github.com/gonka-ai/gonka/pull/2036) GitHub 上的升级提案并留下您的评论。

## 2026年11月11日

**DevShard 的新版本现已发布，带来** **网络性能、稳定性和安全性的改进。****[v6](https://github.com/gonka-ai/gonka/releases/tag/devshard%2Fv6.0.0) 的新功能****• 吞吐量提高 30–50%：** 在测试网负载测试中，与前一版本相比，每秒持续请求数（RPS）更高。

**• 内存使用：** 稳态内存更低，且追赶过程不再导致内存大幅飙升。

**• 改进的对等通信：** 通过 HTTP/2 实现经过身份验证的对等 gRPC，支持连接复用和 gzip 压缩。

**• 更好的安全性和可靠性：** 按对等节点和按连接的速率限制、安全修复以及扩展的负载测试功能。

**主机需要做什么**

无需立即采取行动。在[治理批准](https://node3.gonka.ai/dashboard/gonka/gov/116)后，versiond 将自动下载并验证新的 DevShard 运行时。

为充分利用 HTTP/2 传输和新的连接级保护，建议主机单独、逐台、在 PoC/cPoC 之外更新其 DevShard 基础设施组件（代理、代理路由器、versiond），并遵循[官方升级指南](https://github.com/gonka-ai/gonka/blob/devshard-0.2.x-v6/devshard/docs/release-0.2.16-v6.md#switching-the-wrapping)。

## 2026年10月17日

**提案通过：动态PoC系数的更宽范围**

关于[提案#115](https://gonka.gg/network/proposals/115)的链上投票已通过。新的允许系数范围已记录在网路参数中：

- `MiniMaxAI/MiniMax-M2.7`：固定为 **0.3024**
- `zai-org/GLM-5.3-Flash`：**0.558–1.556470588235**
- `deepseek-ai/DeepSeek-V4-Flash-0731`：**0.2214–1.2403125**

新配置将在提案执行后的第一个PoC开始时生效。这些是允许的上限；它们不会将每个模型的活跃系数直接设为新上限值。

基础系数每个周期根据上一周期的难度归一化算力份额进行调整。目标份额仍为 **33.34% MiniMax、33.33% GLM 和 33.33% DeepSeek**。通常每个周期基础系数调整幅度为当前值的0.5–5%；当某个模型的份额极低时，协议允许更大的引导步长。

当某个模型的份额超过目标时，超出的PoC权重将按其最小系数计分。这会降低其有效系数，从而减少进一步部署到该模型的激励。

主机仍可自由选择部署哪些模型。在规划变更时，请每周期监控[系数](./host/multi_model_poc.md)和[模型分配](https://gonka.gg/network)。

[规范与过渡模拟](https://github.com/gonka-ai/gonka/blob/559e6fe376764acdf4c03246db7326a978e7431f/proposals/multi-model-poc/dynamic-coeff-init.md)。

## 2026年10月15日

新的治理提案#115已开放投票。
该提案提议扩大GLM-5.3-Flash和DeepSeek-V4-Flash的动态PoC系数范围。

**`zai-org/GLM-5.3-Flash`**
- `coeff_max`：0.682 → 1.556470588235
- `relative_difficulty`：2.668169014084 → 2.9
- `coeff_min`：0.558（保持不变）

**`deepseek-ai/DeepSeek-V4-Flash-0731`**
- `coeff_max`：0.2706 → 1.2403125
- `relative_difficulty`：1.541666666666 → 1.705882352941
- `coeff_min`：0.2214（保持不变）

**MiniMax M2.7保持不变**，其固定系数为0.3024。

[计算与模拟](https://github.com/gonka-ai/gonka/blob/559e6fe376764acdf4c03246db7326a978e7431f/proposals/multi-model-poc/dynamic-coeff-init.md)。

请[审阅提案](https://gonkascan.com/?page=governance&proposal_id=115)并于**2026年10月17日00:19 UTC前**投票。

## 2026年10月14日

提案通过：DevShard v4.2

关于[提案#114](https://gonka.gg/network/proposals/114)的链上治理投票已结束。该提案已**批准**。

DevShard v4.2为v4运行时带来了生产修复和性能改进。链上批准的DevShard版本现为：

```text
v4.1   release/devshard/v4.1.0
v4.2   devshard/v4.2.0
```

`v5`已从批准列表中移除。

**主机所需操作**

无需操作。`versiond`会自动下载批准的二进制文件，验证其SHA-256是否与链上值一致，并在`/devshard/v4.2`下提供服务。无需进行完整的链上软件升级。

**网关运营商**

继续使用v4.1，并在适用时迁移到v4.2。

**主要修复与性能改进**

- 修复了流式token验证、超时、验证恢复和网关路由问题。
- 改进了拒绝处理和执行器收据验证。
- 降低了CPU和内存使用率，加快了状态更新，减少了重复验证工作，提高了网关历史记录同步效率。

完整技术范围：[DevShard v4.2治理规范](https://github.com/gonka-ai/gonka/blob/b88062c9529389a61d4ba15b8b5603716a50909e/proposals/governance-artifacts/devshard/v4.2/README.md)。

## 2026年10月11日

**提案#114开放投票：DevShard v4.2**

本提案通过v4.2稳定v4系列，从批准的DevShard版本中移除v5，并保持v4.1不变。下一步计划是从v4.*过渡到稳定的v6版本。

投票将于UTC时间10月14日04:46结束。

[https://gonka.gg/network/proposals/114](https://gonka.gg/network/proposals/114)

请在截止日期前审阅提案并投票。

## 2026年10月7日

**升级已执行：v0.2.16 现已在主网上线**

关于[升级提案v0.2.16](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md)（提案ID 112）的链上治理投票已结束。

该提案已获批准，并于主网第6449400个区块成功执行升级。

**变更内容****1. 可信权重。** 在v0.2.16之前，声称的算力一旦增加，会立即提升参与者在治理、BLS和PoC验证中的权力。这使得未经确认的算力能够影响共识和对其他参与者的验证。本次升级将该权力限制为上一个纪元中已确认的算力。新加入或回归的参与者初始权重为0，若确认失败，则下一个基准权重也将设为0。新的算力仍可立即获得奖励，仅对信任敏感的权力需等待一个已确认的纪元。

**2. 动态系数v1。** 网络需要为每个模型提供可预测的吞吐量，以便用户能够依赖其可用性。每个模型的目标吞吐量应遵循预期需求。使用固定系数时，整个硬件类别往往会转向同一模型，导致各模型的容量难以平衡和预测。本次升级允许治理为每个模型设定目标算力百分比和系数范围，协议将动态调整该范围内的系数，使算力趋向目标。超过目标的算力将以最低系数评分，从而抑制过度供给。治理初始目标基于需求估算和数据源（如OpenRouter）设定。后续版本可聚合主机估算，最终使用链上模型使用数据。本版本仅改变激励机制，不会自动切换主机部署的模型。升级时，最小值和最大值均等于当前比例，因此在治理开放范围前，系数和奖励保持不变。

**3. 费用。** 本次升级将交易类型分组，以便每组可单独定价。在主网上，`epoch`和`cosmos`组按每gas 1 ngonka收费，其他组保持禁用。银行转账、authz授权和feegrant撤销/授权属于`cosmos`组，需使用`--gas-prices 1ngonka`。治理投票仍免费。详情请参阅[为您的账户密钥充值](https://gonka.ai/host/quickstart/#fund-account-fees)。

**4. PoC挑战。** PoC和随机确认PoC用于证明主机声称的算力。在纪元其余时间，推理统计会检查该硬件是否被协议分配的任务使用。高比例的遗漏或无效推理可能导致主机被移除。这提供了强大的持续检查，但其敏感性取决于推理量，可能无法揭示声称算力与可用算力之间的所有差距。PoC挑战为此类情况增加了一层额外的安全保障：经批准的挑战者可要求一个活跃主机暂停推理，以满负荷运行PoC，直至下一次常规PoC。为发起挑战，挑战者需锁定目标主机剩余纪元奖励的一部分作为保证金。若目标通过挑战，将获得该保证金；若失败，挑战者将获得退款，目标将遭受与确认PoC失败相同的惩罚。挑战期间遗漏的推理不计入目标的惩罚。仅允许名单中的devshard托管创建者可发起挑战。若允许名单为空，则任何人皆可发起。更多详情及其他变更请参见：[https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535)

**操作事项****主机**

1. 在下一次PoC前检查费用。冷账户必须持有可支出的GNK，且冷账户到热账户的feegrant必须有效。在服务器上：
```
curl -s http://127.0.0.1:9200/admin/v1/epoch-fee-budget | jq
```
`spendable_covers_budget` 必须为 `true`。锁仓代币不支付费用。暖密钥上的余额在节点使用冷账户作为 `fee_granter` 时不支付费用。如果冷账户可支出余额为 0，请向冷账户发送流动 GNK。如果费用授权额度已用完或过期，请撤销它并重新运行 `grant-ml-ops-permissions`。发送 GNK 不会提高该授权上限。v0.2.12 的授权为 100 GNK。`grant-ml-ops-permissions` 授权 10 GNK。参见 [为您的账户密钥充值。](https://gonka.ai/host/quickstart/#fund-account-fees)

2. 不要重新授予 ML-ops 权限。升级会将 `MsgDeclarePoCIntent` 添加到现有的冷账户到暖账户授权中。来自 `grant-ml-ops-permissions` 的新授权已包含它。`MsgSetPoCDelegation` 和 `MsgRefusePoCDelegation` 仍为独立项。暖密钥使用 `authz exec` 提交意向，而不是将 `--from` 设置为暖密钥。参见 [如何从暖密钥声明 PoC 意向？](https://gonka.ai/FAQ/#how-do-i-declare-a-poc-intent-from-a-warm-key)

3. 从 `effective_coefficient` 读取奖励系数。`poc_params.models[].weight_scale_factor` 为空。相同值位于 `GET /chain-api/productscience/inference/inference/dynamic_coefficients/0`（`0` 为当前纪元）。在此升级之前形成的纪元仍使用 `weight_scale_factor`。参见 [多模型 PoC。](https://gonka.ai/host/multi_model_poc/)

**仪表板维护者**

1. H100 等效值保留在奖励权重中。继续使用 `validation_weights[].weight`。不要读取 `poc_params.models[].weight_scale_factor`。从此次升级开始，绘制 `effective_coefficient`。升级纪元已将其设置为旧比例。升级后的下一个纪元是首个使用新范围的纪元。参见 [H100 备忘录](https://gonka.ai/dashboard-maintainer-memo-v0.2.16-h100/)。

2. 投票权和奖励是不同字段。奖励使用 `weight`。治理、BLS 和 PoC 验证在 `cap_weight_applied` 为真时使用 `cap_weight`。在更早的纪元中，`cap_weight` 不存在，投票权仍遵循 `weight`。参见 [投票权](https://gonka.ai/governance/voting-power-eligibility/) 和 [权重上限是什么？](https://gonka.ai/FAQ/#what-is-the-weight-cap)。

3. `/v1` 整数在 `/v1/epochs/latest`、`/v1/epochs/{epoch}/participants` 和 `/v1/bls/*` 上再次为 JSON 数字。枚举为名称。在您查询的所有主机都升级到 v0.2.16 之前，请继续接受 v0.2.15 的字符串格式。`/v1/versions` 保持不变。参见 [v0.2.15 备忘录](https://gonka.ai/dashboard-maintainer-memo-v0.2.15/)。

4. 费用健康状况是冷账户可支出余额和剩余的冷账户到暖账户授权，而非锁仓余额或暖账户余额。定期支付的消息为 `MsgPoCV2StoreCommit` 和 `MsgSubmitHardwareDiff`。参见 [费用备忘录。](https://gonka.ai/dashboard-maintainer-memo-v0.2.16-fee/)

## 2026 年 10 月 7 日

**升级 v0.2.16：提前下载二进制文件**

v0.2.16 升级提案的链上治理流程即将结束。

- 投票结束：2026 年 10 月 8 日 02:40 UTC
- 提议升级高度：6449400
- 预计升级时间：2026 年 10 月 8 日 ~05:48 UTC

鼓励主机在 [GitHub](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md) 上审阅提案并参与投票。

提前下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。

**升级前，主机必须检查其冷账户到暖账户的费用授权是否有效。冷账户 [必须具备](https://gonka.ai/docs/host/quickstart/#fund-account-fees) 足够的可支出 GNK 以覆盖费用。**

从已包含 `.dapi` 和 `.inference` 的目录运行。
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

## 2026 年 10 月 6 日

目前有两个提案待投票。从本版本开始，升级和奖金支付作为两个独立提案分别投票。

**#112 升级提案：v0.2.16**

[提案 112，升级提案：v0.2.16](https://gonka.gg/network/proposals/112)

**可信权重。** 在 v0.2.16 之前，声称的算力突然增加会立即提升参与者在治理、BLS 和 PoC 验证中的权力。升级将该权力限制为上一纪元已确认的算力。新参与者或回归参与者初始投票权为零，但仍可获得奖励。

**动态系数 v1。** 治理可为每个模型设置网络算力目标百分比和系数范围。协议在该范围内调整系数，使算力趋向目标。超过目标的算力按最小系数评分。

**费用。** 交易类型被分组，并添加了每条消息的汽油规则。纪元和 cosmos 组默认启用，每单位汽油为 1 ngonka，其他组保持禁用。升级前，请检查您的冷账户到暖账户费用授权是否有效，并确保冷账户有足够的可支出 GNK 以覆盖费用。

**PoC 挑战。** 经批准的挑战者可要求活跃主机暂停推理并以满负荷运行 PoC。挑战者锁定一笔付款，若主机通过则支付给主机，失败则退还。失败的处罚与确认 PoC 失败相同。仅允许名单中的 devshard 托管创建者可发起挑战。

**#113 分发 v0.2.16 奖金奖励**

[提案 113，分发 v0.2.16 奖金奖励](https://gonka.gg/network/proposals/113)

来自社区资金的 104,150 美元，用于 Gonka 协议的开发、研究、基础设施、安全报告和代码审查工作。涵盖 v0.2.16 及跨越多个升级周期的更大项目：Decode-PoC、gonka-poc vLLM 插件、模型基准测试与集成、漏洞报告、trainshards 以及安全和升级审查。每位受益者的分配详情见提案。

**如何投票**

分别对每个提案投票，一次使用 `112`，一次使用 `113`。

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

您可以在投票关闭前更改投票，最后一次投票为准。

两个提案的投票均于 10 月 8 日 02:40 UTC 关闭。

[完整技术范围、贡献者列表和 PR 引用](https://github.com/gonka-ai/gonka/blob/136041c81ea8ff38e7620d76af66a7c7fe7eec50/proposals/governance-artifacts/update-v0.2.16/README.md)

## 2026 年 10 月 2 日

**提案 109，升级提案：v0.2.16，已被否决。**

该提案将 v0.2.16 升级和 104,150 美元社区资金奖金支付合并为单一投票。虽无反对票和否决票，但因投票未达到 25% 的法定人数而被否决。

## 2026 年 9 月 30 日

**v0.2.16 升级提案进入治理**

[v0.2.16 提案](https://gonkascan.com/?page=governance&proposal_id=109)（提案编号 109）现已上链并开放投票。

主网链/API工作聚焦于可信权重、动态系数、交易费用组和PoC挑战。若提案获通过，治理、BLS和PoC验证权将仅限于上一个纪元已确认的算力，而新的算力仍可立即获得奖励。治理可为每个模型设置目标份额和系数范围。该提案启用动态模型系数，最小范围为：升级时每个模型从其现有系数开始，上下浮动最多10%。新增消息组和gas规则，所有组默认禁用，因此协议仍不收取费用。经许可的挑战者可将一个活跃主机从推理任务移至全容量PoC，直至下一次常规PoC。

**关键变更**

1. **可信权重。** 在v0.2.16之前，突然增加的声明算力会立即提升参与者在治理、BLS和PoC验证中的权力。这使得未确认的算力影响共识及对其他参与者的验证。此次升级将该权力限制为上一个纪元已确认的算力。新加入或回归的参与者起始为0，若确认失败，则下一个基准设为0。新的算力仍可立即获得奖励。仅对信任敏感的权力需等待一个确认纪元。
2. **动态系数v1。** 网络需要每个模型具备可预测的吞吐量，以便用户信赖其可用性。每个模型的目标吞吐量应符合预期需求。使用固定系数时，整个硬件类别往往会转向同一模型，导致各模型的算力难以平衡和预测。此次升级允许治理为每个模型设置网络算力的目标百分比和系数范围。协议将动态调整该范围内的系数，使算力趋向目标。超出目标的算力按最低系数评分，以抑制供过于求。治理初始目标基于需求估算和数据源（如OpenRouter）设定。后续版本可聚合主机估算，最终使用链上模型使用数据。此版本仅改变激励机制，不会自动切换主机部署的模型。
3. **费用。** 历史上，协议从未收取交易费用。因此攻击者可低成本提交大量消息，而每个验证者却需承担处理和存储成本。此次升级对交易类型分组，并添加每条消息的gas规则，使每组可独立定价。所有组默认禁用且不收费。治理可稍后启用并定价。升级提案信息也可在升级高度启用这些组。
4. **PoC挑战。** PoC和随机确认PoC用于证明主机声明的算力。在纪元其余时间，推理统计检查该硬件是否用于协议分配的任务。高比例的遗漏或无效推理可导致主机被移除。这提供了强有力的持续检查，但其敏感性依赖于推理量，可能无法揭示声明与可用算力之间的所有差距。PoC挑战为此类情况增加了一层额外安全。经许可的挑战者可要求一个活跃主机暂停推理，转为全容量运行PoC，直至下一次常规PoC。为发起挑战，挑战者需锁定目标剩余纪元奖励的一部分作为保证金。若目标通过，获得该保证金；若失败，挑战者退款，目标将遭受与确认PoC失败相同的惩罚。挑战期间遗漏的推理不计入目标。仅允许名单中的devshard托管创建者可发起挑战。若允许名单为空，则任何人皆可发起。

**提案启用动态模型系数，最小范围**

目标配置定义于dynamic-coeff-init.md。升级将应用以下初始配置。每个模型从其现有系数开始，范围在上下10%内，且在目标边界内。未列于该文档的模型仅使用10%的限制。

升级时的初始配置，使用现有系数：0.3024（MiniMax）、0.62（GLM）和0.246（DeepSeek）：

| 模型 | 起始系数 | 允许范围 | 相对难度 |
| --- | --- | --- | --- |
| MiniMax M2.7 | 0.3024 | 固定为0.3024 | 1 |
| GLM 5.3 Flash | 0.62 | 0.558 - 0.682 | 2.668169014084 |
| DeepSeek V4 Flash 0731 | 0.246 | 0.2214 - 0.2706 | 1.541666666666 |
| 其他启用的模型 | 当前比例 | 当前比例 * [0.9, 1.1] | 1 |

起始系数来自升级高度的链参数。当前纪元奖励权重保持不变。后续纪元将使用新范围。

目标算力份额在启用的模型间均等分配，四舍五入至总计100%。治理可稍后应用目标配置而不重置系数。主机自行选择部署的模型。

更多详情请参阅发布：[https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.16](https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.16)

**升级计划**

节点二进制文件通过链上软件升级提案进行升级。现有主机无需在升级过程中手动更新其 `api` 或 `node` 容器。请勿为此升级重新授权密钥或迁移模型。Devshard二进制文件保持已批准的版本。

若治理投票通过，治理、BLS和验证投票将遵循上限权重。奖励仍基于真实权重。

**如何投票**

如果您无法直接访问持有投票权的密钥，或希望由其他密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将冷密钥的治理投票权限授予热密钥。

提案详情和投票可通过 `inferenced` 访问。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：`--unordered` 和 `--timeout-duration` 标志需要 v0.2.12 或更高版本的 `inferenced`。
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 109 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年10月2日 02:40 UTC / 2026年10月1日 19:40 PDT
- 提议的升级高度：6353400
- 预计升级时间：2026年10月2日 ~07:05 UTC / 2026年10月2日 ~00:05 PDT

**注意**

- 请在升级窗口期间保持在线，以便及时应用任何后续步骤或缓解指令。
- 升级期间，Cosmovisor会在`.inference/data`目录中创建完整状态备份；请确保有足够的磁盘空间（主网中Cosmovisor对`application.db`的备份通常为数十GB，需提前确认）。有关如何安全删除`.inference`目录中旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果`application.db`占用了大量磁盘空间，可应用[指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)中描述的Cosmovisor备份清理技术。

## 2026年9月27日

**提案通过：DevShard v5.0.2**

提案ID为108的链上治理投票已结束。

该提案已获批准。

DevShard v5已更新至v5.0.2，该版本限制了耗尽连接并导致节点宕机的Postgres负载池。链上`approved_versions`现在为：

```
v4.1   release/devshard/v4.1.0
v5     devshard/v5.0.2
```

v3和纯v4已被移除。

**主机所需操作**

无需操作。`versiond`会下载新二进制文件，验证其sha256并运行。

**网关运营商**

`/devshard/v3`和`/devshard/v4`不再提供服务。请迁移至`/devshard/v4.1`。当前网关版本为v4.1.2，镜像为`mainnet-v0.2.15-v4.1.2`；请固定摘要而非标签。

完整技术范围：[PR 1840](https://github.com/gonka-ai/gonka/pull/1840)

## 2026年9月25日

**提案108开放投票：DevShard v5.0.2**

修复DevShard节点故障的重要补丁，同时淘汰v3和v4。

投票将于**2026年9月27日 00:03 UTC**结束。

**修复内容**

每个运行的DevShard版本都会根据主机CPU数量开启一个Postgres连接池。在多核主机上运行多个版本可能导致耗尽所有可用连接，从而导致节点失败。v5.0.2将负载池上限设置为会话限制（`PG_POOL_MAX_CONNS`，默认为4）。

它还停止了在每次心跳上叠加推断超时等待计时器，在轮换后立即开启下一次心跳，并记录持有验证租约的进程，仅允许该进程完成或释放租约。

**链上变更**

`approved_versions`变为：

```
v4.1   release/devshard/v4.1.0     unchanged
v5     devshard/v5.0.2             updated
```

v3和纯v4已被移除。主机无需任何操作：`versiond`会自动获取新二进制文件，验证其sha256并运行。

本提案无奖金。

**投票**

请在截止日期前投出您的选票。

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

完整技术范围：[PR 1840](https://github.com/gonka-ai/gonka/pull/1840)

## 2026年9月22日

**升级v0.2.16的拉取请求审查**

下一次链上软件升级v0.2.16的拉取请求已开放审查 [https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535)。有意义的审查贡献，包括重要评论、漏洞发现和安全问题，可能在下一次升级周期中获得社区奖金。

主网链/API工作重点在于可信权重、动态系数、交易费组和PoC挑战。如果提案获得批准，治理、BLS和PoC验证权将仅限于上一轮次已确认的算力，而新算力仍可立即获得奖励。治理可为每个模型设置目标份额和系数范围。升级时这些范围保持封闭，因此系数和奖励不会变动。新增了消息组和Gas规则，所有组默认禁用，协议仍不收取费用。获准的挑战者可将一个活跃主机从推理任务移至满负荷PoC，直至下一次常规PoC。

**关键变更**

1. **可信权重。** 在v0.2.16之前，声称算力的突然增加会立即提升参与者在治理、BLS和PoC验证中的权力，使未确认的算力影响共识和其他参与者的验证。该升级将该权力限制为上一轮次已确认的算力。新加入或回归的参与者初始为0，确认失败会将下一轮基线设为0。新算力仍可立即获得奖励。仅对信任敏感的权力需等待一个确认轮次。
2. **动态系数 v1。** 网络需要为每个模型提供可预测的吞吐量，以便用户能够依赖其可用性。每个模型的目标吞吐量应符合预期需求。使用固定系数时，整个硬件类别往往会转向同一模型，这使得每个模型的容量难以平衡和预测。此升级允许治理为每个模型设置网络计算资源的目标百分比和系数范围。协议将动态调整该范围内的系数，以将计算资源导向目标。超过目标的计算资源按最低系数评分，从而抑制过度供给。治理最初根据需求估算和数据源（如 OpenRouter）设置目标。后续版本可聚合主机估算，最终使用链上模型使用数据。此版本仅改变激励机制，不会自动切换主机部署的模型。升级时，最小值和最大值均等于当前规模，因此在治理开放范围之前，系数和奖励保持不变。
3. **费用。** 历史上，协议未收取任何交易费用。因此，攻击者可以以极低成本提交高频率消息，而每个验证者却需承担处理和存储成本。此升级将交易类型分组，并为每组添加每条消息的 Gas 规则，以便分别定价。所有组默认禁用且不收费。治理可稍后启用并定价。升级提案信息也可在升级高度启用这些组。
4. **PoC 挑战。** PoC 和随机确认 PoC 用于验证主机声称的容量。在 Epoch 的其余时间，推理统计信息会检查该硬件是否被用于协议分配的工作。高比例的遗漏或无效推理可能导致主机被移除。这提供了强大的持续检查，但其敏感性取决于推理量，可能无法揭示声称容量与实际可用容量之间的所有差距。PoC 挑战为此类情况增加了额外的安全层。经批准的挑战者可要求一个活跃主机暂停推理，以满载运行 PoC，直至下一次常规 PoC。为发起挑战，挑战者需锁定目标剩余 Epoch 奖励的一部分作为押金。若目标通过，其获得押金；若失败，挑战者获得退款，目标将遭受与失败确认 PoC 相同的惩罚。挑战期间遗漏的推理不计入目标处罚。仅允许名单上的 devshard 托管合约创建者可发起挑战。若允许名单为空，则任何人都可发起挑战。
更多详情及其他变更见：[https://github.com/gonka-ai/gonka/pull/1535 ](https://github.com/gonka-ai/gonka/pull/1535 )

**行动项**

1. **所有人。** 现在 —— 审阅 PR。阅读 [https://github.com/gonka-ai/gonka/pull/1535](https://github.com/gonka-ai/gonka/pull/1535)，对任何发现、问题、改进建议、边界情况或漏洞留下评论。
2. **主机。** 投票前无需任何操作。不要更新容器、重新授权密钥或为此次升级移动模型。
3. **仪表板维护者。** 若治理投票通过，治理、BLS 和验证投票将采用上限权重。奖励仍基于实际权重。


## 2026 年 9 月 18 日

**提案通过：批准 devshard v5 及奖金发放**

提案 ID 为 105 的链上治理投票已结束。

该提案以 123,754 票赞成和反对票获得批准。

**变更内容**

DevShard v5 已添加至链上批准的 devshard 版本列表：

```
name    v5
binary  https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.1/devshardd.zip
sha256  e4dcde3990a3af62efcf6af5da8557b05ed3a98ede4a343aab020986a68a2012
```

主要协议新增功能为 height-sync，它为 DevShard 会话提供经过签名、可重放的主网高度视图，并为未来的 cPoC、超时、争议和 QoS 机制建立协议级逻辑时间。该版本还包括高可用性改进、热切换和会话恢复、网关更新、验证和结算修复、安全加固、可观测性改进以及扩展的端到端测试。

**主机所需操作**

无需操作。`versiond` 将下载新运行时，验证其 sha256，并在已运行的版本旁启动。`v3`、`v4` 和 `v4.1` 仍为批准版本，因此现有会话和路由前缀不受影响。这是运行时版本，而非网关发布：任何网关迁移将另行公告并提供独立指南。

**奖金**

该提案还从社区销售合约向多个开发周期中参与工作的核心贡献者发放 91,300 USDT：@a-kuprin、@qdanik、@Ryanchen911、@aikuznetsov、@snevolin、@shd 和 @redstartechno。所有付款已在链上执行。

技术范围、个人贡献、PR 引用及完整奖金明细：[PR 1584](https://github.com/gonka-ai/gonka/pull/1584)

## 2026 年 9 月 16 日

**devshard v5 提案重新提交治理（提案 104 的重提）**

提案 ID 105 将 `v5` 添加至批准的 devshard 版本列表，并从社区销售合约发放 91,300 USDT 的贡献者奖金。

**Devshard v5**

这是仅限 devshard 的变更。Cosmovisor 不参与，链不会停止，推理服务持续运行。若获批准，`versiond` 将下载二进制文件，将其 SHA-256 与链上存储的值进行验证，并启动运行时。v5 将与现有的 v3、v4 和 v4.1 运行时并行运行，因此不会自动迁移，经纪人可逐步迁移其网关。

主要协议新增功能为 height-sync，它为 devshard 会话提供经过签名、可重放的主网高度视图，并为未来的 cPoC、超时和争议机制以及协议级 QoS 建立协议级逻辑时间。该版本还包括高可用性改进、热切换和会话恢复、网关更新、验证和结算修复、安全加固、可观测性改进以及扩展的端到端测试。

该版本已由核心测试团队和外部测试实验室进行测试。

```
https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.1/devshardd.zip
sha256 e4dcde3990a3af62efcf6af5da8557b05ed3a98ede4a343aab020986a68a2012
```

技术范围、个人贡献、PR 引用及完整奖金明细：[gonka-ai/gonka#1584](https://github.com/gonka-ai/gonka/pull/1584)

完整说明：[update-v0.2.15-devshard-v5/README.md](https://github.com/gonka-ai/gonka/blob/devshard-0.2.15-v5/proposals/governance-artifacts/update-v0.2.15-devshard-v5/README.md)（sha256 `7bba17188e4c3d15476f2c6330281b3908fc124e9eb26950acd6f9f927d89dc4`）

**奖金发放**

受益人为在多个开发周期和版本中活跃的 Gonka 核心贡献者：@akup / @a-kuprin、@qdanik、@Ryanchen911、@aikuznetsov、@snevolin、@shd 和 @redstartechno。

| 金额 | 受益人 |
| --- | --- |
| 36,000 USDT | gonka1ejkupq3cy6p8xd64ew2wlzveml86ckpzn9dl56 |
| 23,000 USDT | gonka1j3f2xkapx8cmczpjqcsrh7cc3peyj3ngkjv4p8 |
| 12,000 USDT | gonka1vnupswg7qz2w5k5ax6zrp02mxmln6arnvjc87h |
| 11,500 USDT | gonka1p2hjjf63dqhpf5qmyaaq6u73zrzsrf3ra3qxk2 |
| 6,500 USDT | gonka1frlfyz2wtltdy47dq3w9pwc8ruvjvlthp2lh53 |
| 2,000 USDT | gonka1zqss46r6jf6dhhyaa777kc2ppvjhn0ufkx4y57 |
| 300 USDT | gonka105ce4495mj0mwkxqeasgdzqfq5jjrfq32eza5l |

**投票**

投票将于 **2026年9月18日16:47 UTC** 结束。提案通过需满足：权重达到25%的最低出席率、多数赞成票，且反对票（含否决权）低于33.4%。

请投票。此前的尝试因参与率不足而失败，当时无人反对，因此参与是此提案通过的唯一障碍。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：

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

要检查投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 105 -o json --node $NODE_URL/chain-rpc/
```
如果您没有直接访问拥有投票权的密钥，或希望由另一个密钥代您投票，请参阅有关将治理投票权限从冷密钥授予热密钥的指南。

## 2026年9月18日

**提案被拒绝：批准 devshard v5 和奖励发放**

提案 ID 104 的链上治理投票已结束。该提案因 `failed_reason`：`proposal did not get enough votes to pass` 被拒绝。

最终投票结果：赞成 25291，反对 0，否决 0，弃权 0。

无人投反对票。参与率约为网络权重的 6%，低于 25% 的法定人数，因此该提案因参与不足而失败。

## 2026年9月16日

**GLM-5.3-Flash 已上线**

自第 395 个周期起，`zai-org/GLM-5.3-Flash` 已成为活跃模型组，并在主网上提供推理服务。

如果您希望托管它，欢迎加入。在部署窗口期间声明对该模型的意向并配置您的 MLNode，该窗口在下一次 PoC 开始前 500 个区块开启。

**别忘了您的参与选择**

GLM-5.3-Flash 的不参与惩罚自第 394 个周期起生效。对于每个经治理批准的模型，您必须明确选择：自行提供服务、委托或拒绝。不采取任何操作将导致每周期扣除您全部权重的 15%，并持续至您做出选择为止。

**请勿委托给守护节点**

创世守护节点为：

```
gonka1y2a9p56kv044327uycmqdexl7zs82fs5ryv5le
gonka1dkl4mah5erqggvhqkpc8j3qs5tyuetgdy552cp
gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5
```

## 2026年9月14日

**devshard v5 提案已进入治理**

提案 ID 104 有两项内容：将 `v5` 添加到已批准的 devshard 版本列表中，并从社区销售合约发放 91,300 USDT 的贡献者奖励。

**Devshard v5**

这是一项仅限 devshard 的更改。它通过链上参数提案进行，而非完整的链软件升级：不涉及 Cosmovisor，链不会停止，推理服务持续运行。若获得批准，`versiond` 将下载二进制文件，并将其 SHA-256 值与链上存储的值进行验证，然后启动运行时。

v5 将与现有的 v3、v4 和 v4.1 运行时并行运行。通过该提案本身不会转移任何流量，因此经纪人可以在之后逐步迁移其网关。

```
https://github.com/gonka-ai/gonka/releases/download/devshard%2Fv5.0.0/devshardd.zip
sha256 ae2d1f90374b54efd4290b4df8b8c0ae339deb0d3b6e5b10936ea9f73155f564
```

PoC 模型集不受影响：MiniMax-M2.7、DeepSeek-V4-Flash-0731 和 GLM-5.3-Flash 保持其当前参数和权重。

**奖励发放**

该提案还发放 91,300 USDT 的贡献者奖励，分配给七名接收方：

| 金额 | 接收方 |
| --- | --- |
| 36,000 USDT | gonka1ejkupq3cy6p8xd64ew2wlzveml86ckpzn9dl56 |
| 23,000 USDT | gonka1j3f2xkapx8cmczpjqcsrh7cc3peyj3ngkjv4p8 |
| 12,000 USDT | gonka1vnupswg7qz2w5k5ax6zrp02mxmln6arnvjc87h |
| 11,500 USDT | gonka1p2hjjf63dqhpf5qmyaaq6u73zrzsrf3ra3qxk2 |
| 6,500 USDT | gonka1frlfyz2wtltdy47dq3w9pwc8ruvjvlthp2lh53 |
| 2,000 USDT | gonka1zqss46r6jf6dhhyaa777kc2ppvjhn0ufkx4y57 |
| 300 USDT | gonka105ce4495mj0mwkxqeasgdzqfq5jjrfq32eza5l |

**投票**

投票将于 **2026年9月16日01:23（UTC）** 结束。提案通过需满足：权重达到25%的法定人数、多数赞成票，且反对票（含否决）低于33.4%。

提案详情及投票可通过 `inferenced` 查看。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`、`no`、`abstain`、`no_with_veto`）：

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

查询投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 104 -o json --node $NODE_URL/chain-rpc/
```

如果您没有直接访问拥有投票权密钥的权限，或希望由其他密钥代为投票，请参阅关于从冷钱包密钥向热钱包密钥授予治理投票权限的指南。

## 2026年9月12日

**提案通过：补偿Daniil和David Liberman参加All-In峰会2026的费用**

提案ID为103的链上治理投票已结束。

该提案已获批准。从社区池中拨款15,500 USDT，用于补偿Gonka协议的联合创建者Daniil和David Liberman参加All-In峰会2026的两张参会通行证费用。

峰会于2026年9月13日至15日在洛杉矶举行。标准参会通行证每人7,500 USDT，门票已先行支付。本次补偿涵盖两张门票及提现交易费用。本提案未申请补偿机票、住宿及其他费用。

最终投票结果：赞成184762，反对0，含否决反对0，弃权0。

主持人无需采取任何行动。

## 2026年9月11日

**提案通过：批准Quant Mesh Limited作为账本集成合作方并拨付初始账本集成款项**

提案ID为102的链上治理投票已结束。

该提案已获批准。Quant Mesh Limited被正式批准为Gonka与Ledger集成的法律签约方，并从社区池中拨款350,350 USDT至`gonka1yqj5xf0wtqgpdmv5v68cus0tp2j5fv7lzcfd6g`。

该拨款涵盖第一阶段启动费用275,000 USDT、第一年年度激活费75,000 USDT及350 USDT处理费。授权与资金拨付严格限于完整提案中所述的Ledger集成。

链上转账已完成。

最终投票结果：赞成146903，反对0，含否决反对0，弃权5568。

主持人无需采取任何行动。

## 2026年9月11日 {#proposal-101}

**提案通过：添加GLM-5.3-Flash，移除Kimi-K2.6和GLM-5.2-FP8作为PoC模型**

提案ID为101的链上治理投票已结束。

该提案已获批准。`zai-org/GLM-5.3-Flash` 现已成为治理批准的模型并纳入PoC模型集，而 `moonshotai/Kimi-K2.6` 和 `zai-org/GLM-5.2-FP8` 已从 `poc_params.models` 中移除。这两个ID仍保留在 `GET /v1/governance/models`（推理目录）中，但不再作为PoC模型。

`MiniMaxAI/MiniMax-M2.7` 和 `deepseek-ai/DeepSeek-V4-Flash-0731` 不受影响：其PoC参数和权重保持不变。

该模型及其参数由kaitaku.ai团队提出，经vbgd0独立验证，并联合提交。相关测量数据及阈值设定依据详见 [gonka-ai/gonka#1734](https://github.com/gonka-ai/gonka/pull/1734)。

**当前PoC模型集为**

| 模型 | weight_scale_factor | penalty_start_epoch |
| --- | --- | --- |
| MiniMaxAI/MiniMax-M2.7 | 0.3024 | 278 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 0.246 | 360 |
| zai-org/GLM-5.3-Flash | 0.62 | 394 |

**这对主机意味着什么**

GLM-5.3-Flash 的激活纪元为 **394**。从该纪元起，`penalty_start_epoch` 生效，因此未明确选择的主机将面临不参与惩罚。如果您计划提供服务，尽早声明意向将使团队有最佳机会组建。主机指南：[GLM-5.3-Flash 启动](./host/glm-bootstrap.md)。

最终投票结果：赞成 309308，反对 0，带否决反对 0，弃权 3168。

## 2026 年 9 月 11 日

**提案通过：devshard v4.1**

提案 ID 100 的链上治理投票已结束。

该提案已获批准，`v4.1` 已添加至批准的 devshard 版本列表中。`versiond` 将下载二进制文件，将其 SHA-256 值与链上存储的值进行验证，然后启动运行时。无需手动主机操作。

v4.1 现在与现有的 v3 和 v4 运行时并行运行，因此当前流量继续被服务，经纪人可以逐步迁移其网关。

二进制文件：

```
https://github.com/gonka-ai/gonka/releases/download/release%2Fdevshard%2Fv4.1.0/devshardd.zip
sha256 69e58e6b6c124fc218d3ed1e38d7853c0a8ce20df660d348fc28ccd249a1ccf1
```

最终投票结果：赞成 312476，反对 0，带否决反对 0，弃权 0。

## 2026 年 9 月 9 日

**提案 101：添加 GLM-5.3-Flash，从 PoC 模型中移除 Kimi-K2.6 和 GLM-5.2-FP8**

提案 101 将 `zai-org/GLM-5.3-Flash` 注册为治理批准的模型，并将其添加到 PoC 模型集中。同时将其从 `poc_params.models` 中移除 `moonshotai/Kimi-K2.6` 和 `zai-org/GLM-5.2-FP8`。

`MiniMaxAI/MiniMax-M2.7` 和 `deepseek-ai/DeepSeek-V4-Flash-0731` 不受影响：它们的 PoC 参数和权重保持不变。所有其他链上参数保持不变。

该模型及其参数由 kaitaku.ai 团队提出，经 vbgd0 独立验证，现共同提出。发布输入、测量数据及阈值设定的推理依据详见 [gonka-ai/gonka#1734](https://github.com/gonka-ai/gonka/pull/1734)。

**GLM-5.3-Flash 参数**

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

模型参数：`--max-model-len 400000 --kv-cache-dtype fp8 --enable-auto-tool-choice --tool-call-parser glm47 --reasoning-parser glm45 --trust-remote-code`

**这对主机意味着什么**

GLM-5.3-Flash 的激活纪元为 **394**。从该纪元起，`penalty_start_epoch` 生效，因此未明确选择的主机将面临不参与惩罚。

本提案通过后，PoC 模型集为：

| 模型 | weight_scale_factor | penalty_start_epoch |
| --- | --- | --- |
| MiniMaxAI/MiniMax-M2.7 | 0.3024 | 278 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 0.246 | 360 |
| zai-org/GLM-5.3-Flash | 0.62 | 394 |

**投票**

投票将于 **2026 年 9 月 10 日 23:17 UTC** 结束。提案通过需满足：权重占比 25% 的参与门槛、多数赞成，且带否决的反对票少于 33.4%。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：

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

要检查投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 101 -o json --node $NODE_URL/chain-rpc/
```

如果您没有直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅有关将冷密钥的治理投票权限授予热密钥的指南。

## 2026年9月9日

**devshard v4.1 运行时提案已进入治理阶段**

提案编号100将`v4.1`添加到devshard版本的批准列表中。

这是一个仅限devshard的更改。它通过链上参数提案进行，而非完整的链软件升级：Cosmovisor不参与，链不会暂停，推理服务持续运行。若获批准，`versiond`将下载二进制文件，并将其SHA-256与链上存储的值进行验证，然后启动运行时。

v4.1将与现有的v3和v4运行时并行运行。提案通过本身不会转移任何流量，因此经纪商可在之后逐步迁移其网关。

**二进制文件**

```
https://github.com/gonka-ai/gonka/releases/download/release%2Fdevshard%2Fv4.1.0/devshardd.zip
sha256 69e58e6b6c124fc218d3ed1e38d7853c0a8ce20df660d348fc28ccd249a1ccf1
```

**投票**

投票将于**2026年9月10日22:36 UTC**结束。提案通过需满足：权重达到25%的法定人数、多数赞成票，且反对并行使否决权的票数少于33.4%。

主机无需执行任何操作。

提案详情和投票可通过`inferenced`查看：任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：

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

要检查投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 100 -o json --node $NODE_URL/chain-rpc/
```

如果您没有直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅有关将冷密钥的治理投票权限授予热密钥的指南。

## 2026年9月4日

**提案通过：支持Gonka出席TOKEN2049新加坡**

提案编号99的链上治理投票已结束。

该提案已获批准。它从社区资金池拨出100,000 USDT，用于支持Gonka参与2026年10月7日至8日在滨海湾金沙举行的TOKEN2049新加坡活动。资金涵盖黄金赞助包及相关后勤：差旅、住宿、本地协调、嘉宾接待、活动运营和支援材料。

## 2026年9月4日

**Devshard二进制更新：`v4.0.2`**

`v4.0.2` devshard二进制文件已可用。主机可使用以下说明手动更新v4二进制文件。尚未安排自动更新。

**变更内容**

重启时，`v4.0.1`从nonce 1恢复所有会话。拥有大量存储会话的节点需要数小时才能就绪，`versiond`随后在60秒就绪超时后终止子进程，导致客户端看到HTTP 502错误。

`v4.0.2`加载最新快照，仅恢复其后的差异。此版本与之前的v4版本完全兼容。

发布：[devshard/v4.0.2](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v4.0.2)

**更新说明**

一次更新一个节点，并在继续下一个节点前确认其已恢复正常。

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

向`docker-compose.yml`添加此环境变量：

```yaml
  versiond:
    ...
    environment:
    ...
      - VERSIOND_FORCE=v4
      - VERSIOND_OVERRIDE_v4=/opt/versiond/bin/override/v4/devshardd
```

然后重启：

```shell
source config.env && docker compose up versiond -d --no-deps --force-recreate
```

**检查您部署的版本**

```shell
curl <your_node_url>/devshard/v4/stats/shards | jq '.binary_version'
```
## 2026年8月29日

**提案通过：将DeepSeek V4 Flash的weight_scale_factor提高至0.246**

提案编号98的链上治理投票已结束。

该提案已获批准。它将`weight_scale_factor`对`deepseek-ai/DeepSeek-V4-Flash-0731`的权重系数从0.214提高至0.246。所有其他模型和链参数保持不变。这是提案97的重新提交。链上，提案97以`PROPOSAL_STATUS_REJECTED`结束，原因是`failed_reason`：`proposal did not get enough votes to pass`（未达到25%的法定人数）。最终投票结果：赞成15452票，弃权3093票，反对0票，否决0票。

原始的0.214系数源于被高估的nonce/min数值。测量修正见[gonka-ai/gonka#1640](https://github.com/gonka-ai/gonka/pull/1640)。主机无需执行任何操作。

## 2026年8月25日

**用于仅 devshard 升级的 PR 现已开放审查**

Devshard 升级独立于主区块链更新 devshard 运行时。它们不需要通过 Cosmovisor 协调升级全节点，不影响主网行为，且预计不会导致推理服务中断。如果通过治理流程批准，新的 devshard v5 运行时将与现有的 v4 运行时并行运行。

**关键变更**

1. v5 的主要目标是高度同步：每个主机和序列器在托管日志中维护一个已签名、可重放的主网高度视图，即使在没有推理流量时也是如此。借助该时钟，devshard 现在可以明确知道 cPoC 是否正在运行，并将参与者跳过的推理视为合法跳过。高度同步协议设计：[HEIGHT_SYNC_PROTOCOL_PROPOSAL.md](https://github.com/gonka-ai/gonka/blob/ak/height-sync-protocol/devshard/docs/proposals/HEIGHT_SYNC_PROTOCOL_PROPOSAL.md)

2. 差异高度标记为协议添加了逻辑时间。`observed_height` / `observed_block_hash` 标记已存在于所有之前携带时间戳字段的消息中。后续版本可以将 `confirmed_at` 和 `started_at` 等壁钟字段替换为高度标记。这解决了时间提前攻击问题，并为在协议层面处理流超时打开了道路。本次发布包含这些标记，但尚未将超时和密封决策切换到它们上。

3. 通过所有插槽的往返心跳已添加，因此安静会话仍能定期同步高度，而繁忙会话则可通过普通推理标记实现相同的节奏。

**操作项**

请审查 PR [gonka-ai/gonka#1584](https://github.com/gonka-ai/gonka/pull/1584)，并在任何发现、问题、改进建议、边缘情况或潜在漏洞上留下评论。

有意义的审查贡献，包括重要评论、错误发现和安全问题，可能有资格获得下一升级周期的社区奖励。

这仅是呼吁审查 PR。尚未开始正式投票。

## 2026 年 8 月 25 日

**提案 97 已开放投票：将 DeepSeek V4 Flash 的 weight_scale_factor 提高至 0.246**

一个新的链上治理提案（提案编号 97）已开放投票。

**其内容**

将 `weight_scale_factor` 的 `deepseek-ai/DeepSeek-V4-Flash-0731` 从 0.214 提高至 0.246。所有其他模型和链参数保持不变。

**投票**

投票将于 **UTC 时间 8 月 27 日 03:47** 结束。请尽可能投票。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`、`no`、`abstain`、`no_with_veto`）：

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

要检查投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 97 -o json --node $NODE_URL/chain-rpc/
```

## 2026 年 8 月 21 日

**提案通过：稳定小样本下周期内无效 SPRT**

提案编号 96 的链上治理投票已结束。

该提案已获批准。它调整了在周期早期数据不足时无效推理检查的行为，防止其过早触发。主机无需执行任何操作。

## 2026 年 8 月 20 日

**提案 96 已开放投票：稳定小样本下周期内无效 SPRT**

一个新的链上治理提案（提案编号 96）已开放投票。

**其内容**

在周期早期，数据尚不足，因此无效推理检查（SPRT）可能在样本足够大之前仅因少数无效项而触发。本提案对其进行稳定化：

- 将 `invalidation_h_threshold` 提高至 40，并将 `bad_participant_invalidation_rate` 设为 0.18。
- 在大样本量下，阈值接近 10% 的无效率，因此低于该阈值的诚实参与者不会受到惩罚。真实违规者仍会触发它（约在 360 个样本时为 18%，在 1650 个样本时为 12%）。
- 小样本无法触发它：至少需要 32 个被标记的无效项，且在 500 个样本时观测到的比率必须超过 16%。
- 未使用的停机时间 SPRT 已关闭。周期末统计测试不受影响。

**投票**

这是一个紧急提案，因此投票将于 **UTC 时间 8 月 21 日 06:04**（约 12 小时后）结束。请尽可能投票。如果在规定时间内未达到紧急阈值，该提案不会被拒绝：它将转为常规提案，投票将继续进行更长的常规周期。如果转为常规提案，您需要重新投出选票。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票 (`yes`, `no`, `abstain`, `no_with_veto`):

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

要检查投票状态：

```shell
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 96 -o json --node $NODE_URL/chain-rpc/
```
## 2026年8月18日

作为协议开发的重要里程碑，链已准备好逐步启用 devshard 结算，以提升网络的安全性和可靠性。

一个稳定的网关版本当前正在一个网关上运行，并将用于第一阶段的结算。其统计数据（代表部分网络流量）可在此处查看：[https://tracker.gonka.pro/?view=gateway&epoch=364](https://tracker.gonka.pro/?view=gateway&epoch=364)

**如何阅读仪表板**

此仪表板从网关的角度显示每个主机执行的工作。在结算启用后，Misses 和 Invalid 指标将用于链上。在当前主网阈值配置下，错误率低于 10% 的主机不会触发任何处罚或罚没，但应作为协议开发过程的一部分进行调查。

错误率较高的主机应在结算开始前解决这些问题。无显著问题的主机无需采取任何操作。

仪表板还显示了网关的内部细节，例如特定主机的请求失败原因或无效上下文长度，这些信息有助于排查主机端问题。
超调度和隔离部分旨在为网关开发提供洞察，主机无需对此采取行动。

**下一步：****1) 接下来的 24 小时。** 主机应检查其统计数据并解决任何关键错误或配置问题。如有需要，贡献者可协助调查问题。

**2) 在此 24 小时窗口之后的第一个纪元。** 将在当前网关上手动开始结算，首先从较小的模型开始。此过程将被密切监控，以尽量减少误报记录。Kimi 将稍后加入，因为其在负载下的数据目前可靠性较低。

**3) 接下来的 1-3 天。** 将监控结算结果

**4) 一旦此阶段稳定。** 其他经纪人可部署稳定的网关版本并以受控模式开始结算。

**5) 在所有经纪人成功验证后。** 结算覆盖率将逐步提升至 100%。

此 rollout 有意逐步进行，以便在结算扩展到整个网络之前识别并解决任何意外问题。

## 2026年8月14日

**DeepSeek V4 Flash 已在 Gonka 网络上激活**

在 [提案 94](https://gonka.ai/docs/network-updates/#august-10-2026) 中宣布的启动阶段已完成。自链纪元 360 起，`deepseek-ai/DeepSeek-V4-Flash-0731` 与 MiniMax-M2.7 和 Kimi K2.6 一同作为活跃模型组加入，DeepSeek 组中获得的 PoC 权重现在以校准系数 0.214（后由 [提案 98](#august-29-2026) 提升至 0.246）转换为共识权重。

针对 DeepSeek 的按模型参与强制执行现已生效。已为 DeepSeek 选择 DIRECT、DELEGATE 或 REFUSE 的主机无需执行任何其他操作——现有设置将继续生效。尚未做出选择的主机应尽快选择，以避免每纪元处罚（[https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)）。

## 2026年8月14日

**MLNode 3.0.16 发布**

如果您的所有节点均已使用新版本（3.0.16），则无需操作。

如果仍有节点使用旧版 MLNode（正在服务 Kimi 或 MiniMax 的节点，因为任何已部署 DeepSeek 的节点均已使用 3.0.16），请在方便时将这些节点升级至 3.0.16。

一个请求：请逐步部署。请勿一次性切换所有节点。请先更新少数节点，确认其稳定后再更新其余节点。在验证新版本的同时保持其余节点继续运行是最安全的方式。

MLNode 镜像已在 [`docker-compose.mlnode.yml`](https://github.com/gonka-ai/gonka/blob/vllm-0.25.1-upgrade/deploy/join/docker-compose.mlnode.yml) 的 `vllm-0.25.1-upgrade` 分支中固定为 3.0.16。

默认 MLNode 镜像（3.0.16）基于 CUDA 13.0 构建。如果您的主机仍使用 CUDA 12.9，请改用 `3.0.16-cu129` 标签。这是相同的 MLNode 3.0.16，只是为 CUDA 12.9 构建。两个标签均在同一个 compose 文件中。

更新后，请使用 `mlnode-validate` 进行验证。

## 2026年8月13日

**迁移社区销售和包装代币合约**

将实时的社区销售合约和所有包装代币实例迁移至新存储的 CosmWasm 代码，并为未来的实例化注册该包装代币代码。合约地址和余额保持不变。无需链二进制升级。此举旨在缓解安全报告中发现的理论风险，预计不会影响正常操作。
创世守护者预计会支持该提案。

**如何投票**

如果您无法直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅 [指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) 了解如何将冷密钥的治理投票权限授予热密钥。
提案详情和投票可通过 `inferenced` 进行。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票 (`yes`, `no`, `abstain`, `no_with_veto`)：`--unordered` 和 `--timeout-duration` 标志需要 v0.2.12 或更高版本的 `inferenced`。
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 95 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年8月14日 12:01 UTC
- 预计迁移时间：2026年8月14日 12:01 UTC

## 2026年8月13日

**DeepSeek V4 Flash 引导：意向阈值已达成——请在 epoch 360 快照前完成委托**

`deepseek-ai/DeepSeek-V4-Flash-0731` 在 epoch 359 快照时未达到预合格条件。此后，实时意向和委托权重已满足 `V_min`、`W_threshold` 以及 **>2/3 可达性**（DeepSeek 意向权重加上委托给这些主机的权重）。下一次**官方**检查是 epoch 360 引导快照——在此前请保持委托分散，以确保快照有效。

**将运行 DeepSeek 的主机**

1. 在区块 **5,551,615** 之前保留或提交 `MsgDeclarePoCIntent`：
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. 如果模型已预合格，请在 PoC 开始（区块 **5,552,115**）前的约 500 区块部署窗口内部署 DeepSeek。使用 vLLM 0.25.1 + 发布候选节点配置。

**保留其他模型的主机**

在区块 **5,551,615** 之前，提交委托（有助于引导可达性）或拒绝。从 epoch **360** 开始，DeepSeek `penalty_start_epoch` 将激活——未明确选择的主机将面临不参与罚金。

```
./inferenced tx inference set-poc-delegation deepseek-ai/DeepSeek-V4-Flash-0731 <DELEGATEE>
```

或

```
./inferenced tx inference refuse-poc-delegation deepseek-ai/DeepSeek-V4-Flash-0731
```

委托主机：选择**非守护者** DeepSeek 意向主机，并将权重分散到独立目标上——参见 [多模型 PoC 指南](https://gonka.ai/docs/host/multi_model_poc/)。

**关键时间点*** Epoch 360 快照（`start_poc − deploy_window`）：区块 **5,551,615** —— 约 2026 年 8 月 14 日 01:24 UTC
* Epoch 360 PoC 开始：区块 **5,552,115** —— 约 2026 年 8 月 14 日 02:09 UTC
* DeepSeek 不参与罚金从 epoch **360** 开始生效

更多关于引导机制的说明：[https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)

## 2026年8月13日

**测试 DeepSeek V4 Flash**

DeepSeek 已通过投票并进入引导阶段——如果您计划提供服务，请验证您的设置并立即提交意向。

您所需的一切都在 [`vllm-0.25.1-upgrade` 分支](https://github.com/gonka-ai/gonka/tree/vllm-0.25.1-upgrade/deploy/join) 上。

**1) MLNode (vLLM 0.25.1)**

从该分支获取 MLNode 栈——默认镜像已在 [compose 文件](https://github.com/gonka-ai/gonka/blob/vllm-0.25.1-upgrade/deploy/join/docker-compose.mlnode.yml) 中固定。

**2) 预制节点配置**

同一文件夹下——选择您的 GPU 类型：

- `node-config-deepseekv4flash0731-H100.json`
- `node-config-deepseekv4flash0731-H200.json`
- `node-config-deepseekv4flash0731-B200.json`
- `node-config-deepseekv4flash0731-B300.json`

为在 B* 卡上获得最佳性能，您可以使用从 fp8 + fp4 重新打包为 fp8 + nvfp4 的模型：

- `node-config-deepseekv4flash0731-B200-nvfp4.json`
- `node-config-deepseekv4flash0731-B300-nvfp4.json`

以该格式运行模型需要新的 API 版本 v0.2.15-post5。安装方法：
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
然后使用新的 `model_override` 字段：
```json
        "model_override": {
          "hf_repo": "MJPansa/DeepSeek-V4-Flash-0731-NVFP4",
          "hf_commit": "64d64cd89bc63a66aa46506da89d7821f7491c62"
        },
```
[完整示例](https://github.com/gonka-ai/gonka/blob/aaaa5854c1853696e59406d4d6546b6d6d526587/deploy/join/node-config-deepseekv4flash0731-B300-nvfp4.json#L10)。

建议逐步将节点切换到新 API，而非一次性全 fleet 更新。

**3) 使用 mlnode-validate 验证**

该技能现已支持 DeepSeek。它位于独立的 `./skills` 文件夹中，无需任何代理特定设置——将其符号链接至 `.claude/skills` 并运行 [`mlnode-validate` 技能](https://github.com/gonka-ai/gonka/tree/vllm-0.25.1-upgrade/skills/mlnode-validate)。
```
/mlnode-validate how to use
/mlnode-validate <your-node-ip:port> @deploy/join/node-config-deepseekv4flash0731-B300.json
```
该技能部署模型，测量PoC吞吐量，并将您的输出向量与黄金参考（`deepseek-ai-deepseek-v4-flash-0731.json`）进行对比。若通过，则表示您已达标。

如果您希望提供DeepSeek服务，请使用上述步骤进行设置。否则，请不要忘记委托，以避免不参与罚金。

提醒：明天将上线另一个带有更好日志的MLNode构建版本，因此请留意后续简短通知。

## 2026年8月12日

**DeepSeek V4 Flash 启动（第359轮）**

提案94已通过——DeepSeek V4 Flash已获批准。计划提供该模型的主机应立即声明意向，以便模型能在第359轮启动。

[包含系数的完整表格](https://docs.google.com/spreadsheets/d/1Tw4V7xEXR2p5MbCHqzqjS9vHXQ0eI1IHVXC6guEHnio/edit?gid=0#gid=0)

**效果**

从第359轮开始（PoC启动时间约为2026年8月13日03:24 UTC / 8月12日20:24 PDT），前提是模型满足启动资格：

- `deepseek-ai/DeepSeek-V4-Flash-0731`成为可用的PoC模型。
- `MiniMaxAI/MiniMax-M2.7`保持为基础模型。
- `moonshotai/Kimi-K2.6`保持可用且不变。

**主机所需操作**

1. 声明意向。在提案94通过后、在区块5,536,224（约2026年8月13日02:40 UTC / 8月12日19:40 PDT）的启动快照之前，请提交：
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. 切换您的MLNode。在PoC 359开始前约500个区块的安全窗口内（区块5,536,724，约2026年8月13日03:24 UTC / 8月12日20:24 PDT），配置并切换您的MLNode至DeepSeek V4 Flash（vLLM 0.25.1 + 发布候选配置）。在此窗口内切换是安全的，因为其间无cPoC。
注意：在Blackwell GPU上，为获得最佳性能，您可以使用重新打包为fp8 + nvfp4而非fp8 + fp4的模型，例如 `MJPansa/DeepSeek-V4-Flash-0731-NVFP4`。模型精度相同。为部署此模型，将在启动前发布并共享更新的API二进制文件。
3. 如果您委托。请勿委托给守护节点；请将委托分散至独立的DeepSeek主机。参见[多模型PoC指南](https://gonka.ai/docs/host/multi_model_poc/)。
4. 要保留当前模型。在第360轮之前无需操作。从第360轮起，若您未提供DeepSeek服务，请提交 `PoCDelegation` 或 `PoCRefusal`，否则将适用15%的不参与罚金。

区块高度为精确值；时间仅为估算，将在接近轮次时确认。[更多关于DeepSeek启动的详情](https://gonka.ai/docs/host/deepseek-bootstrap/)。

## 2026年8月10日

**治理投票（提案94）：添加DeepSeek V4 Flash**

将 `deepseek-ai/DeepSeek-V4-Flash-0731` 添加至PoC模型列表的提案现已上链并开放投票。

**提案内容**

本提案将DeepSeek V4 Flash作为新的PoC模型添加至网络。不修改任何现有参数或模型，唯一变化是新增模型条目。

详情：

- 模型：`deepseek-ai/DeepSeek-V4-Flash-0731`（固定版本 `7872f01b1d1fe23eabc4c98b48bffcef5a386062`）
- 需要在vLLM 0.25.1上运行的MLNode，并使用发布候选节点配置（`node-config-release-candidate-*.json` 适用于 B300 / B200 / H200 / H100）
- 候选链参数：PoC `weight_scale_factor = 0.214`，推理 `validation_threshold = 0.90`（处理后的logprobs），`penalty_start_epoch = 360`

DeepSeek的0.214系数为在B300上托管DeepSeek提供了轻微优势。对于其他硬件，产生最高PoC权重的模型保持不变。

与运行MiniMax M2.7的8xH100集群相比：

- 8xH200最优可产生1.46倍权重运行MiniMax M2.7
- 8xB200最优可产生2.96倍权重运行Kimi K2.6
- 8xB300最优可产生3.37倍权重运行DeepSeek V4 Flash

根据模型使用情况，社区之后可决定逐步用DeepSeek替代Kimi或MiniMax（例如，提高系数以激励所有B系列GPU转向DeepSeek）。

包含系数的完整表格：[Google表格](https://docs.google.com/spreadsheets/d/1Tw4V7xEXR2p5MbCHqzqjS9vHXQ0eI1IHVXC6guEHnio/edit?gid=0#gid=0)

**启动机制**

模型通过标准启动流程进入，主机可在投入硬件前评估其可行性：

1. 声明意向：在 `start_poc - deploy_window` 快照前提交 `MsgDeclarePoCIntent`。
2. 预资格快照：链对意向和委托进行快照，并发出建议性预资格事件。
3. 部署窗口：已声明意向的主机配置其MLNode。
4. PoC开始：成员资格由在PoC开始时提交PoC存储提交的人决定，而非由声明意向的人决定。

最终的MLNode版本和设置说明将在投票结束后发布。

有关引导过程的更多详情：[https://gonka.ai/docs/host/deepseek-bootstrap/](https://gonka.ai/docs/host/deepseek-bootstrap/)

**若获批准的影响**

在符合引导资格的前提下，从第359个周期（PoC开始时间约为2026年8月13日03:24 UTC / 8月12日20:24 PDT）起，`deepseek-ai/DeepSeek-V4-Flash-0731`将成为可用的PoC模型。现有模型保持不变。DeepSeek的不参与惩罚从第`360`个周期（`penalty_start_epoch = 360`）开始。

**主机所需操作**

1. 若要提供该模型：在投票结束后声明意向，然后配置您的MLNode（vLLM 0.25.1 + release-candidate配置）：
```
./inferenced tx inference declare-poc-intent deepseek-ai/DeepSeek-V4-Flash-0731
```
2. 若要保留当前模型：在第360个周期前无需操作；从第360个周期起，若您未提供该模型，请为DeepSeek提交`PoCDelegation`或`PoCRefusal`。
3. 在截止日期前对提案94进行投票。

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望由另一个密钥代为投票，请参阅[指南](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过`inferenced`访问。任何活跃节点均可使用：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：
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

要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 94 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

投票持续48小时；投票将于2026年8月12日16:05 UTC / 2026年8月12日09:05 PDT结束。

## 2026年8月3日

**升级已完成：devshard 运行时 v4.0.1 已上线**

针对 `v0.2.15-devshard-v4.0.1` 运行时升级提案（提案ID 93）的链上治理投票已结束。

该提案已获批准，devshard v4 运行时已升级至 v4.0.1。`versiond` 自动下载并验证了替换二进制文件——无需重启主网或手动执行主机操作。

**API 二进制更新：`v0.2.15-post3`**

新的 API 二进制文件 `v0.2.15-post3` 已可用。

此版本改进了 PoC 种子的可靠性，并包含若干 API 和部署修复。

**变更内容**

- PoC 种子稳定性。在纪元边界延迟后恢复遗漏的种子提交，并在临时故障（如签名者不可用）后重试本地种子恢复，以防止验证者被归零。
- API。
    - `/v1/versions` 现在返回增强的 DAPI 版本信息，包括 ML 节点详情。
    - 默认的 Node Manager gRPC 端口现已改为 9400，以确保与自定义配置的兼容性。
- 部署。默认的加入堆栈配置已更新为使用最新的 `v0.2.15-post2` API 镜像。

完整拉取请求：[https://github.com/gonka-ai/gonka/pull/1528](https://github.com/gonka-ai/gonka/pull/1528)

**更新说明**

请更新 api 容器使用的二进制文件。
在开始更新前，请确保 CPoC 或 PoC 当前未运行。
每次 PoC 开始前有 500 个区块的 CPoC 空窗期。请尽可能利用此窗口进行更新。
请一次仅在一台机器上部署更新，以降低操作风险。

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
## 2026年8月1日

**`v0.2.15-devshard-v4.0.1` 运行时升级提案已进入治理流程**

这是一个非关键性的、仅限 devshard 的升级，独立于完整链软件升级运行。它将现有的 devshard v4 运行时替换为 v4.0.1。

这只是一个性能和资源管理补丁，除此之外无其他变更。协议、推理、验证和经济行为均保持不变。变更内容：纪元追踪从每区块链查询改为事件驱动更新，主机会话和验证工作线程的内存清理现在与纪元修剪对齐。

**升级计划**

devshard 运行时通过链上参数提案进行升级，而非完整链软件升级。若获批准，`versiond` 将自动下载并验证替换二进制文件。无需重启主网或手动执行主机操作。

**如何投票**

如果您没有直接访问拥有投票权密钥的权限，或希望由另一个密钥代为投票，请参阅有关将治理投票权限从冷密钥授予热密钥的指南。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：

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

要检查投票状态：

```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 93 -o json --node $NODE_URL/chain-rpc/
```

## 2026年7月30日

**升级已完成：v0.2.15 已上线主网**

针对升级提案 v0.2.15（提案ID 92）的链上治理投票已结束。

该提案已获批准，并于主网区块 5316315 成功执行。该提案同时批准了 devshard v4 运行时，该运行时现在与现有的 v3 运行时并行运行。

## 2026年7月29日

**升级 v0.2.15 和 devshard v4：预下载二进制文件**

针对 **devshard v4 和 v0.2.15** 升级提案的链上治理流程即将结束。

- 投票截止：2026年7月30日 07:08 UTC / 2026年7月30日 12:08 PDT
- 提议的升级高度：5316315
- 预计升级时间：2026年7月30日 15:28 UTC / 2026年7月30日 08:28 PDT

鼓励主机查看 [GitHub](https://github.com/gonka-ai/gonka/pull/1497) 上的提案并参与投票。

提前预下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。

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



## 2026年7月28日

**Devshard v4 和 v0.2.15 主网升级提案进入治理**

合并的 **devshard v4 和 v0.2.15 主网升级提案** 现已上链并开放投票。

本提案包含两个部分：

1. 新 **devshard v4 运行时** 的批准与注册。
2. 一个 **v0.2.15 主网软件升级**，移除了大量过时代码、遗留的交易处理路径及相关组件，这些组件已不再符合当前架构的需求。

尽管这两项变更作为单一投票提交，但它们在操作上是独立的：

- **devshard v4 运行时** 由 `versiond` 通过 devshard 版本管理机制分发并启动。
- **主网 v0.2.15 二进制文件** 通过标准的链上软件升级流程和 Cosmovisor 激活。

**Devshard v4 变更**

v4 的主要目标是在主机故障和升级时实现高可用性。当一台机器宕机或重启时，它仍能继续处理新请求；在版本升级时，多台机器逐台替换版本。这是系列变更中的首次更新，旨在将单体架构重构为高可用、容错、可扩展的架构。

v4 是首个专为多实例高可用设计的版本：在共享的 Postgres 上，通过 versiond-router 后部署 N 个 versioned/devshardd 副本，采用粘性会话路由和验证租约排他性。网关仅通过 gRPC 与链通信。公共可观测性为无版本化（/devshard/sessions|stats|metrics）；仅托管方通过签名聊天绑定。当治理发布具有相同版本名称的新二进制文件（名称不变，仅 sha256 变化）时，versiond 可执行蓝绿切换并排空，确保正在进行的工作（包括 SSE）在旧版本上完成。

v4 还包含了错误修复和安全补丁。

**主网 v0.2.15 变更**

主网升级部分移除了大量过时代码，包括不再符合当前架构需求的遗留交易处理路径及相关组件。
此清理简化了代码库，减少了不必要的复杂性，并提升了系统的整体稳定性和可维护性。通过移除过时行为并将交易处理集中于当前支持的架构，也为未来的开发和升级提供了便利。


更多详情请参阅拉取请求：[https://github.com/gonka-ai/gonka/pull/1497 ](https://github.com/gonka-ai/gonka/pull/1497 )

**升级计划****主网 v0.2.15**

若获得批准，二进制版本将通过链上升级提案进行更新。有关升级流程的更多信息，请参阅 [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.15/docs/upgrades.md)。

**Devshard v4**

本提案同时在 `DevshardEscrowParams.approved_versions` 中注册 devshard v4。

注册条目将包含：

- name: `v4`
- binary: `https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.15/devshardd.zip`
- sha256: `bdc7ee5d08f0090711c60950c7f3ffdd0c7aef5a5badf6f19c2b075b08264ddf`

发布将 `devshardd` 二进制文件作为 Gonka 发布工件。

提案获批后，`versiond` 可自动：

1. 下载获批的二进制文件。
2. 将其 SHA-256 哈希值与链上存储的值进行比对。
3. 启动 v4 `devshardd` 运行时。
4. 通过相应的 devshard 路由配置提供运行时服务。

Devshard v4 将与现有的 v3 运行时并行运行。在经纪人和主机操作员准备并验证其 v4 部署期间，现有的 v3 流量可继续运行。

v4 的批准本身并不要求立即切换所有流量。在运行时启动并验证后，迁移可逐步进行。

**如何投票**

如果您没有直接访问持有投票权密钥的权限，或希望由另一个密钥代为投票，请参阅 [指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) 了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用。
可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票（`yes`，`no`，`abstain`，`no_with_veto`）：`--unordered` 和 `--timeout-duration` 标志需要 `inferenced` v0.2.12 或更高版本。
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

检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 92 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年7月30日 07:08 UTC / 2026年7月30日 12:08 PDT
- 提议的升级高度：5316315
- 预计升级时间：2026年7月30日 15:28 UTC / 2026年7月30日 08:28 PDT

**注意**

- 请在升级窗口期间保持在线，以便及时应用任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整状态备份；请确保有足够的磁盘空间（主网中 Cosmovisor 对 `application.db` 的备份通常为数十 GB，建议提前确认）。有关如何安全删除 `.inference` 目录中旧备份的指导，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用大量磁盘空间，可应用 [指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 中描述的清理技术。
- 如果获得批准，升级后 devshard 存储可选择由共享的 Postgres 实例支持（与负载存储使用相同的环境变量）。本地 SQLite 将保持默认设置，并会自动清理（保留最近3个周期）。

## 2026年7月23日

**升级已执行：v0.2.14 现已在主网上线**

针对升级提案 v0.2.14（提案 ID 89）的链上治理投票已结束。

该提案已获批准，并于主网区块 5195700 成功执行升级。

## 2026年7月22日

**升级 v0.2.14：提前下载二进制文件**

v0.2.14 升级提案的链上治理流程即将结束。

- 投票结束：2026年7月23日 00:02 UTC
- 升级高度：5195700
- 预计升级时间：2026年7月23日 ~03:45 UTC

建议主机查看 [GitHub](https://github.com/gonka-ai/gonka/pull/1267) 上的提案并参与投票。

提前下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。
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

## 2026年7月20日

**v0.2.14 升级提案进入治理**

[v0.2.14 提案](https://github.com/gonka-ai/gonka/pull/1267) 现已上链并开放投票。

主链/API 工作重点包括：PoC 重复工件保护、早期共享检测、经典推理 API 废弃（禁用主网上的 `/v1/chat/completions` 计费并从 API 二进制文件中移除嵌入的 `/v1/devshard`）、奖励接收者路由，以及升级时的安全修复。

devshard 部分正在准备 v3 运行时，以便在链升级期间代理能够无需依赖已废弃的经典 API 路径提供推理服务，从而提升内存利用率并支持在 SQLite 和 Postgres 存储之间安全切换。

更多详情请参见拉取请求：[https://github.com/gonka-ai/gonka/pull/1267](https://github.com/gonka-ai/gonka/pull/1267)

**升级计划**

节点二进制文件通过链上软件升级提案进行升级。现有主机无需在升级过程中手动更新其 `api` 或 `node` 容器。

**如何投票**

如果您没有直接访问拥有投票权密钥的权限，或希望由其他密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用，可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的投票（`yes`、`no`、`abstain`、`no_with_veto`）：`--unordered` 和 `--timeout-duration` 标志需要 `inferenced` 版本 v0.2.12 或更高版本。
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 89 -o json --node $NODE_URL/chain-rpc/
```

**升级前的必要操作**

若提案获得通过，建议完成以下准备工作。

- 现在 / 主网上线升级前 —— 更新您的 API 和网桥。为确保主网上线升级期间以太坊网桥的稳定性，请提前根据[指南](https://gonka.ai/docs/FAQ/#upgrade-v0214-pre-upgrade-api-and-bridge-update)将 `api` 二进制文件和网桥镜像更新至 0.2.14-post3。如果您的 `api` 二进制文件已更新，则只需更新网桥镜像并重启网桥容器。如果您已完成上述两个步骤，则无需重复操作。若您拥有多个节点，请逐个更新，并在非 PoC 或 cPoC 时段执行此步骤。

- 仪表板维护者——本次升级未移除或重构任何现有查询端点。如果您的仪表板从链上读取并显示数据，它将继续正常工作。您需要理解一个语义变更（委托），以及三个小注意事项（详见完整指南：[https://gonka.ai/docs/dashboard-maintainer-memo-v0.2.14/](https://gonka.ai/docs/dashboard-maintainer-memo-v0.2.14/)）

**截止日期**

- 投票截止：2026年7月23日 00:02 UTC / 2026年7月22日 17:02 PDT
- 提议升级高度：5195700
- 预计升级时间：2026年7月23日 03:45 UTC / 2026年7月22日 20:45 PDT

**注意事项**

- 请在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整状态备份；请确保有足够的磁盘空间（主网上 Cosmovisor 对 `application.db` 的备份通常为数十 GB，建议提前确认）。有关如何安全清理 `.inference` 目录中旧备份的指导，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用大量磁盘空间，可应用[指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)中描述的清理技术。
- 若获得批准，升级后 devshard 存储可选择由共享的 Postgres 实例提供支持（与负载存储使用相同的环境变量）。本地 SQLite 将保持默认，并自动清理（保留最近 3 个周期）。

## 2026年7月20日

**[仅 devshard 的 PR](https://github.com/gonka-ai/gonka/pull/1482) 现已开放评审**

devshard 升级独立于主区块链进行。它们不需要通过 Cosmovisor 协调全节点升级，不影响主网行为，且预计不会导致推理服务中断。若通过治理流程批准，新 devshard 版本将与现有的 v3 运行时并行运行。

**关键变更**

- v4 的主要目标是在主机故障和升级期间实现 devshard 主机的高可用性。当一台机器宕机或重启时，它仍能继续处理新请求；在版本升级时，多台机器可逐台替换版本。这是系列 devshard 和网络节点变更中的首次更新，旨在将单体架构重构为高可用、容错、可扩展的架构。
- v4 是首个面向多实例高可用的版本：在共享 Postgres 上通过 versiond-router 部署 N 个 versiond/devshardd 副本，采用粘性会话路由和验证租约排他性。网关仅通过 gRPC 与链通信。公共可观测性为无版本化（/devshard/sessions|stats|metrics）；仅托管所有者通过签名聊天绑定。当治理发布同名新二进制文件（名称不变，仅 sha256 变化）时，versiond 可执行蓝绿切换并排水，确保正在进行的工作（包括 SSE）在旧版本上完成。
- v4 还包含了错误修复和安全补丁。

**行动项**

请审阅 PR [https://github.com/gonka-ai/gonka/pull/1482](https://github.com/gonka-ai/gonka/pull/1482)，并在发现任何问题、疑问、改进建议、边缘情况或潜在漏洞时留下评论。

有意义的评审贡献，包括重要评论、错误发现和安全问题，可能有资格获得下一升级周期的社区奖励。

本次仅为 PR 评审邀请，不启动正式投票。

## 2026年7月16日

**提案88已通过：Kimi-K2.6重新注册，devshard v1/v2已移除**

紧急提案88已在链上获得批准。

**Kimi-K2.6引导（第331轮）**

`moonshotai/Kimi-K2.6`已重新列入治理模型列表，并进入标准引导流程。

* 在区块 **5,105,276** 之前（2026年7月17日，约UTC 12:05）声明意向：
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
* 在第331轮PoC开始前的约500个区块窗口内（区块 **5,105,776** — 2026年7月17日12:50:53 UTC / 05:50 PDT），将您的MLNode切换至Kimi。
* 委托主机：选择非守护者Kimi主机，并将权重分散至独立目标 — 请参阅[多模型PoC指南](https://gonka.ai/docs/host/multi_model_poc/)。

**devshard v1/v2已移除**

`versiond`已停止v1和v2的`devshardd`进程。所有网关流量必须使用`/devshard/v3`。如果您的网关在此次变更后停止提供推理服务，说明您仍在通过已移除的路径路由 — 请遵循v3迁移指南。

## 2026年7月16日

**紧急治理投票（提案88）：重新注册Kimi-K2.6并移除devshard v1/v2运行时**

这是7月15日宣布的Kimi恢复计划的第二步。提案87已将`moonshotai/Kimi-K2.6`从活跃集合中移除；提案88将其重新注册到治理模型列表中，使其从第331轮开始进入标准引导流程。

同一提案还从`devshard_escrow_params`中移除了`approved_versions`的v1和v2版本。一旦通过，`versiond`将停止v1和v2的`devshardd`进程，仅保留v3运行时（`/devshard/v3`）运行。此举消除了旧运行时容器长期存在的内存增长问题 —— 这正是7月15日网络节点OOM事件的根本原因。

**这标志着v3切换最终完成。** 仍通过v1/v2前缀或经典`/v1/devshard`路径路由的网关，在提案通过后将停止提供推理服务。

**主机所需操作**

1. 在截止日期前对提案88进行投票 —— 紧急窗口时间很短。
2. 提供Kimi服务的主机：在投票结束后立即、并在区块 **5,105,276**（2026年7月17日，约UTC 12:05）之前声明对`moonshotai/Kimi-K2.6`的意向，然后在第331轮PoC开始前的约500个区块窗口内（区块 **5,105,776**，2026年7月17日约12:50 UTC）切换您的MLNode：
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
3. 委托引导时：**请勿委托给守护者节点**；将委托分散至独立的Kimi主机。请参阅[多模型PoC指南](https://gonka.ai/docs/host/multi_model_poc/)获取最新的委托指导。
4. 经纪人 / devshard创建者：如果您的任何网关流量仍使用v1/v2或`/v1/devshard` —— 请在投票结束前切换至`/devshard/v3`。

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过`inferenced`查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的投票（`yes`，`no`，`abstain`，`no_with_veto`）：`--unordered`和`--timeout-duration`标志需要v0.2.13或更高版本的`inferenced`。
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
检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 88 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票时间：2026-07-16 11:09 ~ 2026-07-16 23:09（PDT）/ 2026-07-16 18:09 ~ 2026-07-17 06:09（UTC）（紧急，0.667通过阈值；参与率重要，请尽快投票）。
- 意向截止时间（第330轮）：区块 **5,105,276** — 2026年7月17日约UTC 12:05（约05:05 PDT）。
- 第331轮PoC开始：区块 **5,105,776** — 2026年7月17日12:50 UTC（05:50 PDT）。

更多关于引导机制的说明：[https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## 2026年7月15日

**紧急治理投票（提案87）：移除Kimi-K2.6以实现快速重新引导**

`moonshotai/Kimi-K2.6`在第328-329轮失去了PoC验证多数支持（详情见[此处](https://gonka.ai/docs/network-updates/#july-15-2026)）。现在将其从活跃集合中移除并重新引导，是使其以最小停机时间恢复的最快方式 —— 与6月提案78采用的恢复路径相同。

该提案将在下一轮PoC前从PoC参数中移除`moonshotai/Kimi-K2.6`，随后立即重新添加，Kimi将从第331轮开始进入标准引导流程。

**主机所需操作**

1. 在截止日期前对提案87进行投票 —— 紧急窗口时间很短。
2. 提供Kimi服务的主机：请保持Kimi配置就绪，随时准备在引导PoC时切换您的MLNode。
3. 在进行引导委托时：请勿委托给守护节点；将委托分散到独立的Kimi主机上。

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望由另一个密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过`inferenced`查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投票（`yes`，`no`，`abstain`，`no_with_veto`）：`--unordered`和`--timeout-duration`标志需要`inferenced`，v0.2.13或更高版本。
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 87 -o json --node $NODE_URL/chain-rpc/
```

**截止日期*** 投票时间：2026-07-15 17:01 ~ 2026-07-16 05:01（PDT）/ 2026-07-16 00:01 ~ 2026-07-16 12:01（UTC）（紧急，0.667 是票阈值；出勤率重要，请尽快投票）。
* 引导意图截止日期和纪元时间将在引导说明中跟进。

## 2026年7月15日

**Kimi-K2.6 事件（纪元 328–329）：发生了什么、恢复计划以及委托指导的变更**

在纪元 328 中，`moonshotai/Kimi-K2.6` 失去了其 PoC 验证的多数票。在纪元 329 开始时，运行 Kimi 的主机被移出该组。网络其余部分正常运行。

**发生了什么**

两台运行 Kimi 的监护人操作服务器同时故障：

* 其中一台服务器上，运行 Kimi 的 MLNode 因供应商端问题而崩溃。大量 Kimi 委托集中在这台主机上，因此其故障立即移除了这些投票。
* 第二台服务器因内存不足而丢失了其网络节点。

Kimi 的验证投票一直接近 2/3 阈值，因此这次故障足以使该组低于多数。监护人平票决胜机制未触发：当前未赋予模型投票权重的监护人会被过滤出平票决胜机制。这是一个已知问题，将在即将发布的 v0.2.14 升级中修复。

这种情况类似于纪元 306–307 的事件。纪元 329 开始时的投票详细信息仍在确认中；此摘要可能存在小幅修正。

**恢复计划**

恢复 Kimi 最安全的方式是通过全新引导（约 1.5 个纪元）重新添加：

1. [今天] 一项紧急提案将在下一次 PoC 之前移除 Kimi，并在之后立即重新添加。后续将发布包含提案 ID、投票命令和截止日期的单独公告。
2. [明天] Kimi 将再次通过标准引导流程：声明意图、部署窗口、PoC 存储提交。在意图截止日期前将发布说明。

**委托指导变更——请阅读**

之前的指导（包括 2026 年 6 月 27 日的引导公告）建议将监护人节点作为委托目标。此建议现被撤销：

* **请勿委托给监护人节点。** 监护人是 PoC 验证的备用机制。将委托集中于它们会将主机制与备用机制绑定到同一硬件上——本次事件正是这种故障模式。协议层面的限制正在讨论中。
* **避免将委托集中于任何单一主机。** 在支持基于百分比的多主机委托之前，请将委托分散到多个独立运行该模型的主机上。如果您运行多个节点，请向您自己运行模型的节点委托。
* **如果您能直接运行 Kimi——这是最大的帮助。** 更多直接主机意味着更多验证权重，且无单点故障。

**已在进行中的修复*** PoC 验证中的监护人投票（监护人始终可投票）——v0.2.14。
* 自委托问题——v0.2.14。
* Nonce 重复——v0.2.14（当前由早期 API 更新处理）。
* 网络节点的内存增长——已在 devshard v3 中修复；需要从 v1/v2 迁移。完全迁移后，v1/v2 将被移除且 `/v1/devshard` 关闭。为 `api` 和 `versiond` 容器设置独立的内存限制。

**主机所需操作**

1. 一旦紧急 Kimi 提案上链（后续公告），请对该提案进行投票。
2. 如果您计划提供 Kimi：关注引导说明，并准备好声明意图。
3. 如果您为 Kimi 委托：选择非监护人委托目标；尽可能将权重分散到多个独立主机上。
4. 经纪人：立即把 devshard 流量迁移到 `/devshard/v3`。这将修复内存增长问题，并在移除 v1/v2 前必须完成。
5. 检查网络节点的内存并设置容器内存限制（`api`、`versiond`）。

## 2026年7月11日

**v0.2.13-devshard-v3 运行时升级提案已通过治理**

devshard v3 运行时已通过链上批准并添加到 `DevshardEscrowParams.approved_versions`。

该提案涵盖 [devshard v3 发布。](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.14/proposals/governance-artifacts/update-v0.2.13-devshard-v3)

这是一个仅限 devshard 的运行时升级。它独立于完整链软件升级运行，不需要链二进制升级。

提案批准后，v3 现在与现有 devshard 运行时并行运行。新进程在 `/devshard/v3` 前缀下提供服务，而现有 devshard 流量可继续在早期运行时前缀上运行，直到经纪人将流量切换到 v3。

该发布将 `devshardd` 二进制文件作为 Gonka 发布工件发布。`versiond` 会自动下载二进制文件，验证 sha256 哈希，并在现有 `versiond` 容器内启动额外的 `devshardd` 进程。

对于这种仅限 devshard 的运行时升级，无需进行主网重启或手动主机操作。

**操作项**

已列入白名单的 devshard 创建者应在主网 v0.2.14 链升级前，将推理流量切换至 `/devshard/v3`。这将使他们能够在链升级期间继续提供推理服务，而无需依赖已弃用的经典 API 路径。

**关键变更**

- 已准备代理，使其在 v0.2.14 链升级期间无需依赖已弃用的经典 API 路径即可继续提供推理服务。
- 改进了 RAM 利用率。
- 修复了网关运行时行为。
- 启用了 SQLite 和 Postgres 存储之间的安全切换。

## 2026 年 7 月 8 日

**v0.2.13-devshard-v3 运行时升级提案已进入治理阶段**

本提案涵盖 [devshard v3 发布版本。](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.14/proposals/governance-artifacts/update-v0.2.13-devshard-v3)

这是一个仅限 devshard 的升级。它独立于完整的链软件升级运行。一旦获得批准，v3 将与现有的 devshard 运行时并行运行。

v3 运行时使代理能够在 v0.2.14 链升级期间无需依赖已弃用的经典 API 路径继续提供推理服务。同时改进了 RAM 利用率，修复了网关运行时行为，并启用了 SQLite 和 Postgres 存储之间的安全切换。

**升级计划**

devshard 运行时通过链上参数提案进行升级，而非完整的链软件升级。

该提案在 `DevshardEscrowParams.approved_versions` 中注册一个新条目：

- `name`: `v3`
- `binary`: `https://github.com/gonka-ai/gonka/releases/download/release%2Fv0.2.13-devshard-v3.0.0/devshardd.zip`
- `sha256`: `ca1294fc8db3f0907a01f362eb4b13665f66d0fd12cfc6f01468b1e27f0bab63`
  
发布版本将 `devshardd` 二进制文件作为 Gonka 发布工件发布。如果链上提案获得批准，`versiond` 将自动下载该二进制文件，验证 sha256 哈希值，并在现有的 `versiond` 容器内启动一个额外的 `devshardd` 进程。
新进程通过 `/devshard/v3` 前缀提供服务。现有的 devshard 流量可以继续使用早期的运行时前缀，直到代理将流量切换至 v3。在此类升级期间，无需主网重启或手动主机操作。

**如何投票**

如果您没有直接访问具有投票权的密钥，或希望由另一个密钥代为投票，请参阅 [指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过 `inferenced` 进行。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
投出您的投票（`yes`，`no`，`abstain`，`no_with_veto`）：`--unordered` 和 `--timeout-duration` 标志需要 v0.2.13 或更高版本的 `inferenced`。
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 83 -o json --node $NODE_URL/chain-rpc/
```
**截止日期**

投票截止：2026 年 7 月 11 日，UTC 时间 06:41:34

## 2026 年 7 月 8 日

**升级 v0.2.14 的 PR 审查**

[拉取请求](https://github.com/gonka-ai/gonka/pull/PR) 针对下一个链上软件升级 v0.2.14 已开放审查。

主网链/API 工作重点包括：PoC 重复工件保护、早期共享检测、经典推理 API 废弃（在主网上禁用 `/v1/chat/completions` 计费并从 API 二进制文件中移除嵌入的 `/v1/devshard`）、奖励接收者路由以及升级时的安全修复。

devshard 部分准备了 v3 运行时，使代理能够在链升级期间无需依赖已弃用的经典 API 路径提供推理服务，同时提升 RAM 利用率并支持 SQLite 和 Postgres 存储之间的安全切换。

**升级计划**

节点二进制文件通过链上软件升级提案进行升级。现有主机无需在升级过程中手动更新其 `api` 或 `node` 容器。
在此分支上将单独发布 devshard v3 版本，并在主网链升级前进行部署。提前将推理流量切换至 `/devshard/v3` 的代理可以在链升级期间继续提供推理服务。

**提议流程**

1. 活跃主机在 [GitHub](https://github.com/gonka-ai/gonka/pull/PR) 上审查本提案。
2. devshard v3 发布版本将在主网链升级前提出并部署。
3. 经纪人将推理流量切换至 `/devshard/v3`。
4. 如果链上提案获得批准，此 PR 将在链上升级执行后立即合并。
5. 请直接审查 PR 代码，并对您发现的任何问题、疑问、改进建议、边缘情况或漏洞留下评论。

有意义的审查贡献，包括重要评论、漏洞发现和安全问题，可能在下一次升级周期中获得社区奖励。

本次仅为对 Pull Request 的审查请求，不启动正式投票。治理投票流程将在审查期结束后开始。

**Devshard v3 治理投票**

Devshard v3 发布版本将在主网链升级前提出并部署，以便经纪人能够在升级运行前将推理流量移至 `/devshard/v3`。

**主机操作事项**

1. 现在 —— 审查 PR。请阅读 GitHub 上的 PR #1267，并对您发现的任何问题、疑问、改进建议、边缘情况或漏洞留下评论。
2. 现在 / 主网升级前 —— 更新您的 API 和桥接器。为确保主网升级期间以太坊桥接器的稳定性，请提前根据指南将 `api` 二进制文件和桥接镜像更新至 0.2.14。如果您已更新 `api` 二进制文件，则只需更新桥接镜像并重启桥接容器。如果您已完成上述两个步骤，则无需重复操作。如果您有多个节点，请逐个更新，并在非 PoC 或 cPoC 期间执行此步骤。
3. 对 devshard v3 进行投票。
4. 经纪人 —— 将推理流量切换至 `/devshard/v3`。一旦 devshard v3 发布版本部署完成，请将推理流量移至 `/devshard/v3`，以便在链升级期间继续提供推理服务。
5. 仪表板维护者 —— 准备调整指标统计方式。详细说明将在 `devshard v3` 投票启动并顺利接近结束时另行发布。

## 2026 年 7 月 6 日

**安全更新：PoC-v2 权重验证加固 —— 更新您的 API 容器**

上周，HackerOne 上报告了 PoC-v2 权重路径中的一个漏洞。参与者可夸大其计算权重，从而影响区块奖励、共识投票权和治理投票权。

根据历史数据，此前未观察到此类攻击。但在当前周期中，已检测到主机 `gonka1w7s4pharl5qs2lupxkuw2c0gzcls8chehwafg3` 正在使用该攻击。

针对即将发布的 v0.2.14 链升级，已准备好永久修复此问题的补丁。由于攻击已在使用中，因此在升级前提供仅 API 的热修复方案 —— 可异步部署，通过加强 PoC-v2 验证阻止攻击，使复制计算无法通过采样检查。

请更新您的 API 容器。
请确保在非 PoC 或 cPoC 期间执行此步骤。
为降低风险，请逐台部署（一次一台）：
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

## 2026年6月27日

**Kimi-K2.6 启动：第311轮的再次尝试**

`moonshotai/Kimi-K2.6` 在第311轮再次尝试启动。希望提供 Kimi 服务的主机必须在第310轮期间声明其意向，并在新轮次开始前准备好节点。守护节点也将运行 Kimi，因此不愿运行它的主机可以将其权重委托给该节点。

**将运行 Kimi 的主机**

1. 在第310轮期间、区块 **4,797,456** 之前（约6月28日 ~12:00 UTC）声明 PoC 意向：
```
./inferenced tx inference declare-poc-intent moonshotai/Kimi-K2.6
```
2. 如果足够多的主机声明意向，则在第311轮开始前约500个区块的窗口期内将您的节点切换至 Kimi（PoC 开始约在6月28日 ~12:47 UTC）。

**将不运行 Kimi 的主机**

将您的权重委托给运行 Kimi 的主机（或发送拒绝）：
```
./inferenced tx inference set-poc-delegation moonshotai/Kimi-K2.6 <DELEGATEE>
```
~~守护节点 `gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5` 将运行 Kimi，可作为委托目标。~~

> **更新（2026年7月15日）：此建议已撤销 —— 请勿委托给守护节点。** 守护节点是 PoC 验证的后备机制，必须与委托保持独立。请选择一个非守护节点且运行该模型的主机，并避免选择已是主要委托目标的主机。有关更新的委托指南，请参阅 [多模型 PoC 指南](https://gonka.ai/docs/host/multi_model_poc/)。

**关键时间点*** 意向截止时间（第310轮）：区块 **4,797,456** —— 约6月28日 ~12:00 UTC。
* 第311轮开始：区块 **4,797,956** —— 约6月28日 ~12:47 UTC。

更多关于启动机制的说明：[https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## 2026年6月26日

**紧急治理投票79：恢复 `moonshotai/Kimi-K2.6` 并添加 `GLM-5.2`****主要变更****1. 恢复 `Kimi-K2.6`**

`Kimi-K2.6` 将与 `weight_scale_factor=0.9` 一同恢复。该系数设定为：在8xB300硬件上，Kimi 的共识权重与主模型 MiniMax 大致相当。此设定并非偏向任何硬件——MiniMax 上已具备相同的权重。对于运行 Kimi 而非 MiniMax 的8xB300主机，将获得约1%的收益。
此方案使 Kimi 非常适合 8xB200 和 8xB300 服务器。

按硬件类型估算的共识权重：
[https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing)

常规启动流程从第309轮开始。由于投票将在 PoC 前约1小时结束，请在投票结束后立即提交 `MsgDeclarePoCIntent`。
更多关于启动的信息：https://gonka.ai/docs/host/kimi-bootstrap/

**2. 添加 `GLM-5.2`**

`GLM-5.2` 将与 `weight_scale_factor=2.47` 和 `penalty_start_epoch=500` 一同添加（这实际上取消了该模型的不参与惩罚）。该系数设定为：在8xB300硬件上，GLM-5.2 的共识权重与 MiniMax 大致相当。此设定并非偏向任何硬件。对于运行 GLM-5.2 而非 MiniMax 的8xB300主机，将获得约2%的收益。
此方案使其非常适合 8xB300 服务器。

按硬件类型估算的共识权重：
[https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1yQ-8UHnHC5pvqd6uDB1dRPzHJ2qfJoQrXssXIGi8QMg/edit?usp=sharing)

MLNode 版本和操作说明将在投票结束后发布。

**启动机制说明**

两种模型均通过标准启动流程进入，主机可在投入硬件前确认其可行性：

1. **声明意向。** 计划提供 Kimi 或 GLM-5.2 服务的主机需在 `start_poc - deploy_window` 的启动快照前为该模型提交 `MsgDeclarePoCIntent`。
   
2. **预资格快照。** 在 `start_poc - deploy_window`，链将快照意向和委托，并发出建议性的预资格事件（治理批准、权重阈值 `W_threshold`、最少成员数 `V_min`、>2/3 可达性）。这使操作员能在配置硬件前确认模型是否可行。
   
3. **部署窗口。** 已声明意向的主机在部署窗口期内为其模型配置 MLNode。
   
4. **PoC 开始。** 成员资格由 PoC 开始时实际提交 PoC 存储提交的主机决定——而非仅凭声明意向。只有满足资格条件的模型才会激活。

**若获批准的效果**

从第309轮开始（PoC 开始约6月26日15:25 UTC；生效约16:00 UTC），前提是各模型满足启动资格条件：

* `moonshotai/Kimi-K2.6` 再次成为活跃的 PoC 模型。
* `zai-org/GLM-5.2-FP8` 作为可选 PoC 模型可用，且无非参与惩罚。
* `MiniMaxAI/MiniMax-M2.7` 仍为基础模型。

**为何紧急**

提案必须在第308轮结束前完成，以便两个模型都能启动进入第309轮。每轮约22.8小时，标准48小时投票周期无法容纳在一个轮次内；而12小时紧急周期可以。创世守护节点预计支持本提案。

**主机需采取的操作**

1. **要提供 Kimi：** 在投票结束**后立即**为 `moonshotai/Kimi-K2.6` 声明意向。然后，在 PoC 309 期间将您的 MLNode 切换至该模型。在 PoC 开始前有约500个区块的安全窗口，在此期间切换是安全的，因为此期间无 cPoC。

2. **要提供GLM-5.2：** 在部署窗口期间为`zai-org/GLM-5.2-FP8`声明意向并配置您的MLNode。提供服务是自愿的——未选择参与的主机不会受到任何惩罚。

3. **要继续使用MiniMax：** 继续提供`MiniMaxAI/MiniMax-M2.7`——无需任何操作。

4. **在截止日期前对提案79进行投票。** 加急窗口时间很短。

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望使用其他密钥代为投票，请参阅[指南](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将冷密钥的治理投票权限授予热密钥。提案详情和投票可通过`inferenced`查看：任何活跃节点均可使用：

* http://node1.gonka.ai:8000
* http://node2.gonka.ai:8000
* https://node3.gonka.ai

投出您的投票（`yes`，`no`，`abstain`，`no_with_veto`）：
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
要检查投票状态：
```
    export NODE_URL=https://node3.gonka.ai/
    ./inferenced query gov votes 79 -o json --node $NODE_URL/chain-rpc/
```
**截止日期*** 提案79投票截止：*2026年6月26日14:18:58 UTC*（加急）。
* 加急提案要求0.667的赞成阈值；参与率很重要，请尽快投票。

## 2026年6月25日

**提案78已通过：`MiniMaxAI/MiniMax-M2.7`现为唯一PoC模型；Kimi K2.6和Qwen3-235B已被移除**

提案78的加急投票已通过。这些变更自第308个纪元起生效。

**当前生效内容**

1. 委托`initial_model_id`已设置为`MiniMaxAI/MiniMax-M2.7`——MiniMax为基座模型。
2. `MiniMaxAI/MiniMax-M2.7`是PoC参数中唯一的模型。
3. `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`和`moonshotai/Kimi-K2.6`已从PoC参数中移除。
4. `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`和`moonshotai/Kimi-K2.6`已从治理模型中删除。

自第308个纪元起，`MiniMaxAI/MiniMax-M2.7`是唯一的活跃PoC模型。Qwen3-235B和Kimi K2.6不再活跃。

**主机所需操作*** 请确保您的MLNode正在提供`MiniMaxAI/MiniMax-M2.7`。任何仍使用Qwen或Kimi的主机，直到切换前将无法获得本纪元的cPoC奖励。
* 有意再次提供Kimi的主机应保留Kimi的配置并准备在PoC 309时将MLNode切换回Kimi——在第308纪元期间将进行一项恢复Kimi的投票。

**即将进行**

在第308纪元期间将进行一次加急投票，合并两项变更，均将于第309纪元生效（PoC开始时间约为2026年6月26日15:25 UTC）：

* **恢复Kimi K2.6**——重新添加Kimi并重启其引导流程。
* **添加GLM-5.2**——添加GLM-5.2，**不设不参与惩罚**，以便主机可自愿选择参与，提前衡量模型需求，不提供服务的主机不会受罚。

## 2026年6月25日

**加急治理投票（提案78）：MiniMax-M2.7成为唯一PoC模型；Kimi K2.6被移除以便快速重启；Qwen3-235B退役**

`moonshotai/Kimi-K2.6`目前缺乏足够的投票以通过PoC验证。因此，提供Kimi的参与者已被移出组别，Kimi无法进入下一个纪元。现在将其从活跃集合中移除并重新引导，是最快恢复且停机时间最短的方式。

一项加急提案现已上链，以便在下一个纪元开始前生效。
链上提案在一次投票中执行以下操作：
1. 将委托`initial_model_id`设置为`MiniMaxAI/MiniMax-M2.7`，使MiniMax成为基座模型。
2. 仅在PoC参数中保留`MiniMaxAI/MiniMax-M2.7`。
3. 从PoC参数中移除`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`和`moonshotai/Kimi-K2.6`。
4. 从治理模型中删除`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`和`moonshotai/Kimi-K2.6`。

**每项变更的目的*** **Kimi K2.6——移除以便快速恢复。** 由于Kimi缺乏足够的PoC验证投票，将其移除并重新引导是最快恢复且停机时间最短的方式。下一纪元将进行恢复Kimi的投票。
* **Qwen3-235B——退役（独立、无关变更）。** 退役旧版Qwen3-235B是一项独立的、此前已请求的阵容调整。它与Kimi情况无关，仅因同样是PoC阵容变更而一并包含在此处。
* **MiniMax-M2.7 — 已升级为基础模型。**

由于重置必须在第307个周期结束前完成，因此这些变更合并为一次紧急投票。每个周期约22.9小时，标准的48小时投票周期无法容纳在一个周期内；而12小时的紧急周期可以。创始守护者应支持本提案。

**若获批准的效果**

从第308个周期开始（~UTC 6月25日17:25），`MiniMaxAI/MiniMax-M2.7`将成为唯一的活跃PoC模型。Qwen3-235B和Kimi K2.6将不再活跃。恢复Kimi将在下一个周期的后续投票中处理。

**主机所需操作**

1. **在PoC 308开始前，将您的MLNode切换至`MiniMaxAI/MiniMax-M2.7`。** 所有主机——包括当前使用Qwen或Kimi的主机——都必须将MLNode切换至MiniMax。在PoC开始前有约500个区块的窗口期可以安全切换，因为此时没有cPoC。请现在预先下载FP8权重（如尚未就绪），以避免在周期边界时遭遇Hugging Face速率限制。
2. **请在截止前对提案78进行投票。** 紧急窗口期很短。
3. 计划再次提供Kimi的主机仍应现在将MLNode切换至MiniMax，但需准备好在PoC 309时将其切换回来——第308周期将进行恢复Kimi的投票。


**接下来的内容*** **恢复Kimi K2.6** —— 第308周期将进行后续投票，以重新添加Kimi并重启其引导过程。
* **GLM-5.2** —— 后续提案将添加GLM-5.2，**且不设不参与惩罚**，因此主机可选择加入，提前测试模型需求，而不参与的主机不会受到惩罚。

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅[指南](https://gonka.ai/docs/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)了解如何将冷密钥的治理投票权限授予热密钥。提案详情和投票可通过`inferenced`访问：任何活跃节点均可使用：

* http://node1.gonka.ai:8000
* http://node2.gonka.ai:8000
* https://node3.gonka.ai

投出您的投票（`yes`，`no`，`abstain`，`no_with_veto`）：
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

检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 78 -o json --node $NODE_URL/chain-rpc/
```

**截止日期*** 提案78投票结束：**2026年6月25日15:39:53 UTC**（紧急）。
* 第308个纪元将在稍后形成：PoC开始约16:50 UTC，生效约17:25 UTC。
* 紧急提案需达到0.667的通过阈值；参与率很重要，请尽快投票。

## 2026年6月22日

**v0.2.13-devshard-v2运行时升级提案已通过治理**

devshard v2运行时已获链上批准并添加至`DevshardEscrowParams.approved_versions`。

本提案涵盖devshard v2发布：[https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0)

这是首次仅针对devshard的运行时升级。它独立于完整链软件升级，无需链二进制升级。

提案通过后，v2现在可与现有的v1 devshard运行时并行运行。新进程在`/devshard/v2`前缀下提供服务，而现有的v1流量继续在`/devshard/v1`和`/v1/devshard`上运行。

发布版本将`devshardd`二进制文件作为Gonka发布工件。`versiond`自动下载二进制文件，验证sha256哈希，并在现有的`versiond`容器内启动额外的`devshardd`进程。

对于这种仅针对devshard的运行时升级，无需重启节点容器或手动执行主机步骤。

**关键变更**

- 移除了种子揭示轮次，密封已完成的推理统计信息，并修剪负载，以避免长时间运行的会话将所有已服务的推理保留在RAM或状态中。
- 通过OpenTelemetry和Prometheus添加了内部devshard追踪和指标。
- 通过Grafana、Jaeger、Prometheus、Loki、Promtail和cAdvisor添加了join-stack可观测性。
- 将每个推理的验证计数器移出状态根，存入SQLite/Postgres，并在推理修剪后通过devshard统计端点暴露每个插槽的总计数。
- 在纪元变更时修剪旧纪元存储，将SQLite/Postgres模式设置移出热路径，并强制每个进程仅选择一个存储后端。

## 2026年6月15日

**v0.2.13-devshard-v2运行时升级提案已进入治理阶段。**

本提案涵盖devshard v2发布：[https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0](https://github.com/gonka-ai/gonka/releases/tag/release/devshard/v2.0.0) 
这是首次仅针对devshard的升级。它独立于完整链软件升级。若获批准，v2将与现有的v1 devshard运行时并行运行。
详情请参阅[升级设计文档](https://github.com/gonka-ai/gonka/blob/devshard-0.2.13-v2/devshard/docs/upgrade.md)和[版本化包](https://github.com/gonka-ai/gonka/tree/devshard-0.2.13-v2/versioned)。

**关键变更**

1. 移除种子揭示轮次，密封已完成的推理统计信息，并修剪负载，以避免长时间运行的会话将所有已服务的推理保留在RAM或状态中

2. 通过OpenTelemetry和Prometheus添加内部devshard追踪和指标

3. 通过Grafana、Jaeger、Prometheus、Loki、Promtail和cAdvisor添加join-stack可观测性

4. 将每个推理的验证计数器存储在状态根之外的SQLite/Postgres中，并在推理修剪后通过devshard统计端点暴露每个插槽的总计数

5. 在纪元变更时修剪旧纪元存储，将SQLite/Postgres模式设置移出热路径，并为每个进程选择恰好一个存储后端

**升级计划**

devshard运行时通过链上参数提案升级，而非完整链软件升级。

该提案在`DevshardEscrowParams.approved_versions`中注册一个新条目。

发布版本将`devshardd`二进制文件作为Gonka发布工件。如果链上提案获得批准，`versiond`将自动下载二进制文件，验证sha256哈希，并在现有的`versiond`容器内启动额外的`devshardd`进程。

新进程在`/devshard/v2`前缀下提供服务。现有的v1 devshard流量继续在`/devshard/v1`和`/v1/devshard`上运行。此类升级期间无需重启节点容器或手动执行主机步骤。

**如何投票**

如果您没有直接访问拥有投票权密钥的权限，或希望由另一个密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)了解如何将治理投票权限从冷密钥授予热密钥。
提案详情和投票可通过`inferenced`查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai
  
投出您的选票（`yes`、`no`、`abstain`、`no_with_veto`）：`--unordered`和`--timeout-duration`标志需要v0.2.13或更高版本的`inferenced`。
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
检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 76 -o json --node $NODE_URL/chain-rpc/
```
**截止日期**

投票结束：2026年6月17日 23:39:02 UTC

## 2026年6月6日

**[仅适用于devshard的升级PR](https://github.com/gonka-ai/gonka/pull/1289) 现已开放评审。**

这是首次仅适用于devshard的升级，因此流程不同于标准链升级。Devshard升级独立于主区块链更新devshard运行时，无需通过Cosmovisor协调全节点升级，不影响主网行为，且预计不会导致推理服务中断。

如果通过治理流程批准，新版本的devshard将与现有的v1运行时并行运行。

请直接审查PR，并对任何发现、问题、改进建议、边界情况或潜在漏洞留下评论。

有意义的评审贡献，包括重要评论、错误发现和安全问题，可能有资格在下一个升级周期获得社区奖励。

本次仅为PR评审邀请，不启动正式投票。治理投票流程将在评审期结束后开始。

## 2026年5月28日

**MiniMax-M2.7 已在 Gonka 网络上线**

v0.2.13中宣布的引导阶段已完成。自链纪元278起，MiniMaxAI/MiniMax-M2.7 与 Qwen3-235B 和 Kimi K2.6 一同成为活跃模型组，MiniMax组中获得的PoC权重现在将以校准系数0.3024转换为共识权重。

MiniMax的每模型参与强制执行现已生效。已为MiniMax选择DIRECT、DELEGATE或REFUSE的主机无需执行任何其他操作——现有设置将继续有效。尚未做出选择的主机建议尽快选择，以避免每纪元惩罚（[https://gonka.ai/docs/host/quickstart/#optional-poc-delegation-and-refusal](https://gonka.ai/docs/host/quickstart/#optional-poc-delegation-and-refusal)）。

## 2026年5月26日

**升级已执行：v0.2.13 现已在主网上线**

Upgrade Proposal v0.2.13（提案ID 54）的链上治理投票已结束。
该提案已获批准，并已在区块 `4267300` 成功执行主网升级。

## 2026年5月25日

**升级 v0.2.13：提前下载二进制文件和 MiniMax-M2.7 权重**

v0.2.13升级提案（提案ID [54](https://github.com/gonka-ai/gonka/pull/1143)）已通过链上治理，升级现已安排。

- 升级高度：4267300
- 预计升级时间：2026年5月26日 14:42 UTC（07:42 PDT）

提前下载二进制文件和权重有助于避免在升级窗口期间依赖GitHub / Hugging Face的可用性。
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


## 2026年5月22日

**v0.2.13 投票结束 — 正在准备在高度 4267300 升级**

针对 [Upgrade Proposal v0.2.13](https://github.com/gonka-ai/gonka/pull/1143)（提案 ID `54`）的链上治理投票已结束。该提案已 **通过**。

升级将在主网 **区块高度 4267300** 自动执行（约 **2026年5月26日 星期二 14:42 UTC** / **07:42 PDT**）。

**提醒**

1. 请确保您的桥接容器已更新并同步。以太坊主网桥接合约（`0x972a7a92d92796a98801a8818bcf91f1648f2f68`）、USDC/USDT 代币元数据和 CW20 `wrapped_token` 代码 ID `105` 均通过升级处理器注册，因此桥接将在升级高度在主网上激活。验证说明：[https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026)。
2. 如果您计划提供 `MiniMaxAI/MiniMax-M2.7`，请现在预下载约 230 GB 的 FP8 权重。在启动窗口期间，Hugging Face 的速率限制和带宽饱和可能导致错过首次资格检查。
3. 升级完成后，每个主机都需要为**每个**治理批准的模型声明参与模式 — `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`、`moonshotai/Kimi-K2.6` 和 `MiniMaxAI/MiniMax-M2.7`。仅运行其中一个或两个模型的主机仍需为其他模型选择 DELEGATE 或 REFUSE。MiniMax 截止时间为 **链纪元 `278`**。从第 278 个纪元开始，未采取任何操作的主机会对其全部权重施加每纪元 15% 的惩罚。
4. 请在升级窗口期间保持在线，以便及时应用任何后续步骤或缓解指令。确保 `.inference/data` 有足够的空闲空间用于 cosmovisor 状态备份；如果 `application.db` 较大，请在升级前应用 [cosmovisor 备份指南中的清理技术](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)。
5. v0.2.13 校准将 Kimi K2.6 `WeightScaleFactor` 从 `1.26` 调整为 `0.78`，以反映 Qwen-on-B200 参考的 vLLM-0.20.1 吞吐量基线。此调整**仅适用于您共识权重中 Kimi 相关的部分**；您的 Qwen 相关权重和 Kimi 内部 PoC 分布保持不变。在 B200/B300 上，Kimi 仍是收益最高的选项；在 H100/H200 上，MiniMax-M2.7 成为与 Qwen 相当、高于 Kimi 的选项。

- 提案：[https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)
- 迁移逻辑：[`upgrades.go`](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/inference-chain/app/upgrades/v0_2_13/upgrades.go)

## 2026年5月20日

**v0.2.13 升级提案进入治理**

[v0.2.13 提案](https://github.com/gonka-ai/gonka/pull/1143) 已重新上链并开放投票。这是对之前发布但未通过提案的重新提交，现已更新多项内容。

- 包括：Kimi 的重新校准权重（`0.78`）、新模型 `MiniMaxAI/MiniMax-M2.7`、验证阈值更新、devshard 存储重构，以及若干 PoC/奖励修复。
- 在主网上激活以太坊桥接（参见下方专用部分）。
- 该提案将升级后的宽限期延长至 3000 个区块，以便主机在新快照逻辑稳定期间不受惩罚。
- 治理：将创世守护者投票权降至约 25%，并设置链上法定人数为 0.25。若守护者弃权，非守护者需在剩余 75% 中达到约三分之一的参与率才能满足法定人数（参见 inference-chain 部分）。
- 所需准备：桥接容器检查、MiniMax 决策、仪表板更新、投出选票。
- 除非提案获得批准，否则链上无任何变化。

PR：[https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

**关键变更****模型**

- 将 `MiniMaxAI/MiniMax-M2.7` 添加为治理批准的模型和 PoC 模型。
- 更新推理验证阈值：
    - Qwen 235B：`0.940`
    - Kimi K2.6：`0.900`
    - MiniMax-M2.7：`0.922`
- 根据 vLLM 0.20.1 发布后的 Qwen-on-B200 参考重新校准 `WeightScaleFactor` 值：
    - Qwen 235B：`0.359`（不变）
    - Kimi K2.6：`0.78`（从 1.26 下调，Kimi 在相同 PoC 权重下的每纪元共识权重减少约 38%）
    - MiniMax-M2.7：`0.3024`

参考数据：[https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0)

**inference-chain**

- 将 devshard 非法数限制从 `20_000` 提升至 `1_000_000`。
- 将每个纪元的最大 devshards 数量从 `100` 提升至 `500_000`。
- 修复新模型启动期间确认 PoC 奖励核算。
- 在本次升级纪元剩余时间内禁用确认 PoC，以便新快照逻辑从下一个纪元干净启动。
- 当参与者重新激活时，重置 `ConsecutiveInvalidInferences`。
- 为在 v0.2.12 之前加入的 DAPI 补全缺失的 `MsgRespondDealerComplaints` 授权授权。
- 修复了可能导致桥接和流动性池合约调用中出现间歇性权限错误的连接问题。
- 将创世守护者调整后的投票权降低至约 25%，并将链上治理法定人数设置为 `0.25`。在守护者不投票的情况下，这使得剩余 75% 投票权的有效法定人数为 1/3（`0.25 / 0.75 = 0.334`）。
- 向 `allowed_creator_addresses` 添加 4 个早期主机和经纪人。

**Ethereum 桥接主网激活**

- 通过升级处理程序激活 Ethereum 主网桥接设置。
- 注册 Ethereum 桥接合约地址 `0x972a7a92d92796a98801a8818bcf91f1648f2f68`、USDC 和 USDT 代币元数据、桥接交易授权以及 CW20 `wrapped_token` 代码 ID `105`。
- 激活后，桥接将启用 Gonka 主网与 Ethereum 之间的跨链传输（包括在 Ethereum 上封装 GNK 以及桥接 USDC/USDT）。封装/解封装脚本和操作员工作流程将另行文档化。

**decentralized-api & devshard**

- 默认在端口 `9400` 启用 `NodeManagerGrpcPort`。
- 为 devshard 状态添加 Postgres 支持。
- 为 SQLite 和 Postgres devshard 数据库添加清理功能。
- 添加状态快照以加快 devshard 启动和恢复速度。
- 修复 OpenAI 兼容 API 响应解析问题。
- 修复长时间启动行为和 devshard 失效流程的边缘情况。

**升级计划**

如果获得批准，二进制版本将通过链上升级提案进行更新。有关升级流程的更多信息，请参阅 [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/docs/upgrades.md)

**升级前的必要操作**

如果提案获得批准，建议进行以下准备工作。

**在第 278 个周期前选择 `MiniMaxAI/MiniMax-M2.7` 参与方式（届时开始处罚）**

对于每个经治理批准的模型，多模型 PoC 要求每个主机明确选择参与方式（DIRECT / DELEGATE / REFUSE）。在模型的 `PenaltyStartEpoch` 之后不采取任何操作将导致处罚。在此阶段，您应提前决定首选选项，以便在提案通过且升级成功应用于主网时能够迅速行动。

**桥接容器更新/验证**

所有主机请验证其桥接容器是否已部署、运行最新版本并正确同步。部分主机可能已部署桥接容器。在这种情况下，请先确认您正在运行当前版本，再采取进一步操作。
请遵循以下说明：[https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026)

**仪表板/浏览器更新（升级前或升级后）**

请主机更新仪表板/浏览器。请从 `gonka/deploy/join` 目录运行以下命令。如果您尚未本地克隆 `gonka` 仓库，请先参考加入网络指南。此仪表板更新仅为容器拉取，无论投票结果如何，均可在投票结束前或结束后安全运行。
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**如何投票**

如果您无法直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅 [指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf) 了解如何将治理投票权限从冷密钥授予热密钥。
提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的投票（`yes`、`no`、`abstain`、`no_with_veto`）：`--unordered` 和 `--timeout-duration` 标志需要 v0.2.12 或更高版本的 `inferenced`。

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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 54 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026 年 5 月 22 日 22:12:25 UTC
- 提议的升级高度：4267300
- 预计升级时间：2026 年 5 月 26 日 14:42:02 UTC
- 操作员时间线：投票于 5 月 22 日 22:12 UTC 结束 → 升级高度约 5 月 26 日 14:42 UTC → 升级周期其余部分跳过确认 PoC（≤10000 区块宽限期）→ MiniMax 启动快照在 start_poc − 500 块时（约提前 43 分钟）→ 升级后下一个周期边界启动首个 MiniMax PoC 阶段 → MiniMax 处罚在链周期 278 时执行。

**注意**

- 请确保在升级窗口期间保持在线，以便及时应用任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整状态备份；请确保有足够的磁盘空间（主网 `application.db` 的 Cosmovisor 备份通常为数十 GB，请提前确认）。有关如何安全删除 `.inference` 目录中旧备份的指南，请参阅 [文档。](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- 如果 `application.db` 占用了大量磁盘空间，可以应用 cosmovisor 备份 [指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 中描述的清理技术。
- 该提案将有意在升级高度到升级周期结束（10000区块宽限期）之间跳过确认 PoC。如果获得批准，此跳过是预期行为，并非故障；新的快照逻辑将在下一个周期开始。
- 如果获得批准，升级后 devshard 存储可选择由共享的 Postgres 实例支持（与负载存储使用相同的环境变量）。本地 SQLite 将保持默认设置，并自动清理（保留最近3个周期）。
- 如果提案未通过（未达到法定人数，或 `no_with_veto` 超过⅓），链上无任何变更，升级将不会发生。操作员可能会看到 `PROPOSAL_FAILED` 状态；这是预期行为，无需采取任何操作。

## 2026年5月18日

代理容器可能会全局限制对 devshards 的并行连接数，而非按客户端限制

包含修复的 PR：[https://github.com/gonka-ai/gonka/pull/1183](https://github.com/gonka-ai/gonka/pull/1183)

要应用此修复，请：

1. 在 docker-compose.yml 中设置容器版本
```
...
  proxy:
    container_name: proxy
    image: ghcr.io/product-science/proxy:0.2.12-post5
...
```

2. 重启容器：
```
source config.env && docker compose up -d proxy --force-recreate --no-deps
```

在PoC/确认PoC阶段之外更新容器更安全。要检查是否存在确认PoC：
```
curl "https://node3.gonka.ai/v1/epochs/latest" | jq '.is_confirmation_poc_active'
```

## 2026年5月17日

**第267轮：PoC验证已恢复**

在第267轮中，PoC验证已成功完成，受影响的主机已能重新加入活跃集合。

第266轮的问题是由针对运行Kimi模型的主机的攻击引起的。网络继续运行，但该攻击与若干相关条件共同导致许多参与者未能进入第266轮。

在应用额外保护措施期间，推理服务可能暂时不可用。访问预计将逐步恢复，首先通过若干社区代理和经纪人端点。

**发生了什么**

在第266轮中，网络的活跃权重出现显著下降。

该问题已追溯至具有非标准语义的推理请求。此攻击向量影响了运行Kimi模型的主机，并干扰了它们的PoC参与。

在第267轮中，主机得以恢复，PoC验证已成功完成。

**推理可用性**

使用受影响的非标准语义的请求将不再被网络接受。

在相关保护措施实施期间，推理服务可能暂时不可用。访问预计将逐步恢复，首先通过若干社区代理和经纪人端点。

**第267轮中Kimi的权重**

由于现有协议规则：单一模型的总权重不得超过前一轮所有模型总权重的75%，Kimi在第267轮中的活跃权重较低。

由于第266轮的总活跃权重显著降低，该规则也限制了Kimi在第267轮中的权重。

随着未来轮次中正常的PoC参与持续进行，权重可能需要数天才能稳定。

**主机所需操作**

1. 尽可能保持您的API节点在线并可访问。这有助于保留对主机参与情况的可见性，并支持后续审查。
2. 监控下一阶段的PoC参与情况。确保您的节点如预期般进入PoC，并且活跃权重被正确反映。
3. 仅使用受支持的推理请求格式。不要发送或路由具有非标准请求语义的推理流量。
4. 预期可能出现临时推理中断。访问可能不会立即在所有地方恢复，预计将通过社区代理和经纪人端点逐步恢复。
5. 在社区频道或本帖中分享相关日志或观察结果。如果您的主机在第266轮受到影响，或在后续轮次中行为异常，这一点尤为重要。

## 2026年5月16日

**第266轮：PoC权重下降调查**

在当前轮次（#266）中，网络的活跃权重出现显著下降。
似乎PoC投票未能收集到本轮所需的投票。确切原因尚未确认，社区正在积极调查此情况。

**受影响参与者**

如果您的节点未能进入本轮，请尽可能保持您的API节点在线并可访问。
这可能有助于补偿委员会收集PoC参与的证据，并更准确地核算受影响的贡献。

**调查进行中**

社区成员正在审查第266轮期间发生的情况。一旦对根本原因有更清晰的了解，将分享更新。
如果您有相关的观察、日志、假设或其他有助于调查的技术背景，请在此处分享。

## 2026年5月15日

**v0.2.13升级提案进入治理**

[v0.2.13提案](https://github.com/gonka-ai/gonka/pull/1143) 现已上链并开放投票。

- 包括：Kimi（`0.78`）权重重新校准、新模型 `MiniMaxAI/MiniMax-M2.7`、验证阈值更新、devshard存储重构，以及若干PoC/奖励修复、以太坊桥接主网激活。
- 提案在升级后延长了宽限期，升级后3000个区块内不会惩罚主机。
- 必要准备：桥接容器检查、MiniMax决策、仪表板更新、投票。
- 除非提案获得批准，否则链上不会有任何变化。

PR：[https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

**关键变更****模型**

- 将 `MiniMaxAI/MiniMax-M2.7` 添加为治理批准的模型和概念验证模型。
- 在 vLLM 0.20.1 发布后，基于 Qwen-on-B200 参考重新校准 `WeightScaleFactor` 值：
    - Qwen 235B：`0.359`
    - Kimi K2.6：`0.78`
    - MiniMax-M2.7：`0.3024`
    - 参考数据：[https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1dHHlbhW1_hVgd7Q6MtmcVSOpmnl7NnynoTzPHJ1oU-g/edit?gid=0#gid=0)
- 更新推理验证阈值

**inference-chain**

- 将 devshard 随机数限制从 `20_000` 提高到 `1_000_000`。
- 将每个周期的最大 devshards 数量从 `100` 提高到 `500_000`。
- 修复新模型引导期间确认 PoC 奖励核算问题。
- 在本次升级周期剩余时间内禁用确认 PoC，以便新快照逻辑从下一个周期干净启动。
- 当参与者再次激活时，重置 `ConsecutiveInvalidInferences`。
- 为在 v0.2.12 之前加入的 DAPIs 补全缺失的 `MsgRespondDealerComplaints` 授权。
- 修复桥接和流动性池合约权限检查的 Wasm keeper 访问问题。
- 将创世守护者调整投票权降低至约 25%，并将链上治理法定人数设为 `0.25`。在守护者不投票的情况下，其余 75% 投票权的有效法定人数为 1/3（`0.25 / 0.75 = 0.334`）。

**Ethereum 桥接主网激活**

- 通过升级处理器激活 Ethereum 主网桥接设置。
- 注册 Ethereum 桥接合约地址 `0x972a7a92d92796a98801a8818bcf91f1648f2f68`、USDC 和 USDT 代币元数据、桥接交易授权以及 CW20 `wrapped_token` 代码 ID `105`。

**去中心化 API & devshard**

- 默认在端口 `9400` 启用 `NodeManagerGrpcPort`。
- 为 devshard 状态添加 Postgres 支持。
- 为 SQLite 和 Postgres devshard 数据库添加清理功能。
- 添加状态快照以加快 devshard 启动和恢复速度。
- 修复 OpenAI 兼容 API 响应解析。
- 修复长时间启动行为和 devshard 无效化流程的边缘情况。

**升级计划**

如果获得批准，二进制版本将通过链上升级提案更新。有关升级流程的更多信息，请参阅 [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.13/docs/upgrades.md)

**升级前的必要操作**

如提案获得批准，建议进行以下准备工作。

**在第 278 周期前的 `MiniMaxAI/MiniMax-M2.7` 参与选择**

对于每个治理批准的模型，多模型 PoC 要求每个主机明确选择参与方式（DIRECT / DELEGATE / REFUSE）。在模型的 `PenaltyStartEpoch` 之后不采取任何操作将导致惩罚。在此阶段，您应提前决定首选选项，以便在提案通过且升级成功应用于主网时能迅速行动。

**桥接容器更新/验证**

所有主机需验证其桥接容器是否已部署、运行最新版本并同步正确。部分主机可能已部署桥接容器。若如此，请先确认您运行的是当前版本，再进行后续操作。
请遵循以下说明：[https://gonka.ai/docs/network-updates/#may-7-2026](https://gonka.ai/docs/network-updates/#may-7-2026)

**仪表板/浏览器更新（升级前或升级后）**

主机需更新仪表板/浏览器。请从 `gonka/deploy/join` 目录运行以下命令：
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**如何投票**

如果您无法直接访问拥有投票权的密钥，或希望由其他密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何从冷密钥向热密钥授予治理投票权限。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用。可用节点包括：

- http://node1.gonka.ai:8000
- http://node2.gonka.ai:8000
- https://node3.gonka.ai

投出您的选票 (`yes`, `no`, `abstain`, `no_with_veto`):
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
查看投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 52 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年5月17日 07:58:37 UTC
- 提议的升级高度：4133422
- 预计升级时间：2026年5月18日 13:03:17 UTC

**注意**

- 请在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整的状态备份；请确保有足够的磁盘空间。有关如何安全删除 `.inference` 目录中的旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用了大量磁盘空间，可应用 cosmovisor 备份[指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)中描述的清理技术。
- 该提案将有意跳过从升级高度到升级周期结束（3000区块宽限期）的确认 PoC。如果获得批准，此跳过是预期行为，并非故障；新的快照逻辑将在下一个周期开始。
- 如果获得批准，升级后 devshard 存储可选择由共享的 Postgres 实例支持（与有效载荷存储使用相同的环境变量）。本地 SQLite 将保持默认设置，并自动清理（保留最近 3 个周期）。

## 2026年5月7日

**桥接容器更新/验证必需**

作为即将进行的 v0.2.13 升级的准备工作，该升级可能包括以太坊端合约激活，所有主机需验证其桥接容器是否已部署、运行最新版本并正确同步。

部分主机可能已部署桥接容器。在这种情况下，请先检查您是否正在运行当前版本，再采取进一步操作。

最新桥接镜像：
```
ghcr.io/product-science/bridge:0.2.5-post5@sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371
```
检查您的桥接是否已运行正确版本：
```
docker inspect --format='{{.Image}}' bridge \
    | xargs docker inspect --format='{{range .RepoDigests}}{{.}}{{end}}' \
    | grep -q 'sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371' \
    && echo "BRIDGE v0.2.5-post5 is running" || echo "WARNING: OLD BRIDGE"
```
如果命令返回：
```
BRIDGE v0.2.5-post5 is running
```
您的桥接容器正在运行预期镜像。

请同时验证桥接是否已同步：
```
docker logs bridge --tail 10000 | grep "Skeleton sync bounds" | tail -1
```
输出应指向最近的已确认以太坊区块，且不应显著滞后。

如果命令返回警告，请从 `gonka/deploy/join` 目录部署或更新桥接容器：
```
git checkout release/v0.2.5-post5
docker compose down bridge && sudo rm -rf .inference-eth
source config.env && docker compose pull bridge
source config.env && docker compose up bridge -d --force-recreate --no-deps
```
部署后，请再次验证版本：
```
docker inspect --format='{{.Image}}' bridge \
    | xargs docker inspect --format='{{range .RepoDigests}}{{.}}{{end}}' \
    | grep -q 'sha256:8d2f217115c65b27fcb6fe1497471c30891534f18685bd3007d168aa7f1a9371' \
    && echo "BRIDGE v0.2.5-post5 is running" || echo "WARNING: OLD BRIDGE"
```
如果桥接器无法同步，以太坊检查点同步端点可能不可用。在这种情况下，请更新 `BEACON_STATE_URL` 并重启桥接器：
```
sudo sed -i 's|- BEACON_STATE_URL=.*|- BEACON_STATE_URL=https://beaconstate.info/|' docker-compose.yml

source config.env && docker compose up bridge -d --force-recreate --no-deps
```
更新或重启桥接器后，请按照上述说明验证其是否已同步。

## 2026年5月6日

**升级 v0.2.13 的 PR 审查**

[拉取请求](https://github.com/gonka-ai/gonka/pull/1143) 已开放，供审查下一个链上软件升级 v0.2.13。

请直接审查 PR 代码，并对您发现的任何问题、疑问、改进建议、边界情况或漏洞留下评论。

有意义的审查贡献，包括重要评论、错误发现和安全问题，可能在下一个升级周期中符合社区赏金资格。

本次仅为拉取请求的审查请求，不启动正式投票。治理投票流程将在审查期结束后开始，很可能于明天启动。

**关键变更****inference-chain**

- 确认 PoC 在测量权重、保留权重和奖励重缩放时使用了不同的模型集。在新模型引导期间，这可能导致同时服务合格模型和未合格模型的诚实矿工被惩罚。修复方案存储了一个纪元的可确认模型快照及权重缩放因子，并在所有确认和奖励权重计算中使用该快照。
- 当参与者重新变为 ACTIVE 时，`ConsecutiveInvalidInferences` 未被重置。一个新错误推断会立即再次使其失效。计数器现在在重新激活和即将晋升时重置。
- 在 v0.2.12 之前加入的 DAPIs 在冷到暖的授权中未包含 `MsgRespondDealerComplaints`。升级会补全该权限，以便它们能响应交易商投诉。
- Devshard 结算使用了硬编码的 `20_000` 非 nonce 限制。现在限制为 `DevshardEscrowParams.MaxNonce`，v0.2.13 升级将其设为 `1_000_000`。升级还将 `MaxEscrowsPerEpoch` 提升至 `500_000`。
- 升级为当前纪元安装了一个宽限期条目，延长了 `UpgradeProtectionWindow`（3000 个区块）。从升级高度到升级纪元结束，确认 PoC 触发器将被跳过，因此新的快照逻辑仅从下一个纪元开始运行。复用 v0.2.10 的宽限期原语。
- Wasm keeper 访问在应用布线后解析，因此合约权限检查适用于桥接器和流动性池操作。

**decentralized-api**

- 一些 OpenAI 兼容的上游返回数值型 `stop_reason`。`Choice.StopReason` 现在接受任何 JSON 类型，因此这些响应不再因反序列化失败。
- 内部 devshard 存储迁移不再阻塞 dapi 启动。在迁移和恢复完成前，devshard 路由仍不可用。

**devshard**

- 由于旧的托管数据保留在一个 SQLite 存储中，devshard 存储可能无限增长。现在存储按纪元范围管理，并在后台清理旧纪元，仅保留最近 3 个纪元。
- Devshard 现在支持大型部署的共享存储选项，可使用 Postgres 作为主存储，SQLite 仍作为本地后备。
- Postgres 数据按 `epoch_id` 分区，用于会话、差异和签名，以便清理可干净地删除旧纪元数据。
- 状态快照减少了长时间运行会话的恢复工作量。
- 负载查找固定于托管纪元，并为纪元边界和遗留纪元 0 请求提供回退机制。
- 当前纪元分片统计信息暴露了 nonce、版本、组和每个主机的计数器。

**bridge**

- 桥接工具处理 Sepolia 标志，并将 Gonka BLS 密钥/签名转换为以太坊合约预期的 EIP-2537 格式。
- 添加了用于 GNK 和包装代币桥接操作的脚本。

审查者可在此处找到完整的升级提案、迁移详情、测试摘要和建议流程：

- [https://github.com/gonka-ai/gonka/blob/347d947596aba754e453e58d5f82ae6054233a9a/proposals/governance-artifacts/update-v0.2.13/README.md ](https://github.com/gonka-ai/gonka/blob/347d947596aba754e453e58d5f82ae6054233a9a/proposals/governance-artifacts/update-v0.2.13/README.md )

- [https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

## 2026年5月6日

在 api 容器版本 v0.2.11、v0.2.12 和 v0.2.12-api-post2 中存在潜在问题。容器重启后，9100、9200 和 9400 端口的服务器可能启动延迟。这延迟了 api 激活，导致部分矿工跳过确认 PoC。

修复方案通过并行加载 devshards 并从快照恢复现有 devshard 会话来移除该阻塞。

[https://github.com/gonka-ai/gonka/pull/1143](https://github.com/gonka-ai/gonka/pull/1143)

请更新 api 容器的二进制文件。在每次 PoC 开始前有 500 个区块的无 CPoC（`confirmation_poc_safety_window`）窗口，因此这可能是部署的最安全版本。

更新前，请确保没有 CPoC 或 PoC 正在运行。

部署方式（为降低风险，逐台机器进行）：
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
部署后，请再次确认 9100 和 9200 端口的服务器正在运行：
```
curl http://localhost:9200/admin/v1/nodes # may not be bound to localhost
```

```
curl http://localhost:9100/versions # may not be bound to localhost
```

## 2026年5月6日

在上一轮训练中发现Kimi-K2.6解析某些响应时存在一个小bug。

修复：[https://github.com/gonka-ai/gonka/pull/1143/changes#diff-4c44fd18f746bca1c63d9bcbb9a73f06bc0172bfb8a33152854920d4dffff0e8](https://github.com/gonka-ai/gonka/pull/1143/changes#diff-4c44fd18f746bca1c63d9bcbb9a73f06bc0172bfb8a33152854920d4dffff0e8)

我们建议替换api容器的二进制文件。除修复外，新版本还启用了对devshard数据库的修剪功能，并为devshard状态增加了Postgres支持。

部署方法：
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
此外，如果您有托管Kimi-K2.6的MLNode，请在部署参数中添加部署参数"--enable-auto-tool-choice"。为此，您可以重复执行以下命令（以B200为例）：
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

然后使用docker restart join-mlnode-308-1重启MLNode容器。

这些操作应在PoC/确认PoC未进行时执行。

## 2026年5月5日

在Kimi-K2.6启动过程中，主机观察到30%的最低直接参与阈值在实际中难以满足。为避免Kimi-K2.6在未来的轮次中失去资格的风险，并进一步简化新模型的接入，建议将阈值降低至10%。

安全模型保持不变：PoC验证本身未改变，仍需超多数验证算力才能接受结果。

为使变更在下一轮PoC前生效，该提案将加速处理。投票将持续12小时。

投票方式（`yes`, `no`, `abstain`, `no_with_veto`）：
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

查看投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 48 -o json --node $NODE_URL/chain-rpc/
```

**投票截止**：2026-05-05 19:00:54 UTC

## 2026年5月4日

**Kimi K2.6现已在Gonka网络上线**

`moonshotai/Kimi-K2.6`已完成启动并加入Gonka网络的PoC参与。

该过程由网络中的主机协同完成：基础设施已准备就绪，意向已提交，委托与拒绝已设置，部署已测试。

对于多模型PoC，这意味着Kimi现在作为独立模型组拥有自己的参与和奖励追踪机制。

运行Kimi的主机应继续像往常一样监控其MLNode和PoC参与情况。

## 2026年5月4日

**已提交PoCIntent的主机需执行操作：部署 `Kimi K2.6`**

今日对`moonshotai/Kimi-K2.6`的预评估检查已通过。

已提交PoCIntent的主机应在PoC于块`3874496`启动前，至少将一个MLNode从`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`切换至`moonshotai/Kimi-K2.6`。

预评估与PoC启动之间有500个区块的窗口期。在此期间无CPoC任务，因此已声明意向的主机可安全地将模型节点切换至`Kimi K2.6`。

请遵循指南完成所需部署步骤：[https://gonka.ai/docs/host/kimi-bootstrap/](https://gonka.ai/docs/host/kimi-bootstrap/)

## 2026年5月4日

传输代理`node1`、`node2`和`node3`已被禁用。所有主网推理现在均通过`node4`路由，该代理基于新的`devshard`计费方式运行。

这标志着网络的一个重要里程碑：`devshard`已上线并具备生产就绪能力。`node4`将成为今后推荐的公共网关。

**需执行操作**：请将您的端点更新为`node4`。

## 2026年5月2日

今日的预资格验证未通过，对于`PoCIntent`权重低于30%的主机，请保留您的MLNode使用`Qwen235B`，并于明天提交下一轮的意向。

## 2026年4月30日

**升级已执行：v0.2.12现已在主网上线**

关于升级提案v0.2.12的链上治理投票已结束。该提案已获批准，升级已在主网成功执行。

**当前生效的关键变更**

- **多模型PoC（最大变更）**（[#1039](https://github.com/gonka-ai/gonka/pull/1039)）。将计算证明从单一固定模型转变为按模型分组的PoC。每个经治理批准的模型生成自己的本地PoC权重，并通过模型特定系数聚合为总共识权重。每个主机必须参与每个模型组（直接参与或委托PoC投票权重）。
- **`moonshotai/Kimi-K2.6`作为第二个模型引入**：该模型组将在升级后两个轮次激活。其系数为Qwen235B的3.51倍，基于相同硬件（8xH200、8xB200）上的模型计算复杂度。
- **Devshard独立运行时**（[#1045](https://github.com/gonka-ai/gonka/pull/1045)）。将devshard发布与DAPI/主网发布周期解耦。
- **Certik 审计修复** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789))。已处理审计发现的问题。
- **协议加固**。保留节点（`POC_SLOT=true` 在单次 PoC / CPoC 时间内随机采样。其他更新包括将 `mlnode` 版本传播到链上 `HardwareNode`，修复 DKG 发货人共识，使遗留验证者惩罚与所需抵押品语义对齐，确保 devshard 押金资金的原子性，并在 `inference_finished` 事件解析中添加零时间戳容差。

**主机指南**

- 部署、委托或明确拒绝新的治理批准模型（包含的模型将在升级后 2 个周期激活）。请参阅[指南。](https://gonka.ai/docs/host/multi_model_poc/)

- 请主机更新仪表板/浏览器。请从 `gonka/deploy/join` 目录运行以下命令：

```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

- 二进制版本：通过链上升级流程更新。

- 迁移：迁移详情请参阅 [v0.2.12 文档。](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

有关这些变更的更多详情，请参阅治理工件：[https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.12/proposals/](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.12/proposals/)

## 2026年4月29日

**升级 v0.2.12：提前下载二进制文件**

v0.2.12 升级提案的链上治理流程即将结束。

- 投票截止：2026年4月30日 00:12 UTC
- 升级高度：3834200
- 预计升级时间：2026年4月30日 06:00 UTC

建议主机查阅 [GitHub](https://github.com/gonka-ai/gonka/pull/948) 上的提案并参与投票。

提前下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。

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

## 2026年4月28日

**升级 v0.2.12：升级前模型清理**

v0.2.12 升级提案现已进入链上投票期的中段。

- 投票截止：2026年4月30日 00:12 UTC
- 升级高度：3834200
- 预计升级时间：2026年4月30日 06:00 UTC

建议主机查阅 [GitHub](https://github.com/gonka-ai/gonka/pull/948) 上的提案并投票。

**升级前必须执行的操作**

随着网络接近升级窗口，主机应提前准备节点，以防提案通过。

此清理过程**必须在升级发生前完成**。若在升级时您的节点配置包含不受支持的模型，**节点将被拒绝并下线。**

版本 0.2.12 将移除所有不在升级后批准列表中的治理模型。在主网上，仅保留此前强制实施的模型和 Kimi。
每个 DAPI 会本地持久化其 MLNode 配置。启动时，它会将每个配置的模型与链上治理列表进行验证。如果配置中包含至少一个不受支持的模型，整个节点将被拒绝，主机将下线。

版本 0.2.11 通过将运行时视图裁剪至强制模型来掩盖了此问题，因此即使持久化配置中仍包含额外模型，`/admin/v1/nodes` 仍显示为干净。版本 0.2.12 停止了这种裁剪，直接加载持久化配置。

为解决此问题，以下脚本将查找 `/admin/v1/config` 中包含额外模型的每个节点，并向 `/admin/v1/nodes/<id>` 发送一个包含清理后配置的 `PUT` 请求。这些更改将在 60 秒内持久化。其余模型的参数、硬件和端口将完全保留。未列出强制模型的节点将被跳过，需手动修复。

将以下脚本粘贴到主机的 shell 中。默认情况下，它将应用更改。若要预览更改而不应用，请将 `APPLY=dry` 设置为任意非 `--apply` 的值。

仓库中的脚本：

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


运行脚本后等待 60 秒，以确保更改已持久化，然后再触发升级。然后验证配置：

```bash
curl -sS http://127.0.0.1:9200/admin/v1/config \
  | jq '.nodes[] | {id, models: (.models | keys)}'
```

预期输出：
```json
{
  "id": "<nodeId>",
  "models": [
    "Qwen/Qwen3-235B-A22B-Instruct-2507-FP8"
  ]
}
```
*(其他节点将遵循相同格式)*

## 2026年4月27日

**v0.2.12 升级提案进入治理**

[升级提案](https://github.com/gonka-ai/gonka/pull/948) 的下一个链上软件版本 v0.2.12 已发布至链上并开放投票。

**主要变更**

- **多模型 PoC（最大变更）** ([#1039](https://github.com/gonka-ai/gonka/pull/1039))。将计算证明从单一固定模型过渡为每模型 PoC 组。每个经治理批准的模型生成其自身的本地 PoC 权重，并通过模型特定系数聚合为总共识权重。每个主机必须参与每个模型组（直接参与或委托 PoC 投票权重）。
- **`moonshotai/Kimi-K2.6` 作为第二个模型引入**：模型组将在升级后两个周期激活。该模型的系数为 Qwen235B 的 3.51 倍，基于相同硬件（8xH200、8xB200）上的模型计算复杂度。
- **Devshard 独立运行时** ([#1045](https://github.com/gonka-ai/gonka/pull/1045))。将 devshard 发布与 DAPI/主网发布周期解耦。
- **Certik 审计修复** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789))。已解决审计发现的问题。
- **协议加固**。保留的节点（`POC_SLOT=true` 将随机抽样用于单次 PoC/CPoC 时间。其他更新包括将 `mlnode` 版本传播至链上 `HardwareNode`、修复 DKG 交易商共识、使遗留验证者惩罚与所需抵押品语义对齐、确保 devshard 托管资金的原子性，以及为 `inference_finished` 事件解析添加零时间戳容差。

**升级计划**

二进制版本将通过链上升级提案进行更新。有关升级过程的更多信息，请参阅[/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

**所需操作****升级前**

从 `docker-compose.yml` 部署 `versiond` 和 `proxy` 服务的最新版本（使用标签 release/v0.2.12 的仓库）：
```
git checkout release/v0.2.12
```
部署（重要：必须使用 `--no-deps`）：
```
source config.env && \
docker compose -f docker-compose.yml up versiond proxy -d --no-deps
```
这将使 `devshard` 独立于 `api` 服务运行。

**升级后**

部署、委托或明确拒绝新的治理批准模型（包含的模型将在升级后两个周期激活）。请参阅[指南](https://gonka.ai/docs/host/multi_model_poc/)。

**升级前或升级后**

请主机更新仪表板/浏览器。请从 `gonka/deploy/join` 目录运行以下命令：
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**如何投票**

如果您没有直接访问拥有投票权的密钥，或希望使用其他密钥代为投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用。可用节点包括：

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai)

投出您的投票（ `yes`，`no`，`abstain`，`no_with_veto` ）：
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
要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 44 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年4月30日 00:12 UTC
- 升级高度：3834200
- 预计升级时间：2026年4月30日 06:00 UTC

**注意**

- 请在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解措施。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整的状态备份；请确保有足够的磁盘空间。有关如何安全删除 `.inference` 目录中的旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用了大量磁盘空间，可以应用 [指南](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 中描述的 cosmovisor 备份清理技术。
- 升级后，Postgres 可作为本地负载存储的选项。

## 2025年4月15日

**升级 v0.2.12 的 PR 审查**

[拉取请求](https://github.com/gonka-ai/gonka/pull/948) 已开放，供审查下一个链上软件升级 v0.2.12。

请直接审查 PR 代码，并对发现的问题、疑问、改进建议、边界情况或漏洞留下评论。

有意义的审查贡献，包括重要评论、错误发现和安全问题，可能在下一个升级周期中获得社区奖励。

本次仅为拉取请求的审查请求，不启动正式投票。治理投票流程将在审查期结束后开始。

**关键变更**

- **多模型 PoC（最大变更）** ([#1039](https://github.com/gonka-ai/gonka/pull/1039))。将计算证明从单一固定模型过渡为按模型分组的 PoC。每个经治理批准的模型生成自己的本地 PoC 权重，并通过模型特定系数聚合为总共识权重
- **共识层交易费用与自动迁移** ([#937](https://github.com/gonka-ai/gonka/pull/937), [#981](https://github.com/gonka-ai/gonka/pull/981))。引入由治理控制的 gas 价格。协议职责消息（PoC、验证、推理、BLS DKG）通过 `NetworkDutyFeeBypassDecorator` 免费。`MsgPoCV2StoreCommit` 采用双组件费用（基础验证 + 计数线性）作为主要 Sybil 防御机制。详情请参见 [docs/host_onboarding.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/host_onboarding.md)。
- **Devshard 独立运行时** ([#1045](https://github.com/gonka-ai/gonka/pull/1045))。将 devshard 发布与 DAPI/主网发布周期解耦。
- **Certik 审计修复** ([#1020](https://github.com/gonka-ai/gonka/pull/1020), [#1021](https://github.com/gonka-ai/gonka/pull/1021), [#1022](https://github.com/gonka-ai/gonka/pull/1022), [#987](https://github.com/gonka-ai/gonka/pull/987), [#949](https://github.com/gonka-ai/gonka/pull/949), [#988](https://github.com/gonka-ai/gonka/pull/988), [#825](https://github.com/gonka-ai/gonka/pull/825), [#1011](https://github.com/gonka-ai/gonka/pull/1011), [#1029](https://github.com/gonka-ai/gonka/pull/1029), [#789](https://github.com/gonka-ai/gonka/pull/789))。所有已知审计问题均已解决。
- **协议加固**。实现更强的 PoC v2 RNG（256 位全熵，此前为 32 位），将通过单独的治理投票激活。其他更新包括：将 `mlnode` 版本传播至链上 `HardwareNode`、修复 DKG 交易商共识、使遗留验证者 slashing 与所需抵押品语义对齐、确保 devshard 托管资金的原子性，以及为 `inference_finished` 事件解析添加零时间戳容差。

**升级计划**

二进制版本将通过链上升级提案更新。有关升级流程的更多信息，请参阅 [/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.12/docs/upgrades.md)

**升级后所需操作**

现有主机：

- 确保冷钱包账户持有足够金额（例如 100 GNK），以覆盖自动授予的费用限额消耗。
- 在治理批准新模型后，部署、委托或明确拒绝每个经治理批准的模型（包含的模型将在升级后 3 个周期激活）
- 从 `docker-compose.yml` 部署 `versiond` 服务（使用主分支的最新提交）
- 使用新版本和参数重新创建 `proxy` 容器。文档将提供确切命令。

## 2026年4月1日

ML 节点 `3.0.12-post6` 可用

新版本 mlnode 现已发布：`ghcr.io/gonka-ai/mlnode:3.0.12-post6`

- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6-blackwell
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post6-blackwell-sm120

此版本现已设为主分支的默认版本：[https://github.com/gonka-ai/gonka/commit/ec8f45573149ce5686e8e5fc29f1a8f49a295689](https://github.com/gonka-ai/gonka/commit/ec8f45573149ce5686e8e5fc29f1a8f49a295689)

**变更内容**

此版本已在最近几个周期中被部分矿工使用。
初步观察表明，对于接近 PoC 开始的节点，稳定性有所提升。

更新修复了 PoC 开始附近的一个边界情况，此前在特定条件下可能导致性能下降。

vLLM 的完整变更：[https://github.com/gonka-ai/vllm/compare/release/v0.9.1-pocv2-post5...release/v0.9.1-pocv2-post6](https://github.com/gonka-ai/vllm/compare/release/v0.9.1-pocv2-post5...release/v0.9.1-pocv2-post6)

**指南**

- 建议升级到此版本
- 此版本与以前版本完全兼容

## 2026年3月20日

**升级已完成：v0.2.11 已在主网上线**

v0.2.11 升级提案的链上治理投票已结束。提案已获批准，升级已在主网上成功执行。

**当前生效的关键变更****[初始扩展架构：基于 `devshards` 的推理会话](https://github.com/gonka-ai/gonka/pull/877)**

此升级引入了基于 `devshards` 的推理会话的初始版本，旨在提升推理的可扩展性。

**[`StartInference` 和 `FinishInference` 性能改进](https://github.com/gonka-ai/gonka/pull/812)**

这些性能改进可根据工作负载和网络条件，使每个区块的推理次数最多提升 100 倍。
有关这些及其他变更的更多详细信息，请参见：[https://github.com/gonka-ai/gonka/pull/813](https://github.com/gonka-ai/gonka/pull/813)

**对主机的建议**

- **二进制版本**：通过链上升级流程更新。
- **迁移**：测试和迁移细节请参阅 [v0.2.11 文档](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.11/docs/upgrades.md)。

有关这些变更的更多详细信息，请参见治理文件：[https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.11/proposals/](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.11/proposals/)

## 2026年3月19日

**升级 v0.2.11：提前下载二进制文件**

v0.2.11 升级提案的链上治理流程即将结束。

- 投票截止时间：2026年3月20日 05:59:52 UTC
- 升级高度：3186100
- 预计升级时间：2026年3月20日 14:30 UTC

建议主机查阅 [GitHub](https://github.com/gonka-ai/gonka/pull/813) 上的提案并参与投票。
提前下载二进制文件有助于避免在升级窗口期内依赖 GitHub 的可用性。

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

## 2026年3月18日

**v0.2.11 升级提案进入治理阶段**

下一个链上软件版本 v0.2.11 的升级提案现已上链并开放投票。若获批准，该提案将引入基于 `devshards` 的推理会话的初始版本，以提升推理可扩展性，并显著改善 `Start`/`FinishInference` 性能。

**关键变更****[初始扩展架构：基于 `devshards` 的推理会话](https://github.com/gonka-ai/gonka/pull/877)**

此升级引入了基于 `devshards` 的推理会话的初始版本，旨在提升推理的可扩展性。

目前，通过每个推理的链上交易处理推理会话限制了吞吐量。此设计将推理执行和验证移至指定的链下子组，而链上仅负责会话创建和最终结算。

这有意是一个早期且受限的版本。提出此版本并非因为其已完善，而是因为此类系统需要尽早暴露于真实网络环境中，部分问题仅靠本地测试难以发现。当前实现已设计为避免对矿工奖励产生负面影响。

**[`StartInference` 和 `FinishInference` 性能改进](https://github.com/gonka-ai/gonka/pull/812)**

- 减少 `MsgStartInference` 和 `MsgFinishInference` 的不必要的状态写入和查询开销。
- 简化统计处理，减少推理生命周期中的工作量，以提升区块执行的稳定性。

在类似主网的条件下，这使得每个区块可容纳最多 100 倍的推理次数，具体取决于工作负载和网络条件。  ￼
有关这些及其他变更的更多详细信息，请参见：[https://github.com/gonka-ai/gonka/pull/813](https://github.com/gonka-ai/gonka/pull/813)

**升级前建议操作****`application.db` 剪枝**

强烈建议主机在升级前按照提供的说明对 `application.db` 进行剪枝。

提前执行此操作至关重要。如果大量节点推迟到升级后才进行剪枝，网络中可能会同时出现大量剪枝活动，造成不必要的运营压力。
剪枝说明请见：[https://gonka.ai/FAQ/#__tabbed_7_4](https://gonka.ai/FAQ/#__tabbed_7_4)

**浏览器更新**

请主机更新仪表板/浏览器。请在 `gonka/deploy/join` 目录下运行以下命令：
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```

**如何投票**

如果您没有直接访问具有投票权的密钥，或希望由另一个密钥代表您投票，请参阅[指南](https://gonka.ai/FAQ/#what-should-i-do-if-i-cannot-vote-because-i-do-not-have-access-to-the-cold-key-or-if-i-want-another-key-to-vote-on-my-behalf)，了解如何将治理投票权限从冷密钥授予热密钥。

提案详情和投票可通过 `inferenced` 查看。任何活跃节点均可使用，可用节点包括：

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai)

投出您的选票（ `yes`, `no` , `abstain` , `no_with_veto` ）：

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

查看投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 31 -o json --node $NODE_URL/chain-rpc/
```

**截止日期**

- 投票结束：2026年3月20日，UTC时间05:59:52
- 升级高度：3186100
- 预计升级时间：2026年3月20日，UTC时间14:30

**注意**

- 请在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整的状态备份；请确保有足够的磁盘空间。有关如何安全删除 `.inference` 目录中的旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用了大量磁盘空间，可应用[此处](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)描述的清理技术。
- 升级后，Postgres 可作为本地负载存储的选项。

## 2026年3月17日

**升级 v0.2.11 的 PR 审查**

下一次链上软件升级 v0.2.11 的[拉取请求](https://github.com/gonka-ai/gonka/pull/813)已开放供审查。欢迎提供反馈和改进建议。

本次 PR 审查中做出有意义贡献者，可能在下一次升级中获得奖励。

本次仅为拉取请求的审查邀请，并非正式投票的开始。治理投票流程将在审查期结束后开始。

**主要变更**

[初始扩展架构：基于 `devshards` 的推理会话](https://github.com/gonka-ai/gonka/pull/877)

本次升级引入了基于 `devshards` 的推理会话的初始版本，旨在提升推理的可扩展性。

目前，通过每笔链上交易处理推理限制了吞吐量。此设计将推理执行和验证移至指定的链下子组，而链仅负责会话创建和最终结算。

这有意是一个早期且受限的版本。它被提议用于主网审查和有限的生产测试，并非因为其已被认为完成，而是因为此类系统需要尽早暴露在真实网络条件下。某些类型的问题仅靠本地测试难以发现。当前实现已设计为避免对矿工奖励产生负面影响。

[`StartInference` 和 `FinishInference` 性能改进](https://github.com/gonka-ai/gonka/pull/812)

- 减少 `MsgStartInference` 和 `MsgFinishInference` 的不必要的状态写入和查询开销。
- 简化统计处理，减少推理生命周期中的工作量，以提高区块执行的稳定性。

在类似主网的条件下，这使得每个区块可容纳的推理数量最多提升至 100 倍，具体取决于工作负载和网络条件。  ￼

**升级前建议操作****`application.db` 剪枝**

强烈建议主机在升级前根据提供的说明剪枝 `application.db`。
提前执行此操作非常重要。如果大量节点推迟到升级后才进行剪枝，网络中可能同时开始剪枝活动，造成可避免的操作压力。
剪枝说明请参阅[此处](https://gonka.ai/FAQ/#__tabbed_7_4)。

**浏览器更新**

请主机更新仪表板/浏览器。请从 `gonka/deploy/join` 目录运行以下命令：
```
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml pull explorer
docker compose -f docker-compose.mlnode.yml -f docker-compose.yml up -d explorer
```
审查者可在[此处](https://github.com/gonka-ai/gonka/pull/813)查看完整的升级提案、迁移详情、测试摘要和建议流程。

## 2026年3月16日

**API 二进制文件 `v0.2.10-post7` 已可用**

在 `v0.2.10` 中发现潜在漏洞。为降低当前升级前时期的潜在风险，建议在下一次 PoC 开始前将 api 二进制文件升级至 `v0.2.10-post7`。

完整变更：[https://github.com/gonka-ai/gonka/compare/main…release/v0.2.10-post7](https://github.com/gonka-ai/gonka/compare/main…release/v0.2.10-post7)

应用更新：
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

## 2026年3月11日

**工具调用**

[工具调用](https://gonka.ai/developer/quickstart/#4-tool-calling) 现已通过标准函数调用模式（`type: “function”`）提供支持。

集成流程很简单：

- 由开发者定义函数
- 当请求匹配时，模型返回结构化的调用参数
- 执行由应用端处理。

对于已使用代理层的团队，这可能是简化架构、依赖原生行为的好机会。实际上，这将带来更清晰的集成模式和更易维护的系统。

## 2026年3月6日

**注意：v0.2.11 升级预计将于下周初进入审核和治理投票阶段。**

请留意并计划参与。投票是支持网络发展、确保升级符合参与者实际需求的最简单方式之一。
如果您没有访问持有投票权的冷密钥的权限，建议提前安排投票委托。请联系该密钥的所有者，请求他们授权您代为投票。若无此授权，其他账户无法提交投票。

在此设置中：

- 授予方 = 拥有投票权的账户（冷密钥）
- 被授予方 = 代表授予方提交投票的账户（热密钥）

被授予方仍可为其自身账户投票。授予方可随时撤销此权限。

以下是用于授予、检查、使用和撤销投票委托的复制粘贴命令。

1) 授予投票权限（从授予方密钥运行）
=== "命令"

    ```
    ./inferenced tx authz grant <GRANTEE_GONKA_ADDRESS> generic \
      --msg-type=/cosmos.gov.v1beta1.MsgVote \
      --from=<GRANTER_KEY_NAME> \
      --chain-id=gonka-mainnet \
      --expiration=<UNIX_TIMESTAMP> \
      --home .inference \
      --keyring-backend file
    ```

=== "示例响应"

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

2) 验证授权是否存在（在任意节点上运行）
=== "Command"
    ```
    ./inferenced query authz grants <GRANTER_GONKA_ADDRESS> <GRANTEE_GONKA_ADDRESS> \
      --node="http://<MAINNET_NODE_URL>:26657" \
      --output=json | jq .
    ```

=== "示例响应"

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

3) 使用被授权方投票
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

=== "示例响应"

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

投票选项：

- `VOTE_OPTION_YES`
- `VOTE_OPTION_ABSTAIN`
- `VOTE_OPTION_NO`
- `VOTE_OPTION_NO_WITH_VETO`

4) 撤销委托（从授权方密钥运行）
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
=== "示例响应"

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

## 2026年2月21日

**API 二进制文件 v0.2.10-post3 已发布**

API 二进制文件的新版本已发布。该版本更新了连接超时处理，并在 PoC 验证流水线中引入了额外的检查。

1. 升级 v0.2.10 引入了对 Executor → MLNode 连接的严格 5 分钟超时，而某些请求可能需要更长时间。新版本的 API 将此值恢复，不再强制执行严格限制。
2. 之前的请求重试系统即使因处理超时（而非 TLS 超时）失败，仍会重试推理。
服务器端对长请求的重试通常无效，因为这会导致相同的超时场景。同时，客户端可能收到不一致的输出。新版本的 API 在此类情况下不再重试推理。
3. 当前被保留且不参与 PoC 生成的 MLNode 仍被用于 PoC 验证。这可能导致推理遗漏。新版本将此类节点排除在 PoC 验证之外。
4. PoC 验证流水线中增加了额外的安全措施。

PR: [https://github.com/gonka-ai/gonka/pull/785](https://github.com/gonka-ai/gonka/pull/785)

构建：[https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post3/decentralized-api-amd64.zip](https://github.com/product-science/race-releases/releases/download/release%2Fv0.2.10-post3/decentralized-api-amd64.zip)

应用更新：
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

## 2026年2月20日

**建议（可选）：vLLM / mlnode 构建在 PoC 启动时中断正在进行的请求**

现在提供一个新的 vLLM / mlnode 构建，可在 PoC 启动时中断正在进行的推理请求，以降低因 PoC 开始时仍有请求活跃而导致潜在权重下降的风险。

来源：[https://github.com/gonka-ai/vllm/tree/release/v0.9.1-pocv2-post5/vllm](https://github.com/gonka-ai/vllm/tree/release/v0.9.1-pocv2-post5/vllm)

**建议尝试的镜像：**

- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5-blackwell
- docker pull ghcr.io/gonka-ai/mlnode:3.0.12-post5-blackwell-sm120

**备注：**

- 此构建旨在与前一版本向后兼容。
- 它已为少量节点启用，但仍建议在部署前审查更改。

## 2026年2月19日

**抵押参数更新提案——投票结果**

抵押参数更新提案未能达到法定人数，因此根据当前治理规则被拒绝。这意味着更新的参数将不会激活。

如前所述，第 180 轮次的抵押激活与此投票无关。

由于提案未通过，创世时定义的抵押参数将在第 180 轮次自动生效。

参与者应：

- 审查创世时定义的抵押参数。
- 在第 180 轮次前准备并存入所需的 GNK。
- 确保 [抵押](https://gonka.ai/host/collateral/) 设置正确，否则从第 180 轮次起，PoC 奖励将减少 5 倍。

抵押激活是协议从宽限期过渡到完全抵押的 PoC 权重模型的一部分。治理仍是调整参数的机制，但若无替代方案获批，则默认规则生效。

!!! note "重要：存入时预留缓冲**

    强烈建议参与者**不要**存入精确的最低金额。由于归一化效应和网络级调整，PoC 权重可能在各轮次间波动。较小的权重可能经历相对更大的波动。为避免在轮次边界出现临时抵押不足，建议在抵押水平相对较低时，存入高达计算最低要求 2 倍的金额。这可提供操作安全性，防止因微小参数变动导致意外权重降低。协议不会自动补充抵押。

    如果社区希望再次修订参数，可能会提出进一步的提案。

## 2026年2月19日

**PoC 权重归一化更新**

在最近升级后，节点权重因 PoC 持续时间归一化而调整。
为使 PoC 权重与实际区块生成时间对齐，校准参数基于观察到的区块间隔选定。如实施所示，有效的 PoC 参考窗口比先前名义假设长约 5 个区块。

因此：

- 平均节点权重下降（归一化效应）
- 显示的总 H100 等效容量成比例降低
- 相对 GPU 比例保持不变

**原因**

此前，PoC 权重计算依赖于名义轮次持续时间假设。引入实时归一化后：

- PoC 持续时间与实际区块生成时间对齐
- 权重更准确地反映实际计算时间

由于有效归一化窗口比之前的名义模型长约 5 个区块，因此每轮次重新计算的权重成比例降低。

**观察到的 GPU 权重变化（第 175 轮次 → 第 176 轮次）**

| GPU 类型 | 第175轮 | 第176轮 | 变化 |
|---------------------|----------:|----------:|--------:|
| A100-PCIE-40GB | 11.8 | 10.0 | -15.4% |
| A100-SXM4-80GB | 132.2 | 107.8 | -18.5% |
| H100 80GB HBM3 | 305.1 | 254.5 | -16.6% |
| H100 PCIe | 178.9 | 155.7 | -12.9% |
| H200 | 319.6 | 281.3 | -12.0% |

**为追踪器（仪表板）维护者采取的行动**

由于启用了PoC持续时间归一化，且有效参考窗口现在比之前的名义假设长约5个区块，从第176轮开始的权重值反映了更新的计算模型。
从PoC权重推导H100等效容量或奖励预测的追踪器和仪表板，应从第176轮开始验证其转换系数。
如果仍使用归一化前的假设，显示的硬件等效值和预测奖励可能会被高估。

## 2026年2月18日

**升级已执行：v0.2.10 现已在主网上线**

升级提案 v0.2.10 的链上治理投票已结束。该提案已获批准，并已在主网上成功执行。此升级对PoC验证进行了重大优化，并实现了实时权重归一化，以提高网络的公平性和可扩展性。

**注意**

必须重启ML节点容器以触发模型的重新部署。运行：
```
docker restart join-mlnode-1
```
过渡到 `mlnode:3.0.12-post4-*` 应在升级中引入的3000区块宽限期内完成。

!!! note "兼容性说明"
    此次升级包括迁移到 IBC 栈 v8.7.0。请检查任何解析 `inferenced` CLI 输出的脚本。枚举和 int64/uint64 值现在以字符串形式编码。

    **当前生效的关键变更****PoC 验证采样优化**

    此次升级引入了一种新的 PoC 验证机制，通过为每个参与者分配一组固定的采样验证者，将复杂度从 O(N^2) 降低到 O(N x N_SLOTS)。

    **基于真实时间的 PoC 权重归一化**

    此次升级根据实际的 PoC 持续时间对 PoC 参与者权重进行归一化，以减少区块时间漂移效应，并确保权重结果与实际执行时长保持一致。

    **启用 Qwen235B 工具**

    此次升级为 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 添加了工具调用参数（ `--enable-auto-tool-choice` , `--tool-call-parser hermes` ），并将验证阈值设为 0.958。
    要启用工具，必须重启 MLNode 容器内的 vLLM。

    **其他协议更新**

- 修复：PoC 和 CPoC 交集错误（PR #752）。
- IBC 升级：将 IBC 栈升级到 v8.7.0。
- 惩罚：阈值现在基于链上数据推导（PR #688）。
- 锁仓：支持带有活跃锁仓的流式锁仓转账（PR #641）。
- MLNode：更可靠的 MLNode 容器版本 ghcr.io/product-science/mlnode:3.0.12-post4 / ghcr.io/product-science/mlnode:3.0.12-post4-blackwell。

**宽限期：** 升级后引入了一个3000区块的宽限期，在此期间不进行确认 PoC，并对升级当期的错过率和无效率阈值采取较宽松的标准。

有关这些变更的更多详细信息，请参见治理文档：[https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md)

## 2026年2月18日

**抵押参数更新提案现已开放投票**

更新抵押参数的提案已发布供社区投票。

提议参数：

- 每1单位算力需0.032 GNK（约每H100需10 GNK）
- 错过率或关押罚没率为0.01%
- 无效推理罚没率为0.5%

这意味着，在单个纪元内，即使被惩罚，矿工损失的抵押金也不会超过0.5%。所需抵押金仅占日奖励的约24%。

**警告：** 抵押金将无论投票结果如何均生效。如果本提案未通过，创世时定义的抵押参数将在第180纪元自动激活，而非上述参数。

投票结束后、第180纪元前，每位矿工必须遵循[说明](https://gonka.ai/host/collateral/#slashing)将所需资金转入抵押。否则，从第180纪元起，其奖励将被削减至五分之一。

获取更新参数：
```
export NODE_URL=https://node3.gonka.ai/
diff -u \
  <(./inferenced query inference params -o json --node $NODE_URL/chain-rpc/ | jq '.params') \
  <(./inferenced query gov proposal 28 -o json --node $NODE_URL/chain-rpc/ | jq '.proposal.messages[] | select(."type"=="inference/x/inference/MsgUpdateParams") | .value.params') \
  || true

```

投票方式（`yes`, `no` , `abstain` , `no_with_veto`）：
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

查看投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 28 -o json --node $NODE_URL/chain-rpc/
```
**截止时间：**

投票将于2026年2月19日07:27:06 UTC结束。

## 2026年2月17日

**v0.2.10 升级提案进入治理流程**

下一个链上软件版本 v0.2.10 的升级提案现已上链并开放投票。若获得批准，该提案将引入一项重要的 PoC 验证优化（默认关闭），并实现基于真实时间的权重归一化，以提升网络公平性与可扩展性。

**关键变更****PoC 验证采样优化**

此次升级引入了一种新的 PoC 验证机制，通过为每个参与者分配一组固定的采样验证者，将复杂度从 O(N^2) 降低到 O(N x N_SLOTS)。

**基于真实时间的 PoC 权重归一化**

此升级通过根据实际PoC耗时标准化参与者权重，以减少区块时间漂移影响，并使权重结果与实际执行时长保持一致。

**启用Qwen235B工具**

此升级为`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`添加了工具调用参数（`--enable-auto-tool-choice`、`--tool-call-parser hermes`），并设置验证阈值`0.958`。
要启用工具，必须重启MLNode容器内的vLLM。升级引入了一个3000个区块的宽限期，在此期间不进行确认PoC，并且对升级所在纪元的错过率和无效率阈值放宽。

**其他协议更新**

- 修复PoC与CPoC交集错误（PR #752）
- 将IBC堆栈升级至v8.7.0。
- 惩罚阈值现在基于链上数据推导（PR #688）
- 支持带有活跃锁仓的流式锁仓转账（PR #641）
- 更可靠的MLNode容器版本 `ghcr.io/product-science/mlnode:3.0.12-post4` / `ghcr.io/product-science/mlnode:3.0.12-post4-blackwell`。

有关这些及其他变更的更多详细信息，请参见治理文档 [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md ](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10/README.md)

**升级执行后所需的主机操作**

如果提案获得批准并执行升级，必须重启ML Node容器以触发模型重新部署。运行：
```
docker restart join-mlnode-1
```
过渡到`mlnode:3.0.12-post4-*`应在升级引入的3000个区块宽限期内完成。

**如何投票**

提案详情和投票可通过 `inferenced` 进行。任何活跃节点均可使用。可用节点包括：

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [https://node3.gonka.ai](https://node3.gonka.ai)

投出您的选票（`yes`、`no`、`abstain`、`no_with_veto`）：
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

要检查投票状态：
```
export NODE_URL=https://node3.gonka.ai/
./inferenced query gov votes 27 -o json --node $NODE_URL/chain-rpc/
```
**截止日期**

- 投票截止：2026年2月18日 09:26:26 UTC
- 升级高度：2712600
- 预计升级时间：2026年2月18日 15:30:00 UTC

**注意**

- 检查任何解析 `inferenced` CLI 输出的脚本。由于IBC堆栈升级至v8.7.0，枚举和int64/uint64值现在以字符串形式编码。
- 请确保在升级窗口期间保持在线，以便及时执行任何后续步骤或缓解指令。
- 升级期间，Cosmovisor会在 `.inference/data` 目录中创建完整的状态备份；请确保有足够的磁盘空间。有关如何安全删除 `.inference` 目录中旧备份的指南，请参阅[文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用大量磁盘空间，可应用此处描述的清理技术 [https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it]。
- 升级后，Postgres 可作为本地负载存储的选项。

## 2026年2月16日

**抵押激活及建议初始参数**

距离第180纪元不足7天——是时候做好准备了。

正如AMA期间讨论并基于社区成员提出的论点，建议初始抵押要求较低，惩罚机制也最小化。

将提交供社区投票的参数：

- 每1单位算力需0.032 GNK（约每H100为10 GNK）
- 错过率或封禁惩罚为0.01%
- 无效推理惩罚为0.5%

这意味着即使在一个纪元内被惩罚，矿工最多只会损失其抵押物的0.5%。而所需抵押物仅占日奖励的约24%。

提案提交投票后，将另行发布公告。

警告：抵押品将无论提案投票结果如何均生效。如果本提案未通过，创世中定义的抵押参数将在第180个纪元自动激活，而非上述列出的参数。

任何未来的抵押品增加都将通过单独的投票提出。目标是观察网络稳定性，并确保不公正的惩罚罕见且仅在合理理由下适用。如果稳定性得到证实，逐步将抵押品提高至代币经济白皮书中所述的水平（例如，每块H100约100 GNK）将支持网络的长期成功。

## 2026年2月13日

**即将进行的v0.2.10升级投票与执行时间表**

即将进行的软件升级v0.2.10的链上投票期预计将于周日晚上（洛杉矶时间）/ 周一早上（UTC）开始。
如果提案通过治理批准，升级计划于周二执行。

**大致时间表：**

- 周日晚上（洛杉矶时间）— 投票期开始
- 周一（UTC早晨）— 投票进行中
- 周二— 升级执行（如获批准）

请查阅GitHub上的v0.2.10升级PR并提供您的反馈。有意义的审查贡献可能在下一次升级中获得奖励。

[https://github.com/gonka-ai/gonka/pull/695](https://github.com/gonka-ai/gonka/pull/695)

## 2026年2月13日

如果您节点未能及时应用最新升级，可能在区块2628371处因共识失败而停止运行。这是因为节点运行的是不再与网络兼容的旧版二进制文件。请遵循本指南恢复：[https://gonka.ai/FAQ/#recovery-guide-consensus-failure-after-missing-patch](https://gonka.ai/FAQ/#recovery-guide-consensus-failure-after-missing-patch)

## 2026年2月12日

**网络更新：补丁已发布（PoC / cPoC重叠）**

现已发布补丁以解决当前纪元（169/170）中观察到的事件。

**需要采取的行动**

请主机尽快应用此补丁，以确保正确的PoC验证行为并安全恢复区块生产。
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

## 2026年2月12日

**网络事件：PoC / cPoC重叠（区块生产暂停）**

在当前纪元中观察到cPoC（确认PoC）与PoC之间的重叠。直到纪元最后一个区块，`is_confirmation_poc_active`被观察为`true`。

此重叠的影响正在评估中。初步观察表明，没有节点记录PoC提交，导致该纪元累积权重为零。

作为预防措施，矿工通过协调行动暂时暂停了区块生产。

问题正在定位中。

请保持在线，以便在补丁发布时能立即应用。更多详细信息和补丁说明将在准备就绪后发布。

## 2026年2月12日

**推理功能现已开放**

链上推理访问当前已开放，不再仅限开发者使用。推理请求可通过上一次更新中引入的允许传输代理发送。当前允许列表可通过链上查询：
```
curl "http://node2.gonka.ai:8000/chain-api/productscience/inference/inference/params" | jq '.params.transfer_agent_access_params.allowed_transfer_addresses'
```
允许的传输代理（当前）：
```
 gonka1y2a9p56kv044327uycmqdexl7zs82fs5ryv5le
 gonka1dkl4mah5erqggvhqkpc8j3qs5tyuetgdy552cp
 gonka1kx9mca3xm8u8ypzfuhmxey66u0ufxhs7nm6wc5
 gonka1ddswmmmn38esxegjf6qw36mt4aqyw6etvysy5x
 gonka10fynmy2npvdvew0vj2288gz8ljfvmjs35lat8n
 gonka1v8gk5z7gcv72447yfcd2y8g78qk05yc4f3nk4w
 gonka1gndhek2h2y5849wf6tmw6gnw9qn4vysgljed0u
```
此处有新版本库可用：[https://gonka.ai/developer/quickstart/#3-inference-using-modified-openai-sdk](https://gonka.ai/developer/quickstart/#3-inference-using-modified-openai-sdk)

**注意：** 如果某个地址未包含在允许列表中，则通过该地址路由的推理请求在当前配置下将不被接受。

## 2026年2月10日

**PR审查：升级 v0.2.10**

[拉取请求](https://github.com/gonka-ai/gonka/pull/695) 针对下一个链上软件升级 v0.2.10 已开放审查。欢迎提供反馈和改进建议。当前计划是将审查窗口保持约2天。

对于对本次PR审查的有意义贡献，可能在下一次升级中提出奖励。

本次仅为拉取请求的审查请求，并非正式投票的开始。治理投票流程将在审查期结束后启动。

**关键变更****[PR #710](https://github.com/gonka-ai/gonka/pull/710) PoC验证采样优化**

此升级引入了一种新的PoC验证机制，通过为每位参与者分配固定的采样验证者集合，将复杂度从O(N^2)降低至O(N x N_SLOTS)。参考设计与分析：[https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/poc/optimize.md](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/proposals/poc/optimize.md)

**[PR #725](https://github.com/gonka-ai/gonka/pull/725) 按实际PoC时间归一化PoC权重**

此升级根据实际PoC经过时间归一化PoC参与者的权重，以减少区块时间漂移效应，并确保权重结果与实际执行时长一致。

**其他关键变更：**

- **[PR #708](https://github.com/gonka-ai/gonka/pull/708)** IBC升级至v8.7.0
- **[PR #723](https://github.com/gonka-ai/gonka/pull/723)** Testnet桥接设置脚本
- **[PR #666](https://github.com/gonka-ai/gonka/pull/666)** 工件存储吞吐量优化
- **[PR #688](https://github.com/gonka-ai/gonka/pull/688)** 从链上数据获取惩罚统计
- **[PR #697](https://github.com/gonka-ai/gonka/pull/697)** 适用于macOS测试构建的可移植BLST构建
- **[PR #712](https://github.com/gonka-ai/gonka/pull/712)** 要求proto-go生成代码与提交代码一致
- **[PR #711](https://github.com/gonka-ai/gonka/pull/711)** 从链状态获取PoC测试参数
- **[PR #641](https://github.com/gonka-ai/gonka/pull/641)** 带有锁仓的流式转账
- **[PR #659](https://github.com/gonka-ai/gonka/pull/659)** 模型分配检查上一轮奖励
- **[PR #716](https://github.com/gonka-ai/gonka/pull/716)** 重命名PoC权重函数以提高清晰度和正确性。

**API加固与可靠性修复：**

- **[PR #634](https://github.com/gonka-ai/gonka/pull/634)**：添加请求主体大小限制以降低DoS风险。
- **[PR #727](https://github.com/gonka-ai/gonka/pull/727)**：#634的后续，将响应写入器传递给 `http.MaxBytesReader` 并对齐测试。
- **[PR #638](https://github.com/gonka-ai/gonka/pull/638)**：修复请求处理中的不安全类型断言。
- **[PR #644](https://github.com/gonka-ai/gonka/pull/644)**：避免每次启动时重写静态配置。
- **[PR #661](https://github.com/gonka-ai/gonka/pull/661)**：防止网络短暂中断时API崩溃。
- **[PR #640](https://github.com/gonka-ai/gonka/pull/640)**：为节点版本端点行为添加单元测试。
- **[PR #622](https://github.com/gonka-ai/gonka/pull/622)**：在 `InvalidateInference` 中传播退款错误。
- **[PR #639](https://github.com/gonka-ai/gonka/pull/639)**：在任务申领路径中添加缺失的返回语句。
- **[PR #643](https://github.com/gonka-ai/gonka/pull/643)**：清理执行器选择中的nil参与者。
- **[PR #545](https://github.com/gonka-ai/gonka/pull/545)**：API流程中的小错误修复。

**升级计划**

二进制版本预计将通过链上升级提案进行更新。有关升级流程的更多信息，请参阅 [https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/docs/upgrades.md.](https://github.com/gonka-ai/gonka/blob/upgrade-v0.2.10/docs/upgrades.md.)

现有主机无需升级其 `api` 和 `node` 容器。更新的容器版本旨在供在链上升级完成后加入的新主机使用。

**建议流程**

1. 活跃主机请在GitHub上审查本提案并留下反馈。
2. 社区审核该PR后，预计将从此分支创建v0.2.10版本，并提交此版本的链上升级提案，启动正式的治理投票流程。
3. 如果链上提案通过，此PR将在链上升级执行后被合并。

从[upgrade-v0.2.10](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.10)分支创建发布版本（而非`main`）可最小化`main`分支上`/deploy/join/`目录中容器版本与链上二进制版本不匹配的时间，从而为新主机提供更顺畅的接入体验。

**测试与迁移**

v0.2.10的测试指南和迁移详情请参阅[此处](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.10/proposals/governance-artifacts/update-v0.2.10)。请仔细审阅。

**兼容性说明**

如果您有任何解析`inferenced` CLI JSON输出的脚本，请在此升级后重新检查。由于ibc-go升级至v8.7.0，枚举现在以字符串而非数字编码，int64/uint64值现在也以字符串编码。

## 2026年2月4日

**CLI更新提醒**

为授予v0.2.9升级后创建的热密钥权限，应使用[CLI版本v0.2.9](https://github.com/gonka-ai/gonka/releases/tag/release%2Fv0.2.9)。

## 2026年2月3日

**PoC v2 基于推理的权重调整**

在PoC v2激活后，权重分配现在基于当前模型`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`的实测推理性能。因此，中位GPU权重以及GPU类型间的相对权重比例均已调整。

**观察到的GPU权重变化（Epoch 158 → 159）**

| GPU类型 | Epoch 158 | Epoch 159 | 变化 |
|------------------|-----------|-----------|--------|
| A100-PCIE-40GB | 129.05 | 17.31 | -86.6% |
| A100-SXM4-80GB | 204.12 | 127.75 | -37.4% |
| B200 | 739.81 | 300.75 | -59.3% |
| H100 80GB HBM3 | 424.73 | 292.88 | -31.0% |
| H100 PCIe | 307.03 | 144.53 | -52.9% |
| H200 | 512.38 | 303.88 | -40.7% |

**上下文**

- 观察到的变化表明，GPU 权重差异现在反映的是模型特定的推理吞吐量，而非名义上的硬件规格。例如，H100 PCIe 权重的下降幅度大于 H100 HBM3 权重，这与 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 的观察到的推理行为一致。
- 在当前模型配置下，B200 GPU 的推理性能并未高于 H100 级 GPU，基于观察到的推理轨迹。
- 如果未来通过治理引入更大或更复杂的模型（例如 DeepSeek V3.2），可能会观察到不同的性能特征。
- 在 PoC 之外使用标准 vLLM 基于相同模型 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 进行的控制推理基准测试，显示出与 PoC v2 中观察到的 GPU 类型间相对性能差异一致的结果。

**追踪器（仪表板）维护者操作**

在更新权重分配生效后，追踪器（仪表板）维护者可能希望审查其第 159 及之后周期的系数，以确保与当前 PoC v2 权重分配保持一致。

## 2026 年 2 月 2 日

**网络更新——补丁可用**

现已提供补丁以解决导致 PoC 周期中区块验证暂停的问题。建议主机尽快应用该补丁，以确保正确的 PoC 验证行为并安全恢复区块生成。

**需要采取的操作**

请主机尽快应用补丁，以确保正确的 PoC 验证行为并安全恢复区块生成。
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
进一步的说明，包括恢复区块验证所需的任何协调步骤，将另行提供。

## 2026年2月2日

**为预防措施，区块验证已暂停**

由于在当前的PoC周期中，验证阈值可能无法达到的高风险，主机们集体采取行动暂停了区块验证。
根据当前评估，旨在处理此情况的机制可能无法按预期运行。为防止在不确定或不安全的条件下完成验证器最终确认，网络在验证器选择前已停止运行。

**下一步行动**

以下操作目前正在执行中：

- 确认没有任何验证器集能够达到所需的验证阈值
- 确认验证器最终确认前的网络状态
- 准备修复已识别问题的补丁

**需要采取的行动**

所有主机必须随时准备在短时间内安装补丁。
请保持在线并密切关注公告。一旦补丁准备就绪，将立即发布进一步说明。

## 2026年2月1日

**升级已执行：v0.2.9 现已在主网上线**

关于升级提案 v0.2.9 的链上治理投票已结束。该提案已获批准，并于区块 2451000 成功在主网上执行了升级。此次升级实现了 PoC v2 权重分配机制，并完成了向传统 PoC 机制的过渡。

**注意**

- 下一个 PoC 周期（从第 158 个纪元过渡到第 159 个纪元）至关重要。请确保在线，以便在需要时能够及时应用后续步骤或缓解指令。
- 仅运行 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 的 ML 节点有资格进入下一个（159）纪元并参与 PoC v2 权重分配。运行其他模型的 ML 节点将不会被纳入下一纪元的参与者集合中。

**主机准备**

建议主机确认所有 ML 节点：

- 仅配置为提供受支持的模型 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 镜像已更新为与 PoC v2 兼容的版本

有关将 ML 节点切换至 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`、升级 ML 节点镜像以及移除其他模型的指导，请参阅 [常见问题解答](https://gonka.ai/FAQ/#how-to-switch-to-qwenqwen3-235b-a22b-instruct-2507-fp8-upgrade-ml-nodes-and-remove-other-models)。

**当前生效的关键变更****PoC v2 激活**

- PoC v2 作为权重分配的活跃机制
- 确认 PoC（V2 跟踪）作为结果的权威来源
- 传统 PoC 逻辑不再用于权重计算

**模型配置**

- 网络运行在单模型配置模式下
- 用于 PoC v2 和权重分配的模型是 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 提供其他模型的 ML 节点不参与 PoC v2 权重分配。在支持的情况下，可能会自动切换至 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`

**资格标准**

要符合 PoC v2 权重分配资格，必须同时满足以下两个条件：

- 节点提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 节点运行与 PoC v2 兼容的镜像：
    - ghcr.io/product-science/mlnode:3.0.12-post1
    - ghcr.io/product-science/mlnode:3.0.12-post1-blackwell

**cPoC 情况下的奖励流程修正**

在因 cPoC 惩罚而减少或排除奖励的情况下，未计入部分将转移至社区池。此前，此类奖励会重新分配给其他参与者。

**其他协议更新**

- 转移代理角色在初始阶段仅限于[定义](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#transfer-agent-whitelist)的`allowlist`
- 在参与PoC生成但忽略PoC验证的节点已被从[参与者](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#suspicious-participant-removal)的`allowlist`中移除
- [守护者权重](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#guardian-tiebreaker-for-poc-v2-voting)在PoC v2验证投票阈值未达成时作为确定性后备机制应用

这些变更的更多详细信息请参见治理工件：[https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9 ](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9 )

## 2026年2月1日

v0.2.9升级提案的链上治理流程即将结束。

- 投票截止：2026年2月1日，UTC时间22:02:58
- 升级高度：2451000。
- 预计升级时间：2026年2月2日，UTC时间05:10:00

鼓励主机查看[GitHub](https://github.com/gonka-ai/gonka/pull/668)上的提案并参与投票。

提前预下载二进制文件有助于在升级窗口期间避免依赖GitHub的可用性。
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

## 2026年1月31日

**v0.2.9升级提案进入治理阶段**

下一个链上软件版本v0.2.9的升级提案现已上链并开放投票。若获得批准，该提案将启用PoC v2用于权重分配，并通过链上治理完成向传统PoC机制的过渡。

**关键变更****PoC v2激活**

- PoC v2作为权重分配的活跃机制
- 确认PoC（V2跟踪）作为结果的权威来源
- 传统PoC逻辑不再用于权重计算

**模型配置**

- 网络采用单模型配置
- 用于PoC v2和权重分配的模型为 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 服务于其他模型的ML节点不包含在PoC v2权重分配中。在支持的情况下，可能会自动切换至 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`

**资格标准**

ML节点要符合PoC v2权重分配资格，必须同时满足以下条件：

- 节点仅提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 节点运行PoC v2兼容镜像：
    - ghcr.io/product-science/mlnode:3.0.12-post1
    - ghcr.io/product-science/mlnode:3.0.12-post1-blackwell

**cPoC情况下的奖励流程修正**

在因cPoC处罚而减少或排除奖励的情况下，未计入部分将转移至社区池。此前，此类奖励会在其他参与者间重新分配。

**其他协议更新**

- 转移代理角色在初始阶段仅限于[定义](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#transfer-agent-whitelist)的`allowlist`
- 在参与PoC生成但忽略PoC验证的节点已被从[参与者](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#suspicious-participant-removal)的`allowlist`中移除
- [守护者权重](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9#guardian-tiebreaker-for-poc-v2-voting)在PoC v2验证投票阈值未达成时作为确定性后备机制应用

这些变更的更多详细信息请参见治理工件：[https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9](https://github.com/gonka-ai/gonka/tree/upgrade-v0.2.9/proposals/governance-artifacts/update-v0.2.9)

**主机准备**

鼓励主机确认所有ML节点：

- 仅配置为提供受支持的模型 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 镜像已更新为PoC v2兼容版本

有关切换ML节点到`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`、升级ML节点镜像以及移除其他模型的指南，请参阅[常见问题解答](https://gonka.ai/FAQ/#how-to-switch-to-qwenqwen3-235b-a22b-instruct-2507-fp8-upgrade-ml-nodes-and-remove-other-models)。

**如何投票**

提案详情和投票可通过`inferenced`进行。任何活跃节点均可使用。可用节点包括：

- [http://node1.gonka.ai:8000](http://node1.gonka.ai:8000)
- [http://node2.gonka.ai:8000](http://node2.gonka.ai:8000)
- [http://node3.gonka.ai:8000](http://node3.gonka.ai:8000)
- [https://node4.gonka.ai](https://node4.gonka.ai)

投出您的选票（ `yes` ， `no` ， `abstain` ， `no_with_veto` ）：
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
要查看投票状态：
```
export NODE_URL=https://node4.gonka.ai/
./inferenced query gov votes 26 -o json --node $NODE_URL/chain-rpc/
```
**截止日期**

- 投票结束：2026年2月1日 22:02:58 UTC
- 升级高度：2451000。
- 预计升级时间：2026年2月2日 05:10:00 UTC

鼓励主机查看 [GitHub](https://github.com/gonka-ai/gonka/pull/668) 上的提案并参与投票。

**注意**

- 请在升级窗口期间保持在线，以便在需要时及时应用任何后续步骤或缓解指令。
- 升级期间，Cosmovisor 会在 `.inference/data` 目录中创建完整的状态备份。请确保升级前有足够的磁盘空间。有关如何安全删除 `.inference` 目录中的旧备份的指南，请参阅 [文档](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。
- 如果 `application.db` 占用了大量磁盘空间，可以应用 [此处](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 描述的清理技术。
- 升级后，Postgres 可作为本地负载存储的选项。

## 2026年1月29日

**PoC 验证参与通知**

在最近的周期中，大量 ML 节点未获得 PoC 权重。
分析表明，这是由于 PoC 验证参与不足所致。在多个案例中，参与者发布了 nonce，但未执行验证，或验证级别远低于协议要求。
下表列出了上一周期拥有权重、在当前周期提交了 PoC nonce，但未参与或未充分参与 PoC 验证阶段的参与者：[https://docs.google.com/spreadsheets/d/17agQXP77lATT2bNK12OEOzek5wNSptN2ktiSag3QXB0/](https://docs.google.com/spreadsheets/d/17agQXP77lATT2bNK12OEOzek5wNSptN2ktiSag3QXB0/)

他们的总权重约为 36%。加上完全未参与 PoC 的参与者，PoC 验证参与不足或参与度低的总权重达到约 48%，这一比例过高。
如果您的节点在表中 `validated` 列显示为 0，请检查您的 PoC 验证日志和配置，确保验证正常运行。

此笔记本展示了构建上述表格所使用的过程：[https://github.com/gonka-ai/gonka/blob/gm/debug-155-1/debug-validation.ipynb](https://github.com/gonka-ai/gonka/blob/gm/debug-155-1/debug-validation.ipynb)。

## 2026年1月29日

**升级已执行：v0.2.8 现已在主网上线**

升级提案 v0.2.8 的链上治理投票已结束。该提案已获批准，并在主网上成功执行。
此升级实现了 PoC v2 架构，简化了模型支持，并应用了关键的安全性和可靠性修复。

**当前生效的关键变更****PoC v2 核心集成**

- vLLM 集成：PoC 直接集成到 vLLM 中，无需卸载模型即可立即从推理切换到 PoC。
- MMR 承诺：工件存储通过默克尔山峰范围承诺移至链下；仅 `root_hash` 和 `count` 记录在链上。
- 双模式迁移：支持 V1（常规 PoC）和 V2（确认 PoC）跟踪。

**模型可用性更新**

支持的模型集现已受限。除以下模型外，所有先前支持的模型均已从活跃集中移除：

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`

**安全与可靠性改进**

- SSRF 和 DoS：验证 `InferenceUrl` 以拒绝内部 IP，并添加超时以防止请求挂起。
- 投票翻转：拒绝重复的 PoC 验证以防止覆盖。
- 身份验证绕过：将 `epochId` 绑定到签名，以验证是否属于正确的周期。

**PoC v2 参与资格的主机要求**

参与 PoC v2 的资格要求主机完成以下事项：

- 模型配置：配置 ML 节点以提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- ML 节点升级：使用支持 PoC v2 的版本：
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

!!! note 
    未能满足上述两项条件的节点，在网络过渡到单模型配置后将失去参与 PoC v2 的资格。PoC v2 的权重分配过渡仍受观察性采用阈值和后续治理的约束。

    **维护与操作**

- Cosmovisor：节点和API二进制文件的更新将自动处理。现有主机无需对正在运行的容器执行手动更新。
- 磁盘空间：Cosmovisor会在`.inference/data`目录中创建完整状态备份。请确保有250 GB以上的可用空间。
- Postgres：现在可通过Postgres配置升级后本地负载存储。

建议在升级后窗口期间监控节点状态和Discord通信，以确保稳定性。

## 2026年1月28日

**如何切换到 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`、升级 ML 节点并移除其他模型？**

本指南说明了主机应如何根据v0.2.8模型可用性变化和即将推出的PoC v2更新来升级其ML节点。从第155个周期开始，ML节点配置必须符合PoC v2要求。建议主机在该时间点前审查并准备其ML节点配置。迁移至PoC v2可在第155个周期后安排。迁移阶段结束后，未满足配置要求的ML节点的权重将不被计入。

**1. 背景：模型可用性变更（升级v0.2.8）**

作为v0.2.8升级的一部分，活跃模型集已更新。

**支持的模型（活跃集）**

仅以下模型仍受支持：

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`

`Qwen/Qwen3-32B-FP8`在迁移期间受支持，但不参与PoC v2就绪性或权重分配。参与PoC v2要求提供`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`。

**已移除的模型**

所有先前支持的模型均已从活跃集中移除，不得再提供服务。

**3. PoC v2就绪标准（重要）**

成功参与PoC v2过渡需满足以下两项条件：

- 您的所有ML节点均提供Qwen/Qwen3-235B-A22B-Instruct-2507-FP8。这是唯一贡献PoC v2权重的模型。
- 您的所有ML节点均已升级至PoC v2兼容镜像：
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

!!! note "重要"

    - 仅提供正确模型而未升级ML节点是不够的。
    - 不满足两项条件的节点在网络切换为单模型配置后将不再具备资格。
    - ML节点升级必须在迁移完成且PoC v2通过v0.2.8升级后独立治理提案激活之前完成。
    - v0.2.8升级本身不会启用PoC v2。

**3. 检查ML节点分配状态（推荐的安全步骤）**

更改模型前，您应检查当前的ML节点分配情况。查询您的网络节点管理API：
```
curl http://127.0.0.1:9200/admin/v1/nodes
```
查找字段：
```
"timeslot_allocation": [
  true,
  false
]
```
解释：

- 第一个布尔值：节点是否在当前周期提供推理服务
- 第二个布尔值：节点是否被安排在下一个PoC中提供推理服务

**推荐行为**

- 优先仅在第二个值为`false`的节点上更改模型
- 这可降低在PoC v2行为仍被观察期间的风险
- 鼓励跨周期逐步 rollout

**4. 更新ML节点模型：仅保留受支持的模型**

建议预下载模型权重。为避免启动延迟，请将权重预下载至`HF_HOME`：
```
mkdir -p $HF_HOME
huggingface-cli download Qwen/Qwen3-235B-A22B-Instruct-2507-FP8
```
使用ML节点管理API将ML节点切换至受支持模型（`Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`）。

例如：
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
通过管理 API 应用的更改将替换下一个周期的模型 [https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode)

!!! note 

    `node-config.json` 仅在首次启动网络节点 API 或本地状态/数据库被删除时使用。如需全新重启，请编辑它。对于现有节点，模型更新应通过管理 API 进行。

    **5. 升级 ML 节点镜像（PoC v2 所需）**

    编辑 `docker-compose.mlnode.yml` 并更新 ML 节点镜像：

    标准 GPU
```
image: ghcr.io/product-science/mlnode:3.0.12
```
NVIDIA Blackwell GPU
```
image: ghcr.io/product-science/mlnode:3.0.12-blackwell
```
应用更改并重启服务。从 `gonka/deploy/join`：
```
source config.env
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml pull
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml up -d
```

**6. 验证模型服务（将在下一个周期生效）**

确认 ML 节点仅提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 服务，这是 PoC v2 权重和未来权重分配使用的唯一模型：
```
curl http://127.0.0.1:8080/v1/models | jq
```
可选：重新检查节点分配：
```
curl http://127.0.0.1:9200/admin/v1/nodes
```

!!! note "治理与 PoC v2 激活说明"
    PoC v2 分阶段引入，不会一次性激活。

    **阶段 1. 观察（v0.2.8 之后的当前状态）**

    在 v0.2.8 升级后，PoC v2 逻辑可用，但尚未用于权重分配。

    在此阶段：

    - 主机可以提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 或 `Qwen/Qwen3-32B-FP8`
    - 主机必须将其 ML 节点切换为提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`，并升级为兼容 PoC v2 的版本，才能参与 PoC v2 权重贡献。
    - 网络将观察采用情况，以评估主机是否准备好过渡到 PoC v2 权重。

**阶段 2. 治理提案（可选，未来）**

一旦观察到足够数量的活跃主机采用（约 50%）：

    - 可提交独立的治理提案
    - 该提案可请求批准激活 PoC v2 并使用 PoC v2 进行权重分配

采用阈值仅为观察性，不会触发任何自动更改。

**阶段 3. 激活（仅在治理批准后）**

PoC v2 仅在链上治理提案获得批准时才成为权重分配的激活方法。
    在此提案获得批准前：

    - PoC v2 对权重分配保持非激活状态
    - 现有的 PoC 机制将继续用于确定权重

**摘要检查清单**

在 PoC v2 激活前，请确保：

- ML 节点提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 从配置中移除所有其他模型
- ML 节点镜像为 3.0.12（或 3.0.12-blackwell）

## 2026 年 1 月 28 日

v0.2.8 升级提案的链上治理流程即将结束。

**升级详情**

- 升级高度：区块 2387000
- 预计时间：2026 年 1 月 29 日 06:30:00 UTC

提前预下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。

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

## 2026年1月27日

**v0.2.8 升级提案进入治理流程**

下一个链上软件版本 v0.2.8 的升级提案现已上链并开放投票！
您的审阅与投票对确保网络的稳定性和未来能力至关重要。

**v0.2.8 的关键变更****PoC v2（核心升级）**

- 将 PoC 直接集成到 vLLM 中，无需卸载模型或加载独立的 PoC 模型，即可立即从推理切换到 PoC。
- 使用 MMR（Merkle 山脉范围）承诺将工件存储移至链下——仅在链上记录 root_hash 和 count。
- 包含双模式迁移策略：V1 用于常规 PoC，V2 用于部署期间的确认 PoC 跟踪。

**模型可用性变更**

作为 v0.2.8 升级的一部分，支持的模型集已更新。所有先前支持的模型均从活跃集中移除，但以下模型除外：

- `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- `Qwen/Qwen3-32B-FP8`

通过使用 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 成功参与 PoC v2，并结合所需的 ML 节点版本，可用于评估向 PoC v2 过渡的准备情况。一旦观察到活跃主机中达到足够的采用率（约 50%），可提交单独的治理提案以批准并激活 PoC v2 用于分配权重。该阈值为观察性指标，不会触发任何自动网络变更。

在下一次网络步骤通过治理批准后，网络将暂时仅支持 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`。

**安全性、正确性与可靠性改进**

- SSRF & DoS：验证 InferenceUrl 以拒绝内部 IP，并添加超时以防止请求挂起。
- 投票翻转：通过拒绝重复项防止覆盖 PoC 验证。
- PoC 排除：修复 getInferenceServingNodeIds 以正确排除推理服务节点。
- 身份验证绕过与重放：将 epochId 绑定到签名，并验证授权是否针对正确的 epoch。

由于变更量较大，此处仅突出显示部分项目。更多更新和修复的完整列表请参见 [GitHub 拉取请求。](https://github.com/gonka-ai/gonka/pull/539)

**主机需采取的操作**

为参与 PoC v2 过渡，主机必须完成以下两项操作：

- 确认您的 ML 节点已配置为提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8`
- 将 ML 节点升级至支持 PoC v2 的版本：
    - ghcr.io/product-science/mlnode:3.0.12
    - ghcr.io/product-science/mlnode:3.0.12-blackwell

仅提供 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 而不升级 ML 节点不足以参与 PoC v2。在网络切换至单模型配置后，未满足两项条件的节点将不具备参与 PoC v2 的资格。ML 节点升级必须在 PoC v2 通过治理完全启用前完成。

**如何投票**

您可以使用 `inferenced` 命令获取提案详情并进行投票。请注意，任何活跃节点均可用于查询或投票。当前可用节点包括：

- [http://node1.gonka.ai:8000/](http://node1.gonka.ai:8000/)
- [http://node2.gonka.ai:8000/](http://node2.gonka.ai:8000/)
- [http://node3.gonka.ai:8000/](http://node3.gonka.ai:8000/)
- [https://node4.gonka.ai/](https://node4.gonka.ai/)

要检查投票状态：
```
export NODE_URL=https://node4.gonka.ai/
./inferenced query gov votes 25 -o json --node $NODE_URL/chain-rpc/
```

要投票（ `yes` , `no` , `abstain` , `no_with_veto` ）：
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

**截止日期**

- 投票将于 2026 年 1 月 29 日 03:02:20 UTC 结束。
- 升级提案在区块 2387000 提出。该区块的预计时间为 2026 年 1 月 29 日 06:30:00 UTC。

请查看并如果您是主机，请投票。

**注意 1：** 请在升级窗口期间保持在线，以便在需要时及时应用任何后续步骤或缓解指令。

**注意 2：** 在升级过程中，Cosmovisor 会在 `.inference/data directory` 中创建完整的状态备份。请确保有足够的磁盘空间。有关从 `.inference` 目录安全删除旧备份的说明，请参阅 [此处](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)。如果 `application.db` 占用了大量磁盘空间，可以使用 [此处](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 描述的清理技术。

**注意：** 升级后，可以将 Postgres 配置为本地负载的存储。

## 2026 年 1 月 19 日

**提案更新：批准延长稳定期**

关于延长稳定期的最近治理投票已成功通过。稳定期现已正式延长，以允许进行额外的测试和网络升级。

**主机操作项**

在延长确认后，请利用这段时间为新的 PoC 要求做好准备。

- 模型更新：请将您的 ML 节点切换到 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 模型。
- 逐步部署：如果您运行多个 ML 节点，建议您在多个纪元中逐步执行这些更新。

**如何更新**

有关更新现有 ML 节点的说明，请参见：[https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode)

## 2026 年 1 月 16 日

**稳定期延长**

一项新的治理投票目前正在生效。

该提案将当前的稳定期延长约两周，以便为即将到来的 PoC 变更及相关网络升级进行额外测试。有关新 PoC 开发进展的更多详情，请参见：[https://github.com/gonka-ai/gonka/blob/gm/poc-status/proposals/governance-artifacts/poc-update-status.md](https://github.com/gonka-ai/gonka/blob/gm/poc-status/proposals/governance-artifacts/poc-update-status.md)。

该延长也为主机提供了时间，以准备其设置以满足新的 PoC 要求，包括将 ML 节点切换到 `Qwen/Qwen3-235B-A22B-Instruct-2507-FP8` 模型。有关更新现有 ML 节点的说明，请参见：[https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode](https://gonka.ai/host/mlnode-management/#updating-an-existing-mlnode)。建议运行多个 ML 节点的主机在多个纪元中逐步执行更新。

**投票范围**

如果获得批准，网络将暂时在现有的 `allowlist`（由未表现出非标准硬件行为的主机组成）下继续运行。

开发人员 `allowlist` 将以相同的偏移量延长，并将持续生效至区块 2459375。

未包含在 `allowlist` 中的主机在延长的稳定期内将无法参与 PoC，该期限将在区块 2443558 结束。

**可复现性与方法论**

`allowlist` 为：

- 可在此处获取：[https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)
- 通过预定义的硬件配置模式从公开可观察的链上数据推导而来。这些模式使用此处提供的开源脚本进行评估：[https://github.com/product-science/filter](https://github.com/product-science/filter)

**执行特征**

- 如果提案获得批准，`allowlist` 将自动延长。
- 无需软件升级。
- 如有必要，进一步调整仍需通过治理决定。

**稳定期结束后**

`allowlist` 具有固定过期时间，不会延续至延长的稳定期之后。一旦 `allowlist` 在区块 2443558 过期：

- 网络将恢复至稳定期之前生效的标准参与规则，或
- 任何替代配置必须通过单独的治理决策定义。

**如何投票**

您可以使用 `inferenced` 命令获取提案详情并进行投票。

请注意，任何活跃节点均可用于查询或投票。当前可用的节点包括：

- http://node1.gonka.ai:8000/
- http://node2.gonka.ai:8000/
- http://node3.gonka.ai:8000/
- https://node4.gonka.ai/

要检查投票状态：
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 22 -o json --node $NODE_URL/chain-rpc/
```

投票（ `yes` ， `no` ， `abstain` ， `no_with_veto` ）：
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

**投票后的下一步**

此流程完全通过治理处理，无需软件升级。

**时间表和截止日期**

投票截止：2026年1月18日，05:28:01 UTC。

`Allowlist` 过期：自动在区块 2443558 过期。

## 2026年1月10日

**临时参与者 `allowlist` 修正**

当前有一个新的治理投票正在进行。它通过将若干地址添加到 [允许列表](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv) 来修正一个过滤边缘情况，这些地址此前因硬件名称为空但ML节点权重为零而被过滤掉。该提案还向允许的开发者列表中添加了少量开发者账户，并将 `allowlist` 的过期时间与区块 2,222,222 的参与者注册截止时间对齐。
所有参与逻辑保持不变。此提案仅解决现有过滤逻辑中的一个小问题。

**可复现性与方法论**

`allowlist` 通过公开可观察的链上数据，使用预定义的硬件配置模式推导得出。这些模式使用此处提供的开源脚本进行评估：[https://github.com/product-science/filter](https://github.com/product-science/filter)

`allowlist` 可在此处获取：[https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)

**如何投票**

您可以使用 `inferenced` 命令获取提案详情并投出您的选票。

请注意，任何活跃节点均可用于查询或投票。当前可用的节点包括：

- http://node1.gonka.ai:8000/
- http://node3.gonka.ai:8000/
- https://node4.gonka.ai/

查看投票状态：
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 21 -o json --node $NODE_URL/chain-rpc/
```

投票（ `yes` ， `no` ， `abstain` ， `no_with_veto` ）：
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

**投票后的下一步**

此流程完全通过治理处理，无需软件升级。

**时间表和截止日期**

投票结束：2026年1月12日，UTC时间06:04:14。

`Allowlist`过期：自动在区块2,222,222处。

## 2026年1月10日

**已批准的临时参与者 `allowlist`，将在第135轮激活**

关于临时参与者 `allowlist` 在稳定期的链上治理投票已结束。

该提案已获批准。此提案定义了一个临时 `allowlist`，涵盖在最近多个轮次中行为保持一致的参与者。

**当前生效的关键变更**

1) 网络将使用一个 `allowlist` 运行，其参与者在多个轮次中：

- 报告的硬件特征与常见观察到的配置模式匹配（过滤后的非常规配置字符串列表见此处：[https://github.com/product-science/filter/blob/main/filter_strings.txt](https://github.com/product-science/filter/blob/main/filter_strings.txt))
- 展示的PoC权重不超过可比硬件观察到的权重的150%

2) 之前表现出偏离这些模式的参与者将被排除在 `allowlist` 之外，直至稳定窗口在区块2,222,222结束。

**执行特性**

- `allowlist` 从下一个轮次（第135轮）开始生效
- 激活发生在第135轮的第一次PoC期间
- 无需软件升级
- 从那时起，`allowlist` 将持续有效，直至并包括区块2,222,222

**可重复性与方法论**

- `allowlist` 仅从公开可观察的链上数据推导得出
- 硬件描述符使用开源脚本与预定义的一组配置模式进行评估：[https://github.com/product-science/filter](https://github.com/product-science/filter)
- 生成的 `allowlist` 发布于此：[https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)

**下一步**

主机无需采取任何操作。

## 2026年1月8日

**时间已到：稳定期临时参与者 `Allowlist`**

在成功采用解决PoC相关共识故障的补丁后，一项新的治理投票当前正在生效。

随着区块生产恢复正常，网络即将进入一个短暂的稳定期，为后续增长做准备。

此投票定义了稳定窗口期间参与者的 `allowlist` ([https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv))，反映那些行为始终符合网络预期的参与者集合。

**投票范围**

若获批准，网络将临时使用一个 `allowlist`，包含在先前轮次中未表现出非常规硬件行为的参与者。实际上，`allowlist` 对应于在多个轮次中满足以下条件的参与者：

- 报告的硬件特征已根据预定义的常见硬件配置模式进行评估，以识别偏差和不一致性（非常规配置字符串的确切列表见此处：[https://github.com/product-science/filter/blob/main/filter_strings.txt](https://github.com/product-science/filter/blob/main/filter_strings.txt))，以及
- 观察到的PoC权重低于使用可比硬件的其他参与者所展示权重的150%。
之前持续偏离这些模式的参与者在稳定窗口于区块2222222结束前不属于 `allowlist`。

**可重复性与方法论**

`allowlist` 使用预定义的硬件配置模式从公开可观察的链上数据推导得出。这些模式通过此处提供的开源脚本进行评估：[https://github.com/product-science/filter](https://github.com/product-science/filter)

`allowlist` 可在此处获取：[https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv](https://github.com/product-science/filter/blob/main/artifacts_end2end/allowlist.csv)

**执行特性**

- 如果提案获得批准，`allowlist` 将自动生效。
- 无需软件升级。
- 在成功投票后的下一个PoC中，`allowlist`将激活，预计在区块：2089140。
- 从那时起，`allowlist`将持续有效，直至并包括区块2222222。
- 如有进一步调整，仍需通过治理决定。

**在稳定窗口之后**

`allowlist`定义为具有固定过期时间，不会延续至稳定窗口之后。一旦`allowlist`在区块2222222过期：

- 网络将恢复至稳定期前适用的标准参与规则，或
- 任何替代配置必须通过独立的治理决策定义。

**如何投票**

您可以使用`inferenced`命令获取提案详情并投票。
请注意，任何活跃节点均可用于查询或投票。当前可用节点包括：

- http://node1.gonka.ai:8000/
- http://node2.gonka.ai:8000/
- https://node4.gonka.ai/

要检查投票状态：
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 20 -o json --node $NODE_URL/chain-rpc/
```

要投票（`yes`，`no`，`abstain`，`no_with_veto`）：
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
**投票后的下一步**

此过程完全通过治理处理，无需软件升级。

**时间表与截止日期**

- 投票截止：2026年1月10日，UTC时间06:46:52。
- `Allowlist`激活：在下一个PoC执行于区块2089140后。
- `Allowlist`过期：自动于区块2222222。

请查看并投票，如果您是主机。

## 2026年1月8日

**网络更新——共识已恢复**

在部署补丁后，网络共识已稳定，目前运行在正常参数范围内。

## 2026年1月8日

**网络更新——补丁已准备好部署**

针对PoC期间观察到的近期共识故障的补丁现已可用。

[指南](https://gonka.ai/FAQ/#upgrade-v027)

为恢复可靠的共识进展，至少67%的网络活跃算力必须安装该补丁。

在达到此阈值之前，共识进展可能仍不稳定。

**建议主机尽快应用补丁并在升级后保持在线。
如有必要，将另行发布进一步说明。**

## 2026年1月8日

**网络更新——后续通知**

针对近期共识问题的补丁已准备就绪，详细说明将很快发布。
每位活跃主机的参与对网络推进和恢复正常运行至关重要。请保持在线，并在说明发布后立即准备应用更新。

## 2026年1月8日

**网络更新——PoC期间共识失败**

在Proof-of-Compute（PoC）期间，网络上观察到共识失败。
问题已识别，正在准备补丁以解决根本原因。后续说明和技术细节将很快发布。
建议主机保持在线并监控更新，因为补丁发布后可能需要采取后续操作。

## 2026年1月8日

**v0.2.7升级提案：主网上线的创世验证者增强**

链上治理投票已结束，关于v0.2.7升级提案：创世验证者增强的提案已获得批准，并在主网上成功部署。

**当前生效的关键变更：****创世验证者增强（临时）**

- 临时重新激活创世验证者增强——此前曾使用过的、限时防御机制，现提议重新启用。
- 在网络增长期间提供共识保护。在其先前运行期间：
    - 三位守护者验证者共同持有约34%的共识投票权
    - 未向守护者验证者授予额外奖励
    - 此配置有助于防止边缘情况下的共识停滞
- 当以下两个条件均满足时，创世验证者增强将自动停用：
    - 网络总算力达到15.000.000。
    - 区块达到3.000.000。

**协议稳定性修复（全网）**

此次升级正式固化了此前通过手动API更新分发且已在网络中使用的关键修复。这些修复包括：

- 纠正失败推理请求的计数错误（包括以不支持格式处理但未标记为完成的请求）
- 提升对失败推理处理的弹性
- 为`PoCBatch`和`PoCValidation`交易引入批量处理。

通过将其纳入此处，该行为将成为全网一致应用的协议级规则。

**临时参与与执行限制**

- 主机级别注册：在区块2.222.222之前（约两周后）暂停新主机的注册。此措施旨在稳定网络并为其进一步增长做准备。
- 开发者地址注册：在稳定期间暂停新开发者地址的注册。预定义的`allowlist`开发者地址列表立即生效。列入白名单的开发者地址在此期间可执行推理任务。所有适用于开发者地址的限制，包括开发者级别注册和推理执行，将持续有效至区块2.294.222（约19天）。

**治理控制机制**

本次升级包含的预备变更，为未来通过治理机制控制参与者入网和推理执行提供了支持，无需额外软件升级。本提案未启用任何此类治理激活的限制，需经额外治理投票方可启用。

**第117轮奖励分配**

本提案涵盖与链暂停（第117轮）相关的两项奖励分配：

- 在第117轮期间活跃但未收到奖励的节点，将补发该轮的遗漏奖励。
- 所有在第117轮期间活跃的节点，将额外获得相当于第117轮奖励1.083倍的 payouts，均匀应用于所有符合条件的节点，包括已收到原始奖励的节点。

**关于持续时间与执行的说明**

本升级重新激活或引入的所有保护措施均为临时性，无需人工治理干预即可移除。

**下一步行动：**

- 主机无需采取进一步操作。
- Cosmovisor在每次更新时都会在`.inference`状态文件夹中创建完整备份。为安全执行更新，建议保留250 GB以上的可用磁盘空间。[点击查看](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory) 如何安全删除`.inference`目录中的旧备份。

**备注：**

- 创世验证者增强的完整技术细节请见：
[https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection](https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection)
- 完整技术审查（GitHub PR）：[https://github.com/gonka-ai/gonka/pull/503](https://github.com/gonka-ai/gonka/pull/503)

## 2026年1月7日

版本**v0.2.7**的升级提案已通过链上治理批准。

**升级详情**

- 升级高度：区块2.054.000
- 预计时间：2026年1月8日08:10:00 UTC。

提前预下载二进制文件有助于避免在升级窗口期间依赖 GitHub 的可用性。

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
当所有命令均无错误完成且显示确认消息时，即可认为二进制文件已成功安装。
```
Inference Installed and Verified
--- Final Verification ---
-rwxr-xr-x 1 root root 224376384 Jan  1  2000 .dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api
-rwxr-xr-x 1 root root 215172352 Jan  1  2000 .inference/cosmovisor/upgrades/v0.2.7/bin/inferenced
.dapi/cosmovisor/upgrades/v0.2.7/bin/decentralized-api: OK
.inference/cosmovisor/upgrades/v0.2.7/bin/inferenced: OK
```

**注意**

- 请在升级窗口期间保持在线，以便在出现问题时遵循说明。
- Cosmovisor 在升级期间会创建 `.inference/data` 目录的完整备份。请确保有足够的磁盘空间。如果磁盘使用率较高，`.inference` 中的旧备份[可以安全删除。](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory)
- 可以使用[这些技术](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it)减少 `application.db` 的大文件。

**可选：跳过 Cosmovisor 备份**

通过为 `node` 容器设置环境变量 `UNSAFE_SKIP_BACKUP=true`，Cosmovisor 支持在升级期间跳过自动状态备份。

这可以减少磁盘使用量和升级时间。但是，如果升级失败，将无法恢复到之前的状态。

## 2026年1月7日

**主机的重要提示**

通过为 `node` 容器设置环境变量 `UNSAFE_SKIP_BACKUP=true`，可以在 Cosmovisor 升级期间选择跳过自动备份。
此选项存在风险——如果升级失败，您将无法恢复状态。

## 2026年1月6日

**v0.2.7 升级提案：创世验证者增强进入治理**

与创世验证者增强相关的链上治理提案已发布，现开放投票。

近期网络增长带来了若干挑战。在过去几天中，网络经历了多次问题，其中一些似乎是由故意干扰或压力系统的行为引起的。本提案旨在通过一系列临时措施，增强网络在高负载和不利条件下的弹性。

创世验证者增强最初在网络早期阶段作为临时防御机制引入，并在前两个月运行。当前治理提案旨在根据当前网络状况，临时重新激活此现有机制，并启用一些额外的保护措施。

**主要变更****创世验证者增强（临时）**

- 临时重新激活创世验证者增强——此前使用过的、有时间限制的防御机制，现提议重新启用。
- 网络增长期间的共识保护。在其先前运行期间：
    - 三个守护验证者共同持有约 34% 的共识投票权
    - 未向守护验证者授予额外奖励
    - 此配置有助于防止边缘情况下的共识停滞
- 当满足以下两个条件时，创世验证者增强将自动停用：
    - 网络总权力达到 15,000,000。
    - 区块达到 3,000,000。

**协议稳定性修复（全网）**

此升级将此前通过手动 API 更新分发并已在网络上使用的关键修复正式化。这些修复包括：

- 修正失败推理请求的错误计数（包括以不支持格式处理但未标记为完成的请求）
- 改进对失败推理的处理弹性
- 为 `PoCBatch` 和 `PoCValidation` 交易引入批处理。

通过将其纳入此处，该行为成为全网一致应用的协议级规则。

**临时参与和执行限制**

- 主机级注册：在区块 2,222,222（约两周后）之前，暂停新主机的注册。此措施旨在稳定网络并为其进一步增长做好准备。
- 开发者地址注册：在稳定期间，暂停新开发者地址的注册。预定义的 `allowlist` 开发者地址列表立即生效。列入白名单的开发者地址在此期间可执行推理。所有适用于开发者地址的限制，包括开发者注册和推理执行，将持续到区块 2,294,222（约 19 天）。

**治理控制机制**

本升级包含的预备变更，使未来可通过治理机制控制参与者加入和推理执行，而无需额外的软件升级。本提案不启用任何此类治理激活的限制，需经额外治理投票决定。

**第 117 轮奖励分配**

本提案涵盖与链暂停（第 117 轮）相关的两项奖励分配：

- 在第 117 轮期间活跃但未收到该轮奖励的节点，将补发该轮的缺失奖励。
- 所有在第 117 轮期间活跃的节点，将获得额外支付，金额为第 117 轮奖励的 1.083 倍，均匀适用于所有符合条件的节点，包括已收到原始奖励的节点。

**关于持续时间和执行的说明**

此升级重新激活或引入的所有保护措施均为临时性，无需手动治理干预即可移除。

**如何投票**

您可以使用 `inferenced` 命令获取提案详情并投出您的选票。

要检查投票状态：
```
export NODE_URL=http://node1.gonka.ai:8000
./inferenced query gov votes 19 -o json --node $NODE_URL/chain-rpc/
```

投票（ `yes` , `no` , `abstain` , `no_with_veto` ）：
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

**时间表与截止日期**

- 投票截止：2026年1月8日，UTC时间04:23:14。
- 升级提议区块：2.054.000。
- 预计升级时间：2026年1月8日，UTC时间08:10:00。

**主机请注意****注意 1**

如果您是主机，请审阅提案并投票。
在升级窗口期间保持在线，以便在出现问题时遵循指示。

**注意 2**

Cosmovisor 在执行更新时会在 `.inference/data` 状态文件夹中创建完整备份，请确保您的磁盘有足够的空间。阅读 [此处](https://gonka.ai/FAQ/#how-much-free-disk-space-is-required-for-a-cosmovisor-update-and-how-can-i-safely-remove-old-backups-from-the-inference-directory) 了解如何安全地从 `.inference` 目录中删除旧备份。
如果您的 `application.db` 占用大量空间，您可以使用 [此处](https://gonka.ai/FAQ/#why-is-my-applicationdb-growing-so-large-and-how-do-i-fix-it) 提供的技术进行清理。

**参考**

Genesis 验证者增强的完整技术细节请参见：
[https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection](https://github.com/gonka-ai/gonka/tree/main/proposals/early-network-protection)

完整技术审查（GitHub PR）：[https://github.com/gonka-ai/gonka/pull/503](https://github.com/gonka-ai/gonka/pull/503)

## 2026年1月5日
当前网络上观察到高于常态的推理遗漏率。
在许多情况下，这是由于一个错误，即以不支持格式发出的推理请求未被标记为已完成，尽管请求本身已被处理。以下更新将解决此行为。

参考：[https://github.com/gonka-ai/gonka/pull/517](https://github.com/gonka-ai/gonka/pull/517)

此 `API` 版本改进了对失败推理的处理弹性，并减少了推理遗漏计数问题。它还为 PoCBatch 和 PoCValidation 交易引入了批处理功能。

**升级时间**

在确认 PoC 未激活时应用更新是安全的。

要验证当前状态：
```
curl "http://136.243.34.19:8000/v1/epochs/latest" | jq '.is_confirmation_poc_active'
```
在非确认 PoC 状态下，此值应返回 `false` 。

**安装**

下载并安装新二进制文件，然后重启 `API` 容器：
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
