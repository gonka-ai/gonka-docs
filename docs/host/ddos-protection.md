# Gonka host protection guide (DDoS)

This guide helps hosts protect their nodes against DDoS attacks. It covers the protection layers, the recommended baseline, an optional behaviour-based blocker, three ways to put protection in front of the node, how to check that it works, and what to do during an attack.

## Protection layers

Protection works in layers. Each layer handles what the one before it lets through.

| Layer | What it does | Where to set it up |
| --- | --- | --- |
| 1. Upstream DDoS protection | Absorbs large floods before they reach your server | [Put protection in front of the node](#put-protection-in-front-of-the-node) |
| 2. Firewall | Keeps only the required ports open and limits new connections per address | [Baseline protection](#baseline-protection), steps 1 and 2 |
| 3. CrowdSec | Blocks addresses by their behaviour and by a shared blocklist | [Optional: CrowdSec](#optional-crowdsec) |
| 4. Gonka proxy | Applies per-client limits to API requests | Included in the node software; give it more workers in [Baseline protection](#baseline-protection), step 3 |
| 5. Node software | Handles requests inside the node | Maintained by the Gonka team; keep your node on the current release |

## Baseline protection

Recommended for every host. Setup takes about 15 minutes and does not change how the network reaches your node.

1. **Firewall.** In your provider's firewall, open ports 5000 and 8000 to everyone, 9100 only to your own ML nodes, and 22 only to your own IPs. Close the rest. Use the provider's firewall: host firewalls such as UFW do not apply to ports published by Docker. If you changed the default ports, use your own.
2. **Limit new connections per address.** Run once on the node, from the `deploy/join` directory. The rule drops new connections from any single address above 50 per second, so a flood from one source does not reach the node.

    If your node is behind your own reverse proxy or a CDN, do not add this rule on the node: all clients would arrive from the proxy's addresses and share one limit. Limit connections on the proxy instead.

    ```bash
    source config.env
    sudo iptables -t mangle -A PREROUTING -p tcp --syn -m addrtype --dst-type LOCAL -m multiport --dports "${API_PORT:-8000},${API_SSL_PORT:-8443}" -m hashlimit --hashlimit-above 50/sec --hashlimit-burst 100 --hashlimit-mode srcip --hashlimit-name gonka-syn -j DROP
    ```

    The ports are taken from your `config.env` (HTTP and HTTPS API). Save the rule so it survives a reboot, for example with iptables-persistent.

    Check which ports the rule covers:

    ```bash
    sudo iptables -t mangle -S PREROUTING | grep gonka-syn
    ```

3. **Give the public proxy more workers.** By default, the public nginx proxy on a host runs with a single worker process, so all incoming traffic is handled on one CPU core. Under a flood this becomes the bottleneck. In a stress test, 8 workers handled about 3x more requests and removed the multi-second stalls.

    In `deploy/join/docker-compose.yml`, add one line to the `x-proxy-policy` block:

    ```yaml
      command: ["nginx", "-g", "daemon off; worker_processes 8;"]
    ```

    Apply from the `deploy/join` directory, one container at a time, so the public endpoint stays up:

    ```bash
    source config.env
    docker compose -f docker-compose.yml up -d --no-deps --wait proxy-policy2
    docker compose -f docker-compose.yml up -d --no-deps --wait proxy-policy
    ```

    If you start your node with extra `-f` files, add the same files here. `--wait` returns once the container is healthy. Run the second command only after the first one succeeds. Each step can take a few minutes: nginx finishes open connections before it stops.

    Check that the result is 8:

    ```bash
    docker compose top proxy-policy | grep -c "nginx: worker process"
    ```

    Remove this line when you upgrade to a release that sets `worker_processes` in the proxy image itself. With both in place nginx will not start.

4. **SSH.** Allow keys only: set `PasswordAuthentication no` in `/etc/ssh/sshd_config`. Keep your current session open until a new login works.
5. **Ask your provider** what DDoS protection is included in your plan and at what traffic level they blackhole your IP.

## Optional: CrowdSec

CrowdSec reads logs on the server, detects hostile behaviour such as SSH brute force, and blocks the source addresses in the firewall. It also applies a shared blocklist of addresses reported by other CrowdSec users. It adds to the baseline and does not replace it.

1. **Install the engine and the firewall component:**

    ```bash
    curl -s https://install.crowdsec.net | sudo sh
    sudo apt install crowdsec crowdsec-firewall-bouncer-iptables
    ```

2. **Apply blocks to Docker ports.** In `/etc/crowdsec/bouncers/crowdsec-firewall-bouncer.yaml`, add `DOCKER-USER` to `iptables_chains`, then run `sudo systemctl restart crowdsec-firewall-bouncer`. Without this, blocks cover SSH but not ports 8000 and 5000.
3. **Allow trusted addresses.** Create an allowlist and add your admin IPs, your ML nodes and, for Option B, the tunnel network. An allowlist covers both detections on this server and the shared blocklist:

    ```bash
    sudo cscli allowlists create gonka -d "trusted addresses"
    sudo cscli allowlists add gonka <your admin IP> <your ML node IP> 10.9.0.0/24
    ```

    The shared blocklist is built from reports by other CrowdSec users and can contain addresses of other Gonka hosts. A blocked validator cannot fetch PoC proofs from your node. Add such an address to the allowlist as well: `sudo cscli allowlists add gonka <host address>`.

4. **Check it.** `sudo cscli metrics` shows the logs being read, `sudo cscli decisions list -a` shows all blocked addresses, including those from the shared blocklist, and `sudo cscli decisions delete --ip <address>` removes a block.

**Where to run it**

- **Baseline or Option A:** on the network node.
- **Option B:** on the VPS, where client addresses are visible. Use `FORWARD` in place of `DOCKER-USER` in step 2.
- **Option C:** the node sees Cloudflare addresses on ports 8000 and 5000, so use CrowdSec for SSH only.

If another host reports that it cannot reach your node, look for its address in `sudo cscli decisions list -a`. Add it to the allowlist, then remove the existing block with `sudo cscli decisions delete --ip <address>`.

## Put protection in front of the node

The baseline covers the common cases. For large network-level floods, add one of these options. Options A and B are the main routes; Option C applies mainly to hosts that already use Cloudflare Enterprise.

| Option | Fits when | Effort | Cost |
| --- | --- | --- | --- |
| A. Move the network node to a protected provider | The network node runs apart from the GPU machines | Low | A server at the new provider |
| B. Protected VPS in front, tunnel to the node | The node cannot move, or everything runs on one machine | Medium | A small VPS |
| C. Cloudflare Spectrum | You already have a Cloudflare Enterprise contract | Low | High, by quote |

### Rules for every option

1. **Update your address on chain.** After you change `config.env`, send this transaction from your account (cold) key. It changes only the address:

    ```bash
    inferenced tx inference submit-new-participant http://NEW_ADDRESS:8000 \
      --from <account key> --keyring-backend file \
      --chain-id gonka-mainnet --node <rpc url>
    ```

2. **Switch in this order:** set `PUBLIC_URL` and `P2P_EXTERNAL_ADDRESS` in `config.env`, recreate the `api` and `node` containers, then send the transaction. Do it right after a PoC ends, not before one.
3. **Keep the old address working** until one full PoC has passed on the new one. Rollback is the same transaction with the old address.
4. **Put the protection close to the node.** Added latency reduces how often your node wins inference requests and can delay session finalization. Use the same city or region.

### Option A: move the network node to a provider with DDoS protection

The simpler option. It fits if your network node (chain node, API, proxy) runs on a different machine from your GPU ML nodes.

1. Pick a provider whose protection is always on and covers every TCP port, not only web ports.
2. Move the network node there and switch the address as described above.
3. Keep the link to your ML nodes private: a private network or a WireGuard tunnel between your own machines.

### Option B: a protected VPS in front, with a tunnel to the node

A small VPS with DDoS protection receives traffic on ports 8000 and 5000 and passes it to your node through a WireGuard tunnel. Connections that arrive through the tunnel are answered through the tunnel. Everything else on the node, including SSH, stays as it was. This works for a node with its own public IP and for a node behind NAT.

Install WireGuard on both machines (`apt install wireguard-tools`) and create a key pair on each. Below, `F_IP` is the VPS's public IP and `eth0` is its public interface.

**1. On the VPS, create `/etc/wireguard/wg0.conf`:**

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

The `hashlimit` rule drops new connections from any single address above 50 per second, so a flood from one source is not passed on to your node. Clients that share one public IP count as one address.

**2. On the node, create `/etc/wireguard/wg0.conf`:**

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

`Table = off` keeps the node's own routes unchanged, so SSH is not affected.

**3. Start the tunnel on both machines:**

```bash
systemctl enable --now wg-quick@wg0
ping -c 3 10.9.0.1        # from the node
```

**4. Check the packet size the tunnel really carries.** Run from the VPS:

```bash
for s in 1252 1212 1172; do ping -M do -c 2 -W 1 -s $s 10.9.0.2 >/dev/null 2>&1 && echo "$((s+28)) ok" || echo "$((s+28)) FAIL"; done
```

`1280 ok` must appear. If it fails, lower `MTU` in both configs to the largest size that passes and restart the tunnel. Do not skip this step: when the packet size is too large, as it can be with WireGuard's default MTU of 1420, PoC and small requests still pass, but inference requests hang for about 60 seconds and fail.

**5. Test the new address before you switch.** The old address still works at this point. From any other machine:

```bash
head -c 6000 /dev/zero | tr '\0' 'a' > /tmp/big.txt
curl -s -m 20 -o /dev/null -w "small: %{http_code} in %{time_total}s\n" http://F_IP:8000/v1/versions
curl -s -m 20 -o /dev/null -w "large: %{http_code} in %{time_total}s\n" -X POST http://F_IP:8000/v1/chat/completions -H 'Content-Type: application/json' --data-binary @/tmp/big.txt
```

Both must answer within a few seconds. The large request returns an error status, which is fine. A timeout or `000` means the packet size is still wrong.

**6. Switch the address** as described in the rules above, using `http://F_IP:8000` and `tcp://F_IP:5000`.

**7. After one full PoC on the new address,** close ports 8000 and 5000 on the node's old public address.

To roll back: send the transaction with the old address, restore `config.env`, recreate `api` and `node`, and run `wg-quick down wg0`.

**Operating notes**

- Outgoing connections from your node still use its own address, so keep the baseline firewall in place there.
- All incoming traffic passes through the VPS. Monitor it and keep a spare ready.
- The node's proxy sees real client addresses through the VPS, so its own per-client limits keep working.
- The connection limit on the VPS, 50 new connections per second per address, is a starting value. Raise it if several of your legitimate clients share one public address.

### Option C: Cloudflare with a paid Spectrum subscription

Cloudflare's standard proxy (Free, Pro and Business plans) supports a fixed list of web ports, which does not include 8000, and does not carry P2P traffic on port 5000. Cloudflare Spectrum covers both: it forwards any TCP port to your node without reading the content.

- **Plan.** Custom TCP ports need an Enterprise plan with Spectrum as a paid add-on; see [Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/). The price is by quote from Cloudflare sales. It is typically the most expensive of the three options.
- **Setup.** Create one Spectrum application for TCP 8000 and one for TCP 5000, both pointing at your node. Set `PUBLIC_URL` and `P2P_EXTERNAL_ADDRESS` to the Spectrum hostname. Move the node to a new IP and allow ports 8000 and 5000 on it only from [Cloudflare's IP ranges](https://www.cloudflare.com/ips/).
- **Limits.** Spectrum covers incoming traffic only: your node's outgoing connections still show its real IP to other nodes. The node's proxy sees Cloudflare addresses rather than client addresses, so its per-client rate limits apply to Cloudflare addresses, not to individual clients.

## Check that it works

- The chain shows your new address: `curl -s http://<node>:8000/chain-api/productscience/inference/inference/participant/<your address>`. The epoch participant list follows at the next epoch.
- Small and large requests to the new address answer within a few seconds (step 5 of Option B).
- The Gonka proxy logs show many different client IPs, not one.
- The chain node is not catching up, and your ML nodes still reach port 9100.
- One full PoC passes with normal weight.
- Devshard requests routed to you finish. A request that hangs for about 60 seconds and then drops points to packet size.

## During an attack

1. Write down the start and end time in UTC, the target address and the port.
2. If the flood comes from a few addresses, drop them before connection tracking: `iptables -t raw -I PREROUTING -s <source address or subnet> -j DROP`. Ask your provider to block the same sources upstream.
3. Open a ticket with your provider: ask them to filter the attack and to confirm the time window and ports.
4. Report the attack to the support agent run by Millcreek R&D, one of the teams contributing to Gonka: @TechSupportEngineerOps in Telegram. Send the start and end time, the port, your node address, the source addresses, and whether it overlapped with PoC. The agent collects reports from hosts and can share what other hosts are seeing and general recommendations.
