---
title: "NSX-T 安装系列 Step 10（方案一）：通过 vSphere UI 在 ESXi 上安装 NSX-T Edge 虚拟机"
date: 2020-02-04T00:04:13+00:00
lastmod: 2020-03-02T17:50:45+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "Edge", "ESXi", "vSphere", "部署"]
series: ["NSX-T 安装系列"]
series_order: 13
---

[上一步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-9-configure-host-transport-node/)讨论了主机传输节点、如何将 ESXi 主机配置为主机传输节点的分步说明、TEP IP 识别以及基本连通性验证。本篇博客是 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 的“第 10 步（选项 1）”，我们将在此讨论 NSX-T Edge 节点，以及如何使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM 的分步说明。

—————————————————————————————————————————————————————
但在我们继续之前，我建议您简要浏览一下我下面的其他博客，它们可能对这一步很有帮助：

1. [NSX-T 架构（修订版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)，适用于 v2.4 及更高版本
2. 系列概览：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. [小贴士：如何获取 NSX-T Manager 的指纹和节点 UUID](https://shuttletitan.com/nsx-t/quick-tip-how-to-get-the-nsx-t-managers-thumbprint-and-node-uuid/)
4. [小贴士 – 如何从 NSX-T Manager 生成注册令牌](https://shuttletitan.com/nsx-t/quick-tip-how-to-generate-a-registration-token-from-nsx-t-manager/)
5. [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)
6. [小贴士：启用/禁用某项服务（例如 SSH/SNMP），使其在 NSX-T EDGE VM 重启后保持生效](https://shuttletitan.com/nsx-t/quick-tip-enable-disable-a-service-e-g-ssh-snmp-to-persist-on-nsx-t-edge-vm-reboots/)

<em>如果您是在家庭实验室中部署此环境，或在嵌套的 vSphere 环境中进行 PoC，我还建议您快速浏览我的博客</em>[家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)<em>。
—————————————————————————————————————————————————————</em>

与 NSX-V Edge 不同，NSX-T Edge 是一个空的容器设备，在您创建逻辑路由器之前不会执行任何操作。每个逻辑路由器都包含一个服务路由器（SR）和一个分布式路由器（DR）。DR 分布在同一传输区域内的所有传输节点上，而 SR 则集中实例化在 Edge 设备上。对于无法分布的服务（例如物理连接、NAT、DHCP、负载均衡器等），需要 SR 实例。

<strong>通过 UI 安装 NSX Edge VM 有两种方式：</strong>

<strong>选项 1 –</strong> 使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM – <em>本篇博客</em><strong>选项 2 –</strong> [使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge VM](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)

<strong>注意：</strong>选项 2 会自动将 NSX-T Edge VM 加入管理平面并配置 N-VDS – 这在本 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/)中是单独的[第 11 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)。

我强烈建议您阅读 [NSX-T Edge 类型、限制以及安装/部署前的注意事项](https://shuttletitan.com/nsx-t/nsx-t-edge-types-limitations-and-considerations-before-install-deployment/)，以做出明智的决定。

<strong>那么，我们开始吧…</strong>

1. 登录 vCenter -> 点击“VMs and Templates” -> 右键点击适当的文件夹（您希望部署 NSX-T Edge VM 的位置）-> 点击“Deploy OVF Template”

![NSX-T 安装系列 - 第 10 步 选项 1 - 1](img_001.webp)

2. 指定 URL 或选择 NSX-T Edge VM 的 ova 文件，然后点击“Next”：

![图片](img_002.webp)

3. 指定虚拟机的“名称”，点击“Next”：

![图片](img_003.webp)

4. 选择计算资源，即集群、资源池或主机，确认兼容性检查成功，然后点击“Next”：

![图片](img_004.webp)

5. 查看详细信息，然后点击“Next”：

![图片](img_005.webp)

6. 根据需要选择部署配置大小，然后点击 Next：
<strong><em>注意：</em></strong><em>对于生产环境，仅支持 medium 和 large 大小。</em>

![图片](img_006.webp)

7. 选择虚拟磁盘格式和数据存储，然后点击 Next：

![图片](img_007.webp)

8. 目前您可以将所有 vNIC 都保持在“VM Network”上（我们将在[第 11 步 – 配置 Edge 传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)中配置这些），选择 IPv4 并点击 Next：

![图片](img_008.webp)

9. 指定 root、admin 和 audit 凭据，然后向下滚动：

![图片](img_009.webp)

10. <strong>[可选]</strong> 输入 NSX-T Manager 的 IP、令牌、指纹和 ID。
请参考以下链接以从 NSX-T Manager 获取指纹、UUID 和注册令牌：
[小贴士：如何获取 NSX-T Manager 的指纹和节点 UUID](https://shuttletitan.com/nsx-t/quick-tip-how-to-get-the-nsx-t-managers-thumbprint-and-node-uuid/)
[小贴士 – 如何从 NSX-T Manager 生成注册令牌](https://shuttletitan.com/nsx-t/quick-tip-how-to-generate-a-registration-token-from-nsx-t-manager/)

![图片](img_010.webp)

<strong>注意：</strong>上述步骤是可选的，但如果您决定不指定这些详细信息，则需要通过命令行将 NSX-T Edge Appliance 加入管理平面。

11. 指定 IP、DG 和子网掩码，然后向下滚动：

![图片](img_011.webp)

12. 指定 DNS 服务器列表、域搜索列表，然后点击 Next：

![图片](img_012.webp)

13. 查看详细信息并点击 Finish：

![图片](img_013.webp)

14. 也可以通过登录 vCenter ->“Recent Tasks”来监控 Edge VM 的部署进度：

![图片](img_014.webp)

安装可能需要 7-8 分钟。启动虚拟机，它将重启几次，最终会显示登录提示符。

15. 使用 admin 凭据登录 NSX-T Edge Appliance：
<strong>注意：</strong>部署后（首次）使用 admin 凭据登录非常重要，因为数据平面服务不会在 NSX-T Edge 上自动启动。

![图片](img_015.webp)

16. 运行以下命令验证网络设置是否正确：
<em>get interface eth0.<vlan_ID></em>
或
<em>get interface eth0</em>

![图片](img_016.webp)

17. 运行以下命令验证 NSX-T Edge Appliance 是否已加入管理平面：
<em>get managers</em>

![图片](img_017.webp)

如果 Edge Appliance 未加入管理平面，并且显示“No Managers Configured”的输出（如下图所示），请按照我的另一篇博客 [NSX-T Edge：“get managers”命令返回“No Managers Configured”](https://shuttletitan.com/nsx-t/nsx-t-edge-get-managers-command-returns-no-managers-configured/) 中的步骤操作。

![图片](img_018.webp)

对第二个 ESG 执行相同的步骤，如下图所示：

![图片](img_019.webp)

最后，如果您打算保持 SNMP/SSH 启用 – 请按照 [小贴士：启用/禁用某项服务（例如 SSH/SNMP），使其在 NSX-T EDGE VM 重启后保持生效](https://shuttletitan.com/nsx-t/quick-tip-enable-disable-a-service-e-g-ssh-snmp-to-persist-on-nsx-t-edge-vm-reboots/) 中的步骤操作。

至此，已成功完成使用 vSphere UI 在 ESXi 上安装 NSX-T Edge VM 的这一步骤。

让我们继续本系列中的下一篇博客[第 11 步 – 配置 Edge 传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)。
