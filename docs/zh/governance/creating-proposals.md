# 如何在Gonka上创建和提交治理提案

使用 `inferenced` 提交提案的逐步指南。
与Gonka交易和治理对齐。
运行命令前，请将所有占位符替换为您的实际值。

## 占位符

| 占位符 | 含义 |
|---|---|
| `<COLD_KEY_NAME>` | 您的密钥环中的密钥名称（非您的 `gonka1...` 地址） |
| `<PATH_TO_PROPOSAL_JSON>` | 提案JSON文件的路径，例如 `./proposal.json` |
| `<NODE_URL>` | 不包含 `/chain-rpc/` 的节点基础URL，例如 `http://node1.gonka.ai:8000` |
| `<CHAIN_ID>` | 例如主网使用 `gonka-mainnet` |

如果命令因 `connection` 或 `parse` 失败，请检查所有RPC命令是否都使用 `<NODE_URL>/chain-rpc/` 且仅包含一个 `/chain-rpc/`。

---

## 两个URL（请勿混用）

| 任务 | 变量 |
|---|---|
| `inferenced query / tx`（包括从 **v0.2.17** 开始的参与者注册，参见第4步） | `<NODE_URL>/chain-rpc/`（必须包含 `/chain-rpc/`） |
| HTTP API调用（在链上 **v0.2.17** 之前使用 `curl <NODE_URL>/v2/participants/...`、`create-client`） | `<NODE_URL>`（无 `/chain-rpc/`） |

使用 `<NODE_URL>/chain-rpc/` 进行HTTP API调用（或对 `query`/`tx` 使用无 `/chain-rpc/` 的 `<NODE_URL>`）是错误的，会导致失败或访问错误的服务。

---

## 前提条件
### 安装CLI

从Gonka发布页面下载适用于您操作系统的构建包，解压后：

```bash
chmod +x inferenced
./inferenced --help
```

有关CLI安装的详细说明，请参阅[本地机器CLI设置指南](https://gonka.ai/host/quickstart/#local-machine-install-the-cli-tool)。安装CLI后，您可以返回此页面继续操作。

### 从链上读取治理参数

不要依赖旧文档中的固定数值。治理参数是链上可配置的，因此在起草提案或公布投票规则前，请查询实时值：

```bash
./inferenced query gov params \
  --node "<NODE_URL>/chain-rpc/" \
  --chain-id "<CHAIN_ID>" \
  -o json | jq '.params | {
      min_deposit,
      expedited_min_deposit,
      max_deposit_period,
      voting_period,
      expedited_voting_period,
      quorum,
      threshold,
      expedited_threshold,
      veto_threshold,
      burn_vote_veto
    }'
```

您的提案JSON `deposit` 必须满足 `min_deposit`（相同代币名称，金额 >= 最低要求）。如果提案为加速提案，请同时检查 `expedited_min_deposit`、`expedited_voting_period` 和 `expedited_threshold`。

撰写本文时，主网使用：

```text
min_deposit:              500000000000ngonka   # 500 GNK
expedited_min_deposit:    1000000000000ngonka  # 1000 GNK
max_deposit_period:       86400s    # 24 hours
voting_period:            172800s   # 48 hours
expedited_voting_period:  43200s    # 12 hours
quorum:                   0.25
threshold:                0.500000000000000000
expedited_threshold:      0.667000000000000000
veto_threshold:           0.334000000000000000
burn_vote_veto:           true
```

### 提案JSON

准备一个gov v1 JSON（`messages`、`metadata`、`deposit`、`title`、`summary`）。

提案必须包含至少一条消息 **或** 非空的 `metadata` 字段。若为信号提案，且 `messages` 数组为空且 `metadata` 为空，则提交时会被拒绝（`either metadata or Msgs length must be non-nil`），此时需将 `metadata` 设置为非空值。

需准备两个主要部分：

#### 提案描述字段

链上文本应简短清晰。

确保提案包含以下内容：

- 提案主题的简要摘要。
- 包含所有详细信息的完整提案描述链接。
- 如果提案请求资金，资金应发送到的钱包地址。
- 如果提案请求资金，请求的金额和代币名称。

#### 提案JSON结构

对于JSON结构，最佳方法是检查以往的提案并将其作为参考。

您可以检查以往的提案JSON，了解不同提案类型的结构。
在许多情况下，从类似的以往提案开始并进行修改更为容易。

对于诸如 `MsgUpdateParams` 之类的消息，链期望完整的 params 对象和正确的权限（gov 模块地址）。
获取 gov 模块地址：

```bash
./inferenced query auth module-accounts \
  --node "<NODE_URL>/chain-rpc/" \
  --chain-id "<CHAIN_ID>" \
  -o json | jq -r '.accounts[] | select(.value.name=="gov") | .value.address'
```

在消息类型需要时，使用该地址作为 `authority`。

如果 `jq` 行未输出任何内容，请运行一次不带 `jq` 的相同查询，并手动定位 gov 模块条目。输出格式可能因 SDK 版本而略有不同。

### 可选：新密钥 + 注册参与者

如果您已拥有已充值且已注册的治理密钥，请跳过此步骤，避免重复注册。

从 **v0.2.17** 开始，参与者注册是通过您自己的密钥签名的链上交易。`inferenced create-client`（`POST /v1/participants`）使用的种子 HTTP 路由已被移除，并返回 `410 … POST /v1/participants is deprecated; fund your account and register on-chain with MsgSubmitNewParticipant`。

**4.1 创建密钥**（安全保存助记词）：

```bash
./inferenced keys add "<COLD_KEY_NAME>" --keyring-backend file
./inferenced keys show "<COLD_KEY_NAME>" -a --keyring-backend file   # your gonka1... address
```

**4.2 为地址充值。** 链仅识别已收到代币的账户；未充值的密钥无法签名（`account … not found`）。向该地址发送 GNK（足够支付提案押金加手续费），然后确认：

```bash
./inferenced query bank balances "<YOUR_ADDRESS>" \
  --node "<NODE_URL>/chain-rpc/" --chain-id "<CHAIN_ID>"
```

**4.3 链上注册。** 仅用于治理的参与者没有推理 URL 或验证者密钥，因此传递空 URL：

```bash
./inferenced tx inference submit-new-participant "" \
  --from "<COLD_KEY_NAME>" \
  --keyring-backend file \
  --chain-id "<CHAIN_ID>" \
  --node "<NODE_URL>/chain-rpc/" \
  --gas auto --gas-adjustment 1.5 --gas-prices 1ngonka \
  --unordered --timeout-duration 1m
```

`MsgSubmitNewParticipant` 属于 `onboarding` 费用组。创建参与者收取一次性 **500,000 gas** 费用（当该组启用时，每 gas 为 1 ngonka）；请使用 `--gas auto` 或至少设置 700,000 的限额，以避免因 `out of gas` 导致创建失败。确认：

```bash
curl -s "<NODE_URL>/v2/participants/<YOUR_ADDRESS>" | jq '.participant | {address, inference_url, status}'
```

在 **v0.2.17** 之前的链上，旧的一步命令仍然有效，并使用不带 `/chain-rpc/` 的 `<NODE_URL>`：

```bash
./inferenced create-client "<COLD_KEY_NAME>" --node-address "<NODE_URL>"
```

在 `keys show`、`tx gov submit-proposal` 和 `tx gov vote` 中始终使用相同的 `--keyring-backend`（例如 `file`）。

---

## 在链上发布提案

### 检查余额

```bash
./inferenced query bank balances \
  "$(./inferenced keys show "<COLD_KEY_NAME>" -a --keyring-backend file)" \
  --node "<NODE_URL>/chain-rpc/" \
  --chain-id "<CHAIN_ID>"
```

确保您有足够的 `ngonka`（或节点期望的费用代币）用于 `min_deposit` 和手续费。

### 提交

官方 Gonka 文档推荐的模式：

```bash
./inferenced tx gov submit-proposal "<PATH_TO_PROPOSAL_JSON>" \
  --from "<COLD_KEY_NAME>" \
  --keyring-backend file \
  --chain-id "<CHAIN_ID>" \
  --node "<NODE_URL>/chain-rpc/" \
  --unordered --timeout-duration=60s \
  --gas 2000000 --gas-adjustment 5.0 \
  --yes
```

提交后，请记录输出中的提案编号，或通过查询命令查找。
请分享提案编号，以便社区公告可以发布。

---

## 投票与统计

投票步骤和结果公式请参阅专用页面：

- [Voting on Proposals](https://gonka.ai/governance/voting-on-proposals/)

---

## 提交参数更改提案

**TL;DR：** 使用 `MsgUpdateParams` 起草提案，包含该模块的 **所有** 参数，确保押金满足 `min_deposit`，提交，然后跟踪/存款/投票。

### 获取治理模块地址（权限）

```bash
inferenced query auth module-accounts --node <NODE_URL>/chain-rpc/ | grep -B2 'name: gov'
```

### 导出目标模块的当前参数

```bash
inferenced query inference params -o json --node <NODE_URL>/chain-rpc/ > current_params.json
```

### 检查治理押金和统计参数

```bash
inferenced query gov params -o json --node <NODE_URL>/chain-rpc/ \
  | jq '.params | {
      min_deposit,
      expedited_min_deposit,
      voting_period,
      expedited_voting_period,
      quorum,
      threshold,
      expedited_threshold,
      veto_threshold,
      burn_vote_veto
    }'
```

### 起草提案文件

```bash
inferenced tx gov draft-proposal
# fills draft_proposal.json and draft_metadata.json
```

编辑 `draft_proposal.json` 并包含完整的 `params` 对象。

### 提交提案

```bash
inferenced tx gov submit-proposal ./draft_proposal.json \
  --from <COLD_KEY_NAME> \
  --keyring-backend file \
  --unordered --timeout-duration=60s \
  --gas=2000000 --gas-adjustment=5.0 \
  --node <NODE_URL>/chain-rpc/ \
  --yes
```

### 确保您的提案已在链上

```bash
inferenced query gov proposals --node <NODE_URL>/chain-rpc/
```

### 仔细审查内容（尤其是参数更新）

```bash
# 2a) Get current module params (example: inference module)
inferenced query inference params -o json --node <NODE_URL>/chain-rpc/ > current_params.json

# 2b) Extract proposed params from the proposal
inferenced query gov proposal <VOTE_PROPOSAL_ID> -o json --node <NODE_URL>/chain-rpc/ \
  | jq '.proposal.messages[] | select(."type"=="inference/x/inference/MsgUpdateParams") | .value' \
  > proposed_params.json

# 2c) Diff
diff -u current_params.json proposed_params.json || true
```

对于 `MsgUpdateParams`，模块通常期望 **完整** 的 params 对象，并将 `authority` 设置为 **gov 模块账户**。
