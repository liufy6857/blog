---
title: "在 VMware 家庭实验室中配置 NetApp VSC 9.7"
date: 2021-01-27T17:12:48Z
lastmod: 2021-01-27T17:12:48Z
categories:
  - "storage"
tags: ["存储", "NetApp", "NetApp VSC", "VMware"]
---

作为本系列的第二部分，本文将介绍在 VMware 环境中设置 NetApp VSC 9.7。[第一部分](https://domalab.com/netapp-vsc-9-7-vmware/)介绍了初始部署步骤。启动该虚拟一体机（appliance）将开始设置过程。该过程几乎完全由向导驱动，并使用 OVA 模板向导自定义中配置的值。NetApp VSC 9.7 的设置过程中还内置了 VMware Tools，它们也会被自动安装。在首次启动时，VMware vCenter 控制台中还应显示一条挂载并安装 [VMware Tools](https://docs.vmware.com/en/VMware-Tools/index.html) 的消息。

## 在 VMware 上设置 NetApp VSC 9.7

NetApp VSC 9.7 的设置过程非常快捷，只需很少的输入。初始阶段最重要的是确保安装内置的 VMware Tools。在启动设备时，虚拟一体机会寻找配置文件。实际上，设置过程将使用第一步中提供的值运行向导。

![图片](img_001.webp)

为了确保一切正常，建议安装 VMware Tools。除其他原因外，VMware Tools 有助于执行上一步中提供的值。除此之外，它们还提供了优秀的工具/驱动程序来提升虚拟一体机的性能。其中可能最重要的一点是通过 VMware Tools 增强内存管理。在这种情况下，只需按照屏幕说明操作即可。

![图片](img_002.webp)

当带有 VMware Tools 的 ISO 正确挂载后，系统会自动检测并运行以完成此准备步骤。完成后，它将重启虚拟一体机。

![图片](img_003.webp)

此时，在首次重启时，NetApp VSC 9.7 设备会显示启动模式。默认加载 Standard 模式。

![domalab.com NetApp VSC 9.7 setup VMware](img_004.webp)

此时安装程序会应用配置值，并生成并初始化自签名证书。在继续之前，最好检查这些值是否正确，因为证书等也是基于这些值生成的。此外，DNS 解析至关重要，尤其是在使用 FQDN 名称时。

![domalab.com NetApp VSC 9.7 setup VMware](img_005.webp)

取决于为该一体机分配的内存和性能，在内存中启动和分配服务可能需要一些时间。因此，某些管理页面可能无法立即可用。测试服务、日志、命令等的一种快速有效的方法是访问可通过 Web 浏览器访问的控制面板。默认地址为 <em>https://NetAppVSC_IP:9083</em>。这也是快速检查正在运行的版本的一种便捷方式。

![domalab.com NetApp VSC 9.7 setup VMware](img_006.webp)

下一步是将 NetApp VSC 9.7 设备注册到 VMware vCenter。此步骤至关重要，涉及注册允许 vCenter 与 NetApp VSC 之间进行通信的插件。它需要 NetApp VSC 的名称或 IP、vCenter 以及 vCenter 凭据。如果 vCenter 和 NetApp VSC 之间存在防火墙，则应开放默认网络端口 443（如果配置了其他端口，则开放相应端口）。

![domalab.com NetApp VSC 9.7 setup VMware](img_007.webp)

插件注册成功后，vCenter 控制台会立即显示一条通知。

![domalab.com NetApp VSC 9.7 setup VMware](img_008.webp)

同样，在最近任务（recent tasks）列表中，也可以看到访问、下载并为 VMware Web Console 安装插件文件的操作。

![domalab.com NetApp VSC 9.7 setup VMware](img_009.webp)

现在，在 VMware vCenter 控制台中浏览 Client Plug-Ins（客户端插件）部分，也可以看到该插件及其相关详细信息。

![domalab.com NetApp VSC 9.7 setup VMware](img_010.webp)

至此，NetApp VSC 9.7 设置完成，可以进行下一步：在 VMware vSphere 环境中配置并添加存储。

![domalab.com NetApp VSC 9.7 setup VMware](img_011.webp)
