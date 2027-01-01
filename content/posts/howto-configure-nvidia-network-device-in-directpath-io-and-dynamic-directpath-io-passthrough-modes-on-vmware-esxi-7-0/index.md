---
title: "如何在 VMware ESXi 7.0 上以 DirectPath IO 和 Dynamic DirectPath IO 直通模式配置 NVIDIA 网络设备"
date: 2026-06-30T20:58:12Z
lastmod: 2026-06-30T20:58:12Z
categories:
  - "network"
tags: ["NVIDIA", "网络", "ESXi", "PCI 直通", "DirectPath IO", "vSphere", "网卡"]
series: ["NVIDIA 网络加速 VMware 实践"]
series_order: 4
---

<em>创建于 2020 年 4 月 6 日</em>

## 简介
本文介绍了在 VMware ESXi 7.0 上将 NVIDIA 网络设备配置为 DirectPath I/O 和 Dynamic DirectPath I/O 直通模式以及从中移除该配置的步骤。

可分配硬件（Assignable Hardware）是一个框架，允许 Dynamic DirectPath I/O 使用 vSphere HA 和 DRS 进行 VM 的初始放置。

当使用 NVIDIA vGPU 配置文件打开 VM 电源时，DRS 将选择一台 ESXi 主机来放置该 VM。

可分配硬件要求 VM 使用<strong>硬件版本 17</strong>。

<strong>Dynamic DirectPath I/O 设备的 DRS 负载均衡尚不可用。因此仅适用于 VM 的初始放置。</strong>

## 参考资料
- [vSphere 7 – 可分配硬件](https://blogs.vmware.com/vsphere/2020/03/vsphere-7-assignable-hardware.html)
- [VMware® ESXi Server 的 ConnectX® 以太网驱动](http://www.mellanox.com/page/products_dyn?product_family=29)
- [vSphere 命令行界面概念和示例](https://vdc-download.vmware.com/vmwb-repository/dcr-public/24be7af7-d9cd-48d9-bab8-8c91614be19d/ed3dcaae-2ec1-46fd-9b1a-b7048d837f52/vsphere-esxi-vcenter-server-67-command-line-interface-concepts-examples-guide.pdf)

## DirectPath I/O 和 Dynamic DirectPath I/O 直通模式
![image2020-4-7_11-33-56.png](img_001.webp)

## 配置 NVIDIA 网络设备直通
在为设备配置 PCI 直通之前，请确保平台和设备满足 PCI 直通要求，请参阅 [VMware vSphere VMDirectPath I/O：平台和设备要求 (2142307)](https://kb.vmware.com/s/article/2142307?r=2&other.KM_Utility.getAllTranslatedLanguages=1&other.KM_Utility.getArticleDetails=1&other.KM_Utility.getArticleMetadata=1&ui-comm-runtime-components-aura-components-siteforce-qb.Quarterback.validateRoute=1&ui-force-components-controllers-hostConfig.HostConfig.getConfigData=1)。

要在 ESXi 主机上配置直通设备：

1. 从 VMware vSphere Client 的清单中<strong>选择一台 ESXi</strong> 主机。

2. 使 ESXi 主机[<strong>进入维护模式</strong>](https://pubs.vmware.com/vsphere-6-5/index.jsp?topic=%2Fcom.vmware.vcli.examples.doc%2FGUID-8B7791B1-8CFF-48AE-A4B2-0464867ECE1F.html)。

3. 在<strong>导航器</strong>中单击<strong>配置</strong>、<strong>硬件</strong>和<strong>PCI 设备</strong>。“直通配置”页面列出所有可用的直通设备。

4. <strong>单击</strong> <strong>配置直通</strong>。

5. <strong>选择</strong> <strong>设备</strong>并添加<strong>硬件标签</strong>（“ConnectX-5”）。

![image2020-4-7_21-52-59.png](img_002.webp)

6. <strong>单击</strong> <strong>确定</strong>。

该设备的<strong>PCI 插槽</strong>为 <strong>13:00.1。</strong>

7. <strong>验证</strong>已为设备配置直通模式：

a. 从 <strong>VMware vSphere Client</strong> 的清单中<strong>选择一台 ESX\ESXi</strong> 主机。

b. 在<strong>导航器</strong>中单击<strong>配置、硬件、PCI 设备和已启用直通的设备</strong>。<strong>已启用直通的设备</strong>页面列出所有已启用的直通设备。

c. <strong>验证</strong>：

![image2020-4-7_21-50-20.png](img_003.webp)

8. 使 ESXi 主机[<strong>退出维护模式</strong>](https://pubs.vmware.com/vsphere-6-5/index.jsp?topic=%2Fcom.vmware.vcli.examples.doc%2FGUID-8B7791B1-8CFF-48AE-A4B2-0464867ECE1F.html)。

## 在虚拟机上配置 PCI 设备：
1. 在 vSphere Client 的<strong>导航器</strong>中，<strong>右键单击</strong>该<strong>虚拟机</strong>并单击<strong>编辑设置</strong>。
2. <strong>选择</strong> <strong>虚拟硬件</strong>选项卡。
3. <strong>单击</strong> <strong>添加其他设备</strong>。

![image2020-4-7_12-18-0.png](img_004.webp)

<strong>选择 PCI 设备</strong>。

1.
  1. <strong>选择</strong> <strong>DirectPath IO</strong> 或 <strong>Dynamic DirectPath IO。</strong>
  2. 在<strong>选择硬件</strong>下拉菜单中，选择<strong>PCI 设备。</strong>
     ![image2020-4-7_12-34-35.png](img_005.webp)
  3. <strong>单击</strong> <strong>确定</strong>。

<strong>注意：</strong>分配设备后，虚拟机会自动对完整配置的内存大小进行内存预留。

![image2020-4-7_12-37-7.png](img_006.webp)

<strong>完成！</strong>

## 检查 Distributed Resource Scheduler (DRS) 对工作负载 Dynamic DirectPath I/O 的初始放置
在检查 Distributed Resource Scheduler (DRS) 对工作负载的初始放置之前，请确保已启用 vSphere DRS：

1. 从 <strong>VMware vSphere Client</strong> 的清单中<strong>选择</strong>一个<strong>集群</strong>主机。

2. <strong>确保</strong> <strong>vSphere DRS 已开启。</strong>

3. <strong>将自动化级别</strong>设置为 <strong>手动</strong>。然后<strong>单击确定</strong>。

![image2020-4-9_22-4-3.png](img_007.webp)

我们将自动化级别设置为“手动”只是为了查看放置建议。之后您可以将 DRS 恢复为贵公司的策略级别。

### Distributed Resource Scheduler (DRS) 对工作负载 Dynamic DirectPath I/O 的初始放置
您需要在所有 ESXi 服务器上使用相同的已启用 PCI 直通的设备（设备 PCI ID），以便 DRS 对工作负载 Dynamic DirectPath I/O 进行初始放置。

在我们的案例中为 <strong>13:00.1</strong>

1. 在 vSphere Client 的<strong>导航器</strong>中，<strong>右键单击</strong>已<strong>关闭电源</strong>的<strong>虚拟机</strong>，单击<strong>电源</strong>和<strong>打开电源</strong>。

2. 您将看到“打开电源建议”。

![image2020-4-9_22-9-3.png](img_008.webp)

3. <strong>验证</strong> VM 客户机操作系统中存在该网络适配器。

4. <strong>关闭</strong> <strong>VM</strong> 电源。

5.<strong>使</strong> <strong>ESXi 服务器进入</strong><strong>维护模式。</strong>

6.<strong>打开</strong> <strong>VM</strong> 电源。

7. 您将看到新的“打开电源建议”。

![image2020-4-9_22-16-40.png](img_009.webp)

<strong>完成！</strong>

## 从虚拟机上移除 PCI 设备
1. 在 vSphere Client 的<strong>导航器</strong>中，<strong>右键单击</strong>该<strong>虚拟机</strong>并单击<strong>编辑设置</strong>。
2. <strong>选择</strong> <strong>虚拟硬件</strong>选项卡。
3. 在要移除的 PCI 设备上<strong>单击</strong> <strong>X</strong>。然后<strong>单击确定</strong>。

![image2020-4-12_13-48-38.png](img_010.webp)

## 将 NVIDIA 网络设备恢复为非直通模式
要强制更改为非直通模式，请完成以下步骤：

1. 从 VMware vSphere Client 的清单中<strong>选择一台 ESXi</strong> 主机。

2. 使 ESXi 主机[<strong>进入维护模式</strong>](https://pubs.vmware.com/vsphere-6-5/index.jsp?topic=%2Fcom.vmware.vcli.examples.doc%2FGUID-8B7791B1-8CFF-48AE-A4B2-0464867ECE1F.html)。

3. 在<strong>导航器</strong>中单击<strong>配置</strong>、<strong>硬件</strong>和<strong>PCI 设备</strong>。“直通配置”页面列出所有可用的直通设备。

4. <strong>单击</strong> <strong>配置直通</strong>。

5. <strong>取消选择</strong>要更改为非直通模式的设备。

![image2020-4-7_12-6-47.png](img_011.webp)

5. 单击<strong>确定</strong>。

9.使 ESXi 主机[<strong>退出维护模式</strong>](https://pubs.vmware.com/vsphere-6-5/index.jsp?topic=%2Fcom.vmware.vcli.examples.doc%2FGUID-8B7791B1-8CFF-48AE-A4B2-0464867ECE1F.html)。

<strong>完成！</strong>

## 作者
