---
title: "以交互方式安装 ESXi 8.0"
date: 2022-10-12T00:00:00Z
lastmod: 2022-10-12T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "ESXi"]
---

本篇博文将带您逐步了解如何以交互方式安装 ESXi。

## ESXi 要求

---

请仔细阅读以下内容：

> 注意：本版本中的新增限制
>
> - 弃用 USB 或 SD 卡设备用于完整的 ESXi 安装：从 ESXi 8.0 开始，对旧版 SD 和 USB 设备的支持存在限制，且不再支持包含 SD 卡的新平台认证。启动库（boot bank）分区仍支持 SD 和 USB 设备。弃用使用 SD 和 USB 设备来存储 ESX-OSData 分区，最佳做法是提供一个容量至少为 32 GB 的单独持久本地设备来存储 ESX-OSData 卷。
> - ESXi 引导内存要求提高：ESXi 引导的最低内存要求已从 4GB 提高至 8GB。运行虚拟机所需的最低内存量保持不变，仍为 8GB。
> - 带有 DPU 的 ESXi 安装不支持“reboot -f”选项：尽管 ESXi 支持 -f 强制重新引导选项，但如果您在配有 DPU 的 ESXi 配置上使用 reboot -f，强制重新引导可能会导致无效状态。
> - 不能使用 Auto Deploy 在 DPU 上安装 ESXi。对于在 DPU 上全新安装 ESXi，可以使用交互式和脚本化方法。

> 注意：不支持的 CPU 不允许升级和安装
>
> - 对于使用 Broadcom bnxtnet 网卡驱动程序的 ESXi 主机，在安装或升级到 ESXi 8.0 之前，请确保网卡固件为兼容版本（例如 222.1.68.0 或更高版本）。
> - vSphere 8.0 不再支持硬件供应商已标记为“停止支持”（End of Support）或“生命周期结束”（End of Life）的 CPU。有关更多详细信息，请参阅 VMware 知识库文章 [82794。](https://kb.vmware.com/s/article/82794)
> - 弃用传统 BIOS：在 vSphere 8.0 中，强烈建议使用统一可扩展固件接口（UEFI）引导 ESXi 主机。某些 ESXi 8.0 主机可能无法在传统 BIOS 模式下成功引导。

- [ESXi 系统存储概述](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-474D003B-C6FB-465D-BC1B-5FD30F8E2209.html)
- [ESXi 硬件要求](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DEB8086A-306B-4239-BF76-E354679202FC.html)
- [使用远程管理应用程序](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-0E82A6CA-202A-4C5D-8811-53A7CF8D5CDC.html)
- [增强 ESXi 性能的建议](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-FF4F7C0F-FDED-4256-8331-037EC5A91A22.html)
- [ESXi 主机的入站和出站防火墙端口](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-171B99EA-15B3-4CC5-8B9A-577D8336FAA0.html)
- [系统日志记录所需的可用空间](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DD8C6FF2-1949-4C82-A4BA-578988CA7BA1.html)
- [VMware Host Client 系统要求](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-83042A09-281D-4B74-9176-8E882AD23432.html)
- [ESXi 密码和帐户锁定](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DC96FFDB-F5F2-43EC-8C73-05ACDAE6BE43.html)

## 下载 ESXi 安装程序

---

> 注意：在继续之前，请先向您的服务器供应商核对，确认他们是否未提供包含供应商专用驱动程序的自定义 ISO。在本演示中，我将使用标准的 ESXi ISO。

1. 使用 Customer Connect 帐户登录到 VMware Customer Connect
2. 导航至“Products and Accounts”>“All Products”。

![图片](img_001.webp)

1. 找到 VMware vSphere，然后点击“Download Product”。

![图片](img_002.webp)

1. 从“Select Version”下拉菜单中选择 VMware vSphere 版本。
2. 选择一个 VMware vSphere Hypervisor (ESXi) 版本，然后点击“GO TO DOWNLOADS”。

![图片](img_003.webp)

1. 下载 ESXi ISO 映像

![图片](img_004.webp)

> 注意：有关供应商专用的自定义 ISO，请参阅“Custom ISOs”。![图片](img_005.webp)

## 安装 ESXi

---

在本演示中，我将通过 IPMI 在服务器上安装 ESXi。我将通过其远程控制台挂载 ISO 并以交互方式安装 ESXi。

> 注意：我强烈建议您在安装 ESXi 8 之前启用支持安全引导（Secure Boot）的 UEFI，并确保在 BIOS 中配置了 TPM。因为在此版本中已宣布弃用对传统 BIOS 的支持。

> 如果配置并启用了 TPM，ESXi 主机将对 ESXi 配置进行加密。该功能已在 vSphere 7.0 Update 2 中添加。有关详细信息，请参阅[“Securing the ESXi Configuration”](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.security.doc/GUID-88CDDC04-73F4-44DB-BEF7-E7847E656E84.html)。

1. 通过 USB、IPMI、iDRAC、iLO 等介质从 ESXi 安装程序 ISO 引导。

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

1. 加载 ESXi 安装程序后，在“Welcome to the VMware ESXi Installation”对话框中按“Enter”键。

![图片](img_009.webp)

1. 在“End User License Agreement (EULA)”对话框中按“F11”。

![图片](img_010.webp)

1. ESXi 安装程序将扫描存储设备。发现存储设备后，使用键盘上的方向键选择所需的存储设备。按“Enter”键选择要安装 ESXi 分区的存储设备。

![图片](img_011.webp)

1. 选择键盘布局，使用键盘上的方向键滚动选择，然后按“Enter”继续。

![图片](img_012.webp)

1. 输入 root 密码，然后按“Enter”继续。

![图片](img_013.webp)

1. 按“F11”确认将对存储设备重新分区并开始安装。

![图片](img_014.webp)

![图片](img_015.webp)

1. 在“Installation Complete”（安装完成）对话框中按“Enter”重启并引导进入 ESXi。

![图片](img_016.webp)

![图片](img_017.webp)

1. 引导进入 ESXi 后，系统将显示 DCUI（直接控制台用户界面 / Direct Console User Interface）。在 DCUI 中，您可以配置管理网络设置。这允许您配置静态 IP 地址、DNS、VLAN、IPv6 等。有关 DCUI 的更多信息，请参阅以下 [VMware 文档](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-41638619-B14E-4074-BB90-DACAA1440C1C.html)。

> 注意：在本演示中，我使用 DHCP 来配置管理网络。

> DCUI ALT + 功能键
>
> - ALT+F1 = 切换到控制台。
> - ALT+F2 = 切换到 DCUI。
> - ALT+F11 = 返回横幅屏幕。
> - ALT+F12 = 在控制台上显示 VMkernel 日志。

![图片](img_018.webp)

1. 记下 DCUI 上的 IP 地址，我们将使用它通过 Web 浏览器访问 ESXi Host Client。
2. 在 Web 浏览器的地址栏中输入“https://”，并接受证书警告。

![图片](img_019.webp)

1. 在 ESXi Host Client 登录页面使用“root”账户登录。

![图片](img_020.webp)

1. 配置 CEIP 并点击“OK”继续

![图片](img_021.webp)

1. 您已成功安装 ESXi

![图片](img_022.webp)

### 后续操作

您有两种途径：既可以将该 ESXi 添加到 vCenter Server，也可以将该主机作为独立 ESXi 主机进行管理。请参阅以下 VMware 文档：

[关于 vSphere 单主机管理 - VMware Host Client](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-host-client/GUID-509C12B2-32F2-4928-B81B-DE87C7B2A5F6.html) [将主机添加到 vCenter 中的文件夹或数据中心](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-esxi-management/GUID-CCE2AEC1-FE9F-4387-8EBF-512CB4B51B26.html)

## ESXi Host Client v2

---

值得一提的是，ESXi Host Client 的新版本已随 vSphere 8 一起发布。该新版本使用 Clarity Design System 为用户界面带来了全新外观，提供了新的无障碍选项、自定义用户主题偏好、管理员登录横幅以及浏览器支持更新。有关更多信息，请参阅[“ESXi Host Client v2 易用性更新”](https://blogs.vmware.com/code/2022/10/12/esxi-host-client/)。

![图片](img_023.webp)
