---
title: "部署即时克隆桌面池"
date: 2022-11-20T16:23:57Z
lastmod: 2022-11-20T16:23:57Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "即时克隆"]
---

在上一篇文章中，我配置了 Horizon Connection Server，现在它已准备好发布和部署新的桌面。在本文中，我将详细介绍如何部署一个 Windows 11 桌面池。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- <strong>[部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)</strong>
- [部署发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

当我们谈论虚拟桌面基础架构（VDI）时，通常有两种向用户提供桌面的方式：一种是向用户提供一台独立的虚拟机，以便每个用户都可以连接到自己的虚拟桌面；另一种是仅向用户提供一个会话而不是整台虚拟机，这允许多个用户同时访问相同的资源（服务器）。

在本文中，我将向您展示如何配置基于桌面的池（Desktop-based Pool），在后续文章中我将设置基于会话的池（Session-based Pool）。桌面池还分为自动池和手动池。<strong>自动池</strong>使用即时克隆技术（vmFork）自动创建具有唯一样识的特殊虚拟机（称为主映像或黄金虚拟机映像，Golden VM Image）副本。即时克隆（Instant Clone）所需的存储和管理开销更少，因为在用户注销后，桌面会从黄金虚拟机映像重新构建。<strong>手动池</strong>则基于现有机器创建桌面池，这些机器可以是虚拟机，也可以是非虚拟机：

- 现有虚拟机
- 物理计算机

## 创建自动桌面池

要创建自动桌面池，您需要满足以下先决条件：

- 黄金映像（Golden Image）：这是一台安装了操作系统以及所需 Agent 和应用程序的虚拟机。这里我将跳过创建黄金映像的步骤，请按照[这些说明](https://techzone.vmware.com/creating-optimized-windows-image-vmware-horizon-virtual-desktop)创建黄金虚拟机。简而言之，该过程包括以下步骤：
  - 创建新的虚拟机
  - 安装操作系统
  - 优化操作系统
  - 安装所需应用程序
  - 安装必要的 VMware Agent
  - 关闭虚拟机电源
  - 创建快照
- [Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [即时克隆域管理员（Instant Clone Domain Administrator）](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Active Directory OU](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- 虚拟机文件夹（VM Folder）——vCenter Server 清单中的特定虚拟机文件夹有助于您查找和管理虚拟桌面。请按照[此指南创建文件夹](https://docs.vmware.com/en/VMware-vSphere/6.0/com.vmware.vsphere.vcenterhost.doc/GUID-031BDB12-D3B2-4E2D-80E6-604F304B4D0C.html)。

1- 登录 Horizon 控制台，导航至 <strong>Inventory</strong>（清单）、<strong>Desktops</strong>（桌面），然后点击 <strong>Add</strong>（添加）按钮。

![图片](img_001.webp)

2- 选择 <strong>Automated Desktop Pool</strong>（自动桌面池），然后点击 <strong>Next</strong>（下一步）。

![图片](img_002.webp)

3- 在 <strong>vCenter Server</strong> 页面上，选择 <strong>Instant Clone</strong>（即时克隆），然后点击 <strong>Next</strong>（下一步）。

![图片](img_003.webp)

4- 在 <strong>User Assignment</strong>（用户分配）页面上，选择 <strong>Dedicated</strong>（专用），然后点击 Next（下一步）。

![图片](img_004.webp)

> <strong>专用（Dedicated）</strong>和 <strong>浮动（Floating）</strong>分配之间有什么区别？
> 在专用分配中，每个桌面分配给特定用户，他们在后续登录时使用同一个虚拟桌面，并且该桌面不可供任何其他用户使用。
>
> 相比之下，在浮动分配中，用户每次登录时都会获得一个随机桌面，因此用户在后续登录时不会使用同一个虚拟桌面。
>
> 例如，浮动分配非常适合轮班制工作。无需为每个用户配置虚拟桌面，您只需为当班员工配置桌面即可。并且在轮班结束后（用户注销时），系统会为下一班次重新创建桌面，并向他们提供一个干净的桌面。
> 更少的虚拟机、更少的资源消耗，以及更少的管理开销。

5- 在 <strong>Storage Optimization</strong>（存储优化）页面上，选择 <strong>Use separate datastores for replica and OS disks</strong>（为副本磁盘和操作系统磁盘使用独立的数据存储），然后点击 <strong>Next</strong>。

> 通过这种方式，您可以将副本和克隆放置在具有不同性能特征的独立数据存储上，从而加速磁盘密集型操作。

![图片](img_005.webp)

6- 在 <strong>Desktop Pool Identification</strong>（桌面池标识）页面上，输入池 ID 和合适的显示名称，然后点击 <strong>Next</strong>：

![图片](img_006.webp)

7- 在 <strong>Provisioning Settings</strong>（置备设置）页面上，按如下方式完成设置，然后点击 <strong>Next</strong>：

- 在 <strong>Virtual Machine Naming</strong>（虚拟机命名）中，您可以通过手动指定计算机名称列表或创建命名模式来命名计算机。我更倾向于使用命名模式，只需写下我的模式，它就会自动在名称后生成数字，因此虚拟机的命名将如下所示：
  - WIN11-IC1
  - WIN11-IC2

> - 不过，您也可以在命名模式中使用此类结构来生成固定长度的标记：WIN11-IC-{n:2}，其中 <strong>n</strong> 是可以放置在名称后的位数，这样虚拟机的命名将如下所示：
>   - WIN11-IC-01
>   - WIN11-IC-02

- 在 <strong>Provision Machines</strong>（置备计算机）中，指定是在创建池时部署所有桌面（虚拟机），还是按需部署桌面。
  - <strong>Machines on demand</strong>（按需置备计算机）：置备在 <strong>Min Number of Machines</strong>（最小计算机数）或 <strong>Spare (Powered On) Machines</strong>（备用（已开机）计算机数）中指定的数量（以较高者为准）的虚拟机。
  - <strong>All machines up front</strong>（预先置备所有计算机）：立即置备在 <strong>Max number of machines</strong>（最大计算机数）中指定数量的虚拟机。

![图片](img_007.webp)

8- 在 <strong>vCenter Settings page</strong>（vCenter 设置页面）上，完成以下设置，然后点击 <strong>Next</strong>：

- 对于 <strong>Golden Image M in vCenter</strong>（vCenter 中的黄金镜像）设置，点击 <strong>Browse</strong> 选择根据 [为 VMware Horizon 虚拟桌面创建优化的 Windows 镜像](https://techzone.vmware.com/creating-optimized-windows-image-vmware-horizon-virtual-desktop) 中的说明创建的黄金 Windows 11 虚拟机，然后点击 <strong>Submit</strong>。
- 对于 <strong>Snapshot</strong>（快照）设置，点击 <strong>Browse</strong> 选择作为本次练习前置条件之一从黄金镜像创建的快照，然后点击 <strong>Submit</strong>。
- 在 <strong>VM Folder Location</strong>（虚拟机文件夹位置）部分，如果您已按本次练习前置条件的说明创建了虚拟机文件夹，请点击 <strong>Browse</strong> 选择该文件夹。
- 在 <strong>Resource Settings</strong>（资源设置）部分，点击 <strong>Browse</strong> 为每个设置选择相应的 vCenter 资源。
- 由于我的实验环境有限，我使用了一个数据存储，但建议选择两个数据存储，一个用于 <strong>Instance Clone Datastores</strong>（即时克隆数据存储），另一个用于 <strong>Replica Disk Datastores</strong>（副本磁盘数据存储），以提升性能。
- 对于 <strong>Network</strong>（网络）设置，保留默认值，这意味着它使用黄金虚拟机镜像中的网络配置。

![图片](img_008.webp)

9- 在 <strong>Desktop Pool Settings</strong>（桌面池设置）页面上，保留默认值并点击 <strong>Next</strong>。

10- 在 <strong>Remote Display Settings</strong>（远程显示设置）页面上，保留默认值并点击 <strong>Next</strong>。

11- 在 <strong>Guest Customization</strong>（客户机自定义）页面上，根据您的环境调整设置：

1. 验证是否选择了正确的域和域管理员帐户。
2. 对于 <strong>AD container</strong>（AD 容器），点击 <strong>Browse</strong> 并选择您在上一篇文章中创建的 OU。
  - https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/

![图片](img_009.webp)

12 – 在 <strong>Ready to Complete</strong>（即将完成）页面上，检查配置，然后点击 <strong>Submit</strong>。若要监控池的创建过程，请在列表中点击桌面池的名称。

![图片](img_010.webp)

在 <strong>Summary</strong>（摘要）选项卡页面上，向下滚动到 <strong>vCenter Server</strong> 部分，并注意 <strong>State</strong>（状态）字段。池创建完成后，<strong>State</strong> 字段将显示“<strong>Published</strong>”（已发布）。

![图片](img_011.webp)

> 您可以通过点击“清单”(Inventory) 下的 <strong>Machines</strong>（计算机）来查看更多详细信息。

![图片](img_012.webp)

如您所见，这些虚拟机已在 vCenter 中自动创建。

![图片](img_013.webp)

13 – 现在需要配置授权（entitlements），以控制哪些用户可以访问这些桌面。选择桌面，点击 <strong>Entitlements</strong> 按钮并选择 <strong>Add Entitlements</strong>。

![图片](img_014.webp)

14 – 在“Add Entitlements”（添加授权）对话框中，点击 <strong>Add</strong>。使用 <strong>Find</strong> 搜索用户或组，然后选择要授权的用户或组，并点击 <strong>OK</strong>。

![图片](img_015.webp)

15 – 在“Add Entitlements”对话框中，确认所需的用户或组已显示在列表中，然后点击 <strong>OK</strong>。要验证授权是否已添加，请在池列表中点击桌面或应用程序池的名称，然后选择 <strong>Entitlements</strong> 选项卡。

![图片](img_016.webp)

## 设置 Horizon Client

现在我已经完成了虚拟桌面置备和用户授权，接下来探讨最终用户的连接选项。最终用户可以通过各种 Horizon 客户端（包括桌面客户端和移动客户端）连接到桌面和应用程序。VMware 为多种操作系统（包括 iOS、Android、Chrome、macOS、Windows 和 Linux）提供了原生 Horizon 客户端。或者，最终用户也可以在客户端设备上通过受支持的浏览器连接到远程桌面和应用程序，而无需安装任何应用程序。

1- 在浏览器中输入 <strong>Connection Server</strong> 的 URL：

`Https://<FQDN or IP address of Horizon connection>`

![图片](img_017.webp)

2- 在此页面上，您可以下载 <strong>VMware Horizon Client</strong> 或访问 HTML 版本的 Horizon 客户端。点击安装 <strong>VMware Horizon Client</strong> 前往 [Download VMware Horizon Clients](http://vmware.com/go/viewclients) 页面，下载并安装免费的 Horizon Client 软件。

3- 打开 VMware Horizon Client 并点击 <strong>Add Server</strong> 按钮。

![图片](img_018.webp)

4- 出现提示时，输入 Connection Server 的 FQDN（在我的环境中为 hc01.vmware.local），然后点击 <strong>Connect</strong>。

![图片](img_019.webp)

> 如果收到安全警告，请点击 <strong>Continue</strong> 忽略证书警告。如果您为 Horizon 连接配置了有效的证书，则不会出现此警告。

5- 在“Login”（登录）对话框中，输入有权访问桌面或已发布应用程序的用户的用户名和密码，然后点击 <strong>Login</strong>。

![图片](img_020.webp)

6- 要启动桌面，请双击 <strong>Windows 11 Desktops</strong> 图标以登录 Windows。

![图片](img_021.webp)

7- 如您所见，我已成功登录 Windows。

![图片](img_022.webp)

希望本文对您有所帮助。如果您有任何疑问，请随时与我联系。
