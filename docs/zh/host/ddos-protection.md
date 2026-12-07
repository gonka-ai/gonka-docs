# Gonka 主机防护指南（DDoS）

本指南帮助主机保护其节点免受 DDoS 攻击。内容涵盖推荐的基线配置、三种在节点前部署防护的方法、如何验证防护是否生效，以及在攻击发生时应采取的措施。

## 基线防护

推荐所有主机设置。配置耗时约 15 分钟，且不会改变网络访问您节点的方式。

1. **防火墙。** 在您的服务商防火墙中，将端口 5000 和 8000 开放给所有人，端口 9100 仅开放给您的 ML 节点，端口 22 仅开放给您的 IP。其余端口关闭。使用服务商的防火墙：主机防火墙（如 UFW）不适用于 Docker 发布的端口。如果您更改了默认端口，请使用您自己的端口。
2. **限制每个地址的新连接数。** 在节点上运行，并保存规则以确保重启后仍有效（例如使用 iptables-persistent）：

    ```bash
    iptables -t mangle -A PREROUTING -p tcp --syn -m multiport --dports 8000,5000 -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
    ```

3. **SSH。** 仅允许密钥登录：在 `PasswordAuthentication no` 中设置 `/etc/ssh/sshd_config`。在新登录成功前，保持当前会话打开。
4. **咨询您的服务商** 您的套餐包含哪些 DDoS 防护，以及在什么流量水平下他们会屏蔽您的 IP。

## 在节点前部署防护

基线配置覆盖了常见情况。对于大规模网络层流量攻击，请添加以下选项之一。选项 A 和 B 是主要方案；选项 C 主要适用于已使用 Cloudflare Enterprise 的主机。

| 选项 | 适用场景 | 工作量 | 成本 |
| --- | --- | --- | --- |
| A. 将网络节点迁移到受保护的服务商 | 网络节点与 GPU 机器分离运行 | 低 | 新服务商的一台服务器 |
| B. 前置受保护的 VPS，通过隧道连接到节点 | 节点无法迁移，或所有服务运行在同一台机器上 | 中 | 一台小型 VPS |
| C. Cloudflare Spectrum | 您已拥有 Cloudflare Enterprise 合同 | 低 | 高，按报价 |

### 所有选项的规则

1. **更新链上地址。** 更改 `config.env` 后，从您的账户（冷钱包）密钥发送此交易。仅更改地址：

    ```bash
    inferenced tx inference submit-new-participant http://NEW_ADDRESS:8000 \
      --from <account key> --keyring-backend file \
      --chain-id gonka-mainnet --node <rpc url>
    ```

2. **按此顺序切换：** 在 `config.env` 中设置 `PUBLIC_URL` 和 `P2P_EXTERNAL_ADDRESS`，重新创建 `api` 和 `node` 容器，然后发送交易。请在 PoC 结束后立即操作，不要在 PoC 开始前操作。
3. **在新地址完成一个完整 PoC 前，保持旧地址正常运行。** 回滚操作是使用旧地址发送相同的交易。
4. **将防护部署在靠近节点的位置。** 增加的延迟会降低您的节点赢得推理请求的频率，并可能延迟会话最终确认。请使用相同的城市或区域。

### 选项 A：将网络节点迁移到具有 DDoS 防护的服务商

更简单的方案。适用于您的网络节点（链节点、API、代理）与 GPU ML 节点运行在不同机器上的情况。

1. 选择一个防护始终开启且覆盖所有 TCP 端口（而不仅限于 Web 端口）的服务商。
2. 将网络节点迁移至此，并按上述方式切换地址。
3. 保持与 ML 节点的连接私有：使用您自己机器之间的私有网络或 WireGuard 隧道。

### 选项 B：前置受保护的 VPS，通过隧道连接到节点

一台具有 DDoS 防护的小型 VPS 接收端口 8000 和 5000 的流量，并通过 WireGuard 隧道将流量转发到您的节点。通过隧道到达的连接将通过隧道响应。节点上的其他所有内容（包括 SSH）保持不变。此方案适用于拥有独立公网 IP 的节点，也适用于位于 NAT 后的节点。

在两台机器上安装 WireGuard（`apt install wireguard-tools`），并各自生成密钥对。以下，`F_IP` 是 VPS 的公网 IP，`eth0` 是其公网接口。

**1. 在 VPS 上创建 `/etc/wireguard/wg0.conf`：**

```ini
[Interface]
Address = 10.9.0.1/24
MTU = 1280
ListenPort = 51820
PrivateKey = <VPS private key>
PostUp = sysctl -w net.ipv4.ip_forward=1
PostUp = iptables -t mangle -A PREROUTING -i eth0 -p tcp --syn -m multiport --dports 8000,5000 -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
PostUp = iptables -t nat -A PREROUTING -i eth0 -p tcp -m multiport --dports 8000,5000 -j DNAT --to-destination 10.9.0.2
PostUp = iptables -t mangle -A FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu
PostDown = iptables -t mangle -D PREROUTING -i eth0 -p tcp --syn -m multiport --dports 8000,5000 -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
PostDown = iptables -t nat -D PREROUTING -i eth0 -p tcp -m multiport --dports 8000,5000 -j DNAT --to-destination 10.9.0.2
PostDown = iptables -t mangle -D FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu

[Peer]
PublicKey = <node public key>
AllowedIPs = 10.9.0.2/32
```

`hashlimit` 规则会阻止来自任何单个地址每秒超过50个新连接，因此来自单一来源的流量洪泛不会传递到您的节点。共享一个公共IP的客户端被视为一个地址。

**2. 在节点上创建 `/etc/wireguard/wg0.conf`：**

```ini
[Interface]
Address = 10.9.0.2/24
MTU = 1280
Table = off
PrivateKey = <node private key>
PostUp = ip route add default dev wg0 table 100
PostUp = ip rule add fwmark 0x64 lookup 100 priority 100
PostUp = iptables -t mangle -A PREROUTING -i wg0 -m conntrack --ctstate NEW -j CONNMARK --set-mark 0x64
PostUp = iptables -t mangle -A PREROUTING ! -i wg0 -m connmark --mark 0x64 -j CONNMARK --restore-mark
PostDown = ip rule del fwmark 0x64 lookup 100 priority 100
PostDown = iptables -t mangle -D PREROUTING -i wg0 -m conntrack --ctstate NEW -j CONNMARK --set-mark 0x64
PostDown = iptables -t mangle -D PREROUTING ! -i wg0 -m connmark --mark 0x64 -j CONNMARK --restore-mark

[Peer]
PublicKey = <VPS public key>
Endpoint = F_IP:51820
AllowedIPs = 0.0.0.0/0
PersistentKeepalive = 25
```

`Table = off` 会保持节点自身的路由不变，因此SSH不受影响。

**3. 在两台机器上启动隧道：**

```bash
systemctl enable --now wg-quick@wg0
ping -c 3 10.9.0.1        # from the node
```

**4. 检查隧道实际承载的数据包大小。** 在VPS上运行：

```bash
for s in 1252 1212 1172; do ping -M do -c 2 -W 1 -s $s 10.9.0.2 >/dev/null 2>&1 && echo "$((s+28)) ok" || echo "$((s+28)) FAIL"; done
```

`1280 ok` 必须出现。如果失败，请将两个配置中的 `MTU` 降低到能通过的最大值，然后重启隧道。不要跳过此步骤：当数据包大小过大时（例如WireGuard默认MTU为1420的情况），PoC和小请求仍能通过，但推理请求会挂起约60秒后失败。

**5. 切换前测试新地址。** 此时旧地址仍有效。从其他任何机器上：

```bash
head -c 6000 /dev/zero | tr '\0' 'a' > /tmp/big.txt
curl -s -m 20 -o /dev/null -w "small: %{http_code} in %{time_total}s\n" http://F_IP:8000/v1/versions
curl -s -m 20 -o /dev/null -w "large: %{http_code} in %{time_total}s\n" -X POST http://F_IP:8000/v1/chat/completions -H 'Content-Type: application/json' --data-binary @/tmp/big.txt
```

两者都必须在几秒内响应。大请求返回错误状态是正常的。超时或 `000` 表示数据包大小仍不正确。

**6. 按上述规则切换地址**，使用 `http://F_IP:8000` 和 `tcp://F_IP:5000`。

**7. 在新地址上完成一次完整PoC后，** 关闭节点旧公共地址上的8000和5000端口。

回滚：使用旧地址发送交易，恢复 `config.env`，重新创建 `api` 和 `node`，并运行 `wg-quick down wg0`。

**操作说明**

- 您的节点发出的连接仍使用其自身的地址，因此请保留该处的基线防火墙。
- 所有入站流量都经过VPS。请监控它并准备备用方案。
- 节点的代理通过VPS看到真实的客户端地址，因此其自身的每客户端限制仍有效。
- VPS上的连接限制——每个地址每秒50个新连接——是一个起始值。如果您的多个合法客户端共享一个公共地址，请提高此值。

### 选项C：使用付费Spectrum订阅的Cloudflare

Cloudflare的标准代理（免费、专业和商业计划）仅支持固定的一组Web端口，不包括8000，也无法承载端口5000上的P2P流量。Cloudflare Spectrum同时支持这两者：它将任何TCP端口转发到您的节点，且不读取内容。

- **计划。** 自定义TCP端口需要企业计划并付费添加Spectrum；请参阅[Spectrum各计划支持的协议](https://developers.cloudflare.com/spectrum/protocols-per-plan/)。价格需向Cloudflare销售团队询价，通常是三种方案中最昂贵的。
- **设置。** 为TCP 8000和TCP 5000各创建一个Spectrum应用，均指向您的节点。将 `PUBLIC_URL` 和 `P2P_EXTERNAL_ADDRESS` 设置为Spectrum主机名。将节点移至新IP，并仅允许来自[Cloudflare的IP范围](https://www.cloudflare.com/ips/)的流量访问8000和5000端口。
- **限制。** Spectrum仅覆盖入站流量：您的节点发出的连接仍向其他节点显示其真实IP。节点的代理看到的是Cloudflare地址而非客户端地址，因此其每客户端速率限制适用于Cloudflare地址，而非单个客户端。

## 检查是否正常工作

- 链上显示您的新地址：`curl -s http://<node>:8000/chain-api/productscience/inference/inference/participant/<your address>`。下个纪元将列出该纪元参与者列表。
- 对新地址的小请求和大请求均在几秒内响应（选项B的第5步）。
- Gonka代理日志显示许多不同的客户端IP，而非单一IP。
- 链节点未同步，您的ML节点仍能访问端口9100。
- 一次完整的PoC以正常权重通过。
- 路由到您的Devshard请求已完成。若请求挂起约60秒后丢弃，说明数据包大小有问题。

## 攻击期间

1. 记录UTC时间的开始和结束时间、目标地址和端口。
2. 如果洪泛来自少数几个地址，请在连接跟踪前阻止它们：`iptables -t raw -I PREROUTING -s <source address or subnet> -j DROP`。请您的服务商在上游阻止相同来源。
3. 向您的服务商提交工单：要求他们过滤攻击，并确认时间窗口和端口。
4. 向Millcreek R&D（Gonka的贡献团队之一）的支持代理报告攻击：在Telegram上联系 @TechSupportEngineerOps。发送开始和结束时间、端口、您的节点地址、源地址，以及是否与PoC重叠。该代理收集各主机的报告，可分享其他主机的状况和通用建议。
5. 纪元结束后，对比您本次PoC结果和权重与上一个纪元。
