---
title: "VMware vDefend License Hub 2.0——第 2 部分——从 License Hub 5.1.2 过渡到 2.0"
date: 2026-08-10T14:08:30Z
lastmod: 2026-08-10T14:08:30Z
categories:
  - "security"
tags: ["VMware", "vDefend", "安全", "许可"]
---

![图片](img_001.webp)

欢迎回来！！！我们来到了 VMware vDefend License Hub 博客系列的 <strong>[第 2 部分](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-2-transitioning-from-license-hub-5-1-2-to-2-0/)</strong>，本篇重点介绍在既有环境（brownfield）中从旧版 License Hub 5.1.2 过渡到 2.0 版的过程。

正如在[上一篇文章](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/)中所讨论的，由于架构差异，旧版 License Hub 5.1.2 (1.0) 版本无法直接升级到基于虚拟驱模块（Appliance）的 License Hub 2.0 版本。相反，需要按照 Broadcom 知识库文章 450105 中记录的步骤将旧版 License Hub 转换到 2.0 版本，访问地址：

<strong>https://knowledge.broadcom.com/external/article/450105</strong>

在本文中，我将详细演示该 KB 中概述的具体步骤，这些步骤在我的实验环境中运行得非常完美。如果您正在规划自己的过渡方案，我强烈建议收藏并直接参考官方 KB，因为它将始终提供最新的信息。

如果您错过了关于 License Hub 2.0 架构与部署的[上一篇文章](https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/)，可以在下方查看：

<strong>第 1 部分：</strong> <strong>架构与部署</strong>https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/

让我们开始吧：

#### 当前的 vDefend 许可环境

我们当前 VCF 9.1 实验环境的 vDefend 许可是由 License Hub 5.1.2 版本（<strong>vxdc01-vdefend-lic01-in01.vxplanet.int</strong>）管理的。这是一个双节点的 K8S 集群，带有用于生命周期管理的专用 SSP Installer，并部署在 VCF 实例的管理域（Management Domain）上。

![图片](img_002.webp)

该 License Hub 以离线模式（Disconnected Mode）在 Avi Cloud Console 中注册，并且已将一个 NSX Manager 作为端点接入并分配了许可证。

![图片](img_003.webp)

![图片](img_004.webp)

该 License Hub 5.1.2 的生命周期由专用的 SSP Installer（<strong>vxdc01-vdefend-lic01.vxplanet.int</strong>）管理。

![图片](img_005.webp)

我们在相同的管理域和相同的网络上部署了一个新的 License Hub 2.0（<strong>vxdc01-vdefend-lic02.vxplanet.int</strong>）（只要目标 License Hub 能够访问所有端点，网络是哪个并不重要）。该 License Hub 2.0 已向 Avi Cloud Console 注册，但尚未分配任何许可证。

![图片](img_006.webp)

也没有任何端点接入到 License Hub 2.0。

![图片](img_007.webp)

#### 从 License Hub 5.1.2 过渡到 2.0

<strong>将当前许可使用情况报告上传至 Avi Cloud Console</strong>

过渡过程的第一步是将源 License Hub 的当前许可使用情况报告上传到 Avi Cloud Console，以确保使用情况报告保持同步。

![图片](img_008.webp)

![图片](img_009.webp)

<strong>从 KB 文章 450105 下载迁移脚本</strong>

从源 License Hub 5.1.2 转换到目标 License Hub 2.0 的迁移脚本可在 Broadcom KB 文章 450105 中获取，地址为：

[<em>https://knowledge.broadcom.com/external/article/450105</em>](https://knowledge.broadcom.com/external/article/450105)

我们将在安装了 Python3 且与源及目标 License Hub 均连通的机器上下载并解压该脚本。

<strong>导出源 License Hub 配置</strong>

此步骤将源 License Hub 5.1.2 中的许可和端点配置导出为 JSON 文件，后续步骤中将把该文件作为输入导入到目标 License Hub 2.0 中。我们将运行如下所示的 export_config 脚本：

<em>python3 export_config.py –no-verify-ssl</em>

该脚本采用交互方式运行，会提示输入源 License Hub 及其用户名和密码

![图片](img_010.webp)

脚本的输出将是在当前工作目录中生成的一个名为 <em>source_lh_export.json</em> 的 json 文件

现在我们将编辑此 json 文件，提供所有端点的用户名、密码和证书详细信息，并将其保存以备后续导入，如下所示。这里的证书字段是 Base-64 编码格式的端点 API / Ingress 证书，用于与目标 License Hub 建立信任关系。对于 NSX Manager 端点，这将是 Rest VIP / Cluster VIP 证书。

![图片](img_011.webp)

<strong>将许可证分配恢复到目标 License Hub</strong>

此步骤在 Avi Cloud Console 中执行。在目标 License Hub 中，单击 Actions -> Restore License Hub。

此过程会将许可数据传输到目标 License Hub，并退役源 License Hub。

![图片](img_012.webp)

![图片](img_013.webp)

现在我们应该可以在 Avi Cloud Console 中看到源 License Hub 的许可数据和使用情况信息已迁移到目标 License Hub。

![图片](img_014.webp)

由于该 License Hub 是以离线（disconnected）模式注册的，因此我们需要手动下载许可证文件并上传到目标 License Hub

![图片](img_015.webp)

![图片](img_016.webp)

此时，目标 License Hub 2.0 已获得许可证分配，但端点仍连接到源 License Hub。在下一步中将重新指向这些端点。

![图片](img_017.webp)

<strong>在目标 License Hub 上导入配置</strong>

此步骤将从各端点清除源 License Hub 信息，并将它们重新指向目标 License Hub。我们将如下运行 import_config 脚本。根据端点数量的不同，此步骤可能需要一些时间才能完成。

<em>python3 import_config.py –no-verify-ssl –input .\source_lh_export.json</em>

![图片](img_018.webp)

在此过程中，我们会看到 NSX Manager 端点上的许可证分配已从源 License Hub 中移除，并且 NSX Manager 中触发了告警。这可以忽略。

![图片](img_019.webp)

最后，脚本执行完成后，我们会看到 NSX Manager 端点已注册到目标 License Hub 2.0，并且许可状态已恢复。

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

<strong>退役源 License Hub 5.1.2</strong>

该流程的最后一步是退役源 License Hub 5.1.2。

让我们登录到 SSP Installer 5.1.2 并删除已部署的 License Hub 实例。

![图片](img_023.webp)

![图片](img_024.webp)

最后关闭 SSP Installer 5.1.2 虚拟机电源，并将其从数据存储中清理干净。

![图片](img_025.webp)

<strong>成功！！！</strong> 我们现已成功将 VCF 9.1 实验环境的 vDefend 许可从 License Hub 5.1.2 过渡到 License Hub 2.0。正如我之前提到的，如果您计划自行进行过渡，建议直接参考[官方知识库文章](https://knowledge.broadcom.com/external/article/450105)，因为它始终会反映最新的信息。

希望本文对您有所帮助。感谢阅读。

继续阅读？本系列的其他章节如下：

<strong>第 1 部分：</strong> <strong>架构与部署</strong>https://vxplanet.com/2026/08/10/vmware-vdefend-license-hub-2-0-part-1-architecture-and-deployment/

![图片](img_001.webp)
