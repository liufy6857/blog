---
title: "Horizon View 负载均衡 – NetScaler 11"
date: 2015-07-08T17:26:31
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "NetScaler", "负载均衡", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 8
aliases:
---
使用此过程对 Horizon View Connection Server、Horizon View Security Server 和/或 VMware Access Point 进行负载均衡。

- 概述
  - Horizon 服务器/设备
  - 协议/端口
  - Horizon 7 Origin Check
- 负载均衡监视器
- 负载均衡服务器
- 负载均衡服务
  - 概述
  - 配置摘要
  - TCP 443
  - 其他端口
- 负载均衡虚拟服务器
- 持久性组
- CLI 命令
- Horizon 配置

<a id="overview"></a>

### 概述

<a id="servers"></a>

#### 服务器/设备

VMware 为 Horizon 提供了两种远程访问解决方案：

- [Access Point](https://www.carlstalhood.com/vmware-unified-access-gateway/)
- [Security Server](https://www.carlstalhood.com/vmware-horizon-7-security-server/)

相比 Security Server，Access Point 更受青睐，原因如下：

- 无需与内部 Connection Server 配对。这简化了配置。
- 使用 Linux 设备而非 Windows 服务器。
- 认证可以卸载到 Access Point，包括：智能卡、RSA 和 RADIUS。

如果使用 Access Point 而不是 Security Server，那么在高度可用的 Horizon 基础设施中你将拥有以下机器：

- **两台内部 Connection Server** – 需要在内部 VIP 上进行负载均衡。内部用户连接到内部 VIP。
- **两台 DMZ Access Point 设备** – 需要在 DMZ VIP 上进行负载均衡。外部用户连接到 DMZ VIP。Access Point 连接到内部 VIP。

  ![](img_001.webp)

如果使用 Security Server 而不是 Access Point，典型的 Horizon 基础设施至少会有六台 Connection Server：

- **两台内部 Connection Server** – 需要在内部 VIP 上进行负载均衡。内部用户连接到内部 VIP。
- **两台 DMZ Security Server** – 需要在 DMZ VIP 上进行负载均衡。外部用户连接到 DMZ VIP。每台 Security Server 直接连接到一台“配对”的 Connection Server。
- DMZ Security Server 与**另外两台内部“配对” Connection Server** 配对。无需对内部配对 Connection Server 进行负载均衡，但我们需要监控它们。

  ![](img_002.webp)

由于 Security Server 与 Connection Server 配对，你需要配置负载均衡监视器，以便在配对的 Connection Server 无法访问时禁用该 Security Server。由于 Access Point 不与 Connection Server 配对，因此不需要这种特殊的监控配置。

<a id="protocols"></a>

#### 协议/端口

Horizon 7 引入了新的 Blast Extreme 协议。VMware 技术白皮书 [Blast Extreme Display Protocol in Horizon 7](https://techzone.vmware.com/resource/blast-extreme-display-protocol-vmware-horizon-7)。

对于 VMware Access Point，Blast Extreme 仅需要 TCP 和 UDP 443。Horizon 7 中的 HTML Access 也使用 Blast Extreme 协议（TCP/UDP 443）。如果 VMware Access Point 仅使用 Blast Extreme，那么所需端口数量最少，负载均衡配置也会简化。以下是仅使用 Blast Extreme 的 Access Point 的典型负载均衡端口需求：

- TCP 443
- UDP 443

注意：默认情况下 UDP 处于禁用状态，但可以通过 Blast GPO 设置启用。

对于 View Security Server 且仅使用 Blast Extreme 协议的情况，需要以下负载均衡端口。注意：Access Point 支持 443 端口共享，但 Security Server 不支持。

- TCP 443
- TCP 8443
- UDP 8443

注意：默认情况下 UDP 处于禁用状态，但可以通过 Blast GPO 设置启用。

对于所有不使用 Blast Extreme 的其他配置（PCoIP、HTML Blast），必须对以下端口进行负载均衡：

- TCP 443
- TCP 4172
- UDP 4172
- TCP 8443

如果你仅对内部 Connection Server 进行负载均衡，并且 Secure Gateway 已禁用，那么唯一需要负载均衡的端口是：

- TCP 443

VMware 要求服务器持久性跨越多个负载均衡端口号生效。如果用户在 TCP 443 上被负载均衡到某一台 View Connection Server，那么 UDP 4172 上的连接必须转到同一台 View Connection Server。通常负载均衡持久性仅适用于单个端口号，因此 443 上选择的服务器不会用于 4172 连接。但在 NetScaler 中，你可以配置 **Persistency Group（持久性组）**，以便在多个负载均衡 vServer（不同端口号）之间使用单一的持久性。在 F5 中，你配置的是 **Match Across**。

另请参阅 VMware Communities 上 Mark Benson 撰写的 [Load Balancing with Access Point](https://communities.vmware.com/docs/DOC-32792) 💡

本主题主要关注 NetScaler GUI 配置。或者，你可以直接跳到 CLI 命令部分。

<a id="checkorigin"></a>

### Horizon 7 Origin Check

Horizon 7 可能不接受你的负载均衡 DNS 名称，除非它与 Connection Server 的 Secure Tunnel 配置中配置的名称相同。你可以按照 VMware 2144768 [Accessing the Horizon View Administrator page displays a blank error window in Horizon 7](https://kb.vmware.com/s/article/2144768) 中的说明禁用 Origin Check 来更改此行为。注意：对于 Access Point，此配置几乎是必需的，因为 Connection Server 上的 Secure Tunnel 已禁用。

![](img_003.webp)

<a id="monitors"></a>

### 负载均衡监视器

用户通过多个端口（TCP 443、UDP 443、TCP 8443、UDP 8443、TCP 4172 和 UDP 4172）连接到 Connection Server、Security Server 和 [Access Point](https://www.carlstalhood.com/vmware-unified-access-gateway/) 设备。用户最初连接到 TCP 端口 443，然后被重定向到同一台服务器/设备上最初用于 TCP 443 连接的其他端口之一。如果同一台服务器/设备上 TCP 443 正常但 UDP 4172 已宕，那么你很可能也希望将 TCP 443 一并标记为失效。为此，可为每个端口创建监视器，并将所有监视器绑定到 TCP 443 服务。这样只要任一监视器失效，TCP 443 也会被标记为失效。

注意：Horizon View 6.2.1 及更高版本中已禁用 TLS 1.0。如果你的 NetScaler 在后端支持 TLS 1.2，那么这不是问题。后端 TLS 1.2 在 NetScaler MPX/SDX 10.5 build 58 中加入，在 NetScaler VPX 11.0 build 65 中加入。对于较旧的 NetScaler 版本，你需要在 Horizon 中[启用 TLS 1.0](https://docs.vmware.com/en/VMware-Horizon-6/index.html#com.vmware.horizon-view.security.doc/GUID-134A15A5-3D57-43D2-91C3-CCCCDDC65E7C.html)（以及 [HTML Blast](https://docs.vmware.com/en/VMware-Horizon-6/index.html#com.vmware.horizon-view.security.doc/GUID-37F50EEE-009B-469F-8282-3729F967DAF4.html)），否则监视器将无法工作。

在 NetScaler VPX 11.0 build 64 中，附加到 SSL_BRIDGE 服务的安全 HTTP 监视器会尝试使用 TLS 1.2 而不是 TLS 1.0。要解决此问题，请运行 `set ssl parameter -svctls1112disable enable -montls1112disable enable`，详见 CTX205578 [Back-End Connection on TLS 1.1/1.2 from NetScaler to IIS Servers Break](https://support.citrix.com/article/CTX205578)。

#### SSL 监视器

1. 在左侧展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Monitors**。

   ![](img_004.webp)

2. 在右侧单击 **Add**。

   ![](img_005.webp)

3. 将其命名为 **Horizon-SSL** 或类似名称。
4. 将 **Type** 下拉菜单更改为 **HTTP-ECV**。

   ![](img_006.webp)

5. 在 **Standard Parameters** 选项卡的 **Destination Port** 字段中输入 **443**。

   ![](img_007.webp)

6. 向下滚动并勾选 **Secure** 旁边的复选框。

   ![](img_008.webp)

7. 在 **Special Parameters** 选项卡的 **Send String** 部分输入 `GET /broker/xml`
8. 在 **Receive String** 部分输入 `clientlaunch-default`
9. 向下滚动并单击 **Create**。

   ![](img_009.webp)

#### PCoIP 监视器

1. 在右侧单击 **Add**。

   ![](img_005.webp)

2. 将其命名为 **Horizon-PCoIP** 或类似名称。
3. 将 **Type** 下拉菜单更改为 **TCP**。

   ![](img_010.webp)

4. 在 **Standard Parameters** 选项卡的 **Destination Port** 字段中输入 **4172**。

   ![](img_011.webp)

5. 向下滚动并单击 **Create**。

   ![](img_012.webp)

#### Blast 监视器

1. 在右侧单击 **Add**。

   ![](img_005.webp)

2. 将其命名为 **Horizon-Blast** 或类似名称。
3. 将 **Type** 下拉菜单更改为 **TCP**。

   ![](img_013.webp)

4. 在 **Standard Parameters** 选项卡的 **Destination Port** 字段中输入 **8443**。

   ![](img_014.webp)

5. 向下滚动并单击 **Create**。

   ![](img_012.webp)

#### 配对的 Connection Server 监视器

**注意**：本节步骤不适用于 Access Point 或内部 Connection Server。

View Security Server 与 View Connection Server 配对。如果配对的 View Connection Server 宕机，那么我们可能应该停止将用户发送到相应的 View Security Server。让我们创建一个包含特定 IP 地址的监视器。

1. 右键单击现有的 **Horizon-SSL** 监视器并单击 **Add**。

   ![](img_015.webp)

2. 通常监视器没有定义 Destination IP，这意味着它使用其所绑定服务的 IP 地址。但这里我们打算将此监视器绑定到 View Security Server，却需要它监控配对的不同 IP 地址的 View Connection Server。输入*配对*的 View Connection Server 的 IP 地址。然后重命名监视器，使其包含 View Connection Server 名称。单击 **Create**。

   ![](img_016.webp)

3. 由于我们在监视器中嵌入了 IP 地址，因此必须为每个配对的 Connection Server IP 创建单独的监视器。再创建一个监视器，指定另一台配对的 Connection Server 的 IP。单击 **Create**。

   ![](img_017.webp)

<a id="servers"></a>

### 负载均衡服务器

为 DMZ Security Server、DMZ Access Point 设备和内部非配对 Connection Server 创建 Server 对象。不要为配对 Connection Server 创建 Server 对象。

1. 在左侧展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Servers**。

   ![](img_018.webp)

2. 在右侧单击 **Add**。

   ![](img_019.webp)

3. 输入描述性服务器名称，通常与实际服务器名称一致。
4. 输入 Access Point、Horizon Connection Server 或 Horizon Security Server 的 IP 地址。
5. 输入注释以描述该服务器。单击 **Create**。

   ![](img_020.webp)

6. 继续添加 Access Point、Horizon Connection Server 和/或 Horizon Security Server。

   ![](img_021.webp)

<a id="svcgrps"></a>

### 负载均衡服务

<a id="svcoverview"></a>

#### 概述

服务（Services）与服务组（Service Groups）：

- 对于 **Security Server**，如果配对的 Connection Server 宕机，那么我们也需要 Security Server 一并宕机。绑定到 Security Server 的监视器之一包含配对 Connection Server 的 IP 地址。由于每台 Security Server 与不同的 Connection Server 配对，这意味着每台 Security Server 都有唯一的监控配置。这导致我们无法将多台 Security Server 添加到单个 Service Group，因为整个 Service Group 只能有一种监视器配置。因此，应为每台 Security Server 创建单独的 Service（多个端口号）。
  - 每个服务器的单独服务仅对 TCP 443 是必需的。其他端口可以使用服务组。
- 对于 **Access Point**，没有特殊的监控配置，因此这些设备可以添加到 Service Group（每个端口号一个）。
- 对于**内部 Connection Server**（非配对），没有特殊的监控配置，因此这些设备可以添加到一个 Service Group。内部 Connection Server 通常只需要对 TCP 443 进行负载均衡。

对于内部 Connection Server（不是配对服务器），负载均衡监控非常简单：

- 为 SSL 443 创建服务组。
- 要验证服务器可用性，监控同一台服务器上的 TCP 443 端口。
- 如果隧道已禁用，则内部用户直接连接到 View Agent，内部 Connection Server 上不使用 UDP/TCP 4172 和 TCP 8443。无需为这些端口创建服务组和监视器。

Security Server 和 Access Point 设备更为复杂：

- 对于通过 Access Point 的 **Blast Extreme** 协议，如果未启用 UDP，则只需要 TCP 443 的服务。如果启用了 UDP，则还需要 UDP 443 的负载均衡服务。
- 对于通过 View Security Server 的 **Blast Extreme** 协议，如果未启用 UDP，则只需要 TCP 443 和 TCP 8443 的服务。如果启用了 UDP，则还需要 UDP 8443 的负载均衡服务。
- 对于 **PCoIP** 协议，所有流量最初都通过 TCP 443 连接。然后 Horizon 客户端连接到同一 Security Server 或 Access Point 上的 UDP 4172。如果 4172 宕机，则 443 也应被标记为宕机。为每个端口绑定监视器到 TCP 443 服务。如果任何监视器失败（例如 4172 宕机），则 TCP 443 被标记为宕机，NetScaler 将不再转发流量到该特定服务器/设备上的 TCP 443。
- 每台 Security Server 与一台内部 Connection Server 配对。如果内部 Connection Server 宕机，则 Security Server 应被标记为宕机。这需要为每台 Security Server 配置自定义监视器。Access Point 不存在此问题。

<a id="svcsummary"></a>

#### 负载均衡服务配置摘要

摘要分为 PCoIP 与 Blast Extreme，以及 View Security Server 与 Access Point。如果同时使用 PCoIP 和 Blast Extreme，请合并它们的配置。

**两台用于 Blast Extreme 的 Access Point**：如果它们命名为 VAP01 和 VAP02，则 Horizon 7（无 PCoIP）中 Blast Extreme 的负载均衡服务配置摘要如下（向下滚动查看详细配置）：

- Service Group，Protocol = SSL_BRIDGE
  - Members = VAP01 和 VAP02
  - Port = 443
  - Monitor = SSL (443)
- Service Group，Protocol = UDP（仅在启用 Blast Extreme UDP 时才需要此服务组）
  - Members = VAP01 和 VAP02
  - Port = 443
  - Monitor = SSL (443) 或 ping

**两台用于 PCoIP 协议的 Access Point**：如果它们命名为 VAP01 和 VAP02，则 PCoIP 的负载均衡服务配置摘要如下（向下滚动查看详细配置）：

- Service Group，Protocol = SSL_BRIDGE
  - Members = VAP01 和 VAP02
  - Port = 443
  - Monitor = SSL (443)
- Service Group，Protocol = TCP
  - Members = VAP01 和 VAP02
  - Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service Group，Protocol = UDP
  - Members = VAP01 和 VAP02
  - Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service Group，Protocol = SSL_BRIDGE
  - Members = VAP01 和 VAP02
  - Port = 8443
  - Monitor = Blast (8443)
- Service Group，Portocol = UDP
  - Members = VAP01 和 VAP02
  - Port = 8443
  - Monitor = Blast (8443)

**两台用于 Blast Extreme 的 Security Server**：如果它们命名为 VSS01 和 VSS02，则 Horizon 7（无 PCoIP）中 Blast Extreme 的负载均衡服务配置摘要如下（向下滚动查看详细配置）：

- Service Group，Protocol = SSL_BRIDGE
  - Members = VSS01 和 VSS02
  - Port = 443
  - Monitor = SSL (443)
- Service Group，Protocol = SSL_BRIDGE
  - Members = VSS01 和 VSS02
  - Port = 8443
  - Monitor = Blast (8443)
- Service Group，Protocol = UDP（仅在启用 Blast Extreme UDP 时才需要此服务组）
  - Members = VSS01 和 VSS02
  - Port = 8443
  - Monitor = SSL (443) 或 ping

**两台使用 PCoIP 的 View Security Server**：如果 View Security Server 命名为 VSS01 和 VSS02，则 PCoIP 的负载均衡服务配置摘要如下（向下滚动查看详细配置）：

- Server = VSS01，Protocol = SSL_BRIDGE，Port = 443
  - Monitors = PCoIP (TCP 4172)、SSL (443) 和 Blast (8443)
  - Monitor = SSL (443)，用于配对的 View Connection Server VCS01。
- Server = VSS02，Protocol = SSL_BRIDGE，Port = 443
  - Monitors = PCoIP (TCP 4172)、SSL (443) 和 Blast (8443)
  - Monitor = SSL (443)，用于配对的 View Connection Server VCS02。
- Service Group，Protocol = UDP
  - Members = VSS01 和 VSS02
  - Port = 443
  - Monitor = SSL (443) 或 ping
- Service Group，Protocol = TCP
  - Members = VSS01 和 VSS02
  - Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service Group，Protocol = UDP
  - Members = VSS01 和 VSS02
  - Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service Group，Protocol = SSL_BRIDGE
  - Members = VSS01 和 VSS02
  - Port = 8443
  - Monitor = Blast (8443)
- Service Group，Portocol = UDP
  - Members = VSS01 和 VSS02
  - Port = 8443
  - Monitor = Blast (8443)

#### TCP 443 负载均衡服务

以下是 TCP 443 Horizon 负载均衡服务的通用说明。这些说明详细介绍了更复杂的 Security Server 配置，因为每台 Security Server 都需要监控其配对的 Connection Server。如果你负载均衡的是 Access Point 或内部 Connection Server，可以配置 Service Group 而不是单独的服务。有关你的具体配置，请参阅上面的配置摘要。

1. 在左侧展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Services**。

   ![](img_022.webp)

2. 在右侧单击 **Add**。

   ![](img_023.webp)

3. 为 Service 命名一个描述性名称（例如 svc-VSS01-SSL）。
4. 将选项更改为 **Existing Server**，并选择你之前创建的 Access Point、Security Server 或内部（非配对）Connection Server。
5. 将 **Protocol** 更改为 **SSL_BRIDGE**，然后单击 **OK**。

   ![](img_024.webp)

6. 在左侧的 **Monitors** 部分，单击显示 **1 Service to Load Balancing Monitor Binding** 的位置。

   ![](img_025.webp)

7. 忽略当前监视器，单击 **Add Binding**。

   ![](img_026.webp)

8. 单击 **Click to select** 旁边的箭头。

   ![](img_027.webp)

9. 选择 **Horizon-SSL** 监视器并单击 **Select**。

   ![](img_028.webp)

10. 然后单击 **Bind**。

    ![](img_029.webp)

11. 如果你通过 View Security Server 或 Access Point 对 PCoIP 进行负载均衡，还需添加 PCoIP Secure Gateway (4172) 和 Blast Secure Gateway (8443) 的监视器。如果 4172 或 8443 失败，则 443 需要标记为 DOWN。

    ![](img_030.webp)

    ![](img_031.webp)

12. 如果这是 Security Server，还需添加包含配对 Connection Server IP 地址的监视器。如果配对的 Connection Server 宕机，则 Security Server 需要标记为 DOWN，以便 NetScaler 停止向该 Security Server 发送连接。

    ![](img_032.webp)

13. **Last Response** 应显示 **Success**。如果你为该 Service 绑定了多个监视器，则只有当所有监视器都成功时，成员才会处于 UP 状态。右上角有一个刷新按钮。完成后单击 **Close**。
14. 然后单击 **Done**。

    ![](img_033.webp)

15. 右键单击第一个服务并单击 **Add**。

    ![](img_034.webp)

16. 更改名称以匹配第二台 Horizon Server 或 Access Point。
17. 选择 **Existing Server**，并使用 **Server** 下拉菜单选择第二台 Horizon Server。
18. 其余配置与第一台服务器相同。单击 **OK**。

    ![](img_035.webp)

19. 你需要再次配置监视器。除了配对 View Connection Server 的监控之外，它们与第一台服务器相同。完成后单击 **Done**。

    ![](img_036.webp)

    ![](img_037.webp)

#### 其他端口负载均衡服务

以下是其余 Horizon 服务的通用说明。这些说明使用 Service Group，但你也完全可以改为添加 Service。有关你的具体配置，请参阅上面的摘要。

1. 在左侧转到 **Traffic Mgmt > Load Balancing > Service Groups**。

   ![](img_038.webp)

2. 在右侧单击 **Add**。

   ![](img_039.webp)

3. 将其命名为 **svcgrp-Horizon-UDP443** 或类似名称。UDP 443 用于 Horizon 7 中通过 Access Point 的 Blast Extreme。如果使用 View Security Server，名称应为 **svcgrp-Horizon-UDP8443**。
4. 将 **Protocol** 更改为 **UDP**。单击 **OK**。

   ![](img_040.webp)

5. 单击显示 **No Service Group Member** 的位置。

   ![](img_041.webp)

6. 将选项更改为 **Server Based**，然后单击 **Click to select**。

   ![](img_042.webp)

7. 选择多台 Security Server 或多台 Access Point，然后单击 **Select**。

   ![](img_043.webp)

8. 如果是 Access Point，输入 **443** 作为 **Port**。如果是 View Security Server，输入 **8443** 作为端口。单击 **Create**。

   ![](img_044.webp)

9. 单击 **OK**。

   ![](img_045.webp)

10. 在右侧的 **Advanced Settings** 列中添加 **Monitors** 部分。

    ![](img_046.webp)

11. 单击显示 **No Service Group to Monitor Binding** 的位置。

    ![](img_047.webp)

12. 单击以选择。
13. 选择 **Horizon-SSL** 监视器，单击 **Select**，然后单击 **Bind**。

    ![](img_048.webp)

14. 单击 **Done**。
15. 为 TCP 4172 上的 PCoIP 添加另一个 Service Group。
  1. Name = **svcgrp-Horizon-PCoIPTCP** 或类似名称。
  2. Protocol = **TCP
     ![](img_049.webp)**
  3. Members = 多台 Security Server 或多台 Access Point。
  4. Port = **4172**。

     ![](img_050.webp)

  5. Monitors = **Horizon-PCoIP**。如有需要，可以添加其他监视器。

     ![](img_051.webp)

16. 为 UDP 4172 上的 PCoIP 添加另一个 Service Group。
  1. Name = **svcgrp-Horizon-PCoIPUDP** 或类似名称。
  2. Protocol = **UDP
     ![](img_052.webp)**
  3. Members = 多台 Security Server 或多台 Access Point
  4. Port = **4172**。

     ![](img_053.webp)

  5. Monitors = **Horizon-PCoIP**。如有需要，可以添加其他监视器。

     ![](img_054.webp)

17. 为 SSL_BRIDGE 8443 添加另一个 Service Group。
  1. Name = **svcgrp-Horizon-TCP8443** 或类似名称。
  2. Protocol = **SSL_BRIDGE
     ![](img_055.webp)**
  3. Members = 多台 Security Server 或多台 Access Point
  4. Port = **8443**。

     ![](img_056.webp)

  5. Monitors = **Horizon-Blast**。如有需要，可以添加其他监视器。

     ![](img_057.webp)

18. 如果你还未执行此操作，为 UDP 8443 添加另一个 Service Group（Horizon 7 中的 Blast Extreme）。
  1. Name = **svcgrp-Horizon-UDP8443** 或类似名称。
  2. Protocol = **UDP**![](img_058.webp)
  3. Members = 多台 Security Server 或多台 Access Point
  4. Port = **8443**。

     ![](img_056.webp)

  5. Monitors = **Horizon-Blast**。如有需要，可以添加其他监视器。

     ![](img_057.webp)

19. 这五个服务组看起来应该类似这样：

    ![](img_059.webp)

<a id="vservers"></a>

### 负载均衡虚拟服务器

为内部和 DMZ 分别创建独立的负载均衡 vServer。

- 内部 VIP 对非配对的内部 Connection Server 进行负载均衡。Access Point 设备也使用此 VIP 访问内部 Connection Server。
- DMZ VIP 对 Security Server 或 Access Point 设备进行负载均衡。

*配对*的 View Connection Server 不需要进行负载均衡。

对于内部 Connection Server，你只需要 SSL_BRIDGE 443 的负载均衡器。如果隧道已禁用，则不需要其他端口（UDP/TCP 4172 和 SSL_BRIDGE 8443）的负载均衡器。

不过，Security Server 和 Access Point 侦听更多端口，因此需要为每个端口号配置单独的负载均衡器。以下是它们的 Virtual Server 摘要，所有 Virtual Server 都侦听同一 IP 地址。根据所配置的协议，你可能不需要所有这些 Virtual Server。

- SSL_BRIDGE 443 上的 Virtual Server – 绑定两个 Horizon SSL_BRIDGE 443 Service。
- UDP 443 上的 Virtual Server（Horizon 7）– 绑定 UDP 443 service group。
- UDP 4172 上的 Virtual Server – 绑定 PCoIPUDP service group。
- TCP 4172 上的 Virtual Server – 绑定 PCoIPTCP service group。
- SSL_BRIDGE 8443 上的 Virtual Server – 绑定 SSL_BRIDGE 8443 service group。
- UDP 8443 上的 Virtual Server（Horizon 7）– 绑定 UDP 8443 service group。

执行以下操作来创建 Virtual Server：

1. 在左侧 **Traffic Management** > **Load Balancing** 下，单击 **Virtual Servers**。

   ![](img_060.webp)

2. 在右侧单击 **Add**。

   ![](img_061.webp)

3. 将其命名为 **Horizon-SSL-LB** 或类似名称。
4. 将 *Protocol* 更改为 **SSL_BRIDGE**。
5. 指定一个新的 VIP。此 VIP 将用于所有 Virtual Server。
6. 输入 **443** 作为 Port。
7. 单击 **OK**。

   ![](img_062.webp)

8. 在左侧的 **Services and Service Groups** 部分，单击显示 **No Load Balancing Virtual Server Service Binding** 的位置。

   ![](img_063.webp)

9. 单击 **Click to select** 旁边的箭头。

   ![](img_064.webp)

10. 选择两个 **View-SSL** Service 并单击 **Select**。

    ![](img_065.webp)

11. 单击 **Bind**。

    ![](img_066.webp)

12. 单击 **Continue**。

    ![](img_067.webp)

13. 然后单击 **Done**。持久性将在稍后配置。

    ![](img_068.webp)

14. 如果这是 Horizon 7，并且这是 Access Point，则为 UDP 443 创建另一个负载均衡 Virtual Server：
  1. 与 TCP 443 负载均衡器相同的 VIP。
  2. Protocol = UDP，Port = 443

     ![](img_069.webp)

  3. Service Group Binding = UDP 443 Service Group

     ![](img_070.webp)

15. 如果这是 Security Server 或 Access Point，则为 PCoIP UDP 4172 创建另一个负载均衡 Virtual Server：
  1. 与 443 负载均衡器相同的 VIP。
  2. Protocol = UDP，Port = 4172

     ![](img_071.webp)

  3. Service Group Binding = PCoIP UDP Service Group。

     ![](img_072.webp)

16. 如果这是 Security Server 或 Access Point，则为 PCoIP TCP 4172 创建另一个负载均衡 Virtual Server：
  1. 与 443 负载均衡器相同的 VIP。
  2. Protocol = TCP，Port = 4172

     ![](img_073.webp)

  3. Service Group Binding = PCoIP TCP Service Group

     ![](img_074.webp)

17. 如果这是 Security Server 或 Access Point，则为 SSL_BRIDGE 8443 创建另一个负载均衡 Virtual Server：
  1. 与 443 负载均衡器相同的 VIP。
  2. Protocol = SSL_BRIDGE，Port = 8443

     ![](img_075.webp)

  3. Service Group Binding = TCP 8443 SSL_BRIDGE Service Group

     ![](img_076.webp)

18. 如果这是 Security Server 或 Access Point，则为 UDP 8443 创建另一个负载均衡 Virtual Server：
  1. 与 443 负载均衡器相同的 VIP。
  2. Protocol = UDP，Port = 8443

     ![](img_077.webp)

  3. Service Group Binding = UDP 8443 SSL_BRIDGE Service Group

     ![](img_078.webp)

19. 这样就在同一 VIP 上得到了六个不同协议和端口号的 Virtual Server。

    ![](img_079.webp)

<a id="persistency"></a>

### 持久性组

对于 Security Server 和 Access Point，用户首先连接到 SSL_BRIDGE 443 并被负载均衡。随后到其他端口号的连接必须转到同一台负载均衡服务器。为此，请创建一个 Persistency Group。

对于内部 View Connection Server，你可能只有一台用于这些服务器的 SSL_BRIDGE 负载均衡器，因此可以直接在该负载均衡 vServer 上配置持久性，而不必创建 Persistency Group。但由于 Security Server 和 Access Point 在不同端口上有多个负载均衡 vServer，你需要将它们绑定到一个 Persistency Group 中。

1. 在左侧 **Traffic Management** 下展开 **Load Balancing**，然后单击 **Persistency Groups**。

   ![](img_080.webp)

2. 在右侧单击 **Add**。

   ![](img_081.webp)

3. 为 Persistency Group 命名（例如 Horizon）。
4. 将 **Persistence** 更改为 **SOURCEIP**。
5. 输入等于或大于 Horizon View Administrator 中超时时间的值，默认值为 10 小时（600 分钟）。
6. 在 **Virtual Server Name** 部分中单击 **Add**。

   ![](img_082.webp)

7. 将所有六个 Security Server / Access Point 负载均衡 Virtual Server 移到右侧。单击 **Create**。

   ![](img_083.webp)

<a id="clicommands"></a>

### CLI 命令

以下是仅使用 Blast Extreme（无 PCoIP）的两台 Access Point 最基本配置的 CLI 命令列表：

```
add server VAP01 10.2.2.187
add server VAP02 10.2.2.24
add lb monitor Horizon-SSL HTTP-ECV -send "GET /broker/xml" -recv clientlaunch-default -secure YES
add serviceGroup svcgrp-Horizon-SSL SSL_BRIDGE
add serviceGroup svcgrp-Horizon-UDP443 UDP
bind serviceGroup svcgrp-Horizon-SSL VAP01 443
bind serviceGroup svcgrp-Horizon-SSL VAP02 443
bind serviceGroup svcgrp-Horizon-SSL -monitorName Horizon-SSL
bind serviceGroup svcgrp-Horizon-UDP443 VAP01 443
bind serviceGroup svcgrp-Horizon-UDP443 VAP02 443
bind serviceGroup svcgrp-Horizon-UDP443 -monitorName Horizon-SSL
add lb vserver Horizon-SSL-LB SSL_BRIDGE 10.2.2.204 443
add lb vserver Horizon-UDP443-LB UDP 10.2.2.204 443
bind lb vserver Horizon-SSL-LB svcgrp-Horizon-SSL
bind lb vserver Horizon-UDP443-LB svcgrp-Horizon-UDP443
bind lb group Horizon Horizon-SSL-LB
bind lb group Horizon Horizon-UDP443-LB
set lb group Horizon -persistenceType SOURCEIP -timeout 600
```

以下是更复杂的 Security Server 配置的 CLI 命令列表：

```
add server VSS01 10.2.2.187
add server VSS02 10.2.2.24
add lb monitor Horizon-PCoIP TCP -destPort 4172
add lb monitor Horizon-Blast TCP -destPort 8443
add lb monitor Horizon-SSL HTTP-ECV -send "GET /broker/xml" -recv clientlaunch-default -secure YES
add lb monitor Horizon-SSL-VCS01 HTTP-ECV -send "GET /broker/xml" -recv clientlaunch-default -destIP 10.2.2.19 -destPort 443 -secure YES
add lb monitor Horizon-SSL-VCS02 HTTP-ECV -send "GET /broker/xml" -recv clientlaunch-default -destIP 10.2.2.20 -destPort 443 -secure YES
add service svc-VSS01-SSL VSS01 SSL_BRIDGE 443
add service svc-VSS02-SSL VSS02 SSL_BRIDGE 443
bind service svc-VSS02-SSL -monitorName Horizon-SSL-VCS02
bind service svc-VSS02-SSL -monitorName Horizon-SSL
bind service svc-VSS02-SSL -monitorName Horizon-Blast
bind service svc-VSS02-SSL -monitorName Horizon-PCoIP
bind service svc-VSS01-SSL -monitorName Horizon-SSL-VCS01
bind service svc-VSS01-SSL -monitorName Horizon-Blast
bind service svc-VSS01-SSL -monitorName Horizon-PCoIP
bind service svc-VSS01-SSL -monitorName Horizon-SSL
add serviceGroup svcgrp-Horizon-UDP443 UDP
add serviceGroup svcgrp-Horizon-PCoIPTCP TCP
add serviceGroup svcgrp-Horizon-PCoIPUDP UDP
add serviceGroup svcgrp-Horizon-TCP8443 SSL_BRIDGE
add serviceGroup svcgrp-Horizon-UDP8443 UDP
bind serviceGroup svcgrp-Horizon-UDP443 VSS01 443
bind serviceGroup svcgrp-Horizon-UDP443 VSS02 443
bind serviceGroup svcgrp-Horizon-UDP443 -monitorName Horizon-SSL
bind serviceGroup svcgrp-Horizon-PCoIPTCP VSS01 4172
bind serviceGroup svcgrp-Horizon-PCoIPTCP VSS02 4172
bind serviceGroup svcgrp-Horizon-PCoIPTCP -monitorName Horizon-PCoIP
bind serviceGroup svcgrp-Horizon-PCoIPUDP VSS01 4172
bind serviceGroup svcgrp-Horizon-PCoIPUDP VSS02 4172
bind serviceGroup svcgrp-Horizon-PCoIPUDP -monitorName Horizon-PCoIP
bind serviceGroup svcgrp-Horizon-TCP8443 VSS01 8443
bind serviceGroup svcgrp-Horizon-TCP8443 VSS02 8443
bind serviceGroup svcgrp-Horizon-TCP8443 -monitorName Horizon-Blast
bind serviceGroup svcgrp-Horizon-UDP8443 VSS01 8443
bind serviceGroup svcgrp-Horizon-UDP8443 VSS02 8443
bind serviceGroup svcgrp-Horizon-UDP8443 -monitorName Horizon-Blast
add lb vserver Horizon-SSL-LB SSL_BRIDGE 10.2.2.204 443
add lb vserver Horizon-UDP443-LB UDP 10.2.2.204 443
add lb vserver Horizon-PCoIPUDP-LB UDP 10.2.2.204 4172
add lb vserver Horizon-PCoIPTCP-LB TCP 10.2.2.204 4172
add lb vserver Horizon-8443TCP-LB SSL_BRIDGE 10.2.2.204 8443
add lb vserver Horizon-8443UDP-LB UDP 10.2.2.204 8443
bind lb vserver Horizon-SSL-LB svc-VSS01-SSL
bind lb vserver Horizon-SSL-LB svc-VSS02-SSL
bind lb vserver Horizon-UDP443-LB svcgrp-Horizon-UDP443
bind lb vserver Horizon-PCoIPTCP-LB svcgrp-Horizon-PCoIPTCP
bind lb vserver Horizon-PCoIPUDP-LB svcgrp-Horizon-PCoIPUDP
bind lb vserver Horizon-8443TCP-LB svcgrp-Horizon-TCP8443
bind lb vserver Horizon-8443UDP-LB svcgrp-Horizon-UDP8443
bind lb group Horizon Horizon-SSL-LB
bind lb group Horizon Horizon-UDP443-LB
bind lb group Horizon Horizon-PCoIPUDP-LB
bind lb group Horizon Horizon-PCoIPTCP-LB
bind lb group Horizon Horizon-8443TCP-LB
bind lb group Horizon Horizon-8443UDP-LB
set lb group Horizon -persistenceType SOURCEIP -timeout 600
```

<a id="viewconfig"></a>

### Horizon View 配置 – Security Server

Access Point 不需要本节内容。对于 Access Point，安全网关应被禁用，而不是启用。

1. 在 Security Server（或 Connection Server）上，请求一个与解析到负载均衡 VIP 的 FQDN 匹配的证书。

   ![](img_084.webp)

2. 确保私钥可导出。

   ![](img_085.webp)

3. 将 Friendly Name 设置为 **vdm**，并重启 View Security Server 服务。

   ![](img_086.webp)

4. 在 View Administrator 中，转到 **View Configuration > Servers**。

   ![](img_087.webp)

5. 在右侧切换到 **Security Servers** 选项卡。
6. 突出显示一台服务器并单击 **Edit**。

   ![](img_088.webp)

7. 将各 URL 更改为解析到负载均衡 VIP 的 FQDN。
8. 将 PCoIP URL 更改为 VIP。对于 View Security Server，这通常是一个 NAT 到 DMZ 负载均衡 VIP 的公网 IP。

   ![](img_089.webp)
