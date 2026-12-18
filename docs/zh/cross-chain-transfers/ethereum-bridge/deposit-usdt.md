!!! warning "桥暂时不可用"
    随着一起正在调查的事件发生，Gonka–Ethereum 桥已暂停使用。请勿在进一步通知前使用该桥。请关注官方公告获取更新信息。

!!! warning 
    始终先进行小额测试交易。桥接转账不可逆，因此在转移大额资金前，请先发送小额资金并确认其按预期到达。

    由 Gonka 共识控制的专用桥接智能合约已部署在以太坊上的地址为：

```text
0x972a7a92d92796a98801a8818bcf91f1648f2f68
```

---

# 存入 USDT（以太坊 → Gonka）

要使用已持有 USDT 的现有以太坊地址，请从同一私钥生成 Gonka 地址。该 Gonka 地址将接收封装代币。

如果你希望使用现有的 Gonka 地址，请从同一私钥生成对应的以太坊地址，在其上获取 USDT，并确保拥有足够的 ETH 支付Gas费。

!!! important 
    封装代币将发送到由**签署此以太坊存款的密钥派生**的 `gonka1…` 地址——而不是由助记词派生的 Gonka 账户。如果忽略此步骤，你的资金将进入不同于你常规钱包的 Gonka 地址——虽可通过你的以太坊密钥恢复，但并非你预期的位置。有关如何派生正确地址的说明（或使用仪表板），请参阅 [地址与密钥](addresses-and-keys.md)。

### A) 将 USDT 发送到以太坊上的桥接合约

执行转账至桥接合约：

```javascript
const tx = await usdtContract.transfer(
  "0x972a7a92d92796a98801a8818bcf91f1648f2f68",   // bridge address
  amountBN                                        // BigNumber amount
);
await tx.wait();
```

!!! warning 
    封装余额不会立即显示。桥接会等待以太坊上的存款区块被**确认**（约两个周期），因此从以太坊交易被打包到 Gonka 上的封装余额出现，预计需要 **15–20 分钟**。

### B) 在 Gonka 上检查封装代币余额

查询你的 Gonka 地址拥有的封装代币：

```bash
curl "https://node2.gonka.ai:8443/chain-api/productscience/inference/inference/wrapped_token_balances/{gonkaAddress}"
```

#### 示例响应
```json
{
  "balances": [
    {
      "token_info": {
        "chainId": "ethereum",
        "contractAddress": "0xUSDTContractAddress",
        "wrappedContractAddress": "gonka1CW20WrappedUSDTAddress"
      },
      "symbol": "USDT",
      "balance": "100000",
      "decimals": "6",
      "formatted_balance": "0.1"
    }
  ]
}
```

### C) 在 Gonka 上转账封装 USDT

使用上述查询返回的封装 CW-20 代币合约地址（`gonka1CW20WrappedUSDTAddress`）：

```bash
export WUSDT_CONTRACT="gonka1CW20WrappedUSDTAddress"

./inferenced tx wasm execute $WUSDT_CONTRACT \
  '{"transfer":{"recipient":"gonka1xxxxxxxx...","amount":"123456"}}' \
  --from <your_key_name> \
  --chain-id gonka-mainnet \
  --gas auto --gas-adjustment 2.0 \
  --gas-prices 1000ngonka \
  -y \
  --node http://node1.gonka.ai:8000/chain-rpc/
```

!!! note 
    从 **v0.2.17** 版本起，合约交易的 Gas 费为每单位 1,000 ngonka。费用 = Gas 限制 × 1,000 ngonka，未使用的 Gas 不予退还。发送账户需有足够的可支配 GNK 支付该费用。例如，300,000 Gas 限制的费用为 0.3 GNK。

#### 示例输出
```text
...
txhash: 39E3D4B86CF6B0C8952C789F4D73DB9FE27DEA4BD25F3842BE9298C78980A51D
```

等待 2–3 个区块被挖出，然后检查交易状态：

```bash
./inferenced query tx 39E3D4B86CF6B0C8952C789F4D73DB9FE27DEA4BD25F3842BE9298C78980A51D --node http://node1.gonka.ai:8000/chain-rpc/
```

!!! tip 
    状态为 `"code": 0` 表示转账成功。
    注意 `--gas auto` 可能错误估算 Gas。如果交易失败，状态响应将显示所需 Gas 数量。请使用手动 Gas 限制（例如 `--gas 200000`）更新并重试命令。
