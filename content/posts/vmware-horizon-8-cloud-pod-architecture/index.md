---
title: "Omnissa Horizon 8：Cloud Pod 架构"
date: 2020-08-14T10:50:06
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "Cloud Pod", "CPA", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 7
aliases:
---
本文适用于所有 Horizon 2006 (8.0) 及更新版本。

- 变更日志
- 规划
- 初始化第一个 Pod
- 其他 Pod – 加入联合
- 全局授权
- 监控
- 主站点

<a id="changelog"></a>

### 变更日志

- 2023 Oct 28 – 全局授权 – Horizon 2309 (8.11) 中基于 Load Index 的 **Session Distribution Policy**
- 2023 July 8 – 全局授权 – Horizon 2306 (8.10) 中基于 Session Count 的 **Session Distribution Policy**
- 2023 May 17 – 添加了来自 Omnissa 1027217 的 RPC 端口 [VMware Horizon 端口和网络连接要求](https://kb.omnissa.com/s/article/1027217)。（感谢 Russ W）
- 2021 Jan 10 – 更新了 Horizon 2012 (8.1) 的截图
- 2020 Aug 14 – 针对 Horizon 2006 (8.0) 更新了整篇文章

<a id="planning"></a>

## 规划

Cloud Pod 架构让你可以发布单个图标，在多个站点（数据中心）的多个 Pod 中的多个池之间对连接进行负载均衡。

- **全局授权（Global Entitlements）** – 授权与已发布图标是同一回事。当你创建一个授权（本地或全局）时，你就是在从某个池发布一个图标。
  - 对于本地授权，图标仅从一个池发布。
  - 对于全局授权，图标可以从多个池发布。这些池可以位于一个 Pod 中，也可以来自多个 Pod。
  - 不要为同一个池同时配置全局授权和本地授权。
  - 单个池只能属于一个全局授权。
  - 对于应用程序，每个全局授权只能包含一个应用程序。
- **Pod 联合（Pod Federation）** – 在创建 Pod 联合之前，无法创建全局授权。该联合可以包含一个 Pod 或多个 Pod。
  - 这些 Pod 可以划分为多个站点。每个站点可以包含多个 Pod。
- **全局负载均衡（Global Load Balancing）** – 使用 NetScaler GSLB 或 F5 GTM 将 Horizon Client 连接到全局可用的 Horizon Connection Server。所连接的 Horizon Connection Server 随后使用全局授权来选择站点/Pod/池。
  - 当用户启动全局授权时，Connection Server 会根据全局授权范围选择 Pod，范围可以是 **All Sites**、**Within site** 或 **Within Pod**。这是从用户当前所连接的 Connection Server 的视角来看的。Horizon 会尽可能优先选择本地 Pod。
  - 用户或组可以分配到 **主站点（Home Sites）**。全局授权可以配置为优先选择主站点，而不是常规的站点/Pod 选择条件。
- **专用分配（Dedicated Assignment）** – 对于专用分配池，全局授权仅在初始连接时起作用。一旦用户被分配到某台桌面，就始终会选择那台桌面。如果包含其专用桌面的站点发生故障，系统不会自动为用户提供来自其他站点的桌面。桌面请求会失败，因为专用桌面不可用。管理员可以为用户配置一个单独的全局授权，以便在原始站点恢复之前提供浮动桌面。该浮动授权应安排为根据需要从其他站点交付桌面。
- **防火墙端口** – 参与 Cloud Pod 架构的 Horizon Connection Server 之间通过 TCP 135、TCP 22389、TCP 22636 和 TCP 8472 通信。请确保这些端口已开放。更多信息参见 Ray Heffer 的 [VMware Horizon 7.4 Cloud Pod 架构网络端口](https://www.rayheffer.com/vmware-horizon-7-4-network-ports-cloud-pod-architecture/#more-4064)。

  ![](img_001.webp)

  - 还需要开放动态 RPC 端口，默认端口范围为 49152 到 65535。参见 Omnissa 1027217 [VMware Horizon 端口和网络连接要求](https://kb.omnissa.com/s/article/1027217)。
- **RBAC** – Horizon Console 包含一个新的管理员权限：**Manage Global Sessions**。常规的 **Administrators** 角色可以访问多个 Pod。新的 **Local Administrators** 角色只能管理本地 Pod。

Omnissa 文档中的 [Cloud Pod 架构拓扑限制 Horizon 8](https://docs.omnissa.com/bundle/Horizon-Cloud-Pod-Architecture/page/CloudPodArchitectureTopologyLimitsHorizon8.html)：

- 最大用户数 = 250,000
- 最大 Pod 数 = 50
- 每个 Pod 的最大会话数 = 12,000
- 最大站点数 = 15
- 每个 Pod 的最大 Connection Server 数 = 7
- Horizon Connection Server 实例总数上限 = 350

流量走向（Rob Beekmans – [VMware Horizon View Cloud Pod – 不必要的路由？](http://robbeekmans.net/uncategorized/vmware-horizon-view-cloud-pod-unwanted/)）：

- 使用 F5 GTM 或 NetScaler GSLB 将用户连接到任意 Pod 中的 Horizon Connection Server。如果采用 active/active，则使用就近负载均衡来控制最初访问哪个 Pod。
- Horizon Connection Server 查询全局授权，以确定池的目标 Pod。
- 用户的 PCoIP 会话会经过最初连接的 Horizon Connection Server，并跨越 DCI（数据中心互连）线路到达远程 Pod。无法将 Blast/PCoIP 重新路由到远程 Pod 中的 Horizon Connection Server。事实上，远程 Pod 中的 Horizon Connection Server 从未被访问。你需要足够的 DCI 带宽来处理这些 Blast/PCoIP 流量。
- 注意：Horizon Cloud Universal Broker 不存在此问题。

有关 Horizon 多数据中心设计的更多信息，请参阅 [Workspace ONE 和 Horizon 参考架构](https://techzone.omnissa.com/reference-architecture)，其中包含以下内容：

- Omnissa Access
- App Volumes
- Horizon Cloud Pod 架构
- Dynamic Environment Manager
- SQL AlwaysOn 可用性组
- 网络
- 存储（例如 vSAN）
- Active Directory
- 分布式文件系统
- 全局负载均衡

<a id="initialize"></a>

## 初始化第一个 Pod

1. 在 Horizon Console 中，展开 **Settings** 并单击 **Cloud Pod Architecture**。

   ![](img_002.webp)

2. 在右侧，单击 **Initialize the Cloud Pod Architecture feature**。

   ![](img_003.webp)

3. 单击 **OK** 进行初始化。

   ![](img_004.webp)

4. 将显示状态页面。

   ![](img_005.webp)

5. 在右侧，可以随时单击 **Edit** 按钮重命名该联合。这里重命名的是 Federation（联合），而不是 Pod。

   ![](img_006.webp)

  - 输入一个新名称。

    ![](img_007.webp)

6. 在左侧，展开 **Settings**，然后单击 **Sites**。

   ![](img_008.webp)

7. 在右侧窗口的上半部分，突出显示第一个站点，然后单击 **Edit** 按钮，将 Default First Site 重命名为更具描述性的名称。站点可以包含多个 Pod。站点通常对应一个地理位置或数据中心。

   ![](img_009.webp)

  - 输入站点名称。

    ![](img_010.webp)

  - **Site URL** 是 2406 及更新版本中的功能。它允许你指定一个数据中心专用的 FQDN，当 Cloud Pod 架构选择该站点中的 Horizon Agent 计算机时，Blast 会重定向到该地址。这样可以避免 Blast 连接跨越数据中心互连。UAG 2406 及更新版本支持该功能。
8. 单击站点将其突出显示，以显示窗口下半部分中的 Pod。
9. 在下方突出显示该 Pod，然后单击 **Edit** 使其名称更具描述性。

   ![](img_011.webp)

  - 输入 Pod 名称。

    ![](img_012.webp)

10. 参见 Omnissa 2080522 [在 Cloud Pod 架构 Pod 联合中恢复 View Connection Server 实例](https://kb.omnissa.com/s/article/2080522)。

<a id="additional"></a>

## 其他 Pod – 加入联合

1. 连接到第二个 Pod 中的 Horizon Console。
2. 在左侧，展开 **Settings**，然后单击 **Cloud Pod Architecture**。
3. 在右侧，单击 **Join the pod federation**。

   ![](img_013.webp)

4. 输入已加入该联合的现有 Horizon Connection Server 的名称。
5. 输入凭据并单击 **OK**。

   ![](img_014.webp)

6. 将显示加入状态。

   ![](img_015.webp)

7. 在左侧，展开 **Settings**，然后单击 **Sites**。

   ![](img_016.webp)

8. 如果此 Pod 位于另一个站点，则在窗口上半部分单击 **Add** 创建新站点。

   ![](img_017.webp)

9. 为站点命名并单击 **OK**。

   ![](img_018.webp)

  - **Site URL** 是 2406 及更新版本中的功能。它允许你指定一个数据中心专用的 FQDN，当 Cloud Pod 架构选择该站点中的 Horizon Agent 计算机时，Blast 会重定向到该地址。这样可以避免 Blast 连接跨越数据中心互连。UAG 2406 及更新版本支持该功能。
10. 突出显示第一个站点。
11. 在下方突出显示新 Pod，然后单击 **Edit**。

    ![](img_019.webp)

12. 重命名该 Pod 并将其放入第二个站点。单击 **OK**。

    ![](img_020.webp)

13. Horizon Console 顶部会显示你正在管理哪个 Pod。重命名后，你可能需要刷新页面才能看到正确的 Pod 名称。

    ![](img_021.webp)

<a id="global"></a>

## 全局授权

全局授权包含来自一个或多个 Pod 的一个或多个本地池。对全局授权的连接可以在成员 Pod 和池之间进行负载均衡。

不要为同一个池同时创建全局授权和本地授权，否则用户可能会看到两个图标。创建本地池，但不要对其进行授权（即不要分配用户）。而是创建一个全局授权，并将该本地池添加到其中。

1. 在创建全局授权之前，转到 **Inventory** > **Desktops** 或 **Inventory** > **Applications**，单击池名称，向下滚动到 **Pool Settings** 部分并记录设置。你的全局授权必须具有相同的设置。

   ![](img_022.webp)

2. 在 Horizon Console 左侧，展开 **Inventory**，然后单击 **Global Entitlements**。

   ![](img_023.webp)

3. 在右侧，单击 **Add**。

   ![](img_024.webp)

4. 在 *Type* 页面中，选择 **Desktop Entitlement** 或 **Application Entitlement**，然后单击 **Next**。

   ![](img_025.webp)

5. 在 *Name and Policies* 页面中，为该授权（图标）命名。对于应用程序授权，每个应用程序对应一个全局授权，因此请包含应用程序名称。
  - Horizon 2006 及更新版本可以指定与授权名称不同的 **Display Name**。
  - Horizon 2103 及更新版本可以设置 **Federation Access Group**，以限制管理员对此全局授权的访问。你可以在 Horizon Console 的 **Settings** > **Administrators** 中创建联合访问组，右侧有一个名为 **Federation Access Groups** 的选项卡。你可以稍后编辑全局授权来指定联合访问组。
6. 向下滚动。

   ![](img_026.webp)

7. 向下滚动以查看更多设置：
  1. 你可以从此向导配置标签限制（Connection Server 限制）。

     ![](img_027.webp)

  2. 你可以选择 **Category Folder**，已发布图标将放置在客户端开始菜单或桌面上的该文件夹中。此功能需要 Horizon Client 4.6 及更新版本。

     ![](img_028.webp)

  3. 配置 **Category Folder**。你可以输入新文件夹或选择现有文件夹。指定快捷方式应显示在开始菜单、桌面还是两者上。

     ![](img_029.webp)

8. 向下滚动到 **Policies** 部分并配置以下内容。注意：这些设置必须与本地池匹配，否则你将无法将本地池添加到全局授权。其中一些设置在不删除并重新创建全局授权的情况下无法更改。
  1. 对于桌面授权，**User Assignment** 字段（**Floating** 或 **Dedicated**）必须与本地池匹配。

     ![](img_030.webp)

  2. **Scope** 决定从哪个站点/Pod 选择本地池。用户连接到特定的 Connection Server。Scope 指定本地池是可以从任意站点的任意 Pod 中选择、从与用户所连接 Connection Server 相同的站点中的任意 Pod 中选择，还是从与用户所连接 Connection Server 相同的 Pod 中选择。对于专用分配池，无论用户最初连接到哪个 Connection Server，用户始终连接到已分配的桌面。
  3. **Use home site** 复选框指示全局授权遵循用户的主站点。当你将用户分配到主站点后，用户启动全局授权时，系统会尝试在与用户主站点相同的站点中查找本地 Pod。这有助于让用户的会话靠近其数据（例如主目录、漫游配置文件）。

     ![](img_031.webp)

  4. 将 **Default display protocol** 更改为 **VMware Blast**。这些设置必须与本地池匹配。

     ![](img_032.webp)

  5. Horizon 2306 (8.10) 及更新版本具有 **Session Distribution Policy**，用于在全局授权的本地资源之间分配会话。Horizon 2309 (8.11) 支持 **Session Count** 或 **Load Index**。

     ![](img_033.webp)

  6. 对于桌面授权，你可以允许用户**重新启动**其计算机或使用 **Session Collaboration**，或从不同的客户端设备发起**单独的会话**。这些设置必须与本地池匹配。

     ![](img_034.webp)

  7. 对于应用程序授权，有一个 **Pre-launch** 复选框。如果你需要预启动功能，请在至少一个应用程序上启用 Pre-launch 复选框，并将该应用程序授权给需要预启动功能的用户。这些设置必须与本地池匹配。

     ![](img_035.webp)

  8. 有一个名为 **Client Restrictions** 的复选框。启用后，你可以将客户端计算机帐户添加到 AD 组，并将已发布图标授权给该计算机 AD 组。之后，已发布图标只能从该 AD 组中的客户端计算机访问。

     ![](img_036.webp)

     注意：
    - 仅限 Windows 客户端。如果启用此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更新版本。所有其他版本都会被阻止。
    - 包含客户端计算机的 Active Directory 安全组必须位于默认的 Computer 容器中。
    - 参见 Omnissa 文档中的 [为桌面池、已发布桌面和应用程序池实现客户端限制](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/ImplementingClientRestrictionsforDesktopPoolsPublishedDesktopsandApplicationPools.html)。
  9. 对于应用程序授权，有一个 **Multi-Session Mode** 选择项。必须禁用预启动才能启用此设置。

     ![](img_037.webp)

  10. 进行其他选择。
9. 完成后单击 **Next**。
10. 在 *Users and Groups* 页面中，添加可以查看与该全局授权关联的图标的用户。单击 **Next**。

    ![](img_038.webp)

11. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_039.webp)

12. 在向全局授权添加一些本地池之前，全局授权不会生效。确保你的 Horizon Console 已连接到包含本地池的 Pod。
13. 在左侧，展开 **Inventory**，然后单击 **Global Entitlements**。

    ![](img_040.webp)

14. 在右侧，单击全局授权名称的链接。全局授权会同步到每个 Pod。

    ![](img_041.webp)

15. 切换到 **Local Pools** 选项卡并单击 **Add**。

    ![](img_042.webp)

16. 选择要添加的本地池并单击 **Add**。请记住，每个全局授权只能添加一个应用。此外，你只能添加来自本地 Pod 的池。要添加来自不同 Pod 的池，必须将 Horizon Console 浏览器指向其他 Pod，并在那里编辑全局授权。

    ![](img_043.webp)

17. 如果 GUI 不允许你添加本地池，请尝试从命令行操作以查看实际问题。**lmvutil** 参数名称区分大小写。某些设置只能通过删除全局授权并重新创建来更改。

    ![](img_044.webp)

18. 将 Horizon Console 指向另一个 Pod 并查看全局授权。
19. 在右侧，单击全局授权名称的超链接，并按照相同的步骤添加本地池。Horizon 会根据全局授权中的 **Scope** 策略（All Sites、Within Site 或 Within Pod）以及 **Home Sites**，自动在所有本地池之间对用户连接进行负载均衡。
20. **备份全局授权（backup global entitlement）** 在主全局授权因池容量不足或 Pod 不可用等问题而无法启动会话时，交付远程桌面或已发布的应用程序。
  1. 创建一个包含备份池的新全局授权。
    - 用于备份的新全局授权应具有与生产全局授权相同的设置。
    - 无需将任何人分配给将作为备份的新全局授权。
  2. 将本地池添加到新的全局授权，作为生产环境故障时的备份。
  3. 编辑生产全局授权。

     ![](img_045.webp)

  4. 向下滚动到 **Backup Global Entitlement** 并单击 **Browse**。

     ![](img_046.webp)

  5. 将选择更改为 **Backup Global Entitlement**，选择将备份此全局授权的全局授权。单击 **Submit**。

     ![](img_047.webp)

21. Horizon Console 中的 **Inventory** > **Desktops** 可以显示本地池是否是全局授权的成员。向右滚动以查看 **Global Entitlement** 列。此列似乎不适用于应用程序。

    ![](img_048.webp)

<a id="monitoring"></a>

## 监控

1. 启用全局授权后，会添加一个新的 **Search Sessions** 节点，允许你在联合 Pod 之间搜索会话。**Brokering Pod** 是指包含用户最初连接以获取图标列表的 Connection Server 的 Pod，而不是包含会话实际启动所在本地池的 Pod。

   ![](img_049.webp)

2. Horizon Console 中的 **Monitor** > **Dashboard** 显示远程 Pod 的运行状况。

   ![](img_050.webp)

   ![](img_051.webp)

<a id="homesites"></a>

## 主站点

Home Sites 功能使全局授权在查找远程站点中的池之前，优先选择用户主站点中的本地池。

1. 配置你的 Cloud Pod 架构，包含多个站点且每个站点至少有一个 Pod。
2. 在 Horizon Console 左侧，单击 **Users and Groups**。

   ![](img_052.webp)

3. 在右侧，切换到 **Home Site Assignment** 选项卡并单击 **Add**。

   ![](img_053.webp)

4. 查找要分配到此主站点的用户或组，然后单击 **Next**。

   ![](img_054.webp)

5. 选择要将用户分配到的站点并单击 **Finish**。此站点列表来自你的 Cloud Pod Sites 配置。

   ![](img_055.webp)

6. Home Sites 可以同时分配给用户和组。用户分配会覆盖组分配。

   ![](img_056.webp)

7. 编辑你的全局授权并确保勾选了 **Use Home Site**。你还可以选择要求每个用户都必须有主站点。

   ![](img_057.webp)

8. 每个全局授权都可以有自己的主站点配置，并覆盖全局主站点配置。
  - 在 Horizon Console 中，单击全局授权名称的超链接，切换到名为 **Home Site Override** 的选项卡，然后单击 **Add**。

    ![](img_058.webp)

    ![](img_059.webp)

9. 由于你可能同时拥有用户的默认主站点、组的默认主站点以及特定于全局授权的主站点，因此了解每个用户和授权实际生效的主站点会很有帮助。
  - 在 Horizon Console 的 **Users and Groups** 节点中，切换到 **Home Site Resolution** 选项卡。查找用户，它将显示特定全局授权的主站点解析结果。

    ![](img_060.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
