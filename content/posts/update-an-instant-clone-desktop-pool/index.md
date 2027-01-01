---
title: "更新即时克隆桌面池"
date: 2022-11-30T14:54:27Z
lastmod: 2022-11-30T14:54:27Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "即时克隆"]
---

若要使用即时克隆（Instant Clone）管理操作系统补丁和软件更新，您可以使用推送映像（Push-Image）操作来实现零停机时间的修补过程。首先准备新的虚拟机和快照，然后计划执行推送映像操作。Horizon 会删除未使用的高版本旧桌面并快速创建新桌面；对于其他桌面，它会等待用户注销后再重新创建这些桌面。这种方法消除了启动风暴，减少了存储 IOPS，并减轻了 vCenter Server 的负载。

## <strong>Horizon 8</strong> <strong>系列：</strong>

- [Horizon 概述](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [安装 Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon 初始配置](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [部署即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [部署已发布的桌面和应用程序](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- <strong>[更新即时克隆桌面池](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)</strong>
- [配置 Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [部署和配置 Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [配置 Workspace ONE Access – 第 1 部分](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [配置 Workspace ONE Access – 第 2 部分](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [配置 Workspace ONE Access – 第 3 部分](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

如前所述，要执行此操作，您必须拥有新的黄金映像和快照，或者当前黄金映像的新快照。一种选择是开启当前黄金虚拟机并安装操作系统及软件更新，然后将其关闭并为此虚拟机创建新快照。另一种选择是克隆当前黄金虚拟机，对克隆的虚拟机进行更改，然后为其创建快照。

## 场景

我目前有一个名为“WIN11-Instance”的桌面池，其中包含具有以下配置的 Windows 11 桌面：

- <strong>2 个 CPU</strong> 核心
- <strong>4 GB</strong> 内存

我计划<strong>更新操作系统</strong>，为软件安装<strong>最新补丁</strong>，并将桌面的内存增加到 <strong>8 GB</strong>，CPU 增加到 <strong>4 核</strong>。因此，我开启黄金虚拟机并在其上安装最新的更新和补丁，然后将其关闭并创建一个新的<strong>快照</strong>。

## 将新映像推送到桌面池

1- 在 Horizon 控制台中，导航至 <strong>Inventory</strong>（清册）> <strong>Desktops</strong>（桌面），然后单击桌面池的名称。

![图片](img_001.webp)

2- 在 <strong>Summary</strong>（摘要）选项卡上，单击 <strong>Maintain</strong>（维护）按钮，然后从下拉列表中选择 <strong>Schedule</strong>（计划）。

![图片](img_002.webp)

3- 在 <strong>Image</strong>（映像）页面上，选择新快照。也可以选择不同的黄金映像，但目前我是在当前黄金虚拟机中进行的更改，因此只需选择新的<strong>快照</strong>。

![图片](img_003.webp)

3- 在同一页面上向下滚动，在 <strong>VM Compute Profile Settings</strong>（虚拟机计算配置文件设置）部分中，将 CPU 更改为 <strong>4</strong>，并将 RAM 更改为 <strong>8</strong>。如果查看黄金虚拟机的硬件配置，您会注意到该虚拟机具有 2 个 CPU 核心和 4 GB RAM。您可以选择在黄金映像中或在此处更改这些设置。我更倾向于在此处更改这些设置。

![图片](img_004.webp)

4- 在 <strong>Schedule</strong>（计划）页面上，保留默认设置，然后单击 <strong>Next</strong>（下一步）。默认行为设置为<strong>Wait for users to log oﬀ</strong>（等待用户注销，推荐），但您也可以选择 <strong>Force users to log oﬀ</strong>（强制用户注销），以防您所做的更改非常关键且无法等待用户注销。

![图片](img_005.webp)

5- 在 <strong>Ready to Complete</strong>（即将完成）页面上，检查设置并单击 <strong>Finish</strong>（完成）。

![图片](img_006.webp)

6- 您可以在 <strong>Summary</strong>（摘要）选项卡上监控推送映像操作的进度，该选项卡会显示当前映像和待处理映像的信息，包括所有错误消息。在 <strong>vCenter Server</strong> 部分的 <strong>Secondary Image</strong>（二级映像）下，进度条会显示完成百分比，<strong>State</strong>（状态）会显示当前状态，并在操作成功完成后从 <strong>Publishing</strong>（正在发布）更改为 <strong>Published</strong>（已发布）。

![图片](img_007.webp)

7- 如果您在计划（scheduling）部分设置了 <strong>Force users to log oﬀ</strong>，当前正在使用桌面的用户将会看到以下警告，提示他们只有 5 分钟的时间保存未保存的工作，随后操作系统将自动关机。

![图片](img_008.webp)

8- 要编辑此消息，请导航至 <strong>Settings</strong> > <strong>Global Settings</strong>，然后单击 <strong>Edit</strong>。

![图片](img_009.webp)

9- 向下滚动并根据您的需求修改该消息。

![图片](img_010.webp)

希望本内容对您有所帮助。如果您有任何疑问，请随时与我联系。
