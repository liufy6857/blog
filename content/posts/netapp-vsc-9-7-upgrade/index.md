---
title: "使用最新补丁升级 NetApp VSC 9.7"
date: 2021-01-27T19:59:20Z
lastmod: 2021-01-27T19:59:20Z
categories:
  - "storage"
tags: ["存储", "NetApp", "NetApp VSC", "VMware"]
---

本文介绍了如何将 NetApp VSC 9.7 升级到最新的发布补丁（release patch）的步骤。整个过程非常简单易懂，而且执行起来非常快捷。在继续任何升级之前，最好访问 NetApp 网站并查看[互操作性表（Interoperability Matrix）](https://www.netapp.com/company/interoperability/)，确保 VMware vSphere 组件（vCenter 和 ESXi 主机）与 NetApp ONTAP 和 VSC 版本之间的所有组合均受支持。如果可能的话，在单独的环境中测试该流程是个好主意，当然[家庭实验室（homelab）](https://domalab.com/build-homelab-setup-idea/)是复现和深入了解各种可能场景的绝佳场所。虽然该过程非常易于遵循，但在实践中可能会遇到一些小挑战。通常是服务或插件注册未能按预期工作，这主要归因于防火墙阻止了端口，或者证书已过期或无效。

NetApp VSC 9.7 升级过程基本上需要：

- 从 VMware vSphere Client 中禁用插件
- 删除插件配置文件
- 重启 vCenter 服务
- 升级 NetApp VSC 设备（appliance）
- 注册新插件

本文将简要介绍如何完成该过程。

## NetApp VSC 9.7 升级过程

执行 NetApp VSC 9.7 升级时，首先要做的是（除了阅读上述注意事项之外！）禁用当前安装在 vCenter 中的插件。这可以通过导航至 vCenter > 管理（Administration）> 插件（Plugins）> 选择 NetApp 插件并禁用，轻松完成。

![domalab.com NetApp VSC 9.7 upgrade](img_001.webp)

在 vSphere Client 中禁用插件后，下一步是从 VCSA 设备中删除插件文件。这可以通过本地访问 VCSA 并启用“shell”环境来完成。

![图片](img_002.webp)

在 shell 中，NetApp 插件文件通常位于 <em>/etc/vmware/vsphere-client/vc-packages/vsphere-client-serenity/</em>

![图片](img_003.webp)

另一个位置是 <em>/etc/vmware/vsphere-ui/vc-packages/vsphere-client-serenity/</em>

通常这些文件以 com.netapp.* 开头

![图片](img_004.webp)

执行一个简单的“rm -rf com.netapp.*”即可删除匹配的文件。当然，仔细注意将要删除哪些文件至关重要，因为此操作无法撤销。

![图片](img_005.webp)

下一步是停止 vsphere-client 和 vsphere-ui 服务

![图片](img_006.webp)

现在再次启动 vsphere-client 和 vsphere-ui 服务。

![图片](img_007.webp)

从理论上讲，这些操作足以从 vSphere Client 中删除 NetApp 插件。实际上，如下图所示，只有完全重启 VCSA 才能清除 NetApp 插件配置。

![图片](img_008.webp)

如果仍有残留的插件信息，另一种删除方法是从 VCSA 内置的对象浏览器（object browser）中将其注销。通常可以通过 <em>https://VCSA_IP/mob > content > ExtensionManager > UnregisterExtension > 扩展名进行访问。</em>如下方截图所示：

- com.netapp.vsch5
- com.netapp.nvpf

![domalab.com NetApp VSC 9.7 upgrade](img_009.webp)

旧插件现已删除，NetApp VSC 9.7 升级的下一步是挂载包含最新补丁的 ISO。该 ISO 文件可在 NetApp 网站的下载专区获取。

![图片](img_010.webp)

在继续之前，建议为 NetApp VSC 设备分配至少 12 GB 的 RAM 内存，以确保升级能够顺利进行。

![domalab.com NetApp VSC 9.7 upgrade](img_011.webp)

NetApp VSC 设备现在正以默认模式启动。

![domalab.com NetApp VSC 9.7 upgrade](img_012.webp)

接下来使用“maint”用户凭据登录。

![domalab.com NetApp VSC 9.7 upgrade](img_013.webp)

在此控制台中，下一步是输入选项 2 启动 System Configuration（系统配置）菜单。

![domalab.com NetApp VSC 9.7 upgrade](img_014.webp)

此时在此菜单中选择开始升级流程的选项。系统会显示关于从 7.1 版本开始生效的新要求的警告。

![domalab.com NetApp VSC 9.7 upgrade](img_015.webp)

向导现在已具备所有必要信息，可直接在设备上继续执行 NetApp VSC 升级流程。它会显示当前版本和升级目标版本。

![domalab.com NetApp VSC 9.7 upgrade](img_016.webp)

此阶段的流程不会耗时太久。当然，具体时间也取决于分配的资源情况。

![domalab.com NetApp VSC 9.7 upgrade](img_017.webp)

片刻之后，NetApp VSC 设备将显示熟悉的菜单和地址，以完成新插件的注册。

![图片](img_018.webp)

访问 <em>https://NetAppVSC_IP:9083</em> 时，会显示已更新到 NetApp VSC 9.7P2 版本

![domalab.com NetApp VSC 9.7 upgrade](img_019.webp)

访问 https://NetAppVSC_IP:8143 处的另一个端口，将打开插件注册服务（Plugin registration service）。

![domalab.com NetApp VSC 9.7 upgrade](img_020.webp)

注册成功后，VCSA 将连接 NetApp VSC 设备以下载插件包，并执行归档中的文件。此步骤仅需片刻即可完成。

![domalab.com NetApp VSC 9.7 upgrade](img_021.webp)

片刻之后，在 vSphere Client 控制台中访问 NetApp 插件，即可看到受管的 NetApp ONTAP 集群。

![domalab.com NetApp VSC 9.7 upgrade](img_022.webp)
