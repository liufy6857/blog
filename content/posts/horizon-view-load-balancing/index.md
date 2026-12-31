---
title: "Horizon View 负载均衡 – NetScaler 10.5"
date: 2015-02-24T11:25:47
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "NetScaler", "负载均衡", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 7
aliases:
---
使用此过程对 Horizon View Connection Server、Horizon View Security Server 和/或 VMware Access Point 进行负载均衡。

- 概述
- 监视器
- 服务器
- 服务
- 负载均衡虚拟服务器
- 持久性组
- Horizon View 配置

### 概述

典型的 Horizon View 安装至少包含六台连接服务器：

- **两台内部 View Connection Server** – 需要在内部 VIP 上进行负载均衡
- **两台 DMZ View Security Server** – 需要在 DMZ VIP 上进行负载均衡
- DMZ View Security Server 与**另外两台内部 View Connection Server** 配对。无需对内部配对连接服务器进行负载均衡。但是，我们确实需要监视它们。

如果您使用 [Access Point](https://www.carlstalhood.com/vmware-unified-access-gateway/) 而不是 Security Server，则会有以下机器。不需要进行服务器配对。

- **两台内部 View Connection Server** – 需要在内部 VIP 上进行负载均衡
- **两台 DMZ VMware Access Point 设备** – 需要在 DMZ VIP 上进行负载均衡

本主题重点介绍传统的 View Security Server，但可以轻松调整以适用于 Access Point 设备。区别在于 Access Point 没有配对服务器，因此无需监视配对的服务器。两种解决方案的 VIP 端口相同。

<a id="monitors"></a>

### 监视器

用户通过四个端口连接到 Horizon View Connection Server、Horizon View Security Server 和 [Access Point](https://www.carlstalhood.com/vmware-unified-access-gateway/) 设备：TCP 443、TCP 8443、TCP 4172 和 UDP 4172。用户最初连接到 443 端口，然后会被重定向到最初用于 443 连接的同一台服务器上的其他某个端口。如果其中一个端口不可用，则应将整个服务器从负载均衡中移除。为此，请为每个端口（UDP 4172 除外）创建一个监视器。

1. 在左侧，展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Monitors**。

   ![](img_001.webp)

2. 在右侧，单击 **Add**。

   ![](img_002.webp)

3. 将其命名为 **View-PCOIP** 或类似名称。
4. 将 **Type** 下拉菜单更改为 **TCP**。

   ![](img_003.webp)

5. 在 **Destination Port** 字段中，输入 **4172**。
6. 向下滚动并单击 **Create**。
7. 在右侧，单击 **Add**。

   ![](img_004.webp)

8. 将其命名为 **View-Blast** 或类似名称。
9. 将 **Type** 下拉菜单更改为 **TCP**。

   ![](img_005.webp)

10. 在 **Destination Port** 字段中，输入 **8443**。
11. 向下滚动并单击 **Create**。

    ![](img_006.webp)

12. 在右侧，单击 **Add**。

    ![](img_004.webp)

13. 将其命名为 **View-SSL** 或类似名称。
14. 将 **Type** 下拉菜单更改为 **HTTP-ECV**。

    ![](img_007.webp)

15. 在 **Destination Port** 字段中，输入 **443**。

    ![](img_008.webp)

16. 向下滚动并选中 **Secure** 旁边的复选框。

    ![](img_009.webp)

17. 在 **Special Parameters** 选项卡的 **Send String** 部分中，输入 **GET /broker/xml**/

    ![](img_010.webp)

18. 在 **Receive String** 部分中，输入 **clientlaunch-default**。
19. 向下滚动并单击 **Create**。
20. View Security Server 与 View Connection Server 配对。如果配对的 View Connection Server 不可用，那么我们可能应停止将用户发送到相应的 View Security Server。让我们创建一个包含特定 IP 地址的监视器。右键单击现有的 **View-SSL** 或 **View-SSLAdv** 监视器，然后单击 **Add**。

    ![](img_011.webp)

    ![](img_012.webp)

21. 注意：此步骤不适用于 Access Point。通常，监视器未定义任何 Destination IP，这意味着它使用其所绑定服务的 IP 地址。但是，我们打算将此监视器绑定到 View Security Server，同时需要它监视配对的 View Connection Server，后者是不同的 IP 地址。输入*配对的* View Connection Server 的 IP 地址。然后重命名该监视器，使其包含 View Connection Server 名称。

    ![](img_013.webp)

22. 注意：此步骤不适用于 Access Point。由于我们在监视器中嵌入了一个 IP 地址，因此必须为每个配对的 View Connection Server IP 创建单独的监视器。

    ![](img_014.webp)

<a id="servers"></a>

### 服务器

为 DMZ Security Server 和内部非配对 Connection Server 创建 Server Object。不要为配对的 Connection Server 创建 Server Object。

1. 在左侧，展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Servers**。

   ![](img_015.webp)

2. 在右侧，单击 **Add**。

   ![](img_016.webp)

3. 输入描述性的服务器名称，通常与实际服务器名称一致。
4. 输入 View Connection Server 或 View Security Server 的 IP 地址。
5. 输入描述服务器的注释。单击 **Create**。

   ![](img_017.webp)

6. 继续添加 View Connection Server 或 View Security Server。

   ![](img_018.webp)

<a id="svcgrps"></a>

### 服务

如果部署 View Security Server，请为 DMZ Security Server 和内部非配对 Connection Server 创建 Services Object。不要为配对的 Connection Server 创建 Services Object。

如果部署 Access Point，请为 DMZ Access Point 设备和内部 Connection Server 创建 Services Object。

每台连接服务器和安全服务器都需要单独的 Service 对象。每台 Security Server 监听多个端口号，因此每台 Security Server 将具有多个 Services Object。

对于内部 Connection Server（不是配对服务器），负载均衡监视非常简单：

- 为 SSL 443 创建服务
- 要验证服务器可用性，请监视同一服务器上的 TCP 443 端口。
- 如果禁用了隧道，则内部用户会直接连接到 View Agent，并且内部 Connection Server 上不使用 UDP/TCP 4172 和 TCP 8443。无需为这些端口创建服务和监视器。

Security Server 和 Access Point 更为复杂：

- PCoIP Secure Gateway 和 HTML Blast Secure Gateway 通常在 Security Server 和 Access Point 上启用，但通常不在内部 Connection Server 上启用。
- 所有流量最初都通过 TCP 443 连接。对于 Security Server 和 Access Point，客户端随后连接到同一台 Security Server 上的 UDP 4172 或 TCP 8443。如果 UDP 4172 或 TCP 8443 不可用，那么您可能希望确保 TCP 443 也被关闭。
- 每台 Security Server 与一台内部 Connection Server 配对。如果内部 Connection Server 不可用，则应停用该 Security Server。这不适用于 Access Point。
- 为适应这些故障场景，请将多个监视器绑定到 View Security Server 或 Access Point 的负载均衡 Service。如果任一监视器失败，NetScaler 将不再把流量转发到该特定服务器上的 443。

如果您有两台名为 VSS01 和 VSS02 的 View Security Server 或 Access Point，则配置概括如下（向下滚动查看详细配置）：

- Service = VSS01，Protocol = SSL_BRIDGE，Port = 443
  - Monitors = PCoIP (TCP 4172)、SSL (443) 和 Blast (8443)
  - Monitor = 配对的 View Connection Server VCS01 上的 SSL (443)。Access Point 不需要此监视器。
- Service = VSS02，Protocol = SSL_BRIDGE，Port = 443
  - Monitors = PCoIP (TCP 4172)、SSL (443) 和 Blast (8443)
  - Monitor = 配对的 View Connection Server VCS02 上的 SSL (443)。Access Point 不需要此监视器。
- Service = VSS01，Protocol = TCP，Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service = VSS02，Protocol = TCP，Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service = VSS01，Protocol = UDP，Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service = VSS02，Protocol = UDP，Port = 4172
  - Monitor = PCoIP (TCP 4172)
- Service = VSS01，Protocol = SSL_BRIDGE，Port = 8443
  - Monitor = Blast (8443)
- Service = VSS02，Protocol = SSL_BRIDGE，Port = 8443
  - Monitor = Blast (8443)

如果您不使用 HTML Blast，则可以跳过 8443。如果不使用 PCoIP Secure Gateway，则可以跳过 4172 端口。

1. 在左侧，展开 **Traffic Management**，展开 **Load Balancing**，然后单击 **Services**。

   ![](img_019.webp)

2. 在右侧，单击 **Add**。

   ![](img_020.webp)

3. 为 Service 指定描述性名称（例如 svc-VSS01-SSL）。
4. 将选项更改为 **Existing Server**，然后选择您之前创建的 View Security Server 或内部（非配对）View Connection Server。
5. 将 **Protocol** 更改为 **SSL_BRIDGE**，然后单击 **OK**。

   ![](img_021.webp)

6. 在左侧的 **Monitors** 部分中，单击显示为 **1 Service to Load Balancing Monitor Binding** 的位置。

   ![](img_022.webp)

7. 单击 **Add Binding**。

   ![](img_023.webp)

8. 单击 **Click to select** 旁边的箭头。

   ![](img_024.webp)

9. 选择 **View-SSL** 监视器，然后单击 **OK**。

   ![](img_025.webp)

10. 然后单击 **Bind**。

    ![](img_026.webp)

11. 如果这是 View Security Server，请添加 PCoIP 和 HTML Blast 的监视器。如果其中任一服务失败，则需要将 443 标记为 DOWN。

    ![](img_027.webp)

    ![](img_028.webp)

12. 如果这是 View Security Server，还请添加一个包含配对 View Connection Server IP 地址的监视器。如果配对的 View Connection Server 不可用，则停止向此 View Security Server 发送连接。

    ![](img_029.webp)

13. **Last Response** 应指示 **Success**。如果您将多个监视器绑定到该 Service，则仅当所有监视器都成功时，成员才会处于 UP 状态。右上角有一个刷新按钮。完成后单击 **Close**。

    ![](img_030.webp)

14. 然后单击 **Done**。

    ![](img_031.webp)

15. 右键单击第一个服务，然后单击 **Add**。

    ![](img_032.webp)

16. 更改名称以匹配第二台 View Server。
17. 使用 **Server** 下拉菜单选择第二台 View Server。
18. 其余配置与第一台服务器相同。单击 **OK**。

    ![](img_033.webp)

19. 您将需要再次配置监视器。除了对配对 View Connection Server 的监视之外，它们将与第一台服务器相同。完成后单击 **Done**。

    ![](img_034.webp)

    ![](img_035.webp)

20. 在 TCP 4172 上为 PCoIP 添加另一个 Service。
    1. Name = **svc-VSS01-PCoIPTCP** 或类似名称。
    2. Server = Existing Server，选择第一台 View Server。
    3. Protocol = **TCP**
    4. Port = **4172**。

       ![](img_036.webp)

    5. Monitors = **View-PCoIP**。如果需要，可以添加其他监视器。

       ![](img_037.webp)

21. 对第 2 台 View Security Server 重复上述操作。

    ![](img_038.webp)

22. 在 UDP 4172 上为 PCoIP 添加另一个 Service。
    1. Name = **svc-VSS01-PCoIPUDP** 或类似名称。
    2. Existing Server = 第一台 View Server
    3. Protocol = **UDP**
    4. Port = **4172**。

       ![](img_039.webp)

    5. Monitors = **View-PCoIP**。如果需要，可以添加其他监视器。

       ![](img_040.webp)

23. 对第 2 台 View Server 重复上述操作。

    ![](img_041.webp)

24. 在 SSL_BRIDGE 8443 上为 HTML Blast 添加另一个 Service。
    1. Name = **svc-VSS01-HTMLBlast** 或类似名称。
    2. Existing Server = 第一台 View Server
    3. Protocol =
    4. Port = **8443**。

       ![](img_042.webp)

    5. Monitors = **View-Blast**。如果需要，可以添加其他监视器。

       ![](img_043.webp)

25. 对第 2 台 View Server 重复上述操作。

    ![](img_044.webp)

26. 这八个服务应类似如下所示：

    ![](img_045.webp)

27. 重复这些说明以添加内部（非配对）View Connection Server，只是您只需为 SSL_BRIDGE 443 添加服务，并且只需监视 443。

<a id="vservers"></a>

### 负载均衡虚拟服务器

为内部和 DMZ 创建单独的负载均衡器。

- 内部负载均衡两台非配对的内部 View Connection Server。
- DMZ 负载均衡两台 View Security Server 或 Access Point 设备。

配对的 View Connection Server 不需要进行负载均衡。

对于内部 View Connection Server，您只需为 SSL_BRIDGE 443 设置一个负载均衡器。如果禁用了隧道，则不需要其他端口（UDP/TCP 4172 和 SSL_BRIDGE 8443）的负载均衡器。

但是，View Security Server 和 Access Point 设备上启用了隧道，因此您需要为每个端口号设置单独的负载均衡器。以下是 Virtual Server 的摘要：

- SSL_BRIDGE 443 上的 Virtual Server – 绑定两个 View SSL Service。
- UDP 4172 上的 Virtual Server – 绑定两个 View PCoIPUDP Service。
- TCP 4172 上的 Virtual Server – 绑定两个 View PCoIPTCP Service。
- SSL_BRIDGE 8443 上的 Virtual Server – 绑定两个 View Blast Service。

执行以下操作以创建 Virtual Server：

1. 在左侧 **Traffic Management** > **Load Balancing** 下，单击 **Virtual Servers**。

   ![](img_046.webp)

2. 在右侧单击 **Add**。

   ![](img_047.webp)

3. 将其命名为 **View-SSL-LB** 或类似名称。
4. 将 *Protocol* 更改为 **SSL_BRIDGE**。
5. 指定新的内部 VIP。这一个 VIP 将用于所有 Virtual Server。
6. 输入 **443** 作为 Port。
7. 单击 **OK**。

   ![](img_048.webp)

8. 在左侧的 **Services and Service Groups** 部分中，单击显示为 **No Load Balancing Virtual Server Service Binding** 的位置。

   ![](img_049.webp)

9. 单击 **Click to select** 旁边的箭头。

   ![](img_050.webp)

10. 选择两个 **View-SSL** Service，然后单击 **OK**。

    ![](img_051.webp)

11. 单击 **Bind**。

    ![](img_052.webp)

12. 单击 **OK**。
13. 然后单击 **Done**。持久性将在稍后配置。

    ![](img_053.webp)

14. 如果这是 View Security Server 或 Access Point，或者启用了隧道，则创建另一个用于 PCoIP UDP 4172 的 Load Balancing Virtual Server：
    1. 与 443 Load Balancer 使用相同的 VIP。
    2. Protocol = UDP，Port = 4172

       ![](img_054.webp)

    3. Services = PCoIP UDP Service。

       ![](img_055.webp)

15. 如果这是 View Security Server 或 Access Point，或者启用了隧道，则创建另一个用于 PCoIP TCP 4172 的 Load Balancing Virtual Server：
    1. 与 443 Load Balancer 使用相同的 VIP。
    2. Protocol = TCP，Port = 4172

       ![](img_056.webp)

    3. Services = PCoIP TCP Service。

       ![](img_057.webp)

16. 如果这是 View Security Server 或 Access Point，或者启用了隧道，则创建另一个用于 HTML Blast SSL_BRIDGE 8443 的 Load Balancing Virtual Server：
    1. 与 443 Load Balancer 使用相同的 VIP。
    2. Protocol = SSL_BRIDGE，Port = 8443

       ![](img_058.webp)

    3. Services = HTML Blast SSL_BRIDGE Service。

       ![](img_059.webp)

17. 这样，您将在同一个 VIP 上获得四个 Virtual Server，但它们使用不同的协议和端口号。

    ![](img_060.webp)

<a id="persistency"></a>

### 持久性组

对于 Security Server 和 Access Point 设备，用户将首先连接到 SSL_BRIDGE 443 并进行负载均衡。随后连接到其他端口号的连接必须发往同一台负载均衡服务器。创建 Persistency Group 以促进这一点。

如果在内部 View Connection Server 上禁用了隧道，那么您可能只为这些服务器设置了一个负载均衡器，因此可以直接在该负载均衡器上配置持久性，而不必创建 Persistency Group。但是，由于 View Security Server 有多个负载均衡器，因此需要将它们一起绑定到 Persistency Group 中。

1. 在左侧 **Traffic Management** 下，展开 **Load Balancing**，然后单击 **Persistency Groups**。

   ![](img_061.webp)

2. 在右侧，单击 **Add**。

   ![](img_062.webp)

3. 为 Persistency Group 指定名称（例如 View）。
4. 将 **Persistence** 更改为 **SOURCEIP**。
5. 输入等于或大于 View Administrator 中超时值的超时时间，默认值为 10 小时（600 分钟）。
6. 在 **Virtual Server Name** 部分中，单击 **Add**。

   ![](img_063.webp)

7. 将所有四个 View Security Server / Access Point Load Balancing Virtual Server 移到右侧。单击 **Create**。

   ![](img_064.webp)

<a id="viewconfig"></a>

### Horizon View 配置

1. 在 View Security Server（或 View Connection Server）上，请求一个与解析到 Load Balancing VIP 的 FQDN 匹配的证书。

   ![](img_065.webp)

2. 确保私钥可导出。

   ![](img_066.webp)

3. 将 Friendly Name 设置为 **vdm**，并重新启动 View Security Server 服务。

   ![](img_067.webp)

4. 在 View Administrator 中，转到 **View Configuration > Servers**。

   ![](img_068.webp)

5. 在右侧，切换到 **Security Servers** 选项卡。
6. 突出显示一台服务器，然后单击 **Edit**。

   ![](img_069.webp)

7. 将 URL 更改为解析到负载均衡 VIP 的 FQDN。
8. 将 PCoIP URL 更改为 VIP。对于 View Security Server，这通常是 NAT 到 DMZ Load Balancing VIP 的公共 IP。

   ![](img_070.webp)
