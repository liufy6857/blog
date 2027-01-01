---
title: "部署和配置 Unified Access Gateway"
date: 2022-12-19T16:42:15Z
lastmod: 2022-12-19T16:42:15Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "UAG"]
---

VMware Unified Access Gateway (UAG) 是一种充当内部网络安全网关的虚拟设备。它通常安装在隔离区（DMZ）中，以确保进入企业数据中心的唯一流量是代表经过强身份验证的远程用户的流量，从而为最终用户实现从外部网络安全远程访问各种内部资源。

![图片](img_001.webp)

<strong>Unified Access Gateway</strong> 或 <strong>UAG</strong> 是 VMware Horizon 和 Workspace ONE 部署的核心，它为不同的使用场景和协议提供了多项基本服务，包括：

- 安全访问 Horizon 虚拟桌面和应用程序
- 安全访问内部资源（VMware Tunnel）
- 安全访问内部网站（Web 反向代理）
- 安全访问内部文件共享或 SharePoint 存储库（Content Gateway）
- 安全访问电子邮件基础架构（Secure Email Gateway）

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [<strong>部署和配置 Unified Access Gateway</strong>](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

本文将向您展示如何为您的环境安装和配置 UAG。

## 部署 Unified Access Gateway OVF

部署 UAG 有两种方法：通过 <strong>vCenter</strong> 手动部署 OVA，或使用 <strong>PowerShell</strong> 自动化该流程。在本例中，我更倾向于通过 vCenter 手动部署 OVA。

1- 下载 [VMware Unified Access Gateway 2209](https://customerconnect.vmware.com/en/downloads/details?downloadGroup=UAG2209_DLG&productId=1363&rPId=95699) OVA 文件。

> Unified Access Gateway OVA 有两个版本：非 FIPS 版本和 FIPS 版本。通常您需要使用非 FIPS 版本。

![图片](img_002.webp)

2- 下载 OVF 文件后，登录 vCenter，右键单击 <strong>Cluster</strong>，然后选择 <strong>Deploy OVF Template</strong>（部署 OVF 模板）。

![图片](img_003.webp)

3- 在 <strong>Select an OVF Template</strong>（选择 OVF 模板）页面上，选择 <strong>Local file</strong>（本地文件）并单击 <strong>Upload files</strong>（上传文件）。导航到下载的文件并单击 <strong>Open</strong>（打开）。选中的文件将显示出来，单击 <strong>Next</strong>（下一步）。

![图片](img_004.webp)

4- 为虚拟机提供一个合适的名称并选择一个文件夹，然后单击 <strong>Next</strong>（下一步）。

![图片](img_005.webp)

5- 在 <strong>Select a compute resource</strong>（选择计算资源）页面上，选择主机或群集，然后单击 <strong>Next</strong>（下一步）。

![图片](img_006.webp)

6- 在 <strong>Review Details</strong>（查看详细信息）页面上，单击 <strong>Next</strong>（下一步）。

![图片](img_007.webp)

7- 在 <strong>Configuration</strong>（配置）页面上，选择所需的部署配置，然后单击 <strong>Next</strong>（下一步）。Unified Access Gateway 支持使用单网卡、双网卡或三网卡（NIC）的部署。

- 最简单的 UAG 部署是使用 <strong>单网卡（single NIC）</strong>，所有网络流量都汇聚到一个网络中。
- <strong>双网卡（two NICs）</strong> 将未经身份验证的用户流量与后端及管理流量分离开来。
- <strong>三网卡（three NICs）</strong> 将所有流量彼此相互隔离。

![图片](img_008.webp)

您可以[在此处](https://docs.vmware.com/en/Unified-Access-Gateway/2209/uag-deploy-config/GUID-FFC6B49E-07E2-42F0-AA6D-8811E5340BD6.html)找到有关部署配置类型的更多信息。如上图所示的 <strong>双网卡部署</strong> 中，一个网卡用于未经身份验证的 Internet 访问或外部网络，另一个网卡用于经过身份验证的后端和管理流量。这种部署类型非常适合生产环境。在本示例中我也选择了这种配置类型。

![图片](img_009.webp)

8- 在 <strong>Select storage</strong>（选择存储）页面上，选择虚拟磁盘格式和数据存储，然后单击 <strong>Next</strong>（下一步）。

![图片](img_010.webp)

9- 在 <strong>Select networks</strong>（选择网络）页面上，为每个源选择目标网络，然后单击 <strong>Next</strong>（下一步）。因为我选择了双网卡配置，所以 Internet 流量应走一个网卡，而管理和后端流量应走另一个网卡。

![图片](img_011.webp)

10- 在 <strong>Customize template</strong>（自定义模板）页面上，将 NIC1 和 NIC2 的 IPMode 设置为 <strong>STATICV4</strong>，然后向下滚动。

![图片](img_012.webp)

11- 输入用于<strong>互联网网络</strong>（外部网络）接口的 NIC1 (eth0) IPv4 地址，然后向下滚动。

![图片](img_013.webp)

12- 输入 DNS 地址、子网掩码和默认网关。（我指向了位于 DMZ 中的内部 DNS 服务器）

![图片](img_014.webp)

13- 输入用于<strong>管理</strong>和<strong>后端网络</strong>接口的 NIC2 (eth1) IPv4 地址，然后向下滚动。

![图片](img_015.webp)

14- 输入 <strong>Unified Gateway Appliance Name</strong>（统一网关设备名称），然后向下滚动。

![图片](img_016.webp)

15- 为 <strong>UAG 虚拟机</strong>指定用于访问<strong>控制台</strong>的<strong>用户名</strong>和<strong>密码</strong>，然后向下滚动。

![图片](img_017.webp)

16- 输入 <strong>admin</strong> 用户的密码。

![图片](img_018.webp)

17- 其他设置保持默认，依次点击 <strong>Next</strong>（下一步）和 <strong>Finish</strong>（完成）。虚拟机部署成功后，将其开机。它应该会自动检测到您在部署期间输入的两个 IP 地址。

![图片](img_019.webp)

## 配置 Unified Access Gateway

1- 使用 UAG 的 IP 地址加上 9443 端口访问 UAG 管理控制台登录页面。

Https://UAG的IP地址:9443/admin/index.html

![图片](img_020.webp)

2- 使用 <strong>admin</strong> 用户和您在部署期间输入的密码登录。成功登录后，您将重定向至允许导入设置或手动配置 UAG 设备的窗口。点击 <strong>Configure Manually</strong>（手动配置）下方的 <strong>Select</strong>（选择）。

![图片](img_021.webp)

3- 在 <strong>General Settings</strong>（常规设置）下，点击 <strong>Edge Service Settings</strong>（边缘服务设置）旁边的显示开关，点击后它将变为绿色，然后点击 <strong>Horizon Settings</strong>（Horizon 设置）旁边的齿轮图标。

![图片](img_022.webp)

4- 启用 <strong>Horizon</strong> 并配置以下参数，然后点击 <strong>Save</strong>（保存）。

![图片](img_023.webp)

- 在 <strong>Connection Server URL</strong> 字段中，输入 Connection Server 的 FQDN；如果 Connection Server 位于负载均衡器之后，则输入负载均衡器的 FQDN。由于我的域名包含 <strong>.local</strong>，并且新的 <strong>systemd-resolved</strong> 方式似乎将 <strong>.local</strong> 专用于 <strong>多播 DNS（multicast DNS）</strong>，因此我需要编辑 <strong>resolve.conf</strong>。有关更多信息和操作说明，请访问[此链接](https://roderikdeblock.com/vmware-uag-not-using-dns/)。

![图片](img_024.webp)

- 在 <strong>Connection Server URL Thumbprints</strong>（Connection Server URL 指纹）字段中，输入“`sha1=Horizon Certificate` `Thumbprint`”。要获取指纹，请浏览至 Horizon Connection 并点击证书以打开证书属性，在 <strong>Details 选项卡</strong>（详细信息选项卡）上即可找到该指纹。

![图片](img_025.webp)

- 启用 <strong>PCoIP</strong>、<strong>Blast</strong> 和 <strong>Tunnel</strong>。
- 在 <strong>PCoIP External URL</strong> 字段中，输入 UAG 的外部 IP 地址及端口号 (4172)。如果您使用负载均衡器在多个 UAG 之间进行均衡，请输入负载均衡器的 IP 地址。使用 PCoIP 显示协议的客户端可以使用 PCoIP 安全网关。
- 在 <strong>Blast External URL</strong> 字段中，输入负载均衡器或 UAG 的 FQDN (https://:8443)。它允许用户通过 <strong>Blast Secure Gateway</strong> 建立安全连接。
- 在 <strong>Tunnel External URL</strong> 字段中，输入负载均衡器或 UAG 的 FQDN (https://:443)。使用 RDP 显示协议的客户端可以使用该安全隧道。

![图片](img_026.webp)

5- 点击 <strong>Save</strong>（保存）按钮后，所有项目都应显示为 <strong>绿色（GREEN）</strong>，表明设备能够使用所配置的各种协议与 Horizon Connection Server 进行通信。

![图片](img_027.webp)

6. 使用 UAG 时，您需要在 Connection Server 上[禁用安全网关](https://docs.vmware.com/en/VMware-Horizon/2209/horizon-installation/GUID-5E008047-8312-40A9-985D-11EA304CBB26.html)，并在 UAG 上启用这些网关。我现在已经在 UAG 上启用了网关，因此只需在 Connection Server 上禁用它们即可。在 Horizon Administrator 控制台中，依次导航至 <strong>Settings</strong>（设置）、<strong>Servers</strong>（服务器）和 <strong>Connection Server</strong>，选择您的 Connection Server，然后点击 <strong>Edit</strong>（编辑）按钮。

![图片](img_028.webp)

7- 取消勾选以下选项，并选择“<strong>Do not use Blast Secure Gateway</strong>”（不使用 Blast 安全网关），然后点击 <strong>OK</strong>（确定）。

- 对计算机使用安全隧道连接 (Use Secure Tunnel connection to machine)
- 对计算机的 PCoIP 连接使用 PCoIP 安全网关 (Use PCoIP Secure Gateway for PCoIP connections to machine)

![图片](img_029.webp)

8- 尝试使用负载均衡器或 UAG 的 FQDN 从内部网络外部访问 Horizon。您可以通过 VMware Horizon Client 或浏览器进行连接。在尝试访问时，您很可能会收到以下错误消息。

![图片](img_030.webp)

出现此错误的原因是，用户（或您）尝试连接的 <strong>URL</strong> 必须包含在每台连接服务器（Connection Server）的已知来源（known origins）列表中。要编辑此列表，可以登录用作 Horizon Connection 的服务器，停止“<strong>VMware Horizon View Security Gateway Component</strong>”服务，然后编辑位于该路径下的 locked.properties 文件：“C:\Program Files\VMware\VMware View\Server\sslgateway\conf”（此为默认位置），最后重启该服务。在此示例中，需要将我的<strong>外部 IP 地址</strong>和<strong>外部 FQDN</strong>添加到该列表中。您可以在[此链接](https://kb.vmware.com/s/article/85801?lang=en_US)中找到有关此错误的更多信息。

![图片](img_031.webp)

9 - 如您所见，这次我可以正常访问 UAG 的外部 URL。我使用已授权的用户登录到了 Horizon 桌面。

![图片](img_032.webp)

测试成功，我可以看到可用的应用程序和桌面列表。

![图片](img_033.webp)

希望这些内容对您有所帮助。如果您有任何疑问，请随时与我联系。
