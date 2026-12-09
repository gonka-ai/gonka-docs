# Gonka 主机防护指南（DDoS）

本指南帮助主机保护其节点免受 DDoS 攻击。内容涵盖防护层级、推荐的基线配置、可选的行为式阻断器、两种在节点前部署防护的方法、如何验证防护是否生效，以及在攻击期间应采取的措施。

## 防护层级

防护是分层的。每一层处理前一层放行的流量。

| 层级 | 作用 | 部署位置 |
| --- | --- | --- |
| 上游 DDoS 防护 | 在流量到达您的服务器之前吸收大规模洪水 | [在节点前部署防护](#put-protection-in-front-of-the-node) |
| 防火墙 | 仅开放必需端口，并限制每个地址的新连接数 | [基线防护](#baseline-protection)，步骤 1 和 2 |
| CrowdSec | 根据行为和共享阻断列表阻止地址 | [可选：CrowdSec](#optional-crowdsec) |
| Gonka 代理 | 对 API 请求应用每个客户端的限制 | 包含在节点软件中；在[基线防护](#baseline-protection)步骤 3 中增加工作进程数 |
| 节点软件 | 在节点内部处理请求 | 由 Gonka 团队维护；请保持节点使用最新发布版本 |

## 基线防护

推荐所有主机配置。设置耗时约 15 分钟，不会改变网络访问您节点的方式。

1. **防火墙。** 在您的服务商防火墙中，将端口 5000 和 8000 开放给所有人，端口 9100 仅开放给您的 ML 节点，端口 22 仅开放给您的 IP。关闭其余端口。使用服务商的防火墙：主机防火墙（如 UFW）不适用于 Docker 发布的端口。如果您更改了默认端口，请使用您自己的端口。

如果您通过 HTTPS 提供 API（`NGINX_MODE=https` 或 `both`），请在整个指南中将端口 8443 视为与 8000 相同：在防火墙中开放它，并在选项 B 的隧道规则中添加它。

2. **限制每个地址的新连接数。** 从 `deploy/join` 目录在节点上运行一次。该规则会丢弃来自任何单个地址每秒超过 50 个的新连接，从而防止来自单一来源的洪水到达节点。

如果您的节点位于您自己的反向代理或 CDN 后面，请勿在节点上添加此规则：所有客户端将来自代理的地址并共享一个限制。请在代理上限制连接数。

    ```bash
    source config.env
    sudo iptables -t mangle -A PREROUTING -p tcp --syn -m addrtype --dst-type LOCAL -m multiport --dports "${API_PORT:-8000},${API_SSL_PORT:-8443}" -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
    ```

    端口取自您的 `config.env`（HTTP 和 HTTPS API）。保存规则以确保重启后仍然有效，例如使用 iptables-persistent。

检查规则涵盖的端口：

    ```bash
    sudo iptables -t mangle -S PREROUTING | grep gonka-syn
    ```

3. **为公共代理增加更多工作进程。** 默认情况下，主机上的公共 nginx 代理仅运行单个工作进程，因此所有传入流量都在一个 CPU 核心上处理。在流量洪峰下，这会成为瓶颈。在压力测试中，8 个工作进程处理了约 3 倍的请求，并消除了数秒的延迟。

在 `deploy/join/docker-compose.yml` 中，向 `x-proxy-policy` 块添加一行：

    ```yaml
      command: ["nginx", "-g", "daemon off; worker_processes 8;"]
    ```

    从 `deploy/join` 目录逐个容器应用，以确保公共端点保持在线：

    ```bash
    source config.env
    docker compose -f docker-compose.yml up -d --no-deps --wait proxy-policy2
    docker compose -f docker-compose.yml up -d --no-deps --wait proxy-policy
    ```

    如果您使用额外的 `-f` 文件启动节点，请在此处添加相同的文件。`--wait` 在容器健康后返回。仅在第一个命令成功后运行第二个命令。每个步骤可能需要几分钟：nginx 会在停止前完成开放的连接。

检查结果是否为 8：

    ```bash
    docker compose top proxy-policy | grep -c "nginx: worker process"
    ```

    当您升级到在代理镜像中自行设置 `worker_processes` 的版本时，请移除此行。若两者同时存在，nginx 将无法启动。

4. **SSH。** 仅允许密钥登录：在 `/etc/ssh/sshd_config` 中设置 `PasswordAuthentication no`。在新登录成功前，请保持当前会话打开。
5. **询问您的服务商** 您的计划中包含哪些 DDoS 防护，以及在何种流量水平下他们会封禁您的 IP。

## 可选：CrowdSec

CrowdSec 读取服务器日志，检测诸如 SSH 暴力破解等敌对行为，并在防火墙中阻止源地址。它还应用由其他 CrowdSec 用户报告的共享阻断列表。它在基线基础上增加防护，但不替代基线。

1. **安装引擎和防火墙组件：**

    ```bash
    curl -s https://install.crowdsec.net | sudo sh
    sudo apt install crowdsec crowdsec-firewall-bouncer-iptables
    ```

2. **对Docker端口应用阻止规则。** 在 `/etc/crowdsec/bouncers/crowdsec-firewall-bouncer.yaml` 中，将 `DOCKER-USER` 添加到 `iptables_chains`，然后运行 `sudo systemctl restart crowdsec-firewall-bouncer`。如果不执行此操作，阻止规则仅覆盖SSH，而不覆盖端口8000和5000。
3. **允许受信任的地址。** 创建一个允许列表，添加您的管理员IP、您的ML节点，以及对于选项B，添加隧道网络。允许列表涵盖此服务器上的检测和共享阻止列表：

    ```bash
    sudo cscli allowlists create gonka -d "trusted addresses"
    sudo cscli allowlists add gonka <your admin IP> <your ML node IP> 10.9.0.0/24
    ```

    共享阻止列表由其他CrowdSec用户报告构建，可能包含其他Gonka主机的地址。被阻止的验证器无法从您的节点获取PoC证明。也将此类地址添加到允许列表中：`sudo cscli allowlists add gonka <host address>`。

4. **检查它。** `sudo cscli metrics` 显示正在读取的日志，`sudo cscli decisions list -a` 显示所有被阻止的地址（包括来自共享阻止列表的地址），`sudo cscli decisions delete --ip <address>` 移除一个阻止。

**运行位置**

- **基线或选项A：** 在网络节点上。
- **选项B：** 在VPS上，客户端地址可见。在第2步中使用 `FORWARD` 替代 `DOCKER-USER`。

如果另一台主机报告无法访问您的节点，请在 `sudo cscli decisions list -a` 中查找其地址。将其添加到允许列表，然后使用 `sudo cscli decisions delete --ip <address>` 移除现有阻止。

## 在节点前放置保护

基线覆盖常见情况。对于大规模网络级洪水攻击，请添加以下选项之一。

| 选项 | 适用情况 | 工作量 | 成本 |
| --- | --- | --- | --- |
| A. 将网络节点迁移到受保护的提供商 | 网络节点与GPU机器分开运行 | 低 | 新提供商的一台服务器 |
| B. 前置受保护VPS，通过隧道连接到节点 | 节点无法迁移，或所有内容运行在一台机器上 | 中 | 一台小型VPS |

### 每个选项的规则

1. **更新链上地址。** 更改 `config.env` 后，从您的账户（冷钱包）密钥发送此交易。它仅更改地址：

    ```bash
    inferenced tx inference submit-new-participant http://NEW_ADDRESS:8000 \
      --from <account key> --keyring-backend file \
      --chain-id gonka-mainnet --node <rpc url>
    ```

2. **按此顺序切换：** 在 `config.env` 中设置 `PUBLIC_URL` 和 `P2P_EXTERNAL_ADDRESS`，重新创建 `api` 和 `node` 容器，然后发送交易。请在PoC结束后立即执行，不要在PoC开始前执行。
3. **保持旧地址有效**，直到新地址完成一个完整的PoC周期。回滚操作是使用旧地址发送相同的交易。
4. **将保护放置在靠近节点的位置。** 增加的延迟会降低您的节点赢得推理请求的频率，并可能延迟会话最终确认。请使用相同的城市或区域。

### 选项A：将网络节点迁移到具有DDoS保护的提供商

更简单的选项。如果您的网络节点（链节点、API、代理）与您的GPU ML节点运行在不同机器上，则适用。

1. 选择一个其保护始终开启且覆盖所有TCP端口（而不仅仅是Web端口）的提供商。
2. 将网络节点迁移到该提供商，并如上所述切换地址。
3. 保持与您的ML节点的连接私有：在您自己的机器之间使用私有网络或WireGuard隧道。

### 选项B：前置受保护VPS，通过隧道连接到节点

一台具有DDoS保护的小型VPS接收8000和5000端口的流量，并通过WireGuard隧道将其转发到您的节点。通过隧道到达的连接将通过隧道响应。节点上的其他所有内容（包括SSH）保持不变。此方案适用于具有独立公网IP的节点和位于NAT后的节点。

在两台机器上安装WireGuard（`apt install wireguard-tools`），并在每台机器上创建密钥对。以下，`F_IP` 是VPS的公网IP，`eth0` 是其公网接口。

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

**4. 检查隧道实际承载的数据包大小。** 在 VPS 上运行：

```bash
for s in 1252 1212 1172; do ping -M do -c 2 -W 1 -s $s 10.9.0.2 >/dev/null 2>&1 && echo "$((s+28)) ok" || echo "$((s+28)) FAIL"; done
```

`1280 ok` 必须出现。如果失败，请在两个配置中将 `MTU` 降低至能通过的最大值，然后重启隧道。不要跳过此步骤：当数据包大小过大时（例如 WireGuard 默认 MTU 为 1420），PoC 和小请求仍能通过，但推理请求会挂起约 60 秒后失败。

**5. 在切换前测试新地址。** 此时旧地址仍可使用。从其他任何机器上：

```bash
head -c 6000 /dev/zero | tr '\0' 'a' > /tmp/big.txt
curl -s -m 20 -o /dev/null -w "small: %{http_code} in %{time_total}s\n" http://F_IP:8000/v1/versions
curl -s -m 20 -o /dev/null -w "large: %{http_code} in %{time_total}s\n" -X POST http://F_IP:8000/v1/chat/completions -H 'Content-Type: application/json' --data-binary @/tmp/big.txt
```

两者都必须在几秒内响应。大请求返回错误状态是正常的。超时或 `000` 表示数据包大小仍不正确。

**6. 按上述规则切换地址**，使用 `http://F_IP:8000` 和 `tcp://F_IP:5000`。

**7. 在新地址完成一次完整 PoC 后，** 关闭节点旧公网地址上的 8000 和 5000 端口。

回滚方法：使用旧地址发送交易，恢复 `config.env`，重新创建 `api` 和 `node`，并运行 `wg-quick down wg0`。

**运行注意事项**

- 您的节点的出站连接仍使用其自身地址，因此请保留该处的基线防火墙。
- 所有入站流量均通过 VPS。请监控 VPS 并准备备用方案。
- 节点的代理通过 VPS 获取真实客户端地址，因此其自身的每客户端限制仍有效。
- VPS 上的连接限制（每地址每秒 50 个新连接）为起始值。如果多个合法客户端共享同一公网地址，请提高此值。

## 检查是否正常工作

- 链上显示您的新地址：`curl -s http://<node>:8000/chain-api/productscience/inference/inference/participant/<your address>`。下一个纪元将跟随纪元参与者列表。
- 对新地址的小请求和大请求均在几秒内响应（选项 B 的第 5 步）。
- Gonka 代理日志显示许多不同的客户端 IP，而非单一 IP。
- 链节点未同步，您的 ML 节点仍可访问端口 9100。
- 一次完整 PoC 以正常权重通过。
- 发往您的 Devshard 请求已完成。若请求挂起约 60 秒后断开，表明数据包大小有问题。

## 在攻击期间

1. 记录 UTC 时间的开始和结束时间、目标地址和端口。
2. 如果洪水来自少数几个地址，请在连接跟踪前屏蔽它们：`iptables -t raw -I PREROUTING -s <source address or subnet> -j DROP`。请您的服务商在上游阻止相同来源。
3. 向您的服务商提交工单：要求他们过滤攻击，并确认时间窗口和端口。
4. 向 Millcreek R&D 团队（Gonka 的贡献团队之一）的支持代理报告攻击：在 Telegram 上联系 @TechSupportEngineerOps。发送开始和结束时间、端口、您的节点地址、源地址，以及是否与 PoC 重叠。该代理收集各主机的报告，可分享其他主机的状况及通用建议。
