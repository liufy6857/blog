---
title: "在 Google Cloud Platform 上部署 Horizon Cloud Connector"
date: 2021-12-06T02:27:26
lastmod: 2021-12-06T02:27:31
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Google Cloud", "部署"]
---

在我之前的[文章](https://www.sharingforbetter.net/horizon-cloud-connector-install-and-upgrade/)中，我介绍了针对 VMware vSphere 环境的 Cloud Connector 部署步骤。在本文中，我将提供在 Google Cloud Platform（GCP）上部署 Cloud Connector 的分步指导。

基本上，当 Horizon POD 使用联合架构（federated architecture）部署到云环境中时，Horizon Cloud Connector 会部署在与这组 Horizon 管理组件相同的位置（基础设施）中。在本示例中，我考虑的是部署到 Google Cloud VMware Engine（GCVE）中的联合 POD，其中所有 Horizon 管理组件（即 Horizon Connection Server、Unified Access Gateway、App Volumes Manager、Dynamic Environment Manager 等）位于 GCP 原生基础设施中，而桌面/RDSH/应用程序的 VM 则位于 GCVE 的 vSphere 基础设施内。

## GCVE 上 Horizon 的联合架构

![图片](img_001.webp)

## 任务列表：

- 下载 Horizon Cloud Connector TAR 文件。
- 创建 Google Cloud Storage 存储桶，并将 appliance TAR 文件上传到该存储桶。
- 从上传的 TAR 文件创建自定义映像。
- 从自定义映像创建 Horizon Cloud Connector 虚拟机（VM）实例。

1. 从 myvmware.com 下载适当版本的 Horizon Cloud Connector TAR 格式文件。在本示例中我使用的是 Cloud Connector 版本 2.1。

![图片](img_002.webp)

<strong>说明</strong>：Horizon on GCVE 支持 Cloud Connector 版本 1.10 或更高版本。但请勿使用 Cloud Connector 版本 2.0，因为 VMware 已发现其存在一些问题。详情请参阅 VMware [KB 文章](https://kb.vmware.com/s/article/86364)。

2. 登录 GCP 控制台，导航到 Cloud Storage 存储桶。我的账户中已有一个名为 “image-bako” 的存储桶。如果您没有，则需要创建一个。将（步骤 #1 中下载的）TAR 文件上传到存储桶。

![图片](img_003.webp)

3. 选择 GCP 主菜单 > [Compute Engine] > [Images] > [CREATE IMAGE]。

![图片](img_004.webp)

![图片](img_005.webp)

4. 为映像取一个您选择的名称，定义 Source 为 Connector TAR 文件，选择 Location，然后选择 [Create]。

![图片](img_006.webp)

5. 在 [IMAGES] 下的列表中验证您的映像。

![图片](img_007.webp)

6. 选择 [Compute Engine] > [VM Instances] > [CREATE INSTANCE]。

![图片](img_008.webp)

![图片](img_009.webp)

7. 为 VM 实例取一个您选择的名称 > 定义 Region、Instance Series/type。

![图片](img_010.webp)

9. 在 [Boot Disk] 部分，点击 [CHANGE] > 导航到 [CUSTOM IMAGES] > 选择您的 Project、Image（在步骤 #5 中创建的），然后点击 [SELECT]。

![图片](img_011.webp)

![图片](img_012.webp)

10. 在 Networking 部分，如果您需要通过防火墙允许 SSH 访问 Connector VM，请定义网络标签。在我的示例中，我使用的标签是 “allowtok”。定义 Network 和 Subnetwork。

![图片](img_013.webp)

11. 在 management 部分的 Automation 下，定义 Startup script 以配置 Cloud Connector > 点击 [SELECT] 启动 VM 实例部署。

<strong>说明：</strong>出于安全考虑，Cloud Connector 的 root 账户默认处于禁用状态。在以下示例中，创建了名为 “upen” 的账户并启用了 SSH，用于调试目的；如果不需要，可以跳过此步骤。

```
Startup script in my example
----------------------------
#! /bin/bash
/usr/bin/python3 /opt/vmware/bin/configure-adapter.py --sshEnable
sudo useradd upen
echo -e 'VMware-123\nVMware-123' | passwd upen
sudo usermod -aG ccadmingroup upen
sudo mkdir /home/upen
sudo chmod 755 /home/upen
```

![图片](img_014.webp)

![图片](img_015.webp)

12. 通过 GCP 控制台右上角的 [Bell icon]，可以查看 VM 实例创建的进度。此任务可能需要几分钟。

![图片](img_016.webp)

13. 确认您的 Cloud Connector VM 实例已就绪并正在运行。

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

14. 根据您的环境使用公网 IP 或私网 IP 访问 Cloud Connector 入门控制台 [https://connector ip/view-onboarding]。在本示例中，我使用公网 IP 访问。

如果部署成功，您应该会看到如下控制台。

![图片](img_020.webp)

由于我在演示中允许了 SSH，因此能够 SSH 到我的 Cloud Connector；不过这是可选的。

![图片](img_021.webp)

![图片](img_022.webp)

## 下一步：

请按照以下 VMware 官方文档完成 Cloud Connector 入门。
验证 Horizon POD 和 Connector 已准备好进行配对。[VMware 文档](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.getstarted15/GUID-AA6E124C-7186-4433-AD28-817884474239.html#GUID-AA6E124C-7186-4433-AD28-817884474239)
配对 Horizon POD 和 Cloud Connector 的工作流程。[VMware 文档](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.getstarted15/GUID-CFC5C50E-FBA2-4F9B-89EB-56A090D4C158.html#GUID-CFC5C50E-FBA2-4F9B-89EB-56A090D4C158)

[RETURN TO TOP](https://www.sharingforbetter.net/deployment-of-horizon-cloud-connector-on-google-cloud-platform/)
