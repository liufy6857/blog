---
title: "在 NSX+ 中使用 VPC"
date: 2023-10-12T13:13:05Z
lastmod: 2023-10-12T13:13:05Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全"]
---

NSX+ 中的 VPC（虚拟私有云，Virtual Private Cloud）是对通常在 NSX 中手动创建的许多构造的一种抽象。这些只能在用户创建的项目（Project）中创建（有关创建项目的操作步骤，请参阅 [Projects](https://confluence.eng.vmware.com/display/epgnsxplus/Projects)）。

站点 B（Site B）上有一个使用 NSX 网络的三层应用。该应用包含三台 Web 虚拟机、一台应用虚拟机、一台数据库虚拟机以及一台负载均衡器（LB）虚拟机。所有虚拟机都位于不同的网络上（三台 Web 虚拟机位于同一网络）。

该应用被任意命名为 cda。站点 A 上有一个名为 dist 的类似应用，但 NSX+ 中的大部分工作将针对站点 B 中的 cda 应用虚拟机展开。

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

流量流向：

- HTTP/HTTPS (80/443)，从任意源到 lb network 上的虚拟机
- HTTP (80)，从 lb network 上的虚拟机到 web network 上的虚拟机
- 8443/TCP，从 web network 上的虚拟机到 app network 上的虚拟机
- 8080/TCP，从 app network 上的虚拟机到 db network 上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

<strong>注意：</strong>我必须（再次）拆除为站点 B 创建的 DFW 规则、Segment 和 T1，以便能够在 VPC 的上下文中重新创建它们。

确保您处于 NSX+ 的特定实例视图（Instance-specific view）中（而非全局视图 Global view）

在 NSX+ 界面中，处于默认项目（Project）下时，导航至 <strong>Networking</strong> > <strong>IP Management</strong> > <strong>IP Address Pools ></strong> <strong>IP Address Blocks</strong>。

![图片](img_001.webp)

单击 <strong>Add IP Address Block</strong> 按钮。提供一个有意义的名称，输入相应的 CIDR，并将 <strong>Visibility</strong> 设置为 <strong>External</strong>。

![图片](img_002.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_003.webp)

对需要创建的任何其他外部 IP 块重复此操作。在本例中，由于我们将创建两个 VPC（每个站点一个），因此创建了第二个 IP 块。

![图片](img_004.webp)

单击 <strong>Project</strong> 下拉菜单

![图片](img_005.webp)

单击 <strong>Manage</strong> 链接。单击要向其添加外部 IP 块的第一个项目（本例中为 cda）旁边的三个竖点图标。

![图片](img_006.webp)

选择 <strong>Edit</strong>。在 External IPv4 Blocks 字段中选择相应的 IP 块（本例中为 CDA Public）。

![图片](img_007.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_008.webp)

单击 <strong>Close</strong> 按钮。对 dist 项目重复上述操作（关联 Dist Public IP 块）。

![图片](img_009.webp)

![图片](img_010.webp)

您应该能在相应的本地 NSX Manager 中看到相同的 IP 块（站点 A 的本地 NSX Manager 应能看到 Dist Public 块，站点 B 的本地 NSX Manager 应能看到 CDA Public 块）。

![图片](img_011.webp)

这是来自站点 B LM 的视图。请注意名称旁边的 NSX+ 气泡图标，这表明该块由 NSX+ 管理。

在 NSX+ UI 中，切换到 cda 项目后，您将只看到 CDA Public IP Block。

![图片](img_012.webp)

停留在该页面时（请确保您位于正确的项目中），参考上述类似流程，为该项目中三层应用所使用的四个网络创建私有 IP 块（private IP Blocks）。

![图片](img_013.webp)

在 NSX+ UI 的 cda 项目中，导航至 <strong>VPCs</strong>。

![图片](img_014.webp)

点击 <strong>Add PVC</strong> 按钮。有几个参数需要配置：

- Name：填写有意义的名称
- Site：选择合适的站点，但由于此 VPC 配置在仅能访问一个站点的项目中，因此该选项基本无实际影响。
- Tier-0/VRF Gateway：为此 VPC 选择合适的 T0。在本例中每个站点只有一个，因此同样无实际影响。
- External IPv4 Blocks：选择先前创建的特定于站点的 IP 块（在本例中为 CDA Public，因为它是站点 B）。
- Private IPv4 Blocks：选择先前创建的相应私有 IP 块。
- DNS Server IPs：指定该站点的 DNS 服务器 (192.168.110.10)。
- N-S Services：保持设置为 <strong>On</strong>，因为这样可以启用 DFW、NAT、QoS 等……设置为 Off 时，仅启用分布式路由。
- Default Outbound NAT：保持设置为 On，因为这允许流量流出 VPC。外部 IP 块中的某个 IP 地址将用于 SNAT 规则。
- Edge Cluster：为该站点选择合适的 Edge 集群。每个站点只有一个，因此同样无实际影响。

![图片](img_015.webp)

点击<strong>Save</strong>按钮。

![图片](img_016.webp)

点击<strong>Yes</strong>。展开<strong>Connectivity</strong>。

![图片](img_017.webp)

点击<strong>Connectivity</strong>下<strong>Subnets</strong>旁边的<strong>Set</strong>。

![图片](img_018.webp)

点击<strong>Add Subnet</strong>按钮。指定<strong>Name</strong>、<strong>Access Mode</strong>、<strong>IP Assignment</strong>模式以及<strong>IP CIDR</strong>。

![图片](img_019.webp)

对于我的三层应用程序，需要对四个子网（web、app、db、lb）分别重复此操作

![图片](img_020.webp)

现在，您应该会在 NSX+ 中看到已创建的一个 T1 和多个网段 (Segment)

![图片](img_021.webp)

请注意页面底部 <strong>VPC realized objects</strong> 旁的复选框。默认情况下未勾选该项，可能会让您误以为尚未创建任何内容。

![图片](img_022.webp)

导航至 <strong>Networking</strong> > <strong>Network Services</strong> > <strong>NAT</strong>。

![图片](img_023.webp)

单击 <strong>Gateway</strong> 下拉菜单，然后单击 <strong>Show VPC realized objects</strong> 开关（该项默认未选中）。

![图片](img_024.webp)

![图片](img_025.webp)

您可以看到已为每个子网创建了一条 SNAT 规则，用于将出站流量 NAT 到 10.40.15.0。这与在 [Site B NAT](https://confluence.eng.vmware.com/display/epgnsxplus/Site+B+NAT) 中创建的 SNAT 规则略有不同，但效果完全相同。

导航至 <strong>VPCs</strong> 并编辑当前的 VPC。展开 <strong>Network Services</strong>。

![图片](img_026.webp)

![图片](img_027.webp)

您可以在此处看到自动创建的相同 SNAT 规则。如果您不想依赖自动创建的 SNAT 规则，需要在 VPC 配置中将 <strong>Default Outbound NAT</strong> 设置为 <strong>Off</strong>，然后就可以在此处手动创建规则。

我需要一条 DNAT 规则来允许流量进入 LB 虚拟机，因此我在此处手动创建了一条规则。

单击 <strong>Add NAT Rule</strong> 按钮。按照之前的方式配置该 DNAT 规则。

![图片](img_028.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_029.webp)

点击 <strong>Close</strong> 按钮。

根据在 Projects 中看到的自动创建的 DFW 规则，我推测 VPC 也会有同样的规则，事实证明确实如此。

展开 VPC 的 <strong>Security</strong> 部分。

![图片](img_030.webp)

点击 <strong>E-W Firewall</strong> Rules 旁边的 <strong>3</strong> 链接。

![图片](img_031.webp)

正如在 Projects 中看到的那样，最后一条规则是 DROP 规则，它甚至会阻止三层应用虚拟机访问其默认网关。为了简便起见，我选择将其更改为 ALLOW 规则（而不是重新创建所有必需的规则）。

![图片](img_032.webp)

点击 <strong>Publish</strong> 按钮。

![图片](img_033.webp)

完成此更改后，三层应用已按预期正常工作。
