---
title: "ESXi – 从 SAN 进行 iSCSI 引导"
date: 2025-05-02T23:05:14Z
lastmod: 2025-05-02T23:05:14Z
categories:
  - "virtualization"
tags: ["VMware", "ISCSI", "ESXi", "存储"]
---

如果您正在为 ESXi 主机配置从 SAN 进行 iSCSI 引导（iSCSI boot from SAN），从一开始就需要牢记一个重要细节：每台 ESXi 主机都有其专用的 LUN。这意味着 LUN 与主机之间是一对一的关系——这些引导 LUN 不能跨多台主机共享。

一旦主机启动并运行，您会注意到一个有趣的现象：主机会“看到”一个 iSCSI 配置。您不会发现额外的虚拟交换机，但会出现一个与 iSCSI 相关的额外自定义 VMkernel 接口，名为 <strong>iScsiBootPG</strong>。

话虽如此，在本地存储上安装 ESXi 之后通常需要配置的所有内容仍然适用。您仍然需要设置两个独立的子网和两个 VMkernel 适配器，以便正确实现到共享存储的 iSCSI 多路径。配置 iSCSI 适配器，无论它是硬件适配器还是其他类型。如果您没有硬件 iSCSI 适配器，则需要配置软件 iSCSI 适配器（Software iSCSI adapter）。之后，您可以配置文件存储（datastore）——如果是全新调配的，请继续将其格式化为 VMFS。

---

## 配置固件 – 传统引导（Legacy Boot）

在 Dell iDRAC 中，System Setup 里的所有设置项<em>似乎</em>都藏得很深！我会尽力在此进行说明。不同制造商的配置方法各不相同。有些则直接位于网卡的固件中。

为此，我先从 System Setup 开始。选择 <strong>Device Settings</strong>。

![图片](img_001.webp)

我只打算配置第一个板载网卡（integrated NIC）。

![图片](img_002.webp)

选择 <strong>iSCSI Configuration</strong>。

![图片](img_003.webp)

选择 <strong>iSCSI Initiator Parameters</strong>。

![图片](img_004.webp)

添加 iSCSI 发起程序（initiator）的详细信息。为每个节点提供一个唯一的 iSCSI 限定名称（IQN）。

IQN 格式：<em>iqn.yyyy-mm.naming-authority:unique-name</em>

![图片](img_005.webp)

添加 iSCSI 目标（target）的详细信息。这些信息可能需要从存储管理员处获取，特别是 iSCSI 名称。

![图片](img_006.webp)

对于我这台特定主机，我还设置了 <strong>Legacy Boot Protocol</strong>。其他主机和制造商的实际情况<em>可能会</em>有所不同。

![图片](img_007.webp)

如果主机配置为 UEFI 引导（就像我的配置那样），则该选项将<em>不可</em>选。在这种情况下，需要采用不同的方法。

---

## 配置固件 – UEFI

在 <strong>System Setup</strong> 中，选择 <strong>Network Settings</strong>。

![图片](img_008.webp)

向下滚动到 <strong>UEFI ISCSI Settings</strong>。配置<em>发起程序</em>名称并启用该设备。

![图片](img_009.webp)

启用第一个连接并选择 <strong>Connection 1 Settings</strong>。

![图片](img_010.webp)

根据您的环境配置适当的设置。

- 要使用的接口
- 协议
- VLAN
- 发起程序设置
- 目标设置
- CHAP 设置

<strong>注意：</strong>即使我没有构建 SVI，也必须添加一个 Initiator Gateway。

![图片](img_011.webp)

![图片](img_012.webp)

退出所有界面并重启主机。如果一切配置<em>无误</em>，主机<em>应该</em>会引导至该 iSCSI 目标。

---

## 安装并检查 ESXi 配置

现在安装 ESXi 时，<em>应该</em>会有一个可供安装的<strong>远程 (Remote)</strong> 磁盘。

![图片](img_013.webp)

安装 ESXi 完成后，请继续重启主机。等待 DCUI（直接控制台用户界面）加载完毕，然后登录并完成基本标识设置——例如配置主机名、DNS 等。

完成后，您就可以使用 Web 浏览器登录到该主机了。

正如本文前面所提到的，您可能会注意到一些稍微不同寻常的地方：<strong>iSCSI 软件适配器 (iSCSI Software Adapter)</strong> 已经被启用并配置好了。这并不是默认行为——它是从 SAN 引导 (Boot-from-SAN) 环境特有的。如果您查看 <em>静态目标 (Static Targets)</em> 部分，就会发现引导目标已经定义在那里了。

![图片](img_014.webp)

接下来，我们来看看网络配置部分。您会在这里发现一些在常规环境中通常见不到的额外组件。

其中一个关键的新增项是一个名为 <strong>iScsiBootPG</strong> 的端口组。该端口组是我专门为 iSCSI 引导流量设置的专用网络的一部分——与我环境中的其余流量完全隔离。它配置了相应的 VLAN，以确保主机与存储目标之间的流量能够正确传输。

![图片](img_015.webp)

您还会看到列表中有 <strong>vmk1</strong>——这是一个为了处理 iSCSI 引导流量而自动创建的 VMkernel 适配器。正是它让主机能够在引导过程中通过网络与 SAN 进行通信。如果没有这个适配器，主机将无法访问其引导 LUN。

![图片](img_016.webp)

---

## 总结

从 iSCSI SAN 引导 ESXi 一开始可能看起来有点复杂，但一旦理清了流程，一切就会顺理成章。需要记住的关键点是：每台主机都需要自己的专用 LUN；尽管环境看起来可能略有不同——例如存在 iScsiBootPG 端口组和 vmk1 适配器——但它仍然遵循许多与本地存储相同的配置步骤。

正确设置固件（无论是使用 Legacy 还是 UEFI 引导）是该过程的关键部分，具体步骤因硬件厂商而异。搞定这一步之后，安装 ESXi 以及检查引导后的配置就会变得非常熟悉和轻松了。

归根结底，从 SAN 进行 iSCSI 引导提供了极大的灵活性和集中化的存储管理，对于无状态 (stateless) 或无盘主机尤为如此。只要您的网络规划清晰、固件配置正确，并且存储团队提供了准确的目标端详细信息，您就能在短时间内将其顺利运行起来。

---
