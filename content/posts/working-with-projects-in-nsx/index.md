---
title: "在 NSX+ 中使用项目 (Projects)"
date: 2023-10-12T13:10:21Z
lastmod: 2023-10-12T13:10:21Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全"]
---

NSX 和 NSX+ 中的项目（Project）提供了一种实现多租户的机制。NSX+ 项目将与 CSP 项目直接关联。NSX+ 项目配置将根据站点成员资格同步到相应的本地 NSX Manager。

站点 B（Site B）上有一个使用 NSX 网络的敏捷三层应用。该应用由三个 Web 虚拟机、一个 App 虚拟机、一个 DB 虚拟机以及一个负载均衡器（LB）虚拟机组成。所有虚拟机都位于不同的网络中（三个 Web 虚拟机位于同一网络）。

该应用被任意命名为 cda。站点 A（Site A）上有一个类似的名为 dist 的应用，但 NSX+ 中的大部分操作都将针对站点 B 中的 cda 应用虚拟机。

| app network | 172.32.1.0/24 |
| --- | --- |
| db network | 172.32.2.0/24 |
| lb network | 172.32.0.0/24 |
| web network | 172.32.3.0/24 |

| App VMs | cda-app-01 |
| --- | --- |
| DB VMS | cda-db-01 |
| LB VMs | cda-lb-01 |
| Web VMS | cda-web-01<br>cda-web-02<br>cda-web-03 |
| DNS Server | 192.168.110.10 |
| NTP Server | 192.168.100.1 |

流量走向：

- HTTP/HTTPS (80/443)，从任意源到 lb network 上的虚拟机
- HTTP (80)，从 lb network 上的虚拟机到 web network 上的虚拟机
- 8443/TCP，从 web network 上的虚拟机到 app network 上的虚拟机
- 8080/TCP，从 app network 上的虚拟机到 db network 上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

<strong>注意：</strong>我必须拆除为站点 B 创建的 DFW 规则、Segment 和 T1，以便能够在项目的上下文中重新创建它们。

作为组织管理员（Org Admin），在 VMware Cloud Services Platform (CSP) 中，导航至 <strong>Identity & Access Management</strong> > <strong>Projects</strong>。

![图片](img_001.webp)

你可以看到此组织中没有项目。这并不完全准确，因为每个组织中都有一个默认项目，但你无法对其进行操作，也无法在默认组织下创建项目。此外，你并不是要在此处添加项目，而是在 NSX+ 中添加。

启动 NSX+ 服务。在页面顶部，你将看到当前项目为 default–EPSG_PRE-Prod_Trial_instance，它对应于之前创建的实例名称。该项目是默认创建的，与用户创建的项目相比，你能对其执行的操作非常有限。

![图片](img_002.webp)

点击 <strong>Projects</strong> 下方的 <strong>Manage</strong> 链接。

![图片](img_003.webp)

点击 <strong>Add Project</strong> 按钮。提供一个适当的名称

![图片](img_004.webp)

点击 <strong>Save</strong> 按钮。当系统询问是否要继续编辑时，点击 <strong>No</strong>。

再次点击 <strong>Add Project</strong> 按钮创建第二个项目。为其指定一个适当的名称。

![图片](img_005.webp)

点击 <strong>Save</strong> 按钮。

![图片](img_006.webp)

点击 <strong>Yes</strong> 继续编辑此项目。

根据需要设置站点（Site）。此屏幕截图并不准确，因为我的初衷是让 cda 项目仅适用于站点 B。你可以在下拉列表中看到站点 B。

![图片](img_007.webp)

点击 <strong>Users</strong> 下方的 <strong>Set</strong>。

![图片](img_008.webp)

点击 <strong>Add Role Assignment</strong> 按钮。从 <strong>User</strong> 下拉列表中选择适当的用户。

![图片](img_009.webp)

点击 <strong>Role/Scope</strong> 下方的 <strong>Set</strong>。

![图片](img_010.webp)

点击 Add Role 按钮。为用户选择一个适当的角色。

![图片](img_011.webp)

点击 <strong>Add</strong> 按钮。

![图片](img_012.webp)

点击 <strong>Apply</strong> 按钮。

![图片](img_013.webp)

点击 <strong>Save</strong> 按钮。

![图片](img_014.webp)

点击 <strong>Close</strong> 按钮。

![图片](img_015.webp)

从上面的截图中可以看到，我已经正确地将 Site 设置为了 Site B。

在 <strong>Site</strong> 下，点击 <strong>Add Site</strong> 按钮。选择相应的站点（本例中为 Site B）。此外，设置适当的 T0 和 Edge Clusters。

![图片](img_016.webp)

点击 <strong>Save</strong> 按钮。点击 <strong>Close Editing</strong> 按钮。

![图片](img_017.webp)

我重复了上述步骤，创建了另一个名为 dist 的项目，将 dist 项目分配给 Site A，并将另一个不同用户设置为项目管理员

你可以检查本地 NSX Manager，查看这些项目现在是否也已经在那里可用。

![图片](img_018.webp)

回到 CSP 中，你将看到这两个项目现在都存在于那里：

![图片](img_019.webp)

在 CSP 中，点击 CDA 项目下的 <strong>View Details</strong> 链接。

![图片](img_020.webp)

请注意，由于该项目是在 NSX+ 内创建的，因此 NSXPlus 已列在该项目的 Activated Services 下。

导航至 <strong>Identity & Access Management</strong> > <strong>Active Users</strong> 并选择其中一个新用户。你应该会看到该用户现在拥有 NSX+ Project Admin 服务角色。

![图片](img_021.webp)

以该用户身份登录 CSP 并启动 NSX+ 服务。

![图片](img_022.webp)

此时，我按照之前文章中的步骤创建了 T1 和网段（segments）。我发现连接到这些网段的任何虚拟机都无法与其默认网关（T1 上的一个接口）通信。我发现为所创建的项目预设了一些默认的 DFW 规则。

![图片](img_023.webp)

请注意，最后一条规则设置为 DROP，并且没有任何规则允许该项目中的任何内容与项目外部的任何内容通信。不过我对 PROJECT-cda-default 组感到有些好奇。

![图片](img_024.webp)

![图片](img_025.webp)

该组无法编辑。

深入查阅[文档](https://docs.vmware.com/en/VMware-NSX/4.1/administration/GUID-5A04999A-BC0F-43EB-829C-1015F5D57E5A.html)后，我发现这是符合预期的，我刚才探究的这条规则仅用于允许项目内的虚拟机与项目内的其他虚拟机进行通信。

上述文档链接中的以下摘要最为相关：

<em>默认 DFW 策略可确保项目内的虚拟机只能访问同一项目内的其他虚拟机（包括 DHCP 服务器）。与项目外虚拟机的通信会被阻止。默认情况下，连接到项目内部网段的虚拟机无法 ping 其默认网关。如果需要此类通信，您必须在默认 DFW 策略中添加新规则或修改现有规则。</em>

我将最后一条 DROP 规则更改为 ALLOW（因为这是最简单的选项），流量随即按预期开始正常通行。

我还能够在用户创建的项目中以我上一篇博文中所述的相同方式完成 IDS 配置，其实际效果与在默认项目中的完全一致。
