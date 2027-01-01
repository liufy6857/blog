---
title: "关闭和开启 vSAN 群集电源"
date: 2024-04-04T17:43:36Z
lastmod: 2024-04-04T17:43:36Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以通过以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

vSAN 的实用特性之一是关闭集群向导（Shutdown Cluster Wizard），它可以协助您关闭 vSAN 集群以进行维护或故障排除。在 vSAN 7.0 Update 3 之前的版本中，这些步骤必须手动执行。然而，从该版本开始，您可以使用关闭集群向导来安全、正常地关闭 vSAN 集群。

> 如果您正在使用 VCF 并计划关闭 vSAN 集群，应遵循此处提及的指定顺序：[VMware Cloud Foundation 的关闭和启动](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.1/vcf-operations/GUID-65F5FE47-5831-4C72-B0DB-9D0C537446E2.html)

### 关闭 vSAN 集群

1- 验证 vSAN Skyline Health，确保集群运行状况良好且所有检查项均为绿色！（不过，正如在我的实验环境中看到的那样，在实验环境中实现全绿可能颇具挑战性。）

![图片](img_001.webp)

2- 关闭 vSAN 集群中的所有虚拟机，但排除 vCenter、vCLS 以及 vCenter Server 所使用的虚拟机服务（例如 DNS 和 Active Directory）。（在我的实验环境中，vCenter 和虚拟机服务位于另一个集群中）。

3- 右键单击 vSAN 集群，选择 <strong>vSAN</strong>，然后单击 <strong>Shutdown Cluster</strong>。

![图片](img_002.webp)

4- 验证关闭预检查项是否全部为绿色。如果出现任何问题，请在单击“下一步”（Next）之前予以解决。（在我的实验环境中，由于是嵌套实验环境，因此收到了有关物理磁盘的警告。）

![图片](img_003.webp)

5- 输入执行关闭的原因，然后单击 <strong>Shutdown</strong>。

> 如果 vCenter 部署在 vSAN 集群上，请记下运行 vCenter 的主机 IP 地址，以备在集群重启期间需要用到。

![图片](img_004.webp)

5- 监控关闭过程。

![图片](img_005.webp)

6- 如您所见，集群已成功关机。

![图片](img_006.webp)

### 开启 vSAN 集群

现在我要重启之前关闭的 vSAN 集群。

![图片](img_007.webp)

1- 打开集群各主机的电源。

> 如果 vCenter Server 托管在 vSAN 集群上，请等待 vCenter Server 完全引导启动；若发生任何故障，可以使用之前记录的 vCenter 主机 IP 地址。

2- 等待所有主机完全引导启动，然后右键单击 vSAN 集群，依次选择菜单 <strong>vSAN</strong> 和 <strong>Restart Cluster</strong>。

![图片](img_008.webp)

3- 如果显示 vSAN 已准备好重启，请单击 <strong>Restart</strong>。

![图片](img_009.webp)

4- 监控开机过程。集群重启后，检查 vSAN 运行状况服务以确保您的 vSAN 集群状态正常。

![图片](img_010.webp)
