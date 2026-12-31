---
title: "VMware Horizon 7 – 云 Pod 架构"
date: 2016-03-27T10:26:11
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "Cloud Pod", "CPA", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 9
aliases:
---
本文适用于所有 VMware Horizon 7 版本，包括 7.13 (ESB) 和 7.10.3 (ESB)。

- 变更日志
- 规划
- 初始化第一个 Pod
- 其他 Pod – 加入联合
- 全局授权
- 监控
- 主站点

<a id="changelog"></a>

### 变更日志

- 2019 年 7 月 7 日 – 主站点 – 更新了 Horizon Console 7.9 的覆盖说明
- 2019 年 3 月 23 日 – 为整篇文章添加了 **Horizon Console** 截图
- 2018 年 1 月 28 日 – 在“规划”部分，将 TCP 135 添加到防火墙规则列表中（来源 = Ray Heffer [VMware Horizon 7.4 Network Ports for Cloud Pod Architecture](https://www.rayheffer.com/vmware-horizon-7-4-network-ports-cloud-pod-architecture/#more-4064)）

<a id="planning"></a>

## 规划

云 Pod 架构（Cloud Pod Architecture）允许你发布单个图标，在多个站点（数据中心）中的多个 Pod 内的多个池之间对连接进行负载均衡。

- **全局授权（Global Entitlements）** – 授权与发布的图标是同一回事。当你创建授权（本地或全局）时，你就是在从某个池发布一个图标。
  - 对于本地授权，图标仅从一个池发布。
  - 对于全局授权，图标可以从多个池发布。这些池可以位于一个 Pod 中，也可以来自多个 Pod。
  - 不要为同一个池同时配置全局授权和本地授权。
  - 单个池只能属于一个全局授权。
  - 对于应用程序，每个全局授权只能包含一个应用程序。
- **Pod 联合（Pod Federation）** – 在创建 Pod 联合之前，无法创建全局授权。该联合可以包含一个 Pod 或多个 Pod。
  - 这些 Pod 可以划分为多个站点。每个站点可以包含多个 Pod。
- **全局负载均衡** – 使用 NetScaler GSLB 或 F5 GTM 将 Horizon Client 连接到全局可用的 Horizon Connection Server。随后，所连接的 Horizon Connection Server 会使用全局授权来选择站点/Pod/池。
  - 当用户启动全局授权时，Connection Server 会根据全局授权作用域选择一个 Pod，作用域可以是 **All Sites**（所有站点）、**Within site**（站点内）或 **Within Pod**（Pod 内）。这是从用户当前连接的 Connection Server 的角度来看的。Horizon 会尽可能优先选择本地 Pod。
  - 可以将用户或组分配到**主站点（Home Sites）**。可以将全局授权配置为优先选择主站点，而不是常规的站点/Pod 选择条件。
- **专用分配（Dedicated Assignment）** – 对于专用分配池，全局授权仅在初始连接时提供帮助。一旦用户被分配到某个桌面，之后就会始终选择该桌面。如果包含用户专用桌面的站点发生故障，系统不会自动从其他站点为用户提供桌面。由于专用桌面不可用，桌面请求将会失败。管理员可以为这些用户配置单独的全局授权，以在原始站点恢复之前提供浮动桌面。该浮动授权应安排为根据需要从其他站点交付桌面。
- **防火墙端口** – 参与云 Pod 架构的 Horizon Connection Server 通过 TCP 135、TCP 22389、TCP 22636 和 TCP 8472 相互通信。请确保这些端口已开放。更多信息请参阅 Ray Heffer 的 [VMware Horizon 7.4 Network Ports for Cloud Pod Architecture](https://www.rayheffer.com/vmware-horizon-7-4-network-ports-cloud-pod-architecture/#more-4064)。

  ![](img_001.webp)

- **RBAC** – View Administrator 包含一项新的管理员权限：**Manage Global Sessions**。常规的 **Administrators** 角色可以访问多个 Pod。新的 **Local Administrators** 角色只能管理本地 Pod。

Horizon 7.11 及更高版本中的 [Cloud Pod 限制](https://docs.vmware.com/en/VMware-Horizon-7/7.11/horizon-cloud-pod-architecture/GUID-33DB8B54-71C8-4087-A26B-8E78F5B3473D.html)：

- 最大用户数 = 250,000
- 最大 Pod 数 = 50
- 每个 Pod 的最大会话数 = 12,000
- 最大站点数 = 15
- 每个 Pod 的最大 Connection Server 数 = 7
- 最大 Horizon Connection Server 实例数 = 350

Horizon 7.8 及更高版本中的 [Cloud Pod 限制](https://docs.vmware.com/en/VMware-Horizon-7/7.8/horizon-cloud-pod-architecture/GUID-33DB8B54-71C8-4087-A26B-8E78F5B3473D.html)：

- 最大用户数 = 250,000
- 最大 Pod 数 = 50
- 每个 Pod 的最大会话数 = 10,000
- 最大站点数 = 15
- 每个 Pod 的最大 Connection Server 数 = 7
- 最大 Horizon Connection Server 实例数 = 350

Horizon 7.6 中的 [Cloud Pod 限制](https://docs.vmware.com/en/VMware-Horizon-7/7.6/horizon-cloud-pod-architecture/GUID-33DB8B54-71C8-4087-A26B-8E78F5B3473D.html)：

- 最大用户数 = 200,000
- 最大 Pod 数 = 25
- 每个 Pod 的最大会话数 = 10,000
- 最大站点数 = 10
- 每个 Pod 的最大 Connection Server 数 = 7
- 最大 Horizon Connection Server 实例数 = 175

流量走向（Rob Beekmans – [VMware Horizon View Cloud Pod – unwanted routing?](http://robbeekmans.net/uncategorized/vmware-horizon-view-cloud-pod-unwanted/)）：

- 使用 F5 GTM 或 NetScaler GSLB 将用户连接到任意 Pod 中的 Horizon Connection Server。如果是 active/active 部署，请使用就近负载均衡来控制最初访问哪个 Pod。
- Horizon Connection Server 会查找全局授权，以确定该池的目标 Pod。
- 用户的 PCoIP 会话会经过最初连接的 Horizon Connection Server，并跨越 DCI（数据中心互联）线路到达远程 Pod。无法将 Blast/PCoIP 重新路由到远程 Pod 中的 Horizon Connection Server。事实上，远程 Pod 中的 Horizon Connection Server 永远不会被访问。你需要足够的 DCI 带宽来处理此 Blast/PCoIP 流量。

有关 Horizon 7 多数据中心设计的更多信息，请参阅 [VMware Horizon 7 Enterprise Edition Multi-Site Reference Architecture](https://techzone.vmware.com/resource/vmware-workspace-one-and-vmware-horizon-7-enterprise-edition-premises-reference)，这是一份 88 页的文档，包含以下内容：

- Identity Manager
- App Volumes
- Horizon 7 Cloud Pod Architecture
- User Environment Manager
- SQL AlwaysOn Availability Groups
- 网络
- 存储（例如 vSAN）
- Active Directory
- 分布式文件系统
- 全局负载均衡

<a id="initialize"></a>

## 初始化第一个 Pod

从 Horizon 7.8 开始，可以在 Horizon Console（https://myConnectionServer/newadmin）中配置 Cloud Pod。

1. 在 Horizon Console 中，展开 **Settings** 并单击 **Cloud Pod Architecture**。或者在 View Administrator 中，在左侧展开 **View Configuration**，然后单击 **Cloud Pod Architecture**。

   ![](img_002.webp)

   ![](img_003.webp)

2. 在右侧，单击 **Initialize the Cloud Pod Architecture feature**。![](img_004.webp)![](img_005.webp)
3. 单击 **OK** 进行初始化。

   ![](img_006.webp)

   ![](img_007.webp)

4. 将显示状态页面。

   ![](img_008.webp)

   ![](img_009.webp)

5. 如果出现提示，单击 **OK** 重新加载客户端。

   ![](img_010.webp)

  - 然后在左侧展开 **View Configuration**，并单击 **Cloud Pod Architecture**。

    ![](img_011.webp)

6. 在右侧，可以通过单击 **Edit** 按钮随意重命名联合。

   ![](img_012.webp)

   ![](img_013.webp)

  1. 输入新名称。

     ![](img_014.webp)

     ![](img_015.webp)

7. 在左侧展开 **Settings**（或 **View Configuration**），并单击 **Sites**。

   ![](img_016.webp)

   ![](img_017.webp)

8. 在右侧窗口的上半部分，突出显示第一个站点，然后单击 **Edit** 按钮，将 Default First Site 重命名为更具描述性的名称。

   ![](img_018.webp)

   ![](img_019.webp)

  1. 输入站点名称。

     ![](img_020.webp)

     ![](img_021.webp)

9. 单击该站点以将其突出显示，从而在窗口下半部分显示 Pod。
10. 突出显示该 Pod，然后单击 **Edit** 使名称更具描述性。

    ![](img_022.webp)

    ![](img_023.webp)

  1. 输入 Pod 名称。

     ![](img_024.webp)

     ![](img_025.webp)

11. 请参阅 VMware 2080522 [Restoring View Connection Server instances in a Cloud Pod Architecture pod federation](https://kb.vmware.com/s/article/2080522)。

<a id="additional"></a>

## 其他 Pod – 加入联合

1. 连接到第二个 Pod 中的 View Administrator 或 Horizon Console。
2. 在左侧展开 **Settings**（或 **View Configuration**），并单击 **Cloud Pod Architecture**。
3. 在右侧，单击 **Join the pod federation**。

   ![](img_026.webp)

   ![](img_027.webp)

4. 输入已加入该联合的现有 Horizon Connection Server 的名称。
5. 输入凭据，然后单击 **OK**。

   ![](img_028.webp)

   ![](img_029.webp)

6. 将显示加入状态。

   ![](img_030.webp)

7. 如果出现提示，单击 **OK** 重新加载客户端。

   ![](img_031.webp)

8. 在左侧展开 **Settings**（或 **View Configuration**），并单击 **Sites**。

   ![](img_032.webp)

   ![](img_033.webp)

9. 如果此 Pod 位于不同的站点，则在窗口上半部分单击 **Add** 创建新站点。

   ![](img_034.webp)

   ![](img_035.webp)

10. 为站点指定名称，然后单击 **OK**。

    ![](img_036.webp)

    ![](img_037.webp)

11. 突出显示第一个站点。
12. 在底部，突出显示新 Pod，然后单击 **Edit**。

    ![](img_038.webp)

    ![](img_039.webp)

13. 重命名该 Pod 并将其放入第二个站点。单击 **OK**。

    ![](img_040.webp)

    ![](img_041.webp)

14. 在 Horizon 7.7 及更高版本中，Horizon Administrator 的顶部会显示你正在管理哪个 Pod。重命名 Pod 后，你可能需要刷新页面才能看到正确的 Pod 名称。

    ![](img_042.webp)

    ![](img_043.webp)

<a id="global"></a>

## 全局授权

池和授权是两件不同的事。你可以创建池而不授予任何人访问该池的权限。

本地授权和全局授权是两件不同的事。全局授权是单独创建的，然后你将来自多个 Pod 的池分配到该全局授权。

不要为同一个池同时创建全局授权和本地授权，否则用户可能会看到两个图标。创建本地池，但不要对其进行授权。相反，应创建一个全局授权并将本地池添加到其中。

1. 在 Horizon Console（或 View Administrator）中，在左侧展开 **Inventory**（或 **Catalog**），然后单击 **Global Entitlements**。

   ![](img_044.webp)

   ![](img_045.webp)

2. 在右侧，单击 **Add**。

   ![](img_046.webp)

   ![](img_047.webp)

3. 在 *Type* 页面中，选择 **Desktop Entitlement** 或 **Application Entitlement**，然后单击 **Next**。

   ![](img_048.webp)

   ![](img_049.webp)

4. 在 *Name and Policies* 页面中，为授权（图标）指定名称。对于应用程序授权，每个应用程序对应一个授权，因此请包含应用程序名称。

   ![](img_050.webp)

5. Horizon 7.2 及更高版本允许你从此向导中配置标记限制（Connection Server 限制）。

   ![](img_051.webp)

6. Horizon 7.3 及更高版本允许你选择 **Category Folder**，发布的图标将放置在该文件夹中（位于客户端的“开始”菜单）。此功能需要 Horizon Client 4.6 及更高版本。
7. Horizon 7.5 及更高版本允许你将发布的图标也放到终端桌面上。请参阅 VMware Docs 上的 [Create Shortcuts for a Desktop Pool](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-E4168C67-13FA-4F1B-96CE-DB6EEC3C6086.html)。

   ![](img_052.webp)

   ![](img_053.webp)

  1. 配置 Category Folder。

     ![](img_054.webp)

     ![](img_055.webp)

8. 向下滚动到 **Policies** 部分，并配置以下内容：
  1. **Use home site** 复选框用于指示全局授权遵循用户的主站点。

     ![](img_056.webp)

  2. 将 **Default display protocol** 改为 **VMware Blast**。

     ![](img_057.webp)

    - 在 Horizon 7.3.1 及更高版本中，如果将 **Default display protocol** 设置为 **PCoIP**，那么除非将 **Allow users to choose protocol** 设置为 **Yes**，否则 HTML5 Blast 将无法工作。请参阅 VMware Communities 上的 [Upgraded from 7.0.1 to 7.3.1, getting “You cannot access your applications or desktops”… error](https://communities.vmware.com/thread/573558)。
  3. 在较新版本的 Horizon 中，你可以允许用户重置/重新启动他们的机器。

     ![](img_058.webp)

  4. 勾选 **HTML Access** 旁边的复选框。

     ![](img_059.webp)

  5. Horizon 7.2 添加了 **Pre-launch** 复选框。如果你需要预启动功能，请在至少一个应用程序上启用 Pre-launch 复选框，并将该应用程序授权给需要预启动功能的用户。

     ![](img_060.webp)

  6. Horizon 7.3 添加了一个名为 **Client Restrictions** 的复选框。启用后，你可以将客户端计算机帐户添加到 AD 组，并将发布的图标授权给该计算机 AD 组。此后，只有该 AD 组中的客户端计算机才能访问发布的图标。

     ![](img_061.webp)

    注意：
    - 仅限 Windows 客户端。如果启用了此功能，则所有非 Windows 客户端都会被阻止。
    - 需要 Horizon Client 4.6 及更高版本。所有其他版本都会被阻止。
    - 在 Horizon 7.8 及更高版本中，Active Directory 安全组可以包含属于任何 AD 组织单位 (OU) 或默认 Computers 容器的客户端计算机。对于较旧版本的 Horizon，计算机必须位于 Computers 容器中。
    - 请参阅 VMware Docs 上的 [Implementing Client Restrictions for Desktop and Application Pools](https://docs.vmware.com/en/VMware-Horizon-7/7.12/horizon-published-desktops-applications/GUID-418207DA-6D4F-4E1C-85AB-DB3DF3BF205F.html)。
  7. Horizon 7.7 及更高版本提供了 **Multi-Session Mode** 选项。必须先禁用 Pre-launch 才能启用此设置。

     ![](img_062.webp)

  8. 进行其他选择。
9. 完成后单击 **Next**。

   ![](img_063.webp)

10. 在 *Users and Groups* 页面中，添加可以看见与该全局授权关联的图标的用户。单击 **Next**。

    ![](img_064.webp)

    ![](img_065.webp)

11. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_066.webp)

    ![](img_067.webp)

12. 双击新的全局授权，或单击全局授权名称的链接。

    ![](img_068.webp)

    ![](img_069.webp)

13. 切换到 **Local Pools** 选项卡。

    ![](img_070.webp)

14. 在 **Local Pools** 选项卡上，单击 **Add**。

    ![](img_071.webp)

    ![](img_072.webp)

15. 选择要添加的本地池，然后单击 **Add**。请记住，每个全局授权只能添加一个应用程序。此外，你只能添加来自本地 Pod 的池。若要添加来自其他 Pod 的池，必须将 Horizon Administrator 或 Horizon Console 指向另一个 Pod，并在那里编辑该全局授权。

    ![](img_073.webp)

    ![](img_074.webp)

16. 转到另一个 Pod 并查看全局授权。
17. 在右侧，双击该全局授权，或单击该全局授权名称的超链接。

    ![](img_075.webp)

    ![](img_076.webp)

18. 在 **Local Pools** 选项卡上，单击 **Add** 添加来自此 Pod 的池。

    ![](img_077.webp)

    ![](img_078.webp)

19. Horizon Console 7.11 及更高版本可以配置备份全局授权。当主全局授权因池容量不足或 Pod 不可用等问题而无法启动会话时，备份全局授权可以交付远程桌面或发布的应用程序。
  1. 创建一个包含备份池的 Backup Global Entitlement。你不必向 Backup Global Entitlement 分配任何人。
  2. 编辑生产全局授权。

     ![](img_079.webp)

  3. 在 **Backup Global Entitlement** 下，单击 **Browse**。

     ![](img_080.webp)

  4. 将选择更改为 **Backup Global Entitlement**，选择 Backup Global Entitlement，然后单击 **Submit**。

     ![](img_081.webp)

20. Horizon Console 7.11 及更高版本在 **Inventory** > **Desktops** 中可以显示本地池是否为全局授权的成员。

    ![](img_082.webp)

<a id="monitoring"></a>

## 监控

1. 启用全局授权后，将添加一个新的 **Search Sessions** 节点，允许你跨联合的 Pod 搜索会话。**Search Sessions** 节点在 Horizon Console 7.9 中可用。

   ![](img_083.webp)

   ![](img_084.webp)

2. Horizon Administrator 中的 **Dashboard** 显示远程 Pod 的健康状况。Horizon Console 尚未添加 Dashboard。

   ![](img_085.webp)

<a id="homesites"></a>

## 主站点

主站点（Home Sites）功能使全局授权在查找远程站点中的池之前，优先选择用户主站点中的池。

Horizon 7 允许你在 Horizon Administrator 中为用户配置主站点。Horizon 7.8 允许你在 Horizon Console 中为用户配置主站点。

1. 使用多个站点和每个站点至少一个 Pod 配置你的云 Pod 架构。
2. 在 Horizon Console 或 Horizon Administrator 中，单击左侧的 **Users and Groups**。

   ![](img_086.webp)

   ![](img_087.webp)

3. 在右侧，切换到 **Home Site** 选项卡（或 **Home Site Assignment** 选项卡）。

   ![](img_088.webp)

4. 单击 **Add**。

   ![](img_089.webp)

   ![](img_090.webp)

5. 查找此主站点对应的用户或组，然后单击 **Next**。

   ![](img_091.webp)

   ![](img_092.webp)

6. 选择要将用户分配到的站点，然后单击 **Finish**。

   ![](img_093.webp)

   ![](img_094.webp)

7. 主站点可以同时分配给用户和组。用户分配会覆盖组分配。

   ![](img_095.webp)

   ![](img_096.webp)

8. 编辑你的全局授权，并确保勾选了 **Use Home Site**。你还可以选择要求每个用户都必须有主站点。

   ![](img_097.webp)

9. 每个全局授权都可以有自己的主站点配置，该配置会覆盖全局主站点配置。
   - 在 Horizon Console 中，单击全局授权名称的超链接，切换到名为 **Home Site Override** 的选项卡，然后单击 **Add**。

     ![](img_098.webp)

     ![](img_099.webp)

   - 在 Horizon Administrator 中，双击全局授权，切换到 **Home Site Override** 选项卡，然后单击 **Add**。

     ![](img_100.webp)

10. 由于可能同时存在用户的默认主站点、组的默认主站点以及特定于全局授权的主站点，了解每个用户和授权实际生效的主站点会很有帮助。
   - 在 Horizon Console 中，在 **Users and Groups** 节点中，切换到 **Home Site Resolution** 选项卡。查找用户，它将显示主站点解析结果。

     ![](img_101.webp)

   - 在 Horizon Administrator 中，在 **Users and Groups** 页面的 **Home Site** 选项卡上，如果切换到 **Resolution** 子选项卡，你可以查找用户名，单击 **Look Up**，然后查看该用户针对每个授权被分配到的主站点。

     ![](img_102.webp)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
