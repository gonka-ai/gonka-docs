# Gonka 主机防护指南（DDoS）

本指南帮助主机保护其节点免受 DDoS 攻击。内容涵盖防护层、推荐的基线配置、可选的行为式拦截器、三种在节点前部署防护的方法、如何验证防护是否生效，以及在攻击发生时应采取的措施。

## 防护层

防护是分层的。每一层处理前一层放行的流量。

| 层 | 作用 | 部署位置 |
| --- | --- | --- |
| 上游 DDoS 防护 | 在流量到达您的服务器前吸收大规模洪水攻击 | [在节点前部署防护](#put-protection-in-front-of-the-node) |
| 防火墙 | 仅开放必需端口，并限制每个地址的新连接数 | [基线防护](#baseline-protection)，步骤 1 和 2 |
| CrowdSec | 根据行为和共享黑名单阻止地址 | [可选：CrowdSec](#optional-crowdsec) |
| Gonka 代理 | 对 API 请求应用每个客户端的限制 | 包含在节点软件中 |
| 节点软件 | 在节点内部处理请求 | 由 Gonka 团队维护；请保持节点为最新版本 |

## 基线防护

推荐所有主机配置。设置约需 15 分钟，且不会改变网络访问您节点的方式。

1. **防火墙。** 在您的服务商防火墙中，将端口 5000 和 8000 开放给所有人，端口 9100 仅开放给您的 ML 节点，端口 22 仅开放给您的 IP。关闭其余端口。使用服务商的防火墙：主机防火墙（如 UFW）不适用于 Docker 发布的端口。如果您更改了默认端口，请使用您自己的端口。
2. **限制每个地址的新连接数。** 在节点上运行，并保存规则以确保重启后仍有效（例如使用 iptables-persistent）：

    ```bash
    iptables -t mangle -A PREROUTING -p tcp --syn -m multiport --dports 8000,5000 -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
    ```

3. **SSH。** 仅允许密钥登录：在 `/etc/ssh/sshd_config` 中设置 `PasswordAuthentication no`。在新登录成功前，保持当前会话打开。
4. **向您的服务商咨询** 您的套餐包含哪些 DDoS 防护，以及在多大流量下他们会屏蔽您的 IP。

## 可选：CrowdSec

CrowdSec 读取服务器日志，检测如 SSH 暴力破解等敌对行为，并在防火墙中阻止源地址。它还应用由其他 CrowdSec 用户报告的共享黑名单。它在基线基础上增强防护，而非替代基线。

1. **安装引擎和防火墙组件：**

    ```bash
    curl -s https://install.crowdsec.net | sudo sh
    sudo apt install crowdsec crowdsec-firewall-bouncer-iptables
    ```

2. **将阻止规则应用到 Docker 端口。** 在 `/etc/crowdsec/bouncers/crowdsec-firewall-bouncer.yaml` 中，将 `DOCKER-USER` 添加到 `iptables_chains`，然后运行 `sudo systemctl restart crowdsec-firewall-bouncer`。若不执行此步骤，阻止规则仅覆盖 SSH，而不覆盖端口 8000 和 5000。
3. **允许受信任地址。** 创建白名单，并添加您的管理 IP、您的 ML 节点，以及对于选项 B，隧道网络。白名单同时覆盖本服务器的检测和共享黑名单：

    ```bash
    sudo cscli allowlists create gonka -d "trusted addresses"
    sudo cscli allowlists add gonka <your admin IP> <your ML node IP> 10.9.0.0/24
    ```

    共享黑名单由其他 CrowdSec 用户的报告构建，可能包含其他 Gonka 主机的地址。被阻止的验证节点无法从您的节点获取 PoC 证明。请也将此类地址加入白名单：`sudo cscli allowlists add gonka <host address>`。

4. **检查是否生效。** `sudo cscli metrics` 显示正在读取的日志，`sudo cscli decisions list -a` 显示所有被阻止的地址（包括来自共享黑名单的地址），`sudo cscli decisions delete --ip <address>` 用于移除一个阻止。

运行位置

- **基线或选项 A：** 在网络节点上运行。
- **选项 B：** 在 VPS 上运行，以便看到客户端地址。在第 2 步中用 `FORWARD` 替换 `DOCKER-USER`。
- **选项 C：** 节点在端口 8000 和 5000 上看到的是 Cloudflare 地址，因此仅对 SSH 使用 CrowdSec。

如果其他主机报告无法访问您的节点，请在 `sudo cscli decisions list -a` 中查找其地址。将其加入白名单，然后使用 `sudo cscli decisions delete --ip <address>` 移除现有阻止。

## 在节点前放置防护

基线覆盖了常见情况。对于大规模网络层洪水，请添加以下选项之一。选项A和B是主要路径；选项C主要适用于已使用Cloudflare Enterprise的主机。

| 选项 | 适用情况 | 工作量 | 成本 |
| --- | --- | --- | --- |
| A. 将网络节点迁移到受保护的提供商 | 网络节点与GPU机器分开运行 | 低 | 新提供商上的一台服务器 |
| B. 前置受保护的VPS，通过隧道连接到节点 | 节点无法迁移，或所有内容都在同一台机器上运行 | 中 | 一个小的VPS |
| C. Cloudflare Spectrum | 您已拥有Cloudflare Enterprise合同 | 低 | 高，按报价 |

### 每个选项的规则

1. **更新链上地址。** 更改 `config.env` 后，从您的账户（冷钱包）密钥发送此交易。它仅更改地址：

    ```bash
    inferenced tx inference submit-new-participant http://NEW_ADDRESS:8000 \
      --from <account key> --keyring-backend file \
      --chain-id gonka-mainnet --node <rpc url>
    ```

2. **按此顺序切换：** 在 `config.env` 中设置 `PUBLIC_URL` 和 `P2P_EXTERNAL_ADDRESS`，重新创建 `api` 和 `node` 容器，然后发送交易。请在PoC结束后立即操作，而非在PoC开始前。
3. **在新地址完成一个完整PoC之前，保持旧地址正常运行。** 回滚是使用旧地址发送相同的交易。
4. **将防护部署在靠近节点的位置。** 增加的延迟会降低您的节点赢得推理请求的频率，并可能延迟会话最终确认。请使用同一城市或区域。

### 选项A：将网络节点迁移到具有DDoS防护的提供商

更简单的选项。如果您的网络节点（链节点、API、代理）与您的GPU ML节点运行在不同的机器上，则适用。

1. 选择一个防护始终开启且覆盖所有TCP端口（而不仅是Web端口）的提供商。
2. 将网络节点迁移到该提供商，并按上述方式切换地址。
3. 保持与您的ML节点的连接私有：在您自己的机器之间使用私有网络或WireGuard隧道。

### 选项B：前置受保护的VPS，通过隧道连接到节点

一个具有DDoS防护的小型VPS接收8000和5000端口的流量，并通过WireGuard隧道将其转发到您的节点。通过隧道到达的连接通过隧道响应。节点上的其他所有内容（包括SSH）保持不变。此方案适用于具有独立公网IP的节点和位于NAT后的节点。

在两台机器（`apt install wireguard-tools`）上安装WireGuard并各自创建密钥对。以下，`F_IP` 是VPS的公网IP，`eth0` 是其公网接口。

**1. 在VPS上创建 `/etc/wireguard/wg0.conf`：**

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

`hashlimit` 规则会丢弃来自任何单个地址每秒超过50个的新连接，因此来自单一来源的洪水不会传递到您的节点。共享同一公网IP的客户端被视为一个地址。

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

`Table = off` 保持节点自身的路由不变，因此SSH不受影响。

**3. 在两台机器上启动隧道：**

```bash
systemctl enable --now wg-quick@wg0
ping -c 3 10.9.0.1        # from the node
```

**4. 检查隧道实际承载的包大小。** 从VPS运行：

```bash
for s in 1252 1212 1172; do ping -M do -c 2 -W 1 -s $s 10.9.0.2 >/dev/null 2>&1 && echo "$((s+28)) ok" || echo "$((s+28)) FAIL"; done
```

`1280 ok` 必须出现。如果失败，请在两个配置中将 `MTU` 降低到能通过的最大值，然后重启隧道。不要跳过此步骤：当包大小过大时（如WireGuard默认MTU 1420），PoC和小请求仍能通过，但推理请求会挂起约60秒并失败。

**5. 切换前测试新地址。** 此时旧地址仍有效。从任何其他机器运行：

```bash
head -c 6000 /dev/zero | tr '\0' 'a' > /tmp/big.txt
curl -s -m 20 -o /dev/null -w "small: %{http_code} in %{time_total}s\n" http://F_IP:8000/v1/versions
curl -s -m 20 -o /dev/null -w "large: %{http_code} in %{time_total}s\n" -X POST http://F_IP:8000/v1/chat/completions -H 'Content-Type: application/json' --data-binary @/tmp/big.txt
```

两者都必须在几秒内响应。大请求返回错误状态是正常的。超时或 `000` 表示包大小仍不正确。

**6. 切换地址**，如上文规则所述，使用 `http://F_IP:8000` 和 `tcp://F_IP:5000`。

**7. 在新地址上完成一次完整的 PoC 后**，关闭节点旧公共地址上的 8000 和 5000 端口。

要回滚：使用旧地址发送交易，恢复 `config.env`，重新创建 `api` 和 `node`，并运行 `wg-quick down wg0`。

**运行说明**

- 您的节点的出站连接仍使用其自身地址，因此请在该地址上保持基础防火墙不变。
- 所有入站流量均通过 VPS 传输。请监控它，并准备一个备用节点。
- 节点的代理通过 VPS 获取真实客户端地址，因此其针对每个客户端的限制仍然有效。
- VPS 上的连接限制为每地址每秒 50 个新连接，这是一个起始值。如果您的多个合法客户端共享一个公共地址，请提高此限制。

### 选项 C：使用付费 Spectrum 订阅的 Cloudflare

Cloudflare 的标准代理（免费、专业和商业计划）仅支持固定的 Web 端口列表，不包括 8000，也无法在 5000 端口上传输 P2P 流量。Cloudflare Spectrum 支持两者：它可将任何 TCP 端口转发到您的节点，且不读取内容。

- **计划。** 自定义 TCP 端口需要企业计划并付费添加 Spectrum；请参阅 [Spectrum 各计划支持的协议](https://developers.cloudflare.com/spectrum/protocols-per-plan/)。价格由 Cloudflare 销售团队报价，通常是三种方案中最昂贵的。
- **设置。** 为 TCP 8000 和 TCP 5000 各创建一个 Spectrum 应用，均指向您的节点。将 `PUBLIC_URL` 和 `P2P_EXTERNAL_ADDRESS` 设置为 Spectrum 主机名。将节点移至新 IP，并仅允许来自 [Cloudflare IP 范围](https://www.cloudflare.com/ips/) 的流量访问 8000 和 5000 端口。
- **限制。** Spectrum 仅覆盖入站流量：您的节点的出站连接仍向其他节点显示其真实 IP。节点代理看到的是 Cloudflare 地址而非客户端地址，因此其针对每个客户端的速率限制作用于 Cloudflare 地址，而非单个客户端。

## 检查是否正常工作

- 链上显示您的新地址：`curl -s http://<node>:8000/chain-api/productscience/inference/inference/participant/<your address>`。下一个纪元将列出该地址的参与者。
- 对新地址的小型和大型请求均在几秒内响应（选项 B 的第 5 步）。
- Gonka 代理日志显示许多不同的客户端 IP，而非单一 IP。
- 链节点未同步，您的 ML 节点仍可访问端口 9100。
- 一次完整的 PoC 以正常权重通过。
- 发往您的 Devshard 请求已完成。一个持续约 60 秒后中断的请求表明数据包大小存在问题。

## 在攻击期间

1. 记录攻击的开始和结束时间（UTC）、目标地址和端口。
2. 如果攻击来自少数几个地址，请在连接跟踪前屏蔽它们：`iptables -t raw -I PREROUTING -s <source address or subnet> -j DROP`。请您的服务商在上游阻止相同来源。
3. 向您的服务商提交工单：要求他们过滤攻击，并确认攻击的时间窗口和端口。
4. 向 Millcreek R&D（Gonka 的贡献团队之一）的支援代理报告攻击：在 Telegram 上联系 @TechSupportEngineerOps。发送开始和结束时间、端口、您的节点地址、源地址，以及是否与 PoC 重叠。该代理收集各主机的报告，可分享其他主机的观察结果和通用建议。
