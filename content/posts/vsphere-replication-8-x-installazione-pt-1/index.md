---
title: "vSphere Replication 8.x：安装（第 1 部分）"
date: 2019-09-03T09:00:49+02:00
lastmod: 2023-04-12T10:56:59+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "安装部署", "存储"]
series: ["vSphere Replication 8.x 运维"]
series_order: 1
---

![vmware-vsphere-replication-deployment-01](img_001.webp)

VMware vSphere Replication 8.x 是 VMware 用于<strong>复制生产 VM</strong> 的解决方案，可构建 [DR 站点或迁移策略](https://nolabnoparty.com/vmware-vcenter-high-availability-configurazione-pt-1/)，从而避免服务中断或将 VM 从一个站点迁移到另一个站点。

vSphere Replication 可以在 vSphere 环境中将虚拟机从生产站点复制到<strong>另一个站点或同一站点</strong>。它是一个以 appliance 形式安装的组件，包含在 vSphere 解决方案中，无需购买<strong>额外许可证</strong>。

## 博客系列

vSphere Replication 8.x 安装 - 第 1 部分
[vSphere Replication 8.x 故障切换流程 - 第 2 部分](https://nolabnoparty.com/vsphere-replication-8-x-procedura-di-failover-pt-2/)
[vSphere Replication 8.x 流量隔离 - 第 3 部分](https://nolabnoparty.com/vsphere-replication-8-x-isolamento-del-traffico-pt-3/)
[vSphere Replication 8.x 配置 seeding - 第 4 部分](https://nolabnoparty.com/vsphere-replication-8-x-configurare-il-seeding-pt-4/)

## vSphere Replication 8.x

vSphere Replication 是一款免费产品，与 [vCenter Server](https://nolabnoparty.com/vcenter-server-6-7-converge-tool-convergere-una-psc-esterna-nella-vcsa/) 完全集成，允许复制虚拟机，在<strong>生产站点出现问题</strong>时保护这些 VM。

使用此解决方案，可以从以下站点复制 VM：

- 从生产站点复制到另一个站点（DR 站点）。
- 在同一站点内，从一个集群复制到另一个集群。

后一种场景通常用于需要将<strong>VM 从旧基础设施迁移</strong>到新基础设施时。

![vmware-vsphere-replication-deployment-02](img_002.webp)

#### vSphere Replication 8.2

尽管本文介绍的流程针对的是 8.1.2 版本，但最新的 vSphere Replication 8.2 已经发布，新增了以下功能：

- 支持 VMware vSphere 6.7 Update 2。
- <strong>支持 VM 加密</strong> - 使用 vSphere 6.7 U1 或更高版本时，现在可以复制加密的虚拟机。
- <strong>启用网络加密（Enable network encryption）</strong> - 使用 VMware vSphere 6.0 或更高版本时，可以加密传输的复制数据。
- <strong>Site Recovery UI 改进</strong> - 在 Site Recovery UI 的复制详情部分可以监控目标 datastore。
- <strong>vRealize Operations Management Pack</strong> - RPO 违规以及更全面的 vSphere Replication 状态可见性，是 8.2 新版本中新增的信息。
- <strong>适用于 vSphere Replication 8.2 的 vRealize Orchestrator Plug-In</strong>。

vSphere Replication 8.2 支持以下版本：

- vCenter - 6.0 Update 3 或更高版本
- ESXi - 6.0 Update 3 或更高版本
- vSAN - 6.5 或更高版本

尽管安装使用的是 8.1.2 版本，但对于 8.2 版本，安装和配置流程<strong>是相同的</strong>。

## 在 vSphere 6.7 中安装 vSphere Replication 8.x

要安装 vSphere Replication，首先需要从 VMware 网站[下载 ISO 文件](https://my.vmware.com/en/web/vmware/info/slug/datacenter_cloud_infrastructure/vmware_vsphere/6_7)。

在 vSphere Client 中，右键单击要安装 appliance 的 inventory 对象，选择 <strong>Deploy OVF Template</strong> 选项。

![vmware-vsphere-replication-deployment-03](img_003.webp)

单击 <strong>Browse</strong> 选择安装文件，然后单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-04](img_004.webp)

这些是用于安装的正确文件。

![vmware-vsphere-replication-deployment-05](img_005.webp)

指定 <strong>Virtual machine name</strong> 和位置。单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-06](img_006.webp)

选择要使用的 <strong>compute resource</strong>，单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-07](img_007.webp)

单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-08](img_008.webp)

接受 EULA，单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-09](img_009.webp)

指定所需使用的 vCPU 数量（2 或 4），单击 <strong>Next</strong>。根据要复制的 VM 数量，vSphere Replication 可以采用两种方式安装：

- 2 vCPU，8 GB RAM
- 4 vCPU，16 GB RAM

请注意，在复制过程中会消耗<strong>源主机的 CPU 和 RAM</strong>。

![vmware-vsphere-replication-deployment-10](img_010.webp)

选择 <strong>virtual disk format</strong> 和要使用的 <strong>datastore</strong>。单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-11](img_011.webp)

选择 <strong>Destination Network</strong>（默认情况下 vSphere Replication 使用管理网络传输自身流量），单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-12](img_012.webp)

通过输入 <strong>Password</strong>、<strong>NTP Servers</strong> 和 <strong>Hostname</strong> 指定 appliance 参数。

![vmware-vsphere-replication-deployment-13](img_013.webp)

指定 <strong>Network Properties</strong>。

![vmware-vsphere-replication-deployment-14](img_014.webp)

最后需要指定的两个选项是 appliance 的 <strong>Management Network IP Address</strong> 和 <strong>Management Network Netmask</strong>。单击 <strong>Next</strong> 继续。

![vmware-vsphere-replication-deployment-15](img_015.webp)

指定 <strong>vService bindings</strong>，单击 <strong>Next</strong>。在以前的版本中，需要通过 vSphere Web Client 的 <strong>flex 版本</strong>指定此参数，现在这个问题已经解决。

![vmware-vsphere-replication-deployment-16](img_016.webp)

单击 <strong>Finish</strong> 继续安装 appliance。

![vmware-vsphere-replication-deployment-17](img_017.webp)

## 将 vSphere Replication 连接到 vCenter

appliance 安装成功后，右键单击 vSphere Replication appliance，选择 <strong>Power > Power On</strong>。

![vmware-vsphere-replication-deployment-18](img_018.webp)

访问 appliance 控制台，<strong>确认用于连接的 IP 地址</strong>。

![vmware-vsphere-replication-deployment-19](img_019.webp)

通过浏览器尝试连接 appliance 管理控制台时，可能会显示错误。只需等待<strong>几秒</strong>让服务启动，然后重试即可。

![vmware-vsphere-replication-deployment-20](img_020.webp)

在 <strong>User name</strong> 中输入 <strong>root</strong>，并输入安装配置期间指定的 <strong>Password</strong>。单击 <strong>Login</strong>。

![vmware-vsphere-replication-deployment-21](img_021.webp)

指定 <strong>LookupService Address</strong>：对于使用内部 PSC 的拓扑，输入 vCSA 的地址；如果所用拓扑采用外部 PSC，则输入 PSC 的地址。确保输入正确的 <strong>SSO Administrator</strong> 和 <strong>Password</strong>，然后单击 <strong>Save and Restart Service</strong> 按钮。

![vmware-vsphere-replication-deployment-22](img_022.webp)

单击 <strong>Accept</strong> 接受自签名 SSL 证书。

![vmware-vsphere-replication-deployment-23](img_023.webp)

如果输入了错误的 PSC、SSO Administrator 或 Password，将出现类似图中所示的错误。请仔细检查<strong>输入的参数</strong>并重试。

![vmware-vsphere-replication-deployment-24](img_024.webp)

绿色消息确认 appliance 已成功连接到 vCSA/PSC，并且 <strong>Service Status</strong> 区域显示服务正在运行。

![vmware-vsphere-replication-deployment-25](img_025.webp)

## 配置 vSphere Replication

在 vSphere Client 中单击 <strong>Menu > Site Recovery</strong> 访问 appliance 配置。

![vmware-vsphere-replication-deployment-26](img_026.webp)

在 <strong>Site Recovery</strong> 区域，单击 <strong>OPEN Site Recovery</strong>。

![vmware-vsphere-replication-deployment-27](img_027.webp)

单击 <strong>View Details</strong>。请注意，此配置使用的是<strong>单个 vCenter 的拓扑</strong>，复制在同一 vCenter 内进行。

![vmware-vsphere-replication-deployment-28](img_028.webp)

在 <strong>Summary</strong> 部分，可以查看已连接的 vCenter Server。

![vmware-vsphere-replication-deployment-29](img_029.webp)

在 <strong>Replication Servers</strong> 部分，可以查看用于复制的服务器。

![vmware-vsphere-replication-deployment-30](img_030.webp)

## 配置复制任务

要配置复制任务，选择一个或多个 VM，右键单击所选内容，选择 <strong>All Site Recovery actions > Configure Replication</strong> 选项。

![vmware-vsphere-replication-deployment-31](img_031.webp)

单击 <strong>Yes</strong> 为所选 VM 打开复制向导。

![vmware-vsphere-replication-deployment-32](img_032.webp)

单击 <strong>Next</strong> 继续配置复制。

![vmware-vsphere-replication-deployment-33](img_033.webp)

选择 <strong>Target Site</strong>（本示例中为已配置的 vCenter）以及要使用的复制服务器（若有多台复制服务器可用，可选择 Auto-assign 或 Manual）。单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-34](img_034.webp)

指定 <strong>Disk format</strong> 和 <strong>Target datastore</strong>。此配置页面还提供额外选项，可<strong>为 VM 的磁盘分配不同的 datastore</strong>，并指定<strong>复制是否应使用 seeds</strong>。

![vmware-vsphere-replication-deployment-35](img_035.webp)

默认情况下，VM 的磁盘<strong>位于同一个 datastore</strong> 中，但 VMDK 磁盘也可以<strong>分配到不同的 datastore</strong>。单击 <strong>Change</strong> 链接，为特定 Hard disk <strong>指定不同的 datastore</strong>。

![vmware-vsphere-replication-deployment-36](img_036.webp)

选择要用于所选 Hard disk 的 datastore，单击 <strong>OK</strong>。

![vmware-vsphere-replication-deployment-37](img_037.webp)

指定复制所需的 <strong>RPO</strong>，并通过启用 <strong>Enable point in time instances</strong> 选项设置要采用的 retention。为优化复制一致性和网络性能，启用 <strong>Enable guest OS quiescing</strong> 和 <strong>Enable network compression for VR data</strong> 选项，为复制增加相应功能。单击 <strong>Next</strong>。

![vmware-vsphere-replication-deployment-38](img_038.webp)

单击 <strong>Finish</strong> 保存配置。

![vmware-vsphere-replication-deployment-39](img_039.webp)

要执行复制任务，<strong>虚拟机必须处于开启状态</strong>，否则复制向导将显示警告。

![vmware-vsphere-replication-deployment-40](img_040.webp)

单击 <strong>Replications</strong> 查看所选虚拟机的复制状态。

![vmware-vsphere-replication-deployment-41](img_041.webp)

根据<strong>VM 的大小和可用带宽</strong>，几分钟后复制将成功完成。

![vmware-vsphere-replication-deployment-42](img_042.webp)

被复制的 VM 现在已准备就绪，可在需要时激活。在[第 2 部分](https://nolabnoparty.com/vsphere-replication-8-x-procedura-di-failover-pt-2/)中，将介绍执行故障切换的流程，以便在源 VM 因任何原因停止运行时<strong>快速恢复所提供服务</strong>。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-installazione-pt-1%2F&text=vSphere%20Replication%208.x:%20installazione%20-%20pt.1&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-installazione-pt-1%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-installazione-pt-1%2F&title=vSphere%20Replication%208.x:%20installazione%20-%20pt.1&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-installazione-pt-1%2F&schema=Array&description=vSphere%20Replication%208.x:%20installazione%20-%20pt.1)[WhatsApp](https://wa.me/?text=vSphere%20Replication%208.x:%20installazione%20-%20pt.1%20https%3A%2F%2Fnolabnoparty.com%2Fvsphere-replication-8-x-installazione-pt-1%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
