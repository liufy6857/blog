---
title: "安装 VMware vCenter Server Appliance (VCSA) 7.0U3"
date: 2021-10-10T00:00:00Z
lastmod: 2021-10-10T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "VCSA"]
---

在本演练中，我将安装 vCenter Server Appliance (VCSA) 7 Update 3。

## 部署 vCenter Server Appliance (VCSA) 的先决条件

- 下载 vCenter Server Appliance 安装程序
  - 可在[此处](https://customerconnect.vmware.com/downloads/details?downloadGroup=VC70U3A&productId=974&rPId=76099)获取
- 验证系统是否满足最低软硬件要求。请参阅 [vCenter Server Appliance 的系统要求。](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-752FCA83-1A9B-499E-9C65-D5625351C0B5.html#GUID-752FCA83-1A9B-499E-9C65-D5625351C0B5)
- 如果要在 ESXi 主机上部署该一体机（appliance），请验证该 ESXi 主机未处于锁定模式或维护模式，且不属于完全自动化的 DRS 集群。
- 如果要在 vCenter Server 实例清单中的 DRS 集群上部署该一体机，请验证该集群包含至少一台未处于锁定模式或维护模式的 ESXi 主机。
- 如果计划使用 NTP 服务器进行时间同步，请验证 NTP 服务器正在运行，并且 NTP 服务器与要在其上部署该一体机的目标服务器之间的时间已同步。
- 如果计划在一体机的网络设置中分配静态 IP 地址和 FQDN 作为系统名称，请验证是否已为该 IP 地址配置了正向和反向 DNS 解析记录。

> 有关先决条件的更多信息，请参见[此处。](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-8F62E118-4805-4B0A-904C-C561C1A692E7.html)

## 安装 vCenter Server Appliance (VCSA) 7 Update 3

### 部署 vCenter Server Appliance

1. 挂载从 VMware 下载的 VCSA .ISO 镜像

![图片](img_001.webp)

1. 打开名为“vcsa-ui-installer”的文件夹

![图片](img_002.webp)

1. 根据部署 VCSA 所用的操作系统选择正确的文件夹。由于我使用的是 Windows 10 来部署 VCSA，因此我将选择“Win32”文件夹。

- lin64 - Linux
  - SUSE 15
  - Ubuntu 16.04 和 18.04
- mac - macOS
  - macOS v10.13、10.14、10.15
  - macOS High Sierra、Mojave、Catalina
- Win32 - Windows 操作系统
  - Windows 8、8.1、10
  - Windows 2012 64 位
  - Windows 2012 R2 64 位
  - Windows 2016 64 位
  - Windows 2019 64 位

![图片](img_003.webp)

1. 运行“Installer.exe”打开 vCenter Server 安装程序。

![图片](img_004.webp)

1. 选择“Install”（安装），然后在介绍界面点击“Next”（下一步）。

![图片](img_005.webp)

*[图片 — 原站图片不可用]*

1. 接受最终用户许可协议并点击“Next”（下一步）

![图片](img_007.webp)

1. 指定部署 vCenter Server Appliance 的目标位置。目标可以是 ESXi 主机或现有的 vCenter Server。在本演示中，我将使用一台独立的 ESXi 主机。填写完表单后，点击“Next”（下一步）继续。

![图片](img_008.webp)

> 注意：可能会出现证书警告。点击“Yes”（是）继续。

1. 指定 vCenter Server 的虚拟机设置。点击“Next”（下一步）继续。

- VM Name - 虚拟机名称
- Set root password - 提供 root 密码
- Confirm root password - 确认 root 密码

![图片](img_009.webp)

1. 根据您的环境选择 VCSA 的部署大小。在本演示中，部署大小我将使用“Small”（微型/小型），存储大小使用“Default”（默认）。点击“Next”（下一步）继续。

##### 部署大小

- Tiny（微型）
  - 部署具有 2 个 CPU 和 12 GB 内存的一体机。适用于最多包含 10 台主机或 100 台虚拟机的环境。
- Small（小型）
  - 部署具有 4 个 CPU 和 19 GB 内存的一体机。适用于最多包含 100 台主机或 1,000 台虚拟机的环境。
- Medium（中型）
  - 部署具有 8 个 CPU 和 28 GB 内存的一体机。适用于最多包含 400 台主机或 4,000 台虚拟机的环境。
- Large（大型）
  - 部署具有 16 个 CPU 和 37 GB 内存的一体机。适用于最多包含 1,000 台主机或 10,000 台虚拟机的环境。
- X-Large（超大型）
  - 部署具有 24 个 CPU 和 56 GB 内存的一体机。适用于最多包含 2,000 台主机或 35,000 台虚拟机的环境。

##### 存储大小 (Storage Size)

- 默认 (Default)
  - 对于微型 (Tiny) 部署规模，部署具有 415 GB 存储空间的设备。
  - 对于小型 (Small) 部署规模，部署具有 480 GB 存储空间的设备。
  - 对于中型 (Medium) 部署规模，部署具有 700 GB 存储空间的设备。
  - 对于大型 (Large) 部署规模，部署具有 1065 GB 存储空间的设备。
  - 对于超大型 (X-Large) 部署规模，部署具有 1805 GB 存储空间的设备。
- 大型 (Large)
  - 对于微型 (Tiny) 部署规模，部署具有 1490 GB 存储空间的设备。
  - 对于小型 (Small) 部署规模，部署具有 1535 GB 存储空间的设备。
  - 对于中型 (Medium) 部署规模，部署具有 1700 GB 存储空间的设备。
  - 对于大型 (Large) 部署规模，部署具有 1765 GB 存储空间的设备。
  - 对于超大型 (X-Large) 部署规模，部署具有 1905 GB 存储空间的设备。
- 超大型 (X-Large)
  - 对于微型 (Tiny) 部署规模，部署具有 3245 GB 存储空间的设备。
  - 对于小型 (Small) 部署规模，部署具有 3295 GB 存储空间的设备。
  - 对于中型 (Medium) 部署规模，部署具有 3460 GB 存储空间的设备。
  - 对于大型 (Large) 部署规模，部署具有 3525 GB 存储空间的设备。
  - 对于超大型 (X-Large) 部署规模，部署具有 3665 GB 存储空间的设备。

> 注意：有关部署规模的更多信息，请参见 [vCenter Server Appliance 的硬件要求](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-88571D8A-46E1-464D-A349-4DC43DCAF320.html) 和[部署 vCenter Server Appliance](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-077C7523-E0EA-4922-8D48-C026916323C4.html)所需的信息。

![图片](img_010.webp)

1. 选择数据存储 (Datastore) 以确定 VCSA 的存储位置。单击“下一步 (Next)”继续。

> 注意：在此演示中我勾选了“启用精简置备模式 (Enable Thin Disk Mode)”。如果启用精简置备模式，数据存储大小至少需要保留 25GB 的可用空间。

![图片](img_011.webp)

1. 配置 VCSA 的网络设置。单击“下一步 (Next)”继续。

- 网络 (Network) - 选择 VCSA 要使用的端口组
- IP 版本 (IP Version) - 选择 IPv4 或 IPv6
- IP 分配 (IP assignment) - 选择静态 (Static) 或 dhcp
- FQDN - 提供 VCSA 的完全限定域名 (FQDN) 或 IP 地址（例如 vcentername.domain.com 或 x.x.x.x）
  注意：设备的 IP 地址或 FQDN 将用作系统名称。建议使用 FQDN。但是，如果想要使用 IP 地址，请为设备使用静态 IP 地址分配，因为通过 DHCP 分配的 IP 地址可能会发生更改。
- IP 地址 (IP Address) - 提供 VCSA 的 IP 地址 (x.x.x.x)
- 子网掩码或前缀长度 (Subnet Mask or Prefix Length) - 提供 VCSA 网络的子网掩码或前缀长度（x.x.x.x 或 xx）
- 默认网关 (Default Gateway) - 提供默认网关 (x.x.x.x)
- DNS 服务器 (DNS Servers) - 提供 VCSA 的 DNS 服务器 IP 地址（x.x.x.x,x.x.x.x）
- 常用端口 (Common Ports) - 保留默认值，除非您需要针对自己的环境进行自定义。

![图片](img_012.webp)

1. 检查您的配置，然后单击“完成 (Finish)”启动部署 VCSA 的阶段 1。

![图片](img_013.webp)

1. 成功完成 VCSA 的阶段 1 后，单击“继续 (Continue)”进入阶段 2。

![图片](img_014.webp)

1. 查看介绍页面，然后单击“下一步 (Next)”继续。

![图片](img_015.webp)

1. 为 VCSA 配置 NTP 和 SSH。配置好 NTP 和 SSH 后，单击“下一步 (Next)”继续。

- 时间同步模式 (Time synchronization mode)
  - 选择以下选项之一：
    - 与 NTP 服务器同步时间 (synchronize time with NTP Server)
      - 使用网络时间协议 (NTP) 服务器同步时间。如果选择此选项，必须输入 NTP 服务器的名称或 IP 地址，并用逗号隔开。
    - 与 ESXi 主机同步时间 (synchronize time with the ESXi host)
      - 启用定期时间同步，VMware Tools 会将客户机作系统的时间设置为与 ESXi 主机的时间相同。
- SSH 访问 (SSH Access)
  - 选择以下选项之一：
    - 已禁用 (Disabled)
    - 已启用 (Enabled)

> 注意：对于 vCenter Server 高可用性 (HA)，需要启用 SSH 访问。

![图片](img_016.webp)

1. 选择您的 SSO 配置，然后单击“下一步 (Next)”继续。

> SSO（单点登录）域允许您创建一个新的本地身份源，供您的 vSphere 环境使用。这**不是**您的 Active Directory 域！

- 创建新的 SSO 域（Create a new SSO domain）
  - Single Sign-On Domain（强烈建议保留默认的 “vsphere.local”）
    - vsphere.local
  - Single Sign-On username
    - administrator
  - Single Sign-On Password
    - 为 “administrator” 帐户创建密码
  - Confirm password
    - 确认 “administrator” 帐户的密码
- 加入现有 SSO 域（Join Existing SSO Domain）
  - 此选项允许您加入另一个 vSphere SSO 域。

> 在本演示中，我将创建一个新的 SSO 域。

![图片](img_017.webp)

1. 配置 CEIP（客户体验改善计划），然后单击 “Next” 继续。

![图片](img_018.webp)

1. 查看 “Ready to complete” 屏幕并核实配置。单击 “Finish” 启动阶段 2。

![图片](img_019.webp)

![图片](img_020.webp)

1. 成功完成阶段 2 后，系统将显示一个 URL。单击该 URL 启动 vSphere Client。现在您可以关闭 vCenter Server 安装程序了。

![图片](img_021.webp)

1. 单击 “Launch vSphere Client (HTML5)”。

![图片](img_022.webp)

1. 使用 [administrator@vsphere.local](mailto:administrator@vsphere.local) 帐户登录 vSphere Client。

![图片](img_023.webp)

1. 您已成功部署 vCenter Server Appliance！

![图片](img_024.webp)

### 后续步骤

您现在可以开始添加清单项，例如新建数据中心、新建集群、添加 ESXi 主机、创建虚拟机等；也可以开始配置 vCenter Server，例如添加许可证、配置权限等。请参阅 VMware 文档中的 [vCenter Server Configuration](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vcenter.configuration.doc/GUID-3191913D-621E-4AA1-8F98-55CBB09E0C9F.html)

### 参考资料

[vCenter Server 安装和设置 - VMware vSphere 7.0](https://docs.vmware.com/en/VMware-vSphere/7.0/vsphere-vcenter-server-70-installation-guide.pdf)
