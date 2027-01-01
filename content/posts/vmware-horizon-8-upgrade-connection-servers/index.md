---
title: "VMware Horizon 8升级Connection Servers"
date: 2020-08-24T05:31:55+08:00
lastmod: 2020-08-24T05:33:56+08:00
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "Horizon 8", "Connection Server", "升级", "虚拟桌面"]
---

VMware的 Horizon 8今天已经登陆一般可用性％的博客文章来自VMware [在这里](https://blogs.vmware.com/euc/2020/08/vmware-horizon-8-generally-available.html?src=so_5f2d929e9457f&cid=70134000001CTmC)。VMware Horizon 8代表了VMware Horizon产品的发展。实际上，VMware现在将产品更名为“ VMware Horizon”。此后的版本将采用VMware Horizon YYMM的形式。VMware Horizon 8也称为“ VMware Horizon 2006”。但是，我猜想VMware会保留Horizon 8品牌，因为这是每个人对下一个版本的期望。我想在家庭实验室中获得新版本。我决定从我的VMware Horizon Connection服务器开始。在本文中，我们将介绍VMware Horizon 8升级Connection Servers，以了解如何升级到Horizon 2006。

## 升级到VMware Horizon 8Connection Servers之前

在此版本中，肯定有一些事情要注意。这些是以下内容：

- VMware Horizon 8 2006版本不建议使用View Composer和View Composer链接克隆和永久磁盘。VMware注意到这些组件仍包含在VMware Horizon 8中，但是，它们不建议使用Composer和链接克隆来启动任何新环境。
- VMware Horizon 2006全部涉及即时克隆

通过VMware Horizon 8 2006升级可以启动并运行一系列操作。如下所示：

- 卸载不受支持的组件（Composer等）
- 升级Horizon Client软件
- 备份的VMware Horizon Connection Server配置–如果正在运行复制组（应该如此），则可以从复制组中的一台服务器中获取配置的副本
- 从负载均衡器服务中退出要开始使用的Horizon Connection Server，以便执行维护
- 升级VMware HorizonConnection Servers
- 将Windows终端服务器升级到Windows Server 2012 R2或更高版本，并安装RDS角色
- 跨物理机和虚拟机升级环境中的Horizon Agent
- 使用新升级的虚拟机桌面源创建新的升级池
- Cloud Pod架构具有其[自己的指令集](https://docs.vmware.com/en/VMware-Horizon/2006/horizon-upgrades/GUID-E8549CA4-69E6-4C95-96CB-E95A06A18A64.html#GUID-E8549CA4-69E6-4C95-96CB-E95A06A18A64)

### 复制组中的Horizon 8Connection Servers

仅在一台服务器上执行以下操作：

- 拍摄虚拟机快照
- 记录所有设置，如有必要请截屏
- 使用<strong>vmdexport.exe</strong>实用程序备份Horizon LDAP

在两台服务器上：

- 验证系统要求和先决条件

| <strong>操作系统</strong> | <strong>Horizon 8 2006支持的版本</strong> |
| --- | --- |
| Windows Server 2012 R2 | 标准（64位）数据中心（64位） |
| Windows Server 2016 | 标准（64位）数据中心（64位） |
| Windows Server 2019 | 标准（64位）数据中心（64位） |

支持以下Active Directory级别：

| Microsoft AD域功能级别 | 在Horizon 8 2006中受支持 |
| --- | --- |
| Windows Server 2012R2 | 支持的 |
| Windows Server 2016 | 支持的 |
| Windows Server 2019 | 支持的 |

- HorizonConnection Servers的文档IP地址和计算机名称
- 打开Horizon Console并记录所有特定于实例的设置

## 在升级到VMware Horizon 8Connection Servers之前进行备份

对于我的实验室环境，我只需要在两个VMware Horizon Connection Server 7.12 VM上放置一个快速快照，然后再开始安装VMware Horizon 8 2006。

![图片](img_001.webp)

Horizon 8 2006升级之前的VMware HorizonConnection Servers快照

此外，如果要使用Horizon备份工具进行备份，也可以执行此操作。登录到Horizon Console，然后选择<strong>“设置”>“服务器”>“Connection Servers”</strong> <strong>>“立即备份”</strong>

![图片](img_002.webp)

通过Horizon Console备份VMware Horizon Connection Server

## VMware Horizon 8升级Connection Servers

让我们看一下实际的VMware Horizon 8Connection Servers升级的演练，以了解升级过程。首先，从VMware 下载最新的VMware Horizon Connection Server：

请注意，VMware Horizon 8 的新名称为<strong>2006</strong>。

![图片](img_003.webp)

下载新的VMware Horizon 8Connection Servers

如在下面看到的，新的Horizon 8 Connection Server（2006）的详细信息。文件大小为<strong>303.24 MB</strong>。

![图片](img_004.webp)

Horizon 8Connection Servers文件大小

现在让我们看一下运行安装程序/升级程序。启动VMware Horizon 8 Connection Server可执行文件后，将为提供新近更新的安装程序，并带有重新命名为Horizon的新样式。

![图片](img_005.webp)

开始安装VMware Horizon 8 Connection Server

相当标准的东西，请接受EULA。

![接受EULA VMware Horizon 8升级Connection Servers](img_006.webp)

接受EULA

如果想参加，请选择的CEIP选项。

![图片](img_007.webp)

选择CEIP配置设置

此时，可以单击“ <strong>安装”</strong>按钮并开始安装/升级VMware Horizon 8 Connection Server。

![图片](img_008.webp)

准备开始升级到VMware Horizon 8 Connection Server

片刻之后，安装程序将在升级文件并启动服务后完成。点击<strong>完成</strong>。

![图片](img_009.webp)

升级到VMware Horizon 8 Connection Server成功完成

完成VMware Horizon 8 Connection Server的安装/升级后，可以使用新样式登录到新的Horizon Console HTML5界面。

![图片](img_010.webp)

新的VMware Horizon 8 Connection Server管理控制台登录样式

登录Horizon Console之后，可以看到比以前的Horizon 7版本更时尚，更新的界面。

在我现有的VMware Horizon 7.12Connection Servers上运行“安装程序”后，所有先前的数据和配置均按预期进行。完成升级后，我没有看到任何环境问题。

![图片](img_011.webp)

登录到新的VMware Horizon 8管理控制台后

升级到VMware Horizon 8后，需要注意的另一个细节是许可。由于这是VMware Horizon的新家族，因此升级后将无法使用VMware Horizon 7许可。需要输入VMware Horizon 8 2006许可才能激活，以在升级后在的环境中激活Horizon。

![图片](img_012.webp)

输入的VMware Horizon 8许可证以激活新升级的Connection Servers

## 总结

VMware Horizon 8升级Connection Servers的过程很简单，需要做一些准备工作，以确保环境满足VMware针对新的VMware Horizon 8 2006版本提出的要求。

从此版本开始，VMware肯定对VMware Horizon的外观和品牌进行了一些显着的更改，并将某些强大的新功能和优势集成到了产品中。请继续关注Horizon 8 2006的更多内容！
