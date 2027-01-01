---
title: "安装 VMware vCenter Server Appliance (VCSA) 8.0"
date: 2022-10-11T00:00:00Z
lastmod: 2022-10-11T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "vCenter", "VCSA"]
---

在本演练中，我将安装 vCenter Server Appliance (VCSA) 8.0。

## 部署 vCenter Server Appliance (VCSA) 的先决条件

- 下载 vCenter Server Appliance 安装程序
  - 可在[此处](https://customerconnect.vmware.com/downloads/get-download?downloadGroup=VC800)获取
- 验证您的系统是否满足最低软硬件要求。请参阅 [vCenter Server Appliance 的系统要求。](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-752FCA83-1A9B-499E-9C65-D5625351C0B5.html)
- 如果要在 ESXi 主机上部署该一体机，请验证该 ESXi 主机未处于锁定模式或维护模式，且不属于完全自动化的 DRS 集群。
- 如果要在 vCenter Server 实例清册的 DRS 集群上部署该一体机，请验证该集群包含至少一台未处于锁定模式或维护模式的 ESXi 主机。
- 如果计划使用 NTP 服务器进行时间同步，请验证 NTP 服务器正在运行，且 NTP 服务器与要在其上部署该一体机的目标服务器之间的时间已同步。
- 如果计划在一体机的网络设置中分配静态 IP 地址和 FQDN 作为系统名称，请验证是否已为该 IP 地址配置了正向和反向 DNS 记录。

> 有关先决条件的更多信息，请参见[此处。](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-8F62E118-4805-4B0A-904C-C561C1A692E7.html)

## 安装 vCenter Server Appliance (VCSA) 8

### 部署 vCenter Server Appliance

1. 挂载从 VMware 下载的 VCSA .ISO 镜像

![图片](img_001.webp)

1. 打开名为“vcsa-ui-installer”的文件夹

![图片](img_002.webp)

1. 根据您部署 VCSA 所使用的操作系统选择对应的文件夹。由于我使用的是 Windows 10 来部署 VCSA，因此我将选择“Win32”文件夹。

- 对于 Linux 操作系统，请转到 lin64 子目录并运行 installer 文件。
  - SUSE 15
  - Ubuntu 18.04、20.04、21.10
- 对于 Mac 操作系统，请转到 mac 子目录并运行 Installer.app 文件。
  - macOS 10.15、11、12
  - macOS Catalina、Big Sur、Monterey
- 对于 Windows 操作系统，请转到 win32 子目录并运行 installer.exe 文件。
  - Windows 10、11
  - Windows 2016 64 位
  - Windows 2019 64 位
  - Windows 2022 64 位

![图片](img_003.webp)

1. 运行“Installer.exe”打开 vCenter Server 安装程序。

![图片](img_004.webp)

1. 选择“Install”，并在简介屏幕上单击“Next”。

![图片](img_005.webp)

1. 接受最终用户许可协议并单击“Next”

![图片](img_006.webp)

1. 指定部署 vCenter Server Appliance 的目标。目标可以是 ESXi 主机或现有的 vCenter Server。在本次演示中，我将使用一台独立的 ESXi 主机。填写完表单后，单击“Next”继续。

![图片](img_007.webp)

> 注意：可能会出现证书警告。单击“Yes”继续。

1. 指定 vCenter Server 的虚拟机设置。单击“Next”继续。

- VM Name - 虚拟机名称
- Set root password - 提供密码
- Confirm root password - 确认 root 密码

![图片](img_008.webp)

1. 为您的环境选择 VCSA 部署大小。在本次演示中，部署大小我将选择“Small”，存储大小选择“Default”。单击“Next”继续。

##### 部署大小

- Tiny（微型）
  - 部署配备 2 个 CPU 和 14 GB 内存的一体机。适用于最多包含 10 台主机或 100 台虚拟机的环境。
- Small（小型）
  - 部署配备 4 个 CPU 和 21 GB 内存的一体机。适用于最多包含 100 台主机或 1,000 台虚拟机的环境。
- Medium（中型）
  - 部署配备 8 个 CPU 和 30 GB 内存的一体机。适用于最多包含 400 台主机或 4,000 台虚拟机的环境。
- Large（大型）
  - 部署配备 16 个 CPU 和 39 GB 内存的一体机。适用于最多包含 1,000 台主机或 10,000 台虚拟机的环境。
- X-Large（超大型）
  - 部署配备 24 个 CPU 和 58 GB 内存的一体机。适用于最多包含 2,000 台主机或 35,000 台虚拟机的环境。

##### 存储大小 (Storage Size)

- Default（默认）
  - 对于微型 (tiny) 部署规模，部署具有 579 GB 存储空间的设备。
  - 对于小型 (small) 部署规模，部署具有 694 GB 存储空间的设备。
  - 对于中型 (medium) 部署规模，部署具有 908 GB 存储空间的设备。
  - 对于大型 (large) 部署规模，部署具有 1358 GB 存储空间的设备。
  - 对于超大型 (x-large) 部署规模，部署具有 1283 GB 存储空间的设备。
- Large（大）
  - 对于微型 (tiny) 部署规模，部署具有 1992 GB 存储空间的设备。
  - 对于小型 (small) 部署规模，部署具有 2046 GB 存储空间的设备。
  - 对于中型 (medium) 部署规模，部署具有 2140 GB 存储空间的设备。
  - 对于大型 (large) 部署规模，部署具有 1958 GB 存储空间的设备。
  - 对于超大型 (x-large) 部署规模，部署具有 2383 GB 存储空间的设备。
- X-Large（超大）
  - 对于微型 (tiny) 部署规模，部署具有 4279 GB 存储空间的设备。
  - 对于小型 (small) 部署规模，部署具有 4304 GB 存储空间的设备。
  - 对于中型 (medium) 部署规模，部署具有 4468 GB 存储空间的设备。
  - 对于大型 (large) 部署规模，部署具有 4518 GB 存储空间的设备。
  - 对于超大型 (x-large) 部署规模，部署具有 4620 GB 存储空间的设备。

> 注意：有关部署规模的详细信息，请参见 [vCenter Server Appliance 的硬件要求](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-752FCA83-1A9B-499E-9C65-D5625351C0B5.html) 以及[部署 vCenter Server Appliance 所需的信息](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-F06BA415-66D8-42CD-9151-701BBBCE8D65.html)。

![图片](img_009.webp)

1. 选择数据存储 (Datastore) 以确定 VCSA 的存储位置。点击“Next”继续。

> 注意：在本次演示中我勾选了“Enable Thin Disk Mode”（启用精简置备磁盘模式）。如果启用精简置备磁盘模式，数据存储大小应至少具有 25GB 的可用空间。

![图片](img_010.webp)

1. 配置 VCSA 的网络设置。点击“Next”继续。

- Network（网络）- 选择用于 VCSA 的端口组
- IP Version（IP 版本）- 选择 IPv4 或 IPv6
- IP assignment（IP 分配）- 选择 Static（静态）或 DHCP
- FQDN - 提供 VCSA 的完全限定域名 (FQDN) 或 IP 地址。（vcentername.domain.com 或 x.x.x.x）
  注意：设备的 IP 地址或 FQDN 将用作系统名称。建议使用 FQDN。但是，如果要使用 IP 地址，请为设备使用静态 IP 地址分配，因为通过 DHCP 分配的 IP 地址可能会更改。
- IP Address（IP 地址）- 提供 VCSA 的 IP 地址 (x.x.x.x)
- Subnet Mask or Prefix Length（子网掩码或前缀长度）- 提供 VCSA 网络的子网掩码或前缀长度。（x.x.x.x 或 xx）
- Default Gateway（默认网关）- 提供默认网关 (x.x.x.x)
- DNS Servers（DNS 服务器）- 提供 VCSA 的 DNS 服务器 IP 地址。(x.x.x.x,x.x.x.x)
- Common Ports（通用端口）- 保留默认值，除非您需要针对您的环境进行自定义。

![图片](img_011.webp)

1. 检查您的配置并点击“Finish”，开始部署 VCSA 的阶段 1 (stage 1)。

![图片](img_012.webp)

![图片](img_013.webp)

1. 成功完成 VCSA 的阶段 1 之后，点击“Continue”以进入阶段 2 (stage 2)。

![图片](img_014.webp)

1. 查看简介页面并点击“Next”继续。

![图片](img_015.webp)

1. 为 VCSA 配置 NTP 和 SSH。配置好 NTP 和 SSH 后，点击“Next”继续。

- Time synchronization mode（时间同步模式）
  - 选择以下选项之一：
    - synchronize time with NTP Server（与 NTP 服务器同步时间）
      - 使用网络时间协议 (NTP) 服务器同步时间。如果选择此选项，必须输入以逗号分隔的 NTP 服务器名称或 IP 地址。
    - synchronize time with the ESXi host（与 ESXi 主机同步时间）
      - 启用定期时间同步，VMware Tools 会将客户机操作系统的时钟设置为与 ESXi 主机的时间相同。
- SSH Access（SSH 访问）
  - 选择以下选项之一：
    - Disabled（已禁用）
    - Enabled（已启用）

> 注意：对于 vCenter Server 高可用性 (HA)，需要启用 SSH 访问 (Enable SSH access)。

![图片](img_016.webp)

1. 选择您的 SSO 配置并点击“Next”继续。

> SSO（单点登录）域允许您创建用于 vSphere 环境的新本地身份源。这**不是**您的 Active Directory 域！

- 创建新的 SSO 域（Create new a SSO domain）
  - Single Sign-On 域（强烈建议保留为“vsphere.local”）
    - vsphere.local
  - Single Sign-On 用户名
    - administrator
  - Single Sign-On 密码
    - 为“administrator”账户创建密码
  - 确认密码
    - 确认“administrator”账户的密码
- 加入现有的 SSO 域（Join Existing SSO Domain）
  - 此选项允许您加入另一个 vSphere SSO 域。

> 在本次演示中，我将创建一个新的 SSO 域。

![图片](img_017.webp)

1. 配置 CEIP 并单击“Next”继续。

![图片](img_018.webp)

1. 查看“Ready to complete”屏幕并验证配置。单击“Finish”启动阶段 2。

![图片](img_019.webp)

![图片](img_020.webp)

1. 成功完成阶段 2 后，系统将提供一个 URL。单击该 URL 以启动 vSphere Client。您现在可以关闭 vCenter Server 安装程序。

![图片](img_021.webp)

1. 单击“Launch vSphere Client (HTML5)”。

![图片](img_022.webp)

1. 使用 [administrator@vsphere.local](mailto:administrator@vsphere.local) 账户登录 vSphere Client。

![图片](img_023.webp)

1. 您已成功部署 vCenter Server Appliance！

![图片](img_024.webp)

### 后续步骤

您现在可以开始添加清单项，例如新建数据中心、新建集群、添加 ESXi 主机、创建虚拟机等，或者开始进行 vCenter Server 配置，例如添加许可证、配置权限等。请参阅 VMware 文档[部署 vCenter Server Appliance 后的操作](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-F06BA415-66D8-42CD-9151-701BBBCE8D65.html)。

### 参考资料

[vSphere 安装和设置简介](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-installation/GUID-A71D7F56-6F47-43AB-9C4E-BAA89310F295.html)
