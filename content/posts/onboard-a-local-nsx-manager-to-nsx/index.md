---
title: "将本地 NSX Manager 接入到 NSX+"
date: 2023-10-12T13:03:31Z
lastmod: 2023-10-12T13:03:31Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全"]
---

在将本地 NSX Manager 载入（onboard）到 NSX+ 之前，您需要确保已创建一个分配了 <strong>NSX+ Onboarding</strong> 角色的本地用户（该角色是 NSX 4.1.1 中的新角色，也是首个支持 NSX+ 的 NSX 版本）。您不能使用内置的 admin 账户进行载入。

在 NSX Manager 的 UI 中，导航至 <strong>System</strong> > <strong>Settings</strong> > <strong>User Management</strong> > <strong>Local Users</strong>，然后单击 <strong>Add</strong> > <strong>Local User</strong>。

![图片](img_001.webp)

设置用户名（本例中为 nsxplususer）。

![图片](img_002.webp)

单击 <strong>Save</strong>。

![图片](img_003.webp)

单击新用户旁边的三个竖直点。

![图片](img_004.webp)

选择 <strong>Activate User</strong>。

![图片](img_005.webp)

设置适当的密码并单击 <strong>Save</strong> 按钮。

![图片](img_006.webp)

单击 <strong>User Role Assignment</strong> 选项卡。

![图片](img_007.webp)

单击新用户旁边的三个竖直点。

![图片](img_008.webp)

选择 <strong>Edit</strong>。

![图片](img_009.webp)

单击 Roles 列中的 <strong>1</strong>。

![图片](img_010.webp)

单击 <strong>Add Role</strong> 按钮。

![图片](img_011.webp)

单击 <strong>Select Role</strong> 下拉列表。

![图片](img_012.webp)

选择 <strong>NSX+ Onboarding</strong> 角色。

![图片](img_013.webp)

单击 <strong>Add</strong> 按钮。

![图片](img_014.webp)

单击 <strong>Apply</strong> 按钮。

![图片](img_015.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_016.webp)

另外值得注意的是，如果您计划通过 FQDN 载入本地 NSX Manager，则 NSX 集群 VIP 的 FQDN 必须能够被 VCGW 设备解析。

在配置好本地 NSX Manager 后，您需要返回 CSP 以完成载入。

在 CSP 中，单击 NSXPlus 卡片上的 <strong>Launch Service</strong> 链接。

![图片](img_017.webp)

您应该会看到一个类似于下方的页面，其中显示已创建了一个实例，但已载入（onboarded）的 LM 或 SDDC 数量为 0。

![图片](img_018.webp)

如果您点击该实例，将看到更多详细信息。在此页面中，点击 <strong>Actions</strong> 下拉菜单。

![图片](img_019.webp)

选择 <strong>Add New Sites</strong>。

![图片](img_020.webp)

只要您不是通过 VMC on AWS 载入 SDDC，请点击 <strong>Next</strong> 按钮。

在 <strong>Site Name</strong> 下为站点输入一个有意义的名称。在 <strong>FQDN/IP</strong> 下输入 LM 集群 VIP 的 FQDN 或 IP 地址。在 <strong>Username</strong> 和 <strong>Password</strong> 字段中输入为 NSX+ 载入配置的用户名和密码。在 <strong>Cloud Gateway</strong> 和 <strong>Location</strong> 字段中选择相应的 VCGW 和地理位置。

![图片](img_021.webp)

点击 <strong>Next</strong> 按钮。

您将看到状态从 <strong>Prepare for Onboarding</strong> 变为 <strong>Certificate fetch in progress</strong>。

![图片](img_022.webp)

最终，您应该会看到状态变为 <strong>Accept Certificate</strong>。

![图片](img_023.webp)

点击 Accept Certificate 按钮。

![图片](img_024.webp)

如果证书信息准确无误，请点击 <strong>Accept</strong> 按钮。

状态将变为 <strong>Registration in progress</strong>。

![图片](img_025.webp)

在此过程中，您应该会在 VCGW 設備上看到两个专门与 NSX+ 相关的正在运行的新容器。

```bash
docker ps | grep nsx
CONTAINER ID   IMAGE                                           COMMAND                  CREATED          STAT
US          PORTS                NAMES
c7aed2bb0191   a24c8db885c1                                    "/start-scripts/entr"    2 minutes ago    Up 2
minutes     8080/tcp             atlas-nsx-agent-a24c8db885c1
72fdba263f29   b8164133bb85                                    "./start.sh"             5 minutes ago    Up 5
 minutes    8080/tcp             nsx-discovery-agent-b8164133bb85
```

最终，状态将变为 <strong>Compatible, To be Onboarded</strong>。

![图片](img_026.webp)

如果您愿意，可以在此处通过 <strong>Add NSX Manager</strong> 按钮选择一次载入多个本地 NSX Manager（我一次只载入了一个）。

点击 <strong>Next</strong> 按钮。

![图片](img_027.webp)

这是一个非常重要的警告，因为它告知您，本地 NSX Manager 在载入后将无法恢复为非 NSX+ 管理状态。如果您接受此操作，请点击 <strong>Continue</strong> 继续。

![图片](img_028.webp)

点击 <strong>Save</strong> 按钮。

![图片](img_029.webp)

最初，几乎没有迹象表明载入正在进行，但稍后您会看到 Deployment State 变为 In Progress。

![图片](img_030.webp)

片刻之后，您应该会看到 On-premises 计数变为 1，且 Deployment State 变为 Success。

![图片](img_031.webp)

如果点击 Subscriptions 旁边的 1，您将看到有关有多少站点正在使用已应用的订阅（Applied Subscription）的更详细信息（本例中为一个，因为我们仅载入了一个本地 NSX Manager）。

![图片](img_032.webp)

在 NSX+ UI 顶部，<strong>Global</strong> 下拉菜单下，您现在应该会看到已部署实例的条目，并且已载入（onboarded）1 个本地 On-Prem NSX Manager 的计数。

![图片](img_033.webp)

选择该 NSX+ 实例（在本示例中为 EPSG Pre-Prod Trial Instance）以进行访问。

![图片](img_034.webp)

如果转到“Networking”（网络）选项卡，您将看到与使用本地 NSX Manager UI 几乎相同的界面。

![图片](img_035.webp)

请注意，该视图显示的是 NSX+ Tier-0 网关。由于尚未创建任何网关，因此此处未显示任何内容。如果将视图更改为 <strong>EPSG-Site-A</strong>，您将看到在载入到 NSX+ 之前在本地 NSX Manager 上创建的 Tier-0 网关的详细信息。

![图片](img_036.webp)
