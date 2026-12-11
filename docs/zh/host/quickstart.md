# 设置一个Gonka主机

**主机**（**硬件提供商**或**节点**）向网络提供计算资源，并根据其提供的资源数量和质量获得奖励。

要加入网络，您需要部署两个服务：

- **网络节点** – 由两个节点组成的服务：一个**链节点**和一个**API节点**。此服务处理所有通信。**链节点**连接到区块链，而**API节点**管理用户请求。
- **推理（ML）节点** – 一个在GPU上执行大语言模型（LLM）推理的服务。您至少需要一个**ML节点**才能加入网络。

本指南描述了在同一台机器上部署这两个服务的场景，每个主机拥有一个ML节点。服务以Docker容器形式部署。

??? note "实时演示 — 如何启动节点（主机快速入门）"
    通过快速入门启动节点的演示会话视频记录如下。录制中的某些步骤可能与下方说明不同，因为快速入门会根据社区反馈持续更新。请始终遵循书面快速入门——它反映了当前和正确的流程。

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%;">
      <iframe
        src="https://www.youtube.com/embed/DWOeHQoU_LY"
        title="Gonka: Live Demo — How to Launch a Node (Quickstart for Hosts)"
        frameborder="0"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
        allowfullscreen
        style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
      </iframe>
    </div>

## 先决条件
本节提供有关配置硬件基础设施以参与Gonka网络启动的指导。目标是通过使您的部署符合网络预期来最大化协议奖励。

### 支持的模型
该协议支持**治理批准**的模型用于推理和计算证明（PoC v2）。在Gonka主网上，每个批准的模型都有其独立的PoC组和奖励追踪（自v0.2.12升级以来为多模型PoC）。

| 模型ID | 角色 |
|----------|------|
| `MiniMaxAI/MiniMax-M2.7` | **MiniMax M2.7** — 基础模型（自提案78 / 轮次308起） |
| `deepseek-ai/DeepSeek-V4-Flash-0731` | **DeepSeek V4 Flash** — PoC模型（自提案94 / 轮次360起）。系数位于`poc_params`。 |
| `zai-org/GLM-5.3-Flash` | **GLM-5.3-Flash** — 自轮次395起为活跃PoC模型（[提案101](../network-updates.md#proposal-101)）。`penalty_start_epoch` 394。系数为动态值，其允许范围在`poc_params`中。 |

!!! tip "权威模型列表（治理API）"
    经批准的模型可能在版本或轮次之间发生变化。**在您编辑`node-config.json`之前**，调用治理API，并将返回的每个对象的`"id"`作为`"models"`下的键：
    ```bash
    curl -sS http://node2.gonka.ai:8000/v1/governance/models
    ```
    要仅列出模型ID，请将响应管道化：`jq -r '.models[].id'`。如果`node2.gonka.ai`无法访问，请使用其他参与者的公共API基础URL（协议、主机和端口）。响应还包括网络参数，例如`model_args`；后面的`node-config.json`示例展示了常见硬件的典型`args`——请根据您的GPU和基准测试进行调整。

您通常在`node-config.json`中为每个ML节点运行**一个模型**。

治理列表（`GET /v1/governance/models`，`poc_params.models`）是每个模型的批准目录。模型的系数只有在该组符合条件时才会产生共识权重：满足`v_min`和`w_threshold`的投票权。仅对符合条件的组适用错过/拒绝惩罚。一个被列入名单但无投票权的模型是下一个PoC的启动候选者——仅切换`node-config`不会恢复共识权重。请检查`poc_params`和该轮次的`confirmation_weight_scales`。从**v0.2.16**起，`weight_scale_factor`在`poc_params.models`上为空。已包含在奖励权重中的系数是该轮次`confirmation_weight_scales`上的`effective_coefficient`。参见[多模型PoC](./multi_model_poc.md)。

实时服务是单独的检查：`/v1/epochs/current/participants`。`moonshotai/Kimi-K2.6`和`zai-org/GLM-5.2-FP8`已被[提案101](../network-updates.md#proposal-101)从`poc_params`中移除，且不是PoC模型。GLM-5.3-Flash自轮次395（`penalty_start_epoch` 394）起为活跃PoC组；请参见[GLM-5.3-Flash启动](./glm-bootstrap.md)。

!!! note "如果您不运行所有已批准的模型"
    多模型PoC按**每个模型**跟踪参与情况。对于您未运行的**符合条件**的模型，请使用链上**委托**或**拒绝**。仅对符合条件的组适用常规的错过/拒绝惩罚。一个被列入名单但无投票权的模型是启动候选者；`refuse`不是必需的，也不是启动参与模式。委托/拒绝**不是**上线节点所必需的——您使用与[向ML操作密钥授予权限](#33-local-machine-grant-permissions-to-ml-operational-key)中相同的**账户（冷）密钥**，**在注册和验证之后**。复制粘贴命令在末尾：[可选：PoC委托和拒绝](#optional-poc-delegation-and-refusal)。有关策略和惩罚，请阅读[多模型PoC — 主机操作指南](./multi_model_poc.md)。对于GLM-5.3-Flash（自轮次394起的惩罚），请参见[GLM-5.3-Flash启动](./glm-bootstrap.md)。

!!! note "治理与模型分类"
    - 如果经治理批准，模型可被归类为某一类别。
    - 关于添加或更改支持模型的决策由治理作出。
    - 有关治理流程及如何提议新模型的详细信息，请参阅[交易与治理指南](https://gonka.ai/governance/transactions-and-governance/)。

### 建议的硬件配置
要运行有效的节点，您需要配备[支持的GPU](/host/hardware-specifications/)的机器。以下是参考布局：

| **模型名称** | **ML节点（最少）** | **示例硬件** | **每个ML节点的最小VRAM** |
|------------------------------------------|-------------------|-------------------------------------------------|----------------|
| `MiniMaxAI/MiniMax-M2.7` | ≥ 2 | 每个ML节点：4× A100 / 4× H100 / 2× H200 / 2× B200 | ~320 GB |
| `deepseek-ai/DeepSeek-V4-Flash-0731` | ≥ 2 | 每个ML节点：4× H100 / 2× H200 / 2× B200 / 1× B300 | ~280 GB |
| `zai-org/GLM-5.3-Flash` | ≥ 2 | 8× H100 / 4× H200 / 4× B200 / 2× B300 每个 MLNode | ~560 GB |

这是一个参考架构。您可以调整节点数量或硬件分配，但我们建议遵循核心原则：每个节点应支持所有模型层级的多个 ML 节点。

从 **v0.2.16** 开始，从 `effective_coefficient` 读取纪元的奖励系数，而不是从 `poc_params.models[].weight_scale_factor`（该字段为空）。相同值位于 `GET /chain-api/productscience/inference/inference/dynamic_coefficients/{epoch_index}`。`epoch_index = 0` 是当前纪元。将每个 `Decimal` 解码为 `value × 10^exponent`。下一个 PoC 的边界为 `poc_params.models[].dynamic_coefficient`。在 v0.2.16 之前形成的纪元仍使用 `weight_scale_factor`。只有当模型组符合条件（具有投票权）时，系数才会产生共识权重。参见 [DeepSeek V4 Flash Bootstrap](./deepseek-bootstrap.md)、[GLM-5.3-Flash Bootstrap](./glm-bootstrap.md) 和 [系数表](https://docs.google.com/spreadsheets/d/1Tw4V7xEXR2p5MbCHqzqjS9vHXQ0eI1IHVXC6guEHnio/edit?gid=0#gid=0)。vLLM 参数示例见下面的 `node-config.json` 示例。

有关最优部署配置的更多详细信息，请参见 [此处](https://gonka.ai/host/benchmark-to-choose-optimal-deployment-config-for-llms/)。

托管网络节点的服务器应具备：

- 16 核 CPU (amd64)
- 至少 64 GB 内存（建议 128 GB）
- 1TB NVMe SSD
- 最低 100Mbps 网络连接（建议 1Gbps）

最终需求将取决于连接的 ML 节点数量及其总吞吐量。

!!! tip "不要将所有硬件都置于一个账户密钥下"
    奖励和惩罚按参与者（账户密钥）计算。如果参与者变为 INACTIVE，则无论其硬件实际故障多少，该纪元均无奖励，且其抵押品将因停机被削减。如果您运行大规模集群，请将 ML 节点分散到多个参与者中，每个参与者拥有独立服务器上的独立网络节点，这样一次故障仅影响该参与者的份额。

    用于部署 ML 节点的每台服务器应具备：

- 至少为 GPU 显存 1.5 倍的内存
- 16 核 CPU（网络节点和 ML 节点可部署在同一台服务器上）。
- 已安装并配置 NVIDIA Container Toolkit，CUDA Toolkit 版本在 12.6 至 12.9 之间。您可以通过 `nvidia-smi` 检查版本。

### 网络访问、代理和端口（重要）

Gonka 网络采用基于代理的架构，以保护节点免受滥用和 DDoS 攻击。所有公共 HTTP/HTTPS 流量必须通过代理容器。直接暴露网络节点或 ML 节点服务是不安全的。

有关防火墙规则和在节点前部署 DDoS 保护的方法，请参见 [主机保护指南（DDoS）](ddos-protection.md)。

!!! note "公开暴露的端口"

    以下端口可暴露于公共互联网：

    - 5000 - Tendermint P2P 通信
    - 8000 / 8443 - 仅通过代理的应用服务

!!! warning "警告：内部端口"

    以下端口为仅内部使用，严禁公开访问：

    - 26657 - Tendermint RPC
    - 9100, 9200 — 网络节点内部 API
    - 5050 — ML 节点 / vLLM 推理 API
    - 8080 — ML 节点 API

如果这些端口中的任何一个暴露于公共互联网，您的节点将面临风险。第三方可自由发送请求，过载您的 ML 节点，干扰挖矿，或导致您的节点退出纪元。

**要求：**

    - 仅允许从本地主机、私有网络或白名单访问这些端口
    - 切勿公开暴露
    - Docker 默认设置不安全

!!! note "从升级 0.2.8 开始"

    为默认增强安全性和性能，除非明确覆盖，否则将自动应用以下路由控制和链服务限制。
    ```bash title="API Manual Routes Control"
          # Defines which routes bypass rate limits (Exempt) vs those completely disabled (Blocked)
          - GONKA_API_EXEMPT_ROUTES=chat inference
          - GONKA_API_BLOCKED_ROUTES=poc-batches training
    ```
    
    ```bash title="Chain Routes Disabling"
          # Disables public access to Chain services by default
          - DISABLE_CHAIN_API=${DISABLE_CHAIN_API:-true}
          - DISABLE_CHAIN_RPC=${DISABLE_CHAIN_RPC:-true}
          - DISABLE_CHAIN_GRPC=${DISABLE_CHAIN_GRPC:-true}
    ```

以下情况描述了网络节点和ML节点服务的内部端口隔离。这些规则在代理配置为唯一公共入口点后生效。它们不能替代代理，必须与代理一起使用。

=== "情况1：ML节点和网络节点在同一台机器上"
    将端口仅绑定到本地主机。

**网络节点 (`docker-compose.yml`)**

如果您的ML节点容器和网络节点容器位于同一台机器上，您可以直接编辑 `gonka/deploy/join/docker-compose.yml`：
    ```
    api:
        ports:
            - "127.0.0.1:9100:9100"
            - "127.0.0.1:9200:9200"
    ```

    **ML节点 (`docker-compose.mlnode.yml`)**
    ```
    ports:
        - "127.0.0.1:${PORT:-8080}:8080"
        - "127.0.0.1:${INFERENCE_PORT:-5050}:5000"
    ```

    请勿使用：

    - "9100:9100"
    - "9200:9200"
    - "5050:5000"
    - "8080:8080"

=== "情况2：ML节点和网络节点在不同机器上"
    在此设置中，网络节点与ML节点之间的所有通信必须通过私有网络进行。绝对不得将公共IP或公共DNS名称用于：

    - ML节点API
    - `DAPI_API__POC_CALLBACK_URL`

如果ML节点和网络节点容器位于不同机器上，情况1中描述的修复方法将无效，保护这些端口的具体方式取决于您的设置。您应通过使用相同的Docker网络，或在机器之间设置私有网络、在该网络中暴露端口并关闭公共端口，来建立ML节点与网络容器之间的连接。在此情况下，您还应正确设置配置中的 `DAPI_API__POC_CALLBACK_URL` 变量。此URL必须指向私有/内部地址，而非公共地址。

## 设置您的节点

快速入门指南旨在将网络节点和推理节点部署在同一台机器上（单服务器设置）。

??? note "多节点部署"
    如果您要部署多个GPU节点，请参阅详细的[多节点部署指南](https://gonka.ai/host/multiple-nodes/)以进行正确设置和配置。无论您是将推理节点部署在单台机器上还是跨多台服务器（包括跨地理区域），所有推理节点都必须连接到同一个网络节点。

### 密钥管理概述
在配置您的网络节点之前，您需要设置加密密钥以确保安全操作。  
**建议在启动生产节点前阅读[密钥管理指南](/host/key-management/)。**

我们使用三密钥系统：

- **账户密钥**（冷钱包）- 在您的本地安全机器上创建，用于高风险操作
- **共识密钥**（TMKMS - 温存储）- 由安全的TMKMS服务管理，用于区块验证和网络共识参与
- **ML操作密钥**（温钱包）- 在服务器上创建，用于自动化AI工作负载交易

### [本地机器] 安装CLI工具
`inferenced` CLI 是本地账户管理和网络操作所必需的。它是一个命令行界面工具，允许您从本地机器创建和管理Gonka账户、注册主机并执行各种网络操作。

**选择正确的二进制文件**

GitHub发布版本可能包含多个 `inferenced` 工件。

对于本地CLI使用，请始终下载**特定操作系统的打包CLI构建**，例如：

- `inferenced-darwin-amd64.zip`
- `inferenced-darwin-arm64.zip`
- `inferenced-linux-amd64.zip`
- `inferenced-linux-arm64.zip`

请勿使用专为升级路径或容器/运行时环境设计的通用 `inferenced` 二进制文件。这些工件可能无法在您的本地机器上作为独立CLI正常工作。

**版本要求**

请确保您使用的是 `inferenced` CLI 构建 [版本 0.2.9](https://github.com/gonka-ai/gonka/releases/tag/release/v0.2.9) 或[更新版本](https://github.com/gonka-ai/gonka/releases)。旧版CLI不支持权限授予，可能导致意外行为。

如果您计划提交治理提案，特别是使用新消息类型的提案，请使用最新发布的特定操作系统CLI构建。

**验证安装**

```bash
chmod +x inferenced
./inferenced --help
```

!!! note "macOS 用户"
    在macOS上，如果被提示，您可能需要在 `System Settings` → `Privacy & Security` 中允许执行。向下滚动到有关 `inferenced` 的警告并点击 `Allow Anyway`。

    如果二进制文件在Linux上启动失败并出现类似 `Error relocating ./inferenced: qsort_r: symbol not found` 的错误，您很可能下载了非CLI或仅用于升级的工件，而非特定操作系统的打包CLI构建。请重新下载适用于您操作系统和架构的正确归档文件。

### [本地机器] 创建账户密钥
**重要：请在安全的本地机器上执行此步骤（不要在您的服务器上执行）**

??? note "关于账户密钥（冷密钥）"
    账户密钥是您的主要高权限密钥。它在本地创建，永远不会存储在您的服务器上。

    - 授予所有其他密钥权限的主密钥
    - 必须离线存储在安全的隔离机器上
    - 仅用于授予权限和验证者注册
    - 由助记词保护——如果丢失，所有访问权限将永久丢失

使用 `file` 密钥环后端创建您的账户密钥（在支持的系统上，您也可以使用 `os` 以获得更高安全性）：

```bash
./inferenced keys add gonka-account-key --keyring-backend file
```

CLI 将要求您输入密码，并显示已创建的密钥对信息。
```
❯ ./inferenced keys add gonka-account-key --keyring-backend file
Enter keyring passphrase (attempt 1/3):
Re-enter keyring passphrase:

- address: gonka1rk52j24xj9ej87jas4zqpvjuhrgpnd7h3feqmm
  name: gonka-account-key
  pubkey: '{"@type":"/cosmos.crypto.secp256k1.PubKey","key":"Au+a3CpMj6nqFV6d0tUlVajCTkOP3cxKnps+1/lMv5zY"}'
  type: local


**Important** write this mnemonic phrase in a safe place.
It is the only way to recover your account if you ever forget your password.

pyramid sweet dumb critic lamp various remove token talent drink announce tiny lab follow blind awful expire wasp flavor very pair tell next cable
```

**至关重要**：请将此助记词写下来，并安全地离线存储。此助记词是**唯一**恢复您的账户密钥的方法。

!!! info "硬件钱包支持"
    **当前状态**：在网络启动时，硬件钱包尚不支持。

    **目前**：请将您的账户密钥存储在一台安全的专用机器上，该机器应尽量减少互联网暴露并启用强加密。

    **重要**：无论未来是否采用硬件钱包，都必须始终将助记词作为备份。

### [服务器] 下载部署文件
克隆包含基础部署脚本的仓库：

```bash
git clone https://github.com/gonka-ai/gonka.git -b deploy/mlnode-4.0.0-sigma3 && \
cd gonka/deploy/join
```

!!! note "MLNode 镜像和节点配置"
    [`deploy/mlnode-4.0.0-sigma3`](https://github.com/gonka-ai/gonka/tree/deploy/mlnode-4.0.0-sigma3/deploy/join) 分支固定了 MLNode `ghcr.io/gonka-ai/mlnode:4.0.0-sigma3` 在 `docker-compose.mlnode.yml` 中，并为所有三个 PoC 模型提供 `node-config-*.json` 文件：MiniMax M2.7、DeepSeek V4 Flash 和 GLM-5.3-Flash。如果主机上的 NVIDIA 驱动程序版本低于 580（CUDA 12.x），请使用同一 compose 文件中注明的 `4.0.0-sigma3-cu12` 标签。

    `POC_BATCH_SIZE_DEFAULT` 默认为 32。对于 GLM-5.3-Flash，在 8×H100 和 H200 上将其设置为 16；对于 DeepSeek V4 Flash，在 4×H100 上将其设置为 16。预设特定的镜像、批大小和环境变量列在该分支的 [`docs/mlnode-configs.md`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/docs/mlnode-configs.md) 中。

    并复制 `config` 文件模板：
```
cp config.env.template config.env
```

克隆仓库后，您将找到以下关键配置文件：

| 文件 | 描述 |
|-------------------------------|----------------------------------------------------------------------------------|
| `config.env` | 包含网络节点的环境变量 |
| `docker-compose.yml` | 用于启动网络节点的 Docker Compose 文件 |
| `docker-compose.mlnode.yml` | 用于启动 ML 节点的 Docker Compose 文件 |
| `node-config.json` | 网络节点使用的配置文件，描述了此网络节点管理的推理节点 |

### [服务器] 设置环境变量

<!-- CONDITION START: data-show-when='["non-finished"]' -->
!!! note "配置必需"
    请完成问卷以生成您的 `config.env` 配置。环境变量取决于您的选择（HTTP/HTTPS、SSL 证书方法等）。
    <!-- CONDITION END -->

    <!-- CONDITION START: data-show-when='["domainNo"]' -->
!!! warning "无域名时无法使用 HTTPS"
    SSL/TLS 证书只能为域名（例如 `example.com`）签发，不能为直接 IP 地址签发。由于您表示未配置域名，您的节点将仅设置为 **HTTP**（端口 8000）。

    如果您需要 HTTPS 安全性，您需要：

    1. 获取一个域名，并配置 DNS 指向您的服务器 IP 地址
    2. 按下上方的 **"重置"** 按钮，并在被问及是否有域名时选择 **"是"**

对于生产部署，强烈建议使用 HTTPS 以加密 API 通信并保护敏感数据。
<!-- CONDITION END -->

<div id="quickstart-questionnaire" class="quickstart-questionnaire">
  <div id="quickstart-questions"></div>

<div id="quickstart-config-result" style="display: none;">
    <div class="admonition note">
      <p class="admonition-title">config.env</p>
      <div id="quickstart-config-display">
        <pre><code></code></pre>
      </div>
    </div>
    <p style="margin-top: 1rem; font-size: 0.7rem; color: var(--md-default-fg-color--light);">复制上述配置，并按以下说明编辑值。</p>
    <button class="quickstart-copy-btn">复制到剪贴板</button>
    <button class="quickstart-reset-btn">重置</button>
  </div>
</div>

<!-- CONDITION START: data-show-when='["finished"]' -->

如果您的节点无法连接到默认种子节点，请[参见常见问题解答获取详细信息。](https://gonka.ai/FAQ/#my-node-cannot-connect-to-the-default-seed-node-specified-in-the-configenv)
### [服务器] 编辑环境变量

需要编辑的变量：

<div id="quickstart-edit-table"></div>

其他所有变量均可保持不变。

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto"]' -->
**如何从域名提供商获取变量：**

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "cloudflare"]' -->
??? details "Cloudflare"
    1) 打开 Cloudflare 控制面板。

2) 转到 Profile → API Tokens。

3) 点击 Create Token。

4) 使用 Edit zone DNS 模板，或设置权限：Zone:Read 和 DNS:Edit。

5) 将令牌限制为您的 DNS 区域并创建它。

6) 复制令牌并设置 `CF_DNS_API_TOKEN`。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "route53"]' -->
??? details "AWS Route53"
    **选项 A — AWS CLI**
    ```bash
    HOSTED_ZONE_ID="Z123EXAMPLE"
    cat > route53-acme.json <<'JSON'
    {
    "Version": "2012-10-17",
    "Statement": [
        {
        "Effect": "Allow",
        "Action": ["route53:ChangeResourceRecordSets"],
        "Resource": "arn:aws:route53:::hostedzone/${HOSTED_ZONE_ID}"
        },
        {
        "Effect": "Allow",
        "Action": [
            "route53:ListHostedZones",
            "route53:ListHostedZonesByName",
            "route53:ListResourceRecordSets",
            "route53:GetChange"
        ],
        "Resource": "*"
        }
    ]
    }
    JSON

    aws iam create-policy \
    --policy-name acme-dns-route53-${HOSTED_ZONE_ID} \
    --policy-document file://route53-acme.json | jq -r .Policy.Arn

    USER_NAME="acme-dns"
    POLICY_ARN=$(aws iam list-policies --query "Policies[?PolicyName=='acme-dns-route53-${HOSTED_ZONE_ID}'].Arn" -o tsv)
    aws iam create-user --user-name "$USER_NAME" >/dev/null || true
    aws iam attach-user-policy --user-name "$USER_NAME" --policy-arn "$POLICY_ARN"
    CREDS=$(aws iam create-access-key --user-name "$USER_NAME")
    AWS_ACCESS_KEY_ID=$(echo "$CREDS" | jq -r .AccessKey.AccessKeyId)
    AWS_SECRET_ACCESS_KEY=$(echo "$CREDS" | jq -r .AccessKey.SecretAccessKey)

    echo "AWS_ACCESS_KEY_ID=$AWS_ACCESS_KEY_ID"
    echo "AWS_SECRET_ACCESS_KEY=$AWS_SECRET_ACCESS_KEY"
    echo "AWS_REGION=<your-aws-region>"
    ```

    **选项 B — 控制台**

1) 创建仅限于您的托管区域的 IAM 策略（ChangeResourceRecordSets 和列出权限）。

2) 创建具有编程访问权限的 IAM 用户。

3) 将策略附加到该用户。

4) 创建访问密钥对并设置 `AWS_ACCESS_KEY_ID`、`AWS_SECRET_ACCESS_KEY` 和 `AWS_REGION`。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "gcloud"]' -->
??? details "Google Cloud DNS"
    **选项 A — gcloud CLI：**
    ```bash
    PROJECT_ID="<your-gcp-project>"
    SA_NAME="acme-dns"
    SA_EMAIL="$SA_NAME@$PROJECT_ID.iam.gserviceaccount.com"

    gcloud config set project "$PROJECT_ID"
    # 1) Service account
    gcloud iam service-accounts create "$SA_NAME" \
    --display-name "ACME DNS for proxy-ssl"
    # 2) Role
    gcloud projects add-iam-policy-binding "$PROJECT_ID" \
    --member "serviceAccount:$SA_EMAIL" \
    --role "roles/dns.admin"
    # 3) Key → base64 (single line)
    gcloud iam service-accounts keys create key.json --iam-account "$SA_EMAIL"
    GCE_SERVICE_ACCOUNT_JSON_B64=$(base64 < key.json | tr -d '\n')

    echo "GCE_PROJECT=$PROJECT_ID"
    echo "GCE_SERVICE_ACCOUNT_JSON_B64=$GCE_SERVICE_ACCOUNT_JSON_B64"
    ```
    **选项 B — 控制台**

1) IAM & 管理 → 服务账号 → 创建服务账号（例如：acme-dns）。

2) 为服务账号授予角色：DNS 管理员（`roles/dns.admin`）。

3) 服务账号 → 密钥 → 添加密钥 → 创建新密钥（JSON）→ 下载。

4) 将 JSON 密钥 Base64 编码为单行并设置 `GCE_SERVICE_ACCOUNT_JSON_B64`。将 `GCE_PROJECT` 设置为您的项目 ID。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "azure"]' -->
??? details "Azure DNS"
    **选项 A — Azure CLI**（快速）
    ```bash
    # 1) Login and choose subscription
    az login
    az account set --subscription "<your-subscription-name-or-id>"

    # 2) Set where your DNS zone lives
    RG="<<your-dns-resource-group>>"
    ZONE="<<your-zone>>"         # e.g., gonka.ai
    SP_NAME="gonka-acme-$(date +%s)"

    SUBSCRIPTION_ID=$(az account show --query id -o tsv)
    SCOPE="/subscriptions/$SUBSCRIPTION_ID/resourceGroups/$RG/providers/Microsoft.Network/dnszones/$ZONE"

    CREDS=$(az ad sp create-for-rbac \
    --name "$SP_NAME" \
    --role "DNS Zone Contributor" \
    --scopes "$SCOPE" \
    --only-show-errors)

    # 4) Extract values
    AZURE_CLIENT_ID=$(echo "$CREDS" | jq -r .appId)
    AZURE_CLIENT_SECRET=$(echo "$CREDS" | jq -r .password)
    AZURE_TENANT_ID=$(echo "$CREDS" | jq -r .tenant)

    # 5) Print for your env file
    echo "AZURE_CLIENT_ID=$AZURE_CLIENT_ID"
    echo "AZURE_CLIENT_SECRET=$AZURE_CLIENT_SECRET"
    echo "AZURE_SUBSCRIPTION_ID=$SUBSCRIPTION_ID"
    echo "AZURE_TENANT_ID=$AZURE_TENANT_ID"
    ```
    **选项 B — 门户**

1) 转到 Microsoft Entra ID → 应用注册 → 新注册。复制应用程序（客户端）ID 和目录（租户）ID。

2) 转到证书和密钥 → 新客户端密钥。复制密钥值并设置 `AZURE_CLIENT_SECRET`。

3) 复制您的订阅 ID 并设置 `AZURE_SUBSCRIPTION_ID`。

4) 在您的 DNS 区域中，打开访问控制 (IAM) → 添加角色分配 → DNS 区域贡献者 → 分配给已注册的应用。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "digitalocean"]' -->
??? details "DigitalOcean DNS"
    1) 打开 DigitalOcean 控制面板。

2) 转到 API → 令牌。

3) 生成一个具有写入权限的令牌并设置 `DO_AUTH_TOKEN`。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto", "hetzner"]' -->
??? details "Hetzner DNS"
    1) 打开 https://dns.hetzner.com。

2) 转到 API 令牌。

3) 创建一个新令牌并设置 `HETZNER_API_KEY`。
<!-- CONDITION END -->
<!-- CONDITION END -->

**加载配置：**
```bash
source config.env
```

!!! note "使用环境变量"
    以下各节中的示例将引用这些环境变量（例如 `$PUBLIC_URL`、`$ACCOUNT_PUBKEY`、`$SEED_API_URL`），在本地机器命令和服务器命令中均适用。请确保在每个将执行这些命令的终端会话中运行 `source config.env`。
    <!-- CONDITION END -->



### [服务器] 编辑服务器的推理节点描述

!!! note 
    选择与您将要部署的模型和 GPU 类型匹配的标签。确认模型位于 `GET /v1/governance/models` 中。资格（投票权，`confirmation_weight_scales`）和实时服务（`/v1/epochs/current/participants`）与此目录无关。治理机制负责决定添加或修改支持的模型。有关模型治理工作原理及如何提议新模型的详细信息，请参阅 [交易与治理指南](https://gonka.ai/governance/transactions-and-governance/)。

    === "MiniMax — 4×A100"

    为 **MiniMax M2.7** 在 **4×A100** 上使用此 vLLM 参数集。A100 无法使用 FP8 FlashInfer MoE 路径，因此此配置使用 `marlin` MoE 后端。同时为 `mlnode-308` 服务设置环境变量 `VLLM_USE_FLASHINFER_MOE_FP8=0`。

    仓库中的参考部署配置：[`deploy/join/node-config-minimaxm27-A100.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-minimaxm27-A100.json)。

    !!! note "edit node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "MiniMaxAI/MiniMax-M2.7": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-batched-tokens",
                  "32768",
                  "--revision", "d494266a4affc0d2995ba1fa35c8481cbd84294b",
                  "--tensor-parallel-size", "4",
                  "--gpu-memory-utilization", "0.92",
                  "--max-num-seqs", "128",
                  "--max-model-len", "180000",
                  "--kv-cache-dtype", "fp8",
                  "--moe-backend", "marlin",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "minimax_m2",
                  "--reasoning-parser", "minimax_m2_append_think",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "MiniMax — 4×H100"

为 **MiniMax M2.7** 在 **4×H100** 上使用此 vLLM 参数集。使用 `FLASHINFER` 注意力后端和 FP8 kv-cache。

仓库中的参考部署配置：[`deploy/join/node-config-minimaxm27-H100.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-minimaxm27-H100.json)。

    !!! note "edit node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "MiniMaxAI/MiniMax-M2.7": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-batched-tokens",
                  "32768",
                  "--revision", "d494266a4affc0d2995ba1fa35c8481cbd84294b",
                  "--tensor-parallel-size", "4",
                  "--gpu-memory-utilization", "0.94",
                  "--max-num-seqs", "752",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 752}",
                  "--max-model-len", "180000",
                  "--kv-cache-dtype", "fp8",
                  "--moe-backend", "triton",
                  "--attention-backend", "FLASHINFER",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "minimax_m2",
                  "--reasoning-parser", "minimax_m2_append_think",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "MiniMax — 2×H200"

为 **MiniMax M2.7** 在 **2×H200**（MiniMax 的 Hopper 参考类别）上使用此 vLLM 参数集。使用 `FLASHINFER` 注意力后端、FP8 kv-cache 和 `tensor_parallel_size=2`。

仓库中的参考部署配置：[`deploy/join/node-config-minimaxm27-H200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-minimaxm27-H200.json)。

    !!! note "edit node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "MiniMaxAI/MiniMax-M2.7": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-batched-tokens",
                  "32768",
                  "--revision", "d494266a4affc0d2995ba1fa35c8481cbd84294b",
                  "--tensor-parallel-size", "2",
                  "--gpu-memory-utilization", "0.95",
                  "--max-num-seqs", "608",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 608}",
                  "--max-model-len", "180000",
                  "--kv-cache-dtype", "fp8",
                  "--moe-backend", "triton",
                  "--attention-backend", "FLASHINFER",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "minimax_m2",
                  "--reasoning-parser", "minimax_m2_append_think",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "MiniMax — 2×B200"

为 **MiniMax M2.7** 在 **2×B200**（MiniMax 的 Blackwell 参考类别）上使用此 vLLM 参数集。使用 `flashinfer_trtllm` MoE 后端、FP8 kv-cache 和 `tensor_parallel_size=2`。

仓库中的参考部署配置：[`deploy/join/node-config-minimaxm27-B200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-minimaxm27-B200.json)。

    !!! note "edit node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "MiniMaxAI/MiniMax-M2.7": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-batched-tokens",
                  "32768",
                  "--revision", "d494266a4affc0d2995ba1fa35c8481cbd84294b",
                  "--tensor-parallel-size", "2",
                  "--gpu-memory-utilization", "0.95",
                  "--max-num-seqs", "1536",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 1536}",
                  "--max-model-len", "180000",
                  "--kv-cache-dtype", "fp8",
                  "--moe-backend", "flashinfer_trtllm",
                  "--attention-backend", "FLASHINFER",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "minimax_m2",
                  "--reasoning-parser", "minimax_m2_append_think",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "DeepSeek — 4×H100"

为 **DeepSeek V4 Flash** 在 **4×H100** 上使用此 vLLM 参数集。设置 `POC_BATCH_SIZE_DEFAULT=16`。

仓库中的参考部署配置：[`deploy/join/node-config-deepseekv4flash0731-H100.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-deepseekv4flash0731-H100.json)。

    !!! note "edit node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "deepseek-ai/DeepSeek-V4-Flash-0731": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-seqs", "640",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 640}",
                  "--revision", "7872f01b1d1fe23eabc4c98b48bffcef5a386062",
                  "--tensor-parallel-size", "4",
                  "--gpu-memory-utilization", "0.90",
                  "--max-model-len", "400000",
                  "--max-num-batched-tokens", "16384",
                  "--kv-cache-dtype", "fp8",
                  "--tokenizer-mode", "deepseek_v4",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "deepseek_v4",
                  "--reasoning-parser", "deepseek_v4",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "DeepSeek — 2×H200"

为 **DeepSeek V4 Flash** 在 **2×H200** 上使用此 vLLM 参数集。为此硬件上的 `mlnode-308` 服务设置 `VLLM_MEMORY_PROFILER_ESTIMATE_CUDAGRAPHS=0`。

仓库中的参考部署配置：[`deploy/join/node-config-deepseekv4flash0731-H200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-deepseekv4flash0731-H200.json).

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "deepseek-ai/DeepSeek-V4-Flash-0731": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-seqs", "1024",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 1024}",
                  "--revision", "7872f01b1d1fe23eabc4c98b48bffcef5a386062",
                  "--tensor-parallel-size", "2",
                  "--gpu-memory-utilization", "0.90",
                  "--max-model-len", "400000",
                  "--max-num-batched-tokens", "32768",
                  "--kv-cache-dtype", "fp8",
                  "--tokenizer-mode", "deepseek_v4",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "deepseek_v4",
                  "--reasoning-parser", "deepseek_v4",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "DeepSeek — 2×B200"

使用此 vLLM 参数集在 **2×B200** 上运行 **DeepSeek V4 Flash**。为在 Blackwell 上获得更好性能，请使用 nvfp4 变体 `node-config-deepseekv4flash0731-B200-nvfp4.json`（`model_override` 到 `MJPansa/DeepSeek-V4-Flash-0731-NVFP4`）。

仓库中的参考部署配置：[`deploy/join/node-config-deepseekv4flash0731-B200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-deepseekv4flash0731-B200.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "deepseek-ai/DeepSeek-V4-Flash-0731": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-seqs", "2048",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 2048}",
                  "--revision", "7872f01b1d1fe23eabc4c98b48bffcef5a386062",
                  "--tensor-parallel-size", "2",
                  "--gpu-memory-utilization", "0.90",
                  "--max-model-len", "400000",
                  "--max-num-batched-tokens", "32768",
                  "--kv-cache-dtype", "fp8",
                  "--tokenizer-mode", "deepseek_v4",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "deepseek_v4",
                  "--reasoning-parser", "deepseek_v4",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "DeepSeek — 1×B300"

使用此 vLLM 参数集在 **1×B300** 上运行 **DeepSeek V4 Flash**。为获得更好性能，请使用 nvfp4 变体 `node-config-deepseekv4flash0731-B300-nvfp4.json`（`model_override` 到 `MJPansa/DeepSeek-V4-Flash-0731-NVFP4`）。

仓库中的参考部署配置：[`deploy/join/node-config-deepseekv4flash0731-B300.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-deepseekv4flash0731-B300.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "deepseek-ai/DeepSeek-V4-Flash-0731": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--max-num-seqs", "2048",
                  "--compilation-config", "{\"max_cudagraph_capture_size\": 2048}",
                  "--revision", "7872f01b1d1fe23eabc4c98b48bffcef5a386062",
                  "--tensor-parallel-size", "1",
                  "--gpu-memory-utilization", "0.90",
                  "--max-model-len", "400000",
                  "--max-num-batched-tokens", "32768",
                  "--kv-cache-dtype", "fp8",
                  "--tokenizer-mode", "deepseek_v4",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "deepseek_v4",
                  "--reasoning-parser", "deepseek_v4",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "GLM — 8×H100"

使用此 vLLM 参数集在 **8×H100** 上运行 **GLM-5.3-Flash**。设置 `POC_BATCH_SIZE_DEFAULT=16`。

仓库中的参考部署配置：[`deploy/join/node-config-glm53flash-H100.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-glm53flash-H100.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "zai-org/GLM-5.3-Flash": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--revision", "04c4e9e95c5da8862dced7e5056455116f83a7e0",
                  "--tensor-parallel-size", "8",
                  "--gpu-memory-utilization", "0.95",
                  "--max-num-batched-tokens", "16384",
                  "--kv-cache-dtype", "fp8",
                  "--block-size", "2304",
                  "--max-num-seqs", "256",
                  "--no-enable-flashinfer-autotune",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "glm47",
                  "--reasoning-parser", "glm45",
                  "--language-model-only",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "GLM — 4×H200"

使用此 vLLM 参数集在 **4×H200** 上运行 **GLM-5.3-Flash**。设置 `POC_BATCH_SIZE_DEFAULT=16`。对于 8×H200，请运行两个 4-GPU 实例（`node-config-glm53flash-8xH200.json`）。

仓库中的参考部署配置：[`deploy/join/node-config-glm53flash-H200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-glm53flash-H200.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "zai-org/GLM-5.3-Flash": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--revision", "04c4e9e95c5da8862dced7e5056455116f83a7e0",
                  "--tensor-parallel-size", "4",
                  "--gpu-memory-utilization", "0.90",
                  "--max-num-batched-tokens", "16384",
                  "--kv-cache-dtype", "fp8",
                  "--block-size", "2304",
                  "--max-num-seqs", "256",
                  "--no-enable-flashinfer-autotune",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "glm47",
                  "--reasoning-parser", "glm45",
                  "--language-model-only",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "GLM — 4×B200"

使用此 vLLM 参数集在 **4×B200** 上运行 **GLM-5.3-Flash**。保持 `POC_BATCH_SIZE_DEFAULT=32`。在 NVSwitch VM 上设置 `NCCL_NVLS_ENABLE=0`。

仓库中的参考部署配置：[`deploy/join/node-config-glm53flash-B200.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-glm53flash-B200.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "zai-org/GLM-5.3-Flash": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--revision", "04c4e9e95c5da8862dced7e5056455116f83a7e0",
                  "--tensor-parallel-size", "4",
                  "--gpu-memory-utilization", "0.90",
                  "--max-num-batched-tokens", "32768",
                  "--kv-cache-dtype", "fp8",
                  "--block-size", "2304",
                  "--max-num-seqs", "256",
                  "--no-enable-flashinfer-autotune",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "glm47",
                  "--reasoning-parser", "glm45",
                  "--language-model-only",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

=== "GLM — 2×B300"

使用此 vLLM 参数集在 **2×B300** 上运行 **GLM-5.3-Flash**。保持 `POC_BATCH_SIZE_DEFAULT=32`。在 NVSwitch VM 上设置 `NCCL_NVLS_ENABLE=0`。

仓库中的参考部署配置：[`deploy/join/node-config-glm53flash-B300.json`](https://github.com/gonka-ai/gonka/blob/deploy/mlnode-4.0.0-sigma3/deploy/join/node-config-glm53flash-B300.json)。

    !!! note "编辑 node-config.json"
        ```
        [
          {
            "id": "node1",
            "host": "inference",
            "inference_port": 5000,
            "poc_port": 8080,
            "max_concurrent": 500,
            "models": {
              "zai-org/GLM-5.3-Flash": {
                "args": [
                  "--scheduling-policy", "priority",
                  "--revision", "04c4e9e95c5da8862dced7e5056455116f83a7e0",
                  "--tensor-parallel-size", "2",
                  "--gpu-memory-utilization", "0.90",
                  "--max-num-batched-tokens", "32768",
                  "--kv-cache-dtype", "fp8",
                  "--block-size", "2304",
                  "--max-num-seqs", "256",
                  "--no-enable-flashinfer-autotune",
                  "--enable-auto-tool-choice",
                  "--tool-call-parser", "glm47",
                  "--reasoning-parser", "glm45",
                  "--language-model-only",
                  "--trust-remote-code"
                ]
              }
            }
          }
        ]
        ```

有关最佳部署配置的更多详细信息，请参阅 [此链接](https://gonka.ai/host/benchmark-to-choose-optimal-deployment-config-for-llms/)。

!!! tip "验证部署"
    [`gonka` 仓库](https://github.com/gonka-ai/gonka) 提供了一个代理技能 `mlnode-validate`，用于根据预计算的诚实 PoC 向量验证 ML Node。使用与您部署的模型匹配的黄金参考；MiniMax M2.7、DeepSeek V4 Flash 和 GLM-5.3-Flash 的参考位于 `deploy/mlnode-4.0.0-sigma3` 上的 [`artifacts`](https://github.com/gonka-ai/gonka/tree/deploy/mlnode-4.0.0-sigma3/mlnode/packages/benchmarks/scripts/poc_validation/artifacts) 目录中。Qwen3-0.6B / Qwen3-235B 的工件为历史版本，**不是**主网模型。请参阅 [验证 ML Node 部署](./mlnode-validation.md)。

### [服务器] 预下载模型权重到 Hugging Face 缓存 (HF_HOME)
推理节点从 Hugging Face 下载模型权重。
为确保模型权重在部署前就绪，您应在部署前下载它们。

=== "MiniMax M2.7"

    ```bash
    mkdir -p $HF_HOME
    huggingface-cli download MiniMaxAI/MiniMax-M2.7 --revision d494266a4affc0d2995ba1fa35c8481cbd84294b
    ```

    模型许可证：参见 [模型许可证](../model-licenses.md)。修订版本与 `node-config-minimaxm27-*.json` 文件中锁定的 `--revision` 一致。在 A100 硬件上，还需为 `mlnode-308` 服务设置 `VLLM_USE_FLASHINFER_MOE_FP8=0` 环境变量。

=== "DeepSeek V4 Flash"

    ```bash
    mkdir -p $HF_HOME
    huggingface-cli download deepseek-ai/DeepSeek-V4-Flash-0731 --revision 7872f01b1d1fe23eabc4c98b48bffcef5a386062
    ```

    模型许可：参见 [模型许可](../model-licenses.md)。有关操作说明和链上选项（意图、委托），请参见 [DeepSeek V4 Flash Bootstrap](./deepseek-bootstrap.md)。在 Blackwell GPU 上，`*-nvfp4.json` 配置将加载 nvfp4 重打包的 `MJPansa/DeepSeek-V4-Flash-0731-NVFP4`。

=== "GLM-5.3-Flash"

    ```bash
    mkdir -p $HF_HOME
    huggingface-cli download zai-org/GLM-5.3-Flash --revision 04c4e9e95c5da8862dced7e5056455116f83a7e0
    ```

    模型许可：参见 [模型许可](../model-licenses.md)。有关操作说明和链上选项（意图、委托），请参见 [GLM-5.3-Flash Bootstrap](./glm-bootstrap.md)。

## 启动节点

### [服务器] 拉取 Docker 镜像（容器）

在运行以下命令前，请确保您位于 `gonka/deploy/join` 文件夹中。 
```bash
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml pull
```

### [服务器] 启动初始服务

启动密钥设置所需的必要服务（不包括 API 服务）：

```bash
source config.env && \
docker compose up tmkms node -d --no-deps
```

我们首先启动这些特定容器，因为：

- **`tmkms`** - 生成并安全管理验证器注册所需的共识密钥
- **`node`** - 连接到区块链并提供 RPC 端点以检索共识密钥
- **`api`** - 在此阶段故意排除，因为我们需要在下一步中在其内部创建 ML 操作密钥

!!! note "建议"
    您可以检查日志以确认初始服务已成功启动：

    ```bash
    docker compose logs tmkms node -f
    ```

    如果看到链节点持续处理区块事件，则说明设置正常运行。

??? note "关于共识密钥"
    - 由安全的 TMKMS 服务管理
    - 温存储并防止双重签名
    - 区块验证和网络共识参与
    - 可通过账户密钥或授权委托进行轮换

在 [步骤 3.2.](https://gonka.ai/host/quickstart/#32-server-register-host)（`inferenced register-new-participant`）的注册命令期间，共识密钥将与您的账户密钥（冷密钥）在链上关联，从而将您的节点确立为网络中的有效参与者。

如果您删除或覆盖了 `.tmkms` 文件夹，您的共识密钥将丢失。此密钥是将您的节点链接到区块链验证者集的关键。一旦 `.tmkms` 消失，您必须从头开始整个设置，包括生成新的共识密钥（通过 `tmkms`）（参见 FAQ 页面中的 “[我清除了或覆盖了我的共识密钥](https://gonka.ai/FAQ/#i-cleared-or-overwrote-my-consensus-key)”）。

### 完成密钥设置和主机注册

现在我们需要通过创建温密钥、注册主机和授予权限来完成密钥管理设置：

#### 3.1. [服务器] 创建 ML 操作密钥

??? note "关于 ML 操作密钥（温密钥）"
    - 由账户密钥授权用于 ML 特定交易
    - 服务器上的加密文件，可通过编程方式访问
    - 自动化交易（推理请求、证明提交、奖励）
    - 可随时由账户密钥轮换或撤销
    - 需要持续可用，除非必要，否则请勿删除或轮换。

使用 `file` 密钥环后端在 `api` 容器内创建温密钥（程序化访问所必需）。密钥将存储在映射到容器 `/root/.inference` 的持久卷中：
```bash
docker compose run --rm --no-deps -it api /bin/sh
```

在容器内创建 ML 操作密钥：
```bash
printf '%s\n%s\n' "$KEYRING_PASSWORD" "$KEYRING_PASSWORD" | inferenced keys add "$KEY_NAME" --keyring-backend file
```
!!! note "重要"
    请勿重复运行此命令。
    ML 操作密钥（温密钥）每个服务器仅生成一次，必须在重启后保留。

    - 如果您意外删除或重新初始化，请遵循 FAQ 中的恢复说明： “[我删除了温密钥](https://gonka.ai/FAQ/#i-deleted-the-warm-key)”.
    - 重启节点时，请完全跳过此步骤 — 密钥已生成并持久存储在 API 容器中。

**示例输出：**
```
~ # printf '%s\n%s\n' "$KEYRING_PASSWORD" "$KEYRING_PASSWORD" | inferenced keys add "$KEY_NAME" --keyring-backend file

- address: gonka1gyz2agg5yx49gy2z4qpsz9826t6s9xev6tkehw
  name: node-702105
  pubkey: '{"@type":"/cosmos.crypto.secp256k1.PubKey","key":"Ao8VPh5U5XQBcJ6qxAIwBbhF/3UPZEwzZ9H/qbIA6ipj"}'
  type: local


**Important** write this mnemonic phrase in a safe place.
It is the only way to recover your account if you ever forget your password.

again plastic athlete arrow first measure danger drastic wolf coyote work memory already inmate sorry path tackle custom write result west tray rabbit jeans
```


#### 3.2. [服务器] 注册主机

在同一容器中注册主机 — 这将在链上将您的 URL、账户密钥和共识密钥（自动获取）关联起来：

```
inferenced register-new-participant \
    $DAPI_API__PUBLIC_URL \
    $ACCOUNT_PUBKEY \
    --node-address $DAPI_CHAIN_NODE__SEED_API_URL
```

**预期输出：**
```
...
Found participant: gonka1rk52j24xj9ej87jas4zqpvjuhrgpnd7h3feqmm (url: http://36.189.234.237:19250, status: ACTIVE)
Participant is now available at http://36.189.234.237:19250/v2/participants/gonka1rk52j24xj9ej87jas4zqpvjuhrgpnd7h3feqmm
Account balance: 0
```

!!! warning "账户已拥有 GNK，但尚未发送任何交易"

    在大多数情况下，`inferenced register-new-participant` 可以直接从 `api` 容器内注册您的主机。

    但是，存在一个已知的边缘情况：如果您的账户密钥地址已接收过 GNK，但从未发送过交易，从容器内注册可能会失败，并出现类似以下错误：

    ```text
    rpc error: code = Unknown desc = runtime error: invalid memory address or nil pointer dereference: panic
    ```

    当账户有余额，但其链上交易序列仍为 `0` 时，可能会发生这种情况。

如果上述命令因该错误失败，您可以在**本地机器**上检查账户余额和序列：

    ```bash
    ./inferenced query auth account <YOUR_COLD_ADDRESS> \
      --node <node-url>/chain-rpc/ \
      --output json | jq -r '.account.value.sequence // .sequence // "0"'
    ```

    如果账户的 `ngonka` 余额不为零，且序列命令返回 `0`，请使用下面的手动注册流程。

**步骤 1。** 仍在第 3.1 步的容器内时，获取您的共识密钥并记录下来：
    ```bash
    curl -s $DAPI_CHAIN_NODE__URL/status | jq -r '.result.validator_info.pub_key.value'
    ```

    **步骤 2。** 退出容器，然后在您的**本地机器**（存储您的账户密钥的位置）运行以下命令：
    ```bash
    ./inferenced tx inference submit-new-participant \
        <PUBLIC_URL> \
        --validator-key <CONSENSUS_KEY> \
        --keyring-backend file \
        --from <COLD_KEY_NAME> \
        --timeout-duration 1m \
        --unordered \
        --node <node-url>/chain-rpc/ \
        --chain-id gonka-mainnet
    ```

    `<node-url>` — 网络上任何已运行的节点（例如 `http://node2.gonka.ai:8000`）。不要使用您自己的节点 URL — 在此步骤中它尚未完全启动。

如果您使用自定义 `--keyring-dir` 创建了账户密钥，请在命令中添加 `--keyring-dir <path>`。

该命令将提示 `confirm transaction before signing and broadcasting [y/N]:` — 输入 `y` 继续。

在主网上注册是免费的。入驻费用组已禁用，因此此命令不会消耗 GNK 作为 Gas。

!!! note "每个节点的账户密钥配置"
    为每个网络节点生成唯一的 `ACCOUNT_PUBKEY`，以确保主机之间的正确隔离。

    然后我们可以退出容器：
```bash
exit
```


#### 3.3. [本地机器] 为 ML 操作密钥授予权限
**重要：请在您创建账户密钥的安全本地机器上执行此步骤**

从您的账户密钥向 ML 操作密钥授予权限。这还将创建一个**费用授权**（冷账户 → 热账户），默认消费限额为 **10 GNK**，以便 API 可以从冷账户支付需付费的交易。如果该授权额度后来被用完，您无法直接补充——必须撤销并重新授予；请参阅[刷新费用授权](#refresh-the-feegrant-when-the-10-gnk-allowance-is-used-up)。从 **v0.2.16** 开始，此授权包含 `MsgDeclarePoCIntent`，升级会将其添加到已存在的授权中。升级时无需重新运行此命令。委托和拒绝保持独立。请参阅[如何从热密钥声明 PoC 意图？](../FAQ.md#how-do-i-declare-a-poc-intent-from-a-warm-key)。
```bash
./inferenced tx inference grant-ml-ops-permissions \
    gonka-account-key \
    <ml-operational-key-address-from-step-3.1> \
    --from gonka-account-key \
    --keyring-backend file \
    --gas 2000000 \
    --gas-prices 1ngonka \
    --node <seed_api_url from server's config.env>/chain-rpc/ 
```

**预期输出：**
```
...
Transaction sent with hash: FB9BBBB5F8C155D0732B290C443A0D06BC114CDF43E8EE8FB329D646C608062E
Waiting for transaction to be included in a block...

Transaction confirmed successfully!
Block height: 174
```

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodManual", "domainYes"]' -->
#### 3.4. [服务器] 手动 SSL 证书设置

如果您在上述问卷中选择了手动 SSL 证书设置，请按照以下步骤配置您的 SSL 证书：

##### 准备目录

```bash
mkdir -p secrets/nginx-ssl secrets/certbot
```

##### 生成证书（Dockerized Certbot；DNS‑01）

```bash
DOMAIN=<FULL_DOMAIN_NAME>
ACCOUNT_EMAIL=<EMAIL_ADDRESS>    # renewal notices
mkdir -p secrets/nginx-ssl secrets/certbot

docker run --rm -it \
  -v "$(pwd)/secrets/certbot:/etc/letsencrypt" \
  -v "$(pwd)/secrets/nginx-ssl:/mnt/nginx-ssl" \
  certbot/certbot certonly --manual --preferred-challenges dns \
  -d "$DOMAIN" --email "$ACCOUNT_EMAIL" --agree-tos --no-eff-email \
  --deploy-hook 'install -m 0644 "$RENEWED_LINEAGE/fullchain.pem" /mnt/nginx-ssl/cert.pem; \
                 install -m 0600 "$RENEWED_LINEAGE/privkey.pem"   /mnt/nginx-ssl/private.key'
```

!!! note "DNS 挑战"
    Certbot 将暂停并显示您需要在提供商处添加的 **TXT DNS** 记录。验证通过后，`cert.pem` 和 `private.key` 将出现在 `./secrets/nginx-ssl/` 中。

##### 验证证书文件

确保证书文件已就位：

```bash
ls -la secrets/nginx-ssl/
```

您应看到：
- `cert.pem`（完整链证书）
- `private.key`（权限为 0600 的私钥）

问卷生成的 `config.env` 文件已包含必要的 SSL 配置变量：
- `SERVER_NAME=<FULL_DOMAIN_NAME>`
- `SSL_CERT_SOURCE=./secrets/nginx-ssl`

请在继续之前，使用您的实际域名编辑 `SERVER_NAME`。

<!-- CONDITION END -->

## [服务器] 启动完整节点

最后，启动所有容器，包括 API：

<!-- CONDITION START: data-show-when='["non-finished"]' -->
!!! note "配置必需"
    请完成[上面的问卷](#quickstart-questionnaire)以生成启动命令。
    <!-- CONDITION END -->

    <!-- CONDITION START: data-show-when='["protocolHttp"]' -->
    启动所有容器:

```bash
source config.env && \
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml up -d
```
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodAuto"]' -->
使用自动SSL证书管理启动所有容器:

```bash
source config.env && \
docker compose --profile "ssl" \
  -f docker-compose.yml -f docker-compose.mlnode.yml \
  up -d
```

`--profile "ssl"` 标志启用了 `proxy-ssl` 容器，该容器自动管理SSL证书。
<!-- CONDITION END -->

<!-- CONDITION START: data-show-when='["protocolHttps", "certMethodManual", "domainYes"]' -->
使用手动SSL证书启动所有容器:

```bash
source config.env && \
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml up -d
```
<!-- CONDITION END -->

## 安装 v0.2.16-post5 节点补丁 {#install-v0216-post5}

<!-- TEMPORARY: remove this section once the v0.2.17 upgrade is live on mainnet. -->

!!! warning "临时步骤，直至 v0.2.17 升级在主网上线"
    主网节点运行 `v0.2.16-post5`，这是链节点的安全补丁。`docker-compose.yml` 中的 `node` 镜像是较早的 v0.2.16 版本，因此在容器启动后需手动安装此补丁。

    确保您位于 `gonka/deploy/join` 文件夹中，该文件夹包含 `.inference`。

    下载二进制文件并验证:

```bash
sudo mkdir -p .inference/cosmovisor/upgrades/v0.2.16-post5/bin/

wget -q -O inferenced-amd64.zip \
'https://github.com/millcreek-rd/gonka-public/releases/download/release%2Fv0.2.16-post5/inferenced-amd64.zip' && \
echo "b72076aedf021870d8095ed8ef21766757370232a00e9aa9d7ba67cce209e716 inferenced-amd64.zip" | sha256sum --check && \
sudo unzip -o -j inferenced-amd64.zip -d .inference/cosmovisor/upgrades/v0.2.16-post5/bin/ && \
sudo chmod 755 .inference/cosmovisor/upgrades/v0.2.16-post5/bin/inferenced && \
echo "9d6d8a4f0abaee37218097a3ea618d37f9d3dc4c557cc4f056369ad5f6316dfe .inference/cosmovisor/upgrades/v0.2.16-post5/bin/inferenced" | sudo sha256sum --check
```

仅当两项检查均输出 `OK` 时才继续。然后将节点切换至新二进制文件:

```bash
docker stop node && \
sudo rm -f .inference/data/upgrade-info.json && \
sudo rm -rf .inference/cosmovisor/current && \
sudo ln -sf upgrades/v0.2.16-post5 .inference/cosmovisor/current && \
docker start node
```

检查结果:

```bash
readlink .inference/cosmovisor/current   # upgrades/v0.2.16-post5
docker logs --tail 50 node               # blocks keep advancing, no errors
```

二进制文件及其校验和已发布在 [v0.2.16-post5 发布版](https://github.com/millcreek-rd/gonka-public/releases/tag/release/v0.2.16-post5) 中。

## 验证节点状态 {#verify-node-status}

<!-- CONDITION START: data-show-when='["protocolHttps"]' -->
验证 HTTPS 是否正常工作:

```bash
curl -I https://<FULL_DOMAIN_NAME>:8443/health   # Expect: HTTP/2 200 OK
```
<!-- CONDITION END -->

打开此URL，将 `<your-gonka-cold-address>` 替换为您的地址:
```
http://node2.gonka.ai:8000/v2/participants/<your-gonka-cold-address>
```

您应看到以JSON格式显示的参与者数据（`participant.address`、`participant.inferenceUrl`、`participant.status`）。

要检查账户数据（`pubkey`、`balance`、`denom`），请使用:
```
http://node2.gonka.ai:8000/v2/accounts/<your-gonka-cold-address>
```

当您的节点完成计算证明阶段（每24小时运行一次）后，您可以访问以下URL查看您的节点:
```bash
http://node2.gonka.ai:8000/v1/epochs/current/participants
```

您可以[在MLNode上自行模拟计算证明](https://gonka.ai/FAQ/#how-to-simulate-proof-of-compute-poc)，以确保在链上开始PoC阶段时一切正常。

您可以在该阶段前关闭服务器，并在下一次计算证明开始前重新启动。
要跟踪下一次计算证明会话何时开始，请查看[仪表板](https://gonka.ai/wallet/dashboard/)：
```
http://node2.gonka.ai:8000/dashboard/gonka/validator
```

节点运行后，通过代理检查节点状态。
```bash
curl http://<PUBLIC_IP>:8000/chain-rpc/status
```
在服务器上，您可以使用私有端点（从容器内部或26657绑定到localhost时）。
```bash
curl http://0.0.0.0:26657/status
```
使用创世节点的公共端点。
```bash
curl http://node2.gonka.ai:8000/chain-rpc/status
```

一旦您的节点在仪表板中可见，您可能还想更新您的公开资料（主机名、网站、头像）。这有助于其他参与者在网络中识别您的节点。[详细说明请见此处](https://gonka.ai/host/validator_info/)。

## 为您的账户密钥充值（交易费用）{#fund-account-fees}

**重要：费用由您的冷钱包支付。请在安全的本地机器上执行转账和收费交易。**

从升级 **v0.2.16** 开始，Gonka 对一组特定的主机交易收取链上费用。仅注册不足以加入计算证明或一个纪元：您的冷账户必须持有足够的流动GNK余额，以便这些消息能被包含在链上。

在下一个PoC窗口前为您的账户密钥地址充值。请将此余额与[第5节：本地机器抵押质押](#5-local-machine-deposit-collateral)中锁定的抵押金分开——费用从自由余额中扣除；抵押金则存入抵押模块。

当前费用适用于以下消息类型:

| 消息 | 涵盖内容 |
|---------|----------------|
| `MsgPoCV2StoreCommit` | 在计算证明期间提交PoC v2提交 |
| `MsgSubmitHardwareDiff` | 报告硬件/ML节点变更 |
| `MsgDeclarePoCIntent` | 在引导窗口期间声明模型意向 |
| `MsgSetPoCDelegation` | 将PoC验证权重委托给其他参与者 |
| `MsgRefusePoCDelegation` | 明确拒绝为模型委托PoC |
| `MsgDepositCollateral` | 存入抵押品（本节的后续步骤） |
| `MsgWithdrawCollateral` | 在解绑期后提取抵押品 |

其他协议职责流量（例如常规推理、PoC验证、种子提交、奖励申领和BLS）免费。银行转账、授权授予和费用授予/撤销属于`cosmos`组，每单位gas收费1 ngonka。治理投票免费。始终使用`ngonka`代币进行余额和费用计算。

链会为付费交易扣除`gas limit × price`。`--gas 2000000`按每gas 1 ngonka计算，相当于0.002 GNK。请将手动限额保持在该范围内。十亿gas的限额会从账户中扣除十亿ngonka，即使交易实际使用的gas很少。链会拒绝超过**100 GNK**的费用。低于该上限的任何费用仍全额收取。

`--gas auto`仅设置gas限额。请同时传递`--gas-prices 1ngonka`，或指定明确的`--fees`金额。费用为空的付费交易会因`insufficient fee`而被拒绝。

收费组在链上：

```bash
curl -s http://node2.gonka.ai:8000/chain-api/productscience/inference/inference/params \
  | jq '.params.fee_params | {enabled_fee_groups, groups: [.groups[] | {name, min_gas_price}]}'
```

在主网上，`enabled_fee_groups` 是 `epoch` 和 `cosmos`，每单位气体费用为 1 ngonka。未列在此列表中的组免费。

在您的**本地机器**上获取您的冷账户地址：

```bash
./inferenced keys show gonka-account-key -a --keyring-backend file
```

向该地址发送 GNK。冷账户的一个实用初始充值是 **10 GNK** —— 足够支付数个周期的操作费用以及您从冷账户签名的一次性设置交易（权限授予、委托、抵押金存款）。另外，[§3.3 授予权限](#33-local-machine-grant-permissions-to-ml-operational-key) 创建了一个 **feegrant**，使 ML 操作密钥可以从冷账户支出费用，默认 **支出限额为 10 GNK**。该限额是 feegrant 支出的上限；发送更多 GNK 不会自动增加该限额。抵押金是独立的；参见 [§5 存入抵押金](#5-local-machine-deposit-collateral)。

确认转账已到账（替换 `<your-gonka-cold-address>`）：

```bash
curl -s "http://node2.gonka.ai:8000/v2/accounts/<your-gonka-cold-address>" | jq '.balance, .denom'
```

### 检查一个周期的费用预算

在您的节点运行且 **API** 容器启动后（[§4 启动完整节点](#4-server-launch-full-node)），在**服务器**上运行此命令。管理 API 仅监听本地主机 —— 不通过公共代理暴露。

```bash
curl -s http://127.0.0.1:9200/admin/v1/epoch-fee-budget | jq
```

示例响应：

```json
{
  "denom": "ngonka",
  "spendable_balance": "7254963228",
  "budget_balance": "36266880",
  "count": 23712,
  "count_source": "top_participant",
  "budget_known": true,
  "spendable_covers_budget": true
}
```

**如何阅读：**

- **`budget_balance`** —— 仅针对**本周期**估算所需的 **ngonka** 数量（主要 PoC、可能的确认 PoC 和硬件差异费用）。这是一个包含余量的上限值，而非精确账单。
- **`spendable_balance`** —— 节点当前实际可用于支付费用的金额：冷账户的流动余额，**受 ML 操作密钥剩余 feegrant 额度的限制**。
- **`spendable_covers_budget: true`** —— 该受限金额足以覆盖本周期的估算。
- **`spendable_covers_budget: false`** —— 费用余量不足。请检查两方面：
  - 如果冷账户余额较低 → 向冷账户发送更多 GNK。
  - 如果冷账户仍有资金但 feegrant 支出限额已耗尽 → 撤销并重新授予（见下文）。仅发送 GNK 不会提高 feegrant 限额。
- **`count_source: "top_participant"`** —— 该估算基于上一 PoC 阶段中最繁忙参与者的存储提交量。如需保守的手动估算，请传入您自己的提交数量：

```bash
curl -s "http://127.0.0.1:9200/admin/v1/epoch-fee-budget?count=100" | jq
```

此检查**不包括**上述表格中的抵押金或一次性设置消息 —— 仅涵盖当前周期的重复性 PoC/硬件流量。

### 为多个周期做规划

该端点一次仅估算**一个周期**。费用在交易落地时消耗；未使用的 GNK 保留在您的冷账户中，未使用的 feegrant 余量保留在额度中，直到耗尽。

- **每个周期重新检查** —— 在 PoC 前后再次运行该命令，若网络活动发生变化。
- **提前规划** —— 将 `budget_balance` 乘以您希望覆盖的周期数（例如，主网上 `budget_balance × 90` 约等于三个月，每个周期约 24 小时）。在冷账户中保持这么多流动 GNK，**并**保留足够的 feegrant 额度（默认每个授权为 **10 GNK**）。
- **当 `spendable_covers_budget` 为 false 时** —— 若余额低则补充冷账户；若 feegrant 限额已用尽，则刷新授权（下一节）。不存在“补充 feegrant”的交易。

### 当 10 GNK 额度耗尽时刷新 feegrant

`grant-ml-ops-permissions` 创建一个 **feegrant**，使 ML 操作密钥（热）能够从您的账户密钥（冷）支付费用，默认支出限额为 **10 GNK**。Cosmos 的 feegrant 没有更新/补充消息：当该额度耗尽（或过期）时，即使冷账户仍有余额，API 也无法提交带费用的交易。您必须**撤销**旧额度，然后**重新授予**以创建一个新的 10 GNK 限额。

1. 确保冷账户仍持有足够的流动 GNK（如需则发送更多）。
2. 在您的**本地机器**上撤销旧额度（`[granter] [grantee]` —— 冷，然后热）。在运行授予命令前，等待撤销交易被确认上链。

```bash
./inferenced tx feegrant revoke <cold-account-address> <ml-operational-key-address> \
  --from gonka-account-key \
  --keyring-backend file \
  --node http://node2.gonka.ai:8000/chain-rpc/ \
  --chain-id gonka-mainnet \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka
```

3. 撤销确认后，重新授予：

```bash
./inferenced tx inference grant-ml-ops-permissions \
  gonka-account-key \
  <ml-operational-key-address> \
  --from gonka-account-key \
  --keyring-backend file \
  --gas 2000000 \
  --gas-prices 1ngonka \
  --node http://node2.gonka.ai:8000/chain-rpc/ \
  --chain-id gonka-mainnet
```

如果已存在额度，`grant-ml-ops-permissions` 将跳过创建新的 feegrant 并提示您先撤销。成功重新授予后，使用 `epoch-fee-budget` 重新检查，直到 `spendable_covers_budget` 变为 `true`。

## [本地机器] 存入抵押金

**重要：请在您创建账户密钥的安全本地机器上执行此步骤。**

抵押金是锁定的 GNK，用于激活您 PoC 权重中符合抵押资格的部分。没有它，主机仅能获得**基础权重**（默认 20%），而无法获得计算证明所应得的全部权重。宽限期已结束，因此必须完成此步骤才能以全权重运行。

> **关于时间的说明：** 节点状态验证仅确认您的容器正在运行且参与者已注册。它**不**意味着计算证明已成功 —— PoC 每约 24 小时运行一次，只有在完成后才能在 `$NODE_URL/v1/epochs/current/participants` 查看您的实际权重。以下两个选项允许您要么现在使用估算值存入，要么等待首次 PoC 完成后再使用精确数据存入。

无法提前知道您的 PoC 权重 —— 它由您的硬件、网络当前规模和每个模型的系数决定。

**选项 A — 现在存入（从第 1 个周期起获得全权重）。** 查看网络当前的权重分布，并存入足够覆盖上限的金额。您的节点在首次 PoC 时已具备抵押金。

```bash
export NODE_URL="<seed_api_url from server's config.env>"   # e.g. http://node2.gonka.ai:8000
export CHAIN_ID="gonka-mainnet"

PARAMS=$(curl -s "$NODE_URL/chain-api/productscience/inference/inference/params")
BASE_WEIGHT_RATIO=$(echo "$PARAMS" | jq -r '.params.collateral_params.base_weight_ratio
  | (.value | tonumber) * pow(10; .exponent | tonumber)')
COLLATERAL_PER_UNIT=$(echo "$PARAMS" | jq -r '.params.collateral_params.collateral_per_weight_unit
  | (.value | tonumber) * pow(10; .exponent | tonumber)')

MAX_WEIGHT=$(curl -s "$NODE_URL/v1/epochs/current/participants" \
  | jq '[.active_participants.participants[].weight] | max')

DEPOSIT=$(printf "%.0f" "$(echo "$MAX_WEIGHT * (1 - $BASE_WEIGHT_RATIO) * $COLLATERAL_PER_UNIT * 2" | bc -l)")
echo "Recommended deposit (covers network max with 2x buffer): ${DEPOSIT} ngonka"
```

公式为 `MAX_WEIGHT × (1 − BASE_WEIGHT_RATIO) × COLLATERAL_PER_UNIT × 2`：仅需为权重中符合抵押资格的部分提供支持（其余部分作为基础权重授予），`× 2` 是推荐的安全缓冲。所有参数均从链上读取，因此若治理更新参数，脚本仍保持正确。

> **为何使用 2× 缓冲？** PoC 权重在各周期间波动（网络归一化、模型系数、上限、惩罚）。协议**不会**自动补充：如果您的抵押金在下一个周期边界时不足以覆盖实际权重，您将无声地获得更少权重，直至补充更多抵押金 —— 至少损失一个周期的全部奖励。超额抵押金不会丢失：它保留在模块中，可通过 `withdraw-collateral` 后续提取。

**选项 B — 等待首次 PoC，然后精确存入（损失一个周期的 20% 权重）。** 现在跳过此步骤，等待首次 PoC 阶段完成（每约 24 小时），然后在 `$NODE_URL/v1/epochs/current/participants` 查看您的实际权重，并使用您自己的权重替换上述脚本中的 `MAX_WEIGHT` 重新运行。从第二个周期开始，您的节点将以全权重运行。

从您的账户密钥存入抵押金（始终使用 `ngonka`）：

```bash
./inferenced tx collateral deposit-collateral ${DEPOSIT}ngonka \
  --from gonka-account-key \
  --keyring-backend file \
  --node $NODE_URL/chain-rpc/ \
  --chain-id $CHAIN_ID \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka
```

验证：

```bash
MY_ADDR=$(./inferenced keys show gonka-account-key -a --keyring-backend file)
curl -s "$NODE_URL/chain-api/productscience/inference/collateral/collateral/$MY_ADDR" | jq
```

存款是累加的 —— 若您的权重增长，可稍后使用另一个 `deposit-collateral` 补充。要释放未使用的抵押金，请使用 `withdraw-collateral`（需经历解绑期，默认 1 个周期）。

有关 slashing、提取和参数调优的详细信息，请参阅 [抵押金文档](https://gonka.ai/host/collateral/)。

## 可选：PoC委托与拒绝 {#optional-poc-delegation-and-refusal}

在您的主机已注册、ML运营密钥已授权，并且您能[验证](#verify-node-status)参与状态后使用本节——通常在您的**本地机器**上使用**账户（冷）密钥**（`gonka-account-key`）进行操作。此处内容并非启动容器所必需；仅当您**不**在自己的GPU上运行所有治理批准的模型，而必须**委托**PoC投票给其他参与者、**拒绝**委托或与`params`对比时间时适用。

对于每个`model_id`，您要么运行模型（PoC由您的系统提交），要么链上信号。**委托**是当您信任运行该模型的主机时的常见选择；**拒绝**是明确的退出选项。背景：[多模型PoC——主机操作指南](./multi_model_poc.md)。

将`NODE`设置为任意同步的链RPC（模式与`grant-ml-ops-permissions`相同：从`config.env`获取种子API URL，并附加`/chain-rpc/`）。

```bash
export NODE="<PUBLIC_CHAIN_RPC>"   # e.g. http://node2.gonka.ai:8000/chain-rpc/
export CHAIN_ID="gonka-mainnet"
export KEY="gonka-account-key"
export KEYRING_BACKEND="file"
```

检查治理参数（惩罚、`penalty_start_epoch`等）：

```bash
./inferenced query inference params --node "$NODE" -o json
```

**检查您的PoC委托/拒绝/意向状态**（所有模型）：

```bash
MY_ADDR="$(./inferenced keys show "$KEY" -a --keyring-backend "$KEYRING_BACKEND")"
./inferenced query inference poc-delegation "$MY_ADDR" --node "$NODE" -o json
```

**委托**——将您对该模型PoC验证的权重附加到`DELEGATEE`（他们的`gonka1…`地址）。以MiniMax为例：

```bash
MODEL="MiniMaxAI/MiniMax-M2.7"
DELEGATEE="gonka1xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

./inferenced tx inference set-poc-delegation "$MODEL" "$DELEGATEE" \
  --from "$KEY" \
  --node "$NODE" \
  --chain-id "$CHAIN_ID" \
  --keyring-backend "$KEYRING_BACKEND" \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka \
  -y
```

以DeepSeek为例（例如，您仅在自己的GPU上运行MiniMax）：

```bash
MODEL="deepseek-ai/DeepSeek-V4-Flash-0731"
DELEGATEE="gonka1xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

./inferenced tx inference set-poc-delegation "$MODEL" "$DELEGATEE" \
  --from "$KEY" \
  --node "$NODE" \
  --chain-id "$CHAIN_ID" \
  --keyring-backend "$KEYRING_BACKEND" \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka \
  -y
```

**清除**某个模型的委托：

```bash
MODEL="deepseek-ai/DeepSeek-V4-Flash-0731"

./inferenced tx inference set-poc-delegation "$MODEL" "" \
  --from "$KEY" \
  --node "$NODE" \
  --chain-id "$CHAIN_ID" \
  --keyring-backend "$KEYRING_BACKEND" \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka \
  -y
```

**拒绝**某个模型的委托（链上明确的“否”）。对您未运行的**符合条件**的模型使用此操作（例如GLM-5.3-Flash或DeepSeek，若您仅提供MiniMax）。常规拒绝/遗漏惩罚仅适用于符合条件的组。

```bash
MODEL="deepseek-ai/DeepSeek-V4-Flash-0731"

./inferenced tx inference refuse-poc-delegation "$MODEL" \
  --from "$KEY" \
  --node "$NODE" \
  --chain-id "$CHAIN_ID" \
  --keyring-backend "$KEYRING_BACKEND" \
  --gas auto \
  --gas-adjustment 2.0 \
  --gas-prices 1ngonka \
  -y
```

`declare-poc-intent`主要适用于**新模型引导**窗口；参见[GLM-5.3-Flash引导](./glm-bootstrap.md)和[DeepSeek V4 Flash引导](./deepseek-bootstrap.md)。更多命令和边缘情况：[多模型PoC——主机操作指南](./multi_model_poc.md#copy-paste-setup-commands)。

## 停止并清理您的节点

### 如何停止您的节点

检查您当前所处的纪元。打开URL：[http://node1.gonka.ai:8000/api/v1/epochs/latest](http://node1.gonka.ai:8000/api/v1/epochs/latest)（您也可以使用任何其他活跃参与者的URL）。

在响应中查找：
```
"latest_epoch": {
    "index": 88,
    ...
}
```

记下您的节点最后工作的纪元索引。

在同一JSON响应中查找：
```
"next_epoch_stages": {
  ...
  "claim_money": <block_number>
}
```
此区块号表示您可申领奖励的区块之后。但请注意，您现在应立即禁用每个ML节点（无需等待此区块再禁用您的ML节点）。

禁用每个ML节点。

```
curl -X POST http://<api_node_static_ip>:<admin_port>/admin/v1/nodes/<id>/disable
```
等待下一个纪元。不要立即停止网络节点或ML节点。禁用标志仅在下一个纪元开始后生效。

保持网络节点在线并同步，它应自动处理奖励申领。
要检查您的最新奖励是否已申领，在`claim_money`区块后运行以下命令（将`<YOUR_ADDRESS>`和`<EPOCH>`替换为您的实际值）：
```
inferenced query inference show-epoch-performance-summary <EPOCH> <YOUR_ADDRESS> --node http://node1.gonka.ai:8000/chain-rpc/ --output json
```
示例： 
```
Output:
{
  "epochPerformanceSummary": {
    "epoch_index": "87",
    "participant_id": "<YOUR_ADDRESS>",
    "missed_requests": "1",
    "rewarded_coins": "123456",
    "claimed": true
  }
}
```
如果结果显示`claimed = true`，您的奖励已成功申领。
如果显示`false`，请继续手动申领步骤。

!!! note "手动申领奖励（如需）"
    运行：
    ```
    curl -X POST http://localhost:9200/admin/v1/claim-reward/recover \
     -H "Content-Type: application/json" \
     -d '{"force_claim": true}'
    ```

验证移除与权重。如果您禁用了所有节点，则您的参与者应不再出现在活跃参与者列表中。如果您仍能看到自己的参与者，说明网络仍期望您参与当前纪元，若此时禁用节点，您可能错过推理，影响声誉。

确保您位于`gonka/deploy/join`文件夹中。要停止所有运行的容器：
```
docker compose -f docker-compose.yml -f docker-compose.mlnode.yml down
```
这将停止并移除`docker-compose.yml`和`docker-compose.mlnode.yml`文件中定义的所有服务，除非显式配置，否则不会删除卷或数据。

### 如何清理您的节点（完全重置）

如果您想完全重置节点并移除所有数据（用于重新部署或迁移），请使用以下清理步骤。

1. 要清理缓存并从头开始，删除本地`.inference`和`.dapi`文件夹（推理运行时缓存和身份）：
```bash
rm -rf .inference .dapi .tmkms
```

2. （可选）清除模型权重缓存：
```bash
rm -rf $HF_HOME
```

!!! note 
    删除 `$HF_HOME` 将需要从 Hugging Face 重新下载大型模型文件或重新挂载 NFS 缓存。

    **需要帮助？** 请访问 [常见问题页面](https://gonka.ai/FAQ/) 查找答案，或加入 [Discord 服务器](https://discord.gg/REcpeYc7P7) 获取有关一般问题、技术问题或安全问题的帮助。
