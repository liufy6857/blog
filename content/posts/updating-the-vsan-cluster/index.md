---
title: "更新 vSAN 群集"
date: 2024-04-22T12:29:14Z
lastmod: 2024-04-22T12:29:14Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以通过以下链接访问并探索 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在这篇博文中，我想将我的 vSAN 集群从版本 8 更新到版本 8 Update 2。更新 vSAN 是一个多阶段过程。您必须先更新 vCenter，然后更新 ESXi，最后更新 vSAN 磁盘格式。我将按照以下顺序对整个技术栈进行完整更新：

1. 更新 vCenter Server
2. 更新 ESXi 主机。
3. 更新 vSAN 磁盘格式

> 在进行更新过程之前，与任何更新一样，您应该检查 ESXi 和 vSAN 的硬件兼容性，包括硬件组件、驱动程序、固件等。

### 更新 vCenter Server

我考虑到 vCenter 无法访问互联网或 VMware 更新存储库，因此希望执行离线更新。

1- 从[此链接](https://customerconnect.vmware.com/group/vmware/patch)下载补丁 ISO 镜像，您需要下载以“-FP.iso”结尾的文件。

2- 将 ISO 镜像上传到 vCenter 虚拟机可访问的数据存储中，然后将 ISO 挂载到 vCenter 虚拟机中。

![图片](img_001.webp)

3- 登录到 vCenter Server Appliance 管理界面 (https://appliance-IP-address-or-FQDN:5480)，然后导航到左侧面板并单击 <strong>Update</strong>，接着从右侧单击 <strong>CHECK UPDATES</strong>，并选择 <strong>Check CD-ROM</strong>。

![图片](img_002.webp)

5- 可用的更新将会显示。选中它并单击 <strong>Stage and Install</strong>。

![图片](img_003.webp)

6- 接受最终用户许可协议并单击 <strong>Next</strong>。系统预检查将对补丁进行验证。

![图片](img_004.webp)

7- 确认您已备份 vCenter，然后单击 <strong>Finish</strong>。

> 如果您没有任何 vCenter 备份，请确保在继续操作之前进行备份。

![图片](img_005.webp)

8- 更新安装成功后，验证 vCenter 及其功能。

![图片](img_006.webp)

9- 如果一切正常，现在就可以更新 ESXi 主机了。

### 更新 ESXi 主机

1- 在开始更新 ESXi 主机之前，请验证 vSAN <strong>Skyline Health</strong> 以确保集群的健康状况以及一切正常。（在我的环境中出现警告是因为嵌套 ESXi）

![图片](img_007.webp)

2- 从 <strong>[VMware 下载](https://customerconnect.vmware.com/downloads/details?downloadGroup=ESXI80U2B&productId=1345&rPId=117983)</strong> 获取所需 ESXi 版本的离线捆绑包 (Offline Bundle)。

3- 导航到 vSphere Lifecycle Manager 视图，将 ISO 镜像上传到 Lifecycle Manager 镜像仓库 (Image Depot)，然后从 <strong>Action</strong> 选项卡中选择 <strong>Import Updates</strong>。选择您下载的离线捆绑包并单击 <strong>Next</strong>。

> 如果 vCenter 可以访问互联网，它将自动从 VMware 存储库（VMware Repository）更新目录。

![图片](img_008.webp)

4- 导航到 vSAN 集群，在 <strong>Updates</strong>（更新）选项卡中，单击 <strong>Edit</strong>（编辑）按钮以选择您之前已上传的新映像（Image）。

![图片](img_009.webp)

5- 选择 ESXi 版本，根据需要自定义 <strong>Firmware</strong>（固件）和 <strong>Vendor Addon</strong>（供应商加载项），然后单击 <strong>Save</strong>（保存）。

![图片](img_010.webp)

6- 如果映像有效，它将被保存，随后 vCenter 会针对新映像运行合规性检查。单击 <strong>Stage All</strong>（暂存全部）开始对主机进行暂存。

> 您应该看不到任何警告；正如我之前提到的，由于我的家庭实验室采用的是嵌套虚拟化，因此才会出现这些警告。

![图片](img_011.webp)

暂存（Staging）是指将软件仓库组件从 vSphere Lifecycle Manager 下载到 ESXi 主机但暂不应用的过程。

![图片](img_012.webp)

7- 暂存完成后，单击 <strong>Remediate All</strong>（全部修复）以启动更新。

![图片](img_013.webp)

8- 将弹出 <strong>Review Remediation Impact</strong>（查看修复影响）窗口，查看相关信息，接受最终用户许可协议（EULA），然后单击 <strong>Start remediation</strong>（开始修复）。

![图片](img_014.webp)

9- 更新程序会将 ESXi 主机置于维护模式、执行升级、验证升级是否完成、退出维护模式，然后继续处理下一台主机。

![图片](img_015.webp)

您可以在 <strong>Image Compliance</strong>（映像合规性）中监控更新状态。

![图片](img_016.webp)

更新完成后，您将看到集群中的所有主机均与新映像保持合规。

![图片](img_017.webp)

10- vSAN 主机更新完成，现在可以执行磁盘格式升级了。单击 <strong>Pre-check Upgrade</strong>（升级预检查），系统将分析集群以检查是否存在可能阻碍成功升级的问题。

![图片](img_018.webp)

11- 如果收到 <strong>Ready to Upgrade</strong>（准备升级）提示，单击 <strong>Upgrade</strong>（升级）以启动向新版本 vSAN 磁盘格式的升级。

![图片](img_019.webp)

如您所见，我的全部 6 块磁盘均已成功升级到新版本。

![图片](img_020.webp)

12- 如果查看 Skyline Health，您将看到该功能的新版本。您可以监控集群组件的状态、诊断故障并排查问题。我非常喜欢这个新设计，因为它使故障排除和运行状况检查变得容易得多。

![图片](img_021.webp)

您已成功将 vSAN 集群更新至新版本！
