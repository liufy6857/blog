---
title: "VMware Horizon 6 – Cloud Pod 架构（Cloud Pod Architecture）"
date: 2015-09-12T11:33:04
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "Cloud Pod", "CPA", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 9
aliases:
---
<a id="planning"></a>

## 规划

Cloud Pod Architecture 允许你创建一个单一图标，在多个站点（数据中心）中的多个 Pod 里的多个池之间对连接进行负载均衡。

- 授权可以是本地或全局的。本地表示池仅位于单个 Pod 中。全局表示将多个 Pod 中的池合并到一个授权中。
  - 不要为同一个池同时配置全局授权和本地授权。
  - 单个池只能属于一个全局授权。
  - 全局授权可以在单个 Pod 中工作（适用于大型池）；也可以使用多个 Pod 和多个站点。
  - Horizon 6.2 支持针对应用程序的全局授权。但是，每个全局授权只能对应一个应用程序。
- 使用 NetScaler GSLB 或 F5 GTM 将 Horizon Client 连接到 Horizon 6 Connection Server。随后，Horizon 6 Connection Server 使用全局授权来选择 Pod/池/桌面。
- 默认情况下，与 View Client 所连接的 Horizon 6 Connection Server 位于同一站点的 Pod 中的池，优先于远程站点中的池。可使用主站点（Home Sites）覆盖此行为。主站点分配给 Active Directory 用户组。
- 对于专用分配（Dedicated Assignment）池，全局授权仅有助于初始连接。一旦用户被分配到某个桌面，就始终选择该桌面。如果包含其专用桌面的站点发生故障，系统不会自动从另一个站点为其提供桌面。由于专用桌面不可用，桌面请求将失败。管理员可以为这些用户配置单独的全局授权，以提供浮动桌面，直到原站点恢复。应配置该浮动授权，使其能够按需从其他站点交付桌面。
- 参与 Cloud Pod Architecture 的 Horizon 6 Connection Server 通过 TCP 22389 和 TCP 8472 相互通信。请确保这些端口处于开放状态。
- View Administrator 包含一项新的管理员权限：**Manage Global Sessions**。常规的 **Administrators** 角色可访问多个 Pod。新的 **Local Administrators** 角色只能管理本地 Pod。

限制：

- 最大用户数 = 20,000
- 最大 Pod 数 = 4
- 最大站点数 = 2
- 最大 Horizon 6 Connection Server 数 = 20

流量走向（Rob Beekmans – [VMware Horizon View Cloud Pod – unwanted routing?](http://robbeekmans.net/uncategorized/vmware-horizon-view-cloud-pod-unwanted/)）：

- 使用 F5 GTM 或 NetScaler GSLB 将用户连接到任意 Pod 中的 Horizon 6 Connection Server。如果采用主动/主动模式，请使用邻近负载均衡（proximity load balancing）来控制最初访问哪个 Pod。
- Horizon 6 Connection Server 查找全局授权，以确定池的目标 Pod。
- 用户的 PCoIP 会话会经过最初连接的 Horizon 6 Connection Server，并穿过 DCI（数据中心互联）线路到达远程 Pod。无法将 PCoIP 重新路由到远程 Pod 中的 Horizon 6 Connection Server。实际上，远程 Pod 中的 Horizon 6 Connection Server 永远不会被访问。你需要足够的 DCI 带宽来处理此 PCoIP 流量。

<a id="initialize"></a>

## 初始化第一个 Pod

1. 在 View Administrator 中，展开左侧的 **View Configuration**，然后单击 **Cloud Pod Architecture**。
2. 在右侧，单击 **Initialize the Cloud Pod Architecture feature**。

   ![](img_001.webp)

3. 单击 **OK** 进行初始化。

   ![](img_002.webp)

4. 将显示状态页面。

   ![](img_003.webp)

5. 单击 **OK** 重新加载客户端。

   ![](img_004.webp)

6. 展开左侧的 **View Configuration**，然后单击 **Cloud Pod Architecture**。

   ![](img_005.webp)

7. 可以随意重命名该联合（federation）。

   ![](img_006.webp)

   ![](img_007.webp)

8. 展开左侧的 **View Configuration**，然后单击 **Sites**。

   ![](img_008.webp)

9. 重命名 Default First Site，使其更具描述性。

   ![](img_009.webp)

   ![](img_010.webp)

10. 如果单击站点以将其高亮显示，则可以重命名 Pod，使其更具描述性。

    ![](img_011.webp)

    ![](img_012.webp)

11. 如果在启用全局授权之后添加副本服务器，请参阅 [在复制的 View Connection Server 实例上设置 Cloud Pod Architecture 功能](https://kb.vmware.com/s/article/2080521)。
12. 请参阅 [在 Cloud Pod Architecture Pod 联合中恢复 View Connection Server 实例](https://kb.vmware.com/s/article/2080522)。

<a id="additional"></a>

## 添加更多 Pod – 加入联合

1. 连接到第二个 Pod 中的 View Administrator。
2. 在左侧，展开 **View Configuration**，然后单击 **Cloud Pod Architecture**。
3. 在右侧，单击 **Join the pod federation**。

   ![](img_013.webp)

4. 输入已加入该联合的现有 Horizon 6 Connection Server 的名称。
5. 输入凭据并单击 **OK**。

   ![](img_014.webp)

6. 将显示加入状态。

   ![](img_015.webp)

7. 单击 **OK** 重新加载客户端。

   ![](img_016.webp)

8. 在左侧，展开 **View Configuration**，然后单击 **Sites**。

   ![](img_017.webp)

9. 如果此 Pod 位于不同站点，则单击 **Add** 创建新站点。

   ![](img_018.webp)

10. 为站点命名并单击 **OK**。

    ![](img_019.webp)

11. 高亮显示第一个站点。
12. 在底部，高亮显示新 Pod 并单击 **Edit**。

    ![](img_020.webp)

13. 重命名该 Pod 并将其放入第二个站点。单击 **OK**。

    ![](img_021.webp)

<a id="global"></a>

## 全局授权

不要为同一个池同时创建全局授权和本地授权，否则用户可能会看到两个图标。

1. 在 View Administrator 中，展开左侧的 **Catalog**，然后单击 **Global Entitlements**。

   ![](img_022.webp)

2. 在右侧，单击 **Add**。

   ![](img_023.webp)

3. 在 *Type* 页面中，选择 **Desktop Entitlement** 或 **Application Entitlement**，然后单击 **Next**。

   ![](img_024.webp)

4. 在 *Name and Policies* 页面中，为授权（图标）指定名称。对于应用程序授权，每个应用程序对应一个授权，因此请包含应用程序名称。
5. 进行其他选择。**Use home site** 复选框告知全局授权遵循用户的主站点，但用户主站点只能在命令行（**lmvutil**）中配置。单击 **Next**。

   ![](img_025.webp)

6. 如果创建桌面授权，则还有更多选项。

   ![](img_026.webp)

7. 在 *Users and Groups* 页面中，添加可以看到该图标的用户。单击 **Next**。

   ![](img_027.webp)

8. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_028.webp)

9. 双击新的全局授权。

   ![](img_029.webp)

10. 在 **Local Pools** 选项卡中，单击 **Add**。

    ![](img_030.webp)

11. 选择要添加的池，然后单击 **Add**。请记住，每个全局授权只能包含一个应用程序。

    ![](img_031.webp)

12. 转到另一个 Pod 并查看 Global Entitlements。
13. 在右侧，双击该 Global Entitlement。

    ![](img_032.webp)

14. 在 **Local Pools** 选项卡中，单击 **Add** 添加此 Pod 中的池。

    ![](img_033.webp)

<a id="monitoring"></a>

## 监控

1. 启用全局授权后，View Administrator 中会添加一个新的 **Search Sessions** 节点。这样你就可以搜索跨联合 Pod 的会话。

   ![](img_034.webp)

2. **Dashboard** 显示远程 Pod 的运行状况。

   ![](img_035.webp)

<a id="homesites"></a>

## 主站点

主站点无法在 View Administrator 中指定，因此请改用 **lmvutil**：

- **lmvutil** 几乎不提供任何反馈。
- 其参数名称区分大小写。
- 每条命令都要求你进行身份验证。
- 组和用户使用不同的命令。
- 组的主站点不支持嵌套。

执行以下操作来创建主站点并将其分配给用户：

1. 以管理员身份运行命令提示符。

   ![](img_036.webp)

2. 要为用户创建主站点，请参阅 [pubs.vmware.com](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.cloudpodarchitecture.doc/GUID-20916EA2-E853-421A-A29D-23B960181131.html)。

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
