---
title: "在 NSX+ 中配置 IDS"
date: 2023-10-12T13:09:11Z
lastmod: 2023-10-12T13:09:11Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全", "IDS"]
---

站点 B 有一个使用 NSX 网络的典型三层应用程序。该应用包含三台 Web 虚拟机、一台 App 虚拟机、一台 DB 虚拟机以及一台负载均衡器 (LB) 虚拟机。所有虚拟机均位于不同的网络中（三台 Web 虚拟机位于同一网络）。

该应用被随意命名为 cda。站点 A 处有一个名为 dist 的类似应用，但在 NSX+ 中的大多数操作都将针对站点 B 中的 cda 应用虚拟机进行。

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

- HTTP/HTTPS (80/443)，从任意源到 lb 网络上的虚拟机
- HTTP (80)，从 lb 网络上的虚拟机到 web 网络上的虚拟机
- 8443/TCP，从 web 网络上的虚拟机到 app 网络上的虚拟机
- 8080/TCP，从 app 网络上的虚拟机到 db 网络上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

在 NSX+ 中配置 IDS 之前，必须先在本地 NSX Manager 上将其启用。

在本地 NSX Manager 上，导航至<strong>Security</strong>（安全）> <strong>Policy Management</strong>（策略管理）> <strong>IDS/IPS & Malware Prevention</strong>（IDS/IPS 和恶意软件防护）。

![图片](img_001.webp)

点击 <strong>Skip Setup</strong>（跳过设置）按钮。

![图片](img_002.webp)

再次点击 <strong>Skip Setup</strong>（跳过设置）按钮。

![图片](img_003.webp)

导航至 <strong>Settings</strong>（设置）> <strong>Shared</strong>（共享）。

![图片](img_004.webp)

将集群的 <strong>IDS/IPS</strong> 设置为 <strong>On</strong>（开启）。

![图片](img_005.webp)

点击 <strong>Yes</strong>（是）按钮。

![图片](img_006.webp)

返回 NSX+ 用户界面，确保您位于 NSX+ 的实例特定视图（而不是全局视图）中。

导航至 <strong>Security</strong>（安全）> <strong>Policy Management</strong>（策略管理）> <strong>IDS/IPS</strong> > <strong>Signature Management</strong>（特征码管理）。

![图片](img_007.webp)

如果点击 <strong>Update Now</strong>（立即更新）链接，应该会导入最新的特征码。

![图片](img_008.webp)

![图片](img_009.webp)

点击 <strong>Site Assignment</strong>（站点分配）下的 <strong>Select</strong>（选择）。相应地选择站点。

![图片](img_010.webp)

点击 <strong>Assign</strong>（分配）按钮。

![图片](img_011.webp)

点击 <strong>Profiles</strong>（配置文件）选项卡。

![图片](img_012.webp)

点击 <strong>Add Profile</strong>（添加配置文件）按钮。提供一个有意义的名称并选择适当的入侵严重度（在本例中为全部）。

![图片](img_013.webp)

点击 <strong>Save</strong> 按钮。

![图片](img_014.webp)

点击 <strong>Distributed Rules</strong> 选项卡。

![图片](img_015.webp)

点击 <strong>Add Global Policy</strong>。提供一个有明确含义的名称。

![图片](img_016.webp)

该策略命名为 Protect Web，因为它将用于监控三层应用程序中的 Web 虚拟机。

点击 <strong>Security Profiles</strong> 区域。点击 <strong>Add Profile</strong> 按钮并选择先前创建的 <strong>All Signatures</strong> 配置文件。

![图片](img_017.webp)

点击 <strong>Apply</strong> 按钮。

![图片](img_018.webp)

点击 <strong>Applied To</strong> 区域。将 <strong>Select Applied To</strong> 设置为 <strong>Groups</strong>，然后查找并选择相应的组（本例中为 Web VMs）。

![图片](img_019.webp)

点击 <strong>Apply</strong> 按钮。

![图片](img_020.webp)

点击 <strong>Publish</strong> 按钮。

![图片](img_021.webp)

接下来，我从其中一台 Web 虚拟机生成了一些可疑活动（<strong>注意：</strong>我必须禁用 DROP DFW 规则以允许此流量出站……我也可以创建一条新规则来明确允许 Web 虚拟机的此流量）。

![图片](img_022.webp)

您应该会看到在 NSX+ 和本地 NSX Manager 上生成的 iDS 事件。

在本地 NSX Manager 上：

![图片](img_023.webp)

您还可以在运行虚拟机的 ESXi 主机上检查 `/var/log/nsx-idps logs`，以查看检测到的事件证据。

在 NSX+ UI 中：

![图片](img_024.webp)
