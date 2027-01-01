---
title: "在 VMware Horizon 7.12 上配置 Cloud Pod 架构"
date: 2020-03-23T06:22:20
lastmod: 2020-12-27T12:00:03
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 7", "Cloud Pod", "架构"]
---

Horizon Cloud Pod Architecture (CPA) 功能支持将多个 Horizon Pod 链接在一起，从而提供单一的、大规模的桌面和应用代理与管理环境。

Horizon Pod 是一组 Connection Server 实例、共享存储、数据库服务器，以及托管桌面和应用池所需的 vSphere 和网络基础设施。在传统的 Horizon 实现中，每个 Pod 都需要独立管理。使用 CPA，您可以将多个 Pod 链接在一起，形成单一的 Horizon 实现，称为 Pod Federation（Pod 联合），这极大地帮助管理员更轻松地管理大规模 Horizon 部署。

在本文中，我将逐步分享如何配置 CPA 以链接多个 Horizon Pod。

## 规划

- Horizon POD
  - POD-HQ
  - POD-Branch
- Site
  - HQ-Site
  - Branch-Site
- POD Federation 名称 = Cloud POD Federation
- Global Entitlement = CPA_ENABLED_ENTITLEMENT
- 本地桌面分配
  - POD-HQ = POD1-IC-POOL
  - POD-BRANCH = POD2-IC-POOL
- 全局负载均衡器 FQDN –

架构图

- ![图片](img_001.webp)

## 启用 Cloud Pod Architecture 功能

1. 登录主 POD 的 Horizon 管理控制台 > [Settings] > [Cloud Pod Architecture]，选择 [Initiate the Cloud Pod Architecture Feature]。

- ![图片](img_002.webp)

2. 选择 [OK] 并等待初始化完成。如果您的 POD 中存在多个 Connection Server，CPA 功能将在所有 Connection Server 中初始化。

- ![图片](img_003.webp)

- ![图片](img_004.webp)

- ![图片](img_005.webp)

3. CPA 初始化完成后，您将看到如下默认的 POD 和 Site 名称。从列表中选择默认 POD 并单击 [Edit]。

- ![图片](img_006.webp)

4. 为 POD Federation 指定任意名称 > 选择 [OK]，并确认 POD Federation 名称已正确保存。

- ![图片](img_007.webp)

- ![图片](img_008.webp)

## 配置 Site

5. 选择 [Settings] > [Sites]。

- ![图片](img_009.webp)

6. 选择 [Default First Site] > [Edit]，为第一个站点指定任意名称（在我的情况下为 HQ-Site）> [OK] 保存。

- ![图片](img_010.webp)

- ![图片](img_011.webp)

7. 选择 [Site Name] > 选择默认的 [POD Name] > [Edit] > 为第一个 POD 指定任意名称（在我的情况下为 HQ-POD）> [OK] 保存，并确认更改已保存。

- ![图片](img_012.webp)

- ![图片](img_013.webp)

- ![图片](img_014.webp)

## 将第二个 POD 加入 POD Federation

8. 登录第二个 POD 的 Horizon 管理控制台 > [Settings] > [Cloud Pod Architecture]，选择 [Join the pod federation]。

- ![图片](img_015.webp)

9. 输入第一个 POD 的主机名、用户名和密码 > 选择 [OK] 以初始化 POD Federation 加入操作。

- ![图片](img_016.webp)

10. 等待 POD Federation 加入完成。

- ![图片](img_017.webp)

- ![图片](img_018.webp)

11. 转到 [Settings] > [Sites] > 选择 [Add] > 为第二个站点指定任意名称（在我的情况下为 Branch Site）> 单击 [OK] 保存。

- ![图片](img_019.webp)

- ![图片](img_020.webp)

12. 在 [Sites] 列表下选择第一个站点（在我的情况下为 HQ Site），在 [POD] 列表下选择新添加的第二个 POD（在我的情况下为 cluster-JPHLCM-POD2-CS2）> [Edit]。

- ![图片](img_021.webp)

13. 为第二个 POD 指定任意名称，并从下拉列表中选择要指向的站点（在我的情况下为 Branch Site）> [OK] 保存。

- ![图片](img_022.webp)

14. 确认 Site 和 POD 已正确配对。

- ![图片](img_023.webp)

现在您已经完成了 Cloud Pod Architecture 的启用和 Sites 设置。接下来，您需要创建 Global Entitlement，使桌面和池可供目标用户或用户组使用。

## 创建 Global Entitlement

在创建 Global Entitlement 之前，请确保每个 POD 中至少有 1 个本地桌面或应用授权。

15. 登录 Horizon 管理控制台 > [Inventory] > [Global Entitlements] > [Add]，并按照屏幕上的说明操作。

- ![图片](img_024.webp)

- ![图片](img_025.webp)

- ![图片](img_026.webp)

- ![图片](img_027.webp)

- ![图片](img_028.webp)

- ![图片](img_029.webp)

- ![图片](img_030.webp)

16. 确认 Global Entitlement 已正确配置。

- ![图片](img_031.webp)

- ![图片](img_032.webp)

17. 选择 [Local Pools] 选项卡 > [Add]。

- ![图片](img_033.webp)

18. 选择需要作为 Global Entitlement 一部分的本地分配 > [Add]。

HQ-POD

- ![图片](img_034.webp)

BRANCH-POD

- ![图片](img_035.webp)

- ![图片](img_036.webp)

- ![图片](img_037.webp)

19. 转到 [User and Groups] 选项卡，添加需要从 Global Entitlement 访问桌面/应用的用户或用户组。在我的情况下，我将用户组分为 HQ-Users 和 Branch-Users，并将两个组都授权给 Global Entitlement。

注意：此任务也可以在创建 Global Entitlement 时执行。

- ![图片](img_038.webp)

- ![图片](img_039.webp)

20. 转到 [Home Site Override] 选项卡，添加需要使用 POD 作为主站点的用户或用户组。在我的情况下，“HQ-POD”将是“HQ-Users”组的主站点，“BRANCH-POD”将是“Branch-Users”组的主站点。

- ![图片](img_040.webp)

- ![图片](img_041.webp)

21. 从下拉列表中选择主站点 > 选择 [Submit]。

- ![图片](img_042.webp)

21. 对剩余的 POD 重复步骤 20-21，并确认 Home Site Override 已正确配置。

- ![图片](img_043.webp)

现在您已完成 Cloud Pod Architecture 配置。接下来，您将验证 CPA 是否按预期工作。

## Cloud Pod Architecture 验证

22. 使用“HQ-Users”组中的用户登录 Horizon Client 或 Horizon HTML5 门户。在我的情况下，用户“jphlcm-user2”是 AD 服务器中“HQ-Users”安全组的成员。

- ![图片](img_044.webp)

23. 确认用户会话位于 HQ-POD (POD1-IC-POOL) 中且处于已连接状态。

- ![图片](img_045.webp)

24. 使用“Branch-Users”组中的用户登录 Horizon Client 或 Horizon HTML5 门户。在我的情况下，用户“jphlcm-user5”是 AD 服务器中“HQ-Users”安全组的成员。

- ![图片](img_046.webp)

25. 确认用户会话位于 HQ-POD (POD2-IC-POOL) 中且处于已连接状态。

- ![图片](img_047.webp)

## Horizon 仪表板

在 Horizon 7.12 版本中，主仪表板中新增了 Cloud Pod Architecture 视图。您可以轻松查看各 POD 中的活动会话数量。

- ![图片](img_048.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/configure-cloud-pod-architecture-with-horizon-7-12/)

[VMWare Horizon RELEASE NOTES](https://www.sharingforbetter.net/vmware-horizon-7/)
