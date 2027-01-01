---
title: "在 NSX+ 中创建 NAT 和 DFW 规则"
date: 2023-10-12T13:07:14Z
lastmod: 2023-10-12T13:07:14Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络", "NSX Plus", "安全", "NAT"]
---

在我之前的博文中，站点 B（nsxmanager-01b.corp.vmw）是在站点 A（nsxmanager-01a.corp.vmw）之后接入（onboard）的。在此安装中，已经部署了一个 Edge 集群，并且所有 ESXi 主机均已准备就绪。

如果您以前在 NSX 中配置过 NAT 和 DFW 规则，您会发现 NSX+ 中的操作流程几乎完全相同。

我在本系列博文中的目标是配置 T0、T1、Segment（网段）、DFW 和 NAT 规则，以支持一个三层 Web 应用程序。此外还会包含一些 BGP 配置，以便在本地 NSX 环境之外共享路由。

站点 B 有一个使用 NSX 联网的三层应用程序。该应用程序包含三个 Web 虚拟机、一个 App 虚拟机、一个 DB 虚拟机以及一个负载均衡器（LB）虚拟机。所有虚拟机都位于不同的网络上（三个 Web 虚拟机位于同一网络上）。

该应用程序被随意命名为 cda。站点 A 有一个名为 dist 的类似应用程序，但 NSX+ 中的大部分工作都将围绕站点 B 的 cda 应用程序虚拟机展开。

| app 网络 | 172.32.1.0/24 |
| --- | --- |
| db 网络 | 172.32.2.0/24 |
| lb 网络 | 172.32.0.0/24 |
| web 网络 | 172.32.3.0/24 |

| App 虚拟机 | cda-app-01 |
| --- | --- |
| DB 虚拟机 | cda-db-01 |
| LB 虚拟机 | cda-lb-01 |
| Web 虚拟机 | cda-web-01<br>cda-web-02<br>cda-web-03 |
| DNS 服务器 | 192.168.110.10 |
| NTP 服务器 | 192.168.100.1 |

流量走向：

- HTTP/HTTPS (80/443)，从任意源到 lb 网络上的虚拟机
- HTTP (80)，从 lb 网络上的虚拟机到 web 网络上的虚拟机
- 8443/TCP，从 web 网络上的虚拟机到 app 网络上的虚拟机
- 8080/TCP，从 app 网络上的虚拟机到 db 网络上的虚拟机
- DNS (53)，从任意已配置网络上的虚拟机到 192.168.110.10
- NTP (123)，从任意已配置网络上的虚拟机到 192.168.100.1

核心 NSX 基础架构已在站点 B 部署完成。最初，所有必要的组件都是在站点 B 的 LM 上配置的，但现已全部推倒清理，以便在 NSX+ 中重新创建。

在站点 B 创建 T0 后，即可继续创建 T1。

请确保您位于 NSX+ 的实例特定（Instance-specific）视图中（而非 Global 视图）。

站点 B 的三层应用程序仅需要两条 NAT 规则。

在 NSX+ UI 中，导航至 <strong>Networking</strong>> <strong>Network Services</strong>> <strong>NAT</strong>。

![图片](img_001.webp)

确保在 <strong>Gateway</strong>下拉菜单下选中了站点 B 的 T0。

点击 <strong>Add NAT Rule</strong>按钮。根据实际情况配置表单。

![图片](img_002.webp)

点击 <strong>Save</strong>按钮。

![图片](img_003.webp)

对所需的其他任何 NAT 规则重复此操作。对于站点 B 的三层应用程序，只需要再添加一条额外的 DNAT 规则。

![图片](img_004.webp)

创建 DFW 规则的第一步是创建一些组，以便更轻松地组织三层应用程序中的虚拟机。

在 NSX+ UI 中，导航至 <strong>Security</strong>> <strong>Inventory</strong>> <strong>Groups</strong>。

![图片](img_005.webp)

单击 <strong>Add Groups</strong> 按钮。提供一个有意义的名称。

![图片](img_006.webp)

单击 <strong>Compute Members</strong> 下的 <strong>Set</strong>。

![图片](img_007.webp)

在本例中，将 Group Type 保持为 <strong>Generic</strong>。单击 <strong>Add Criterion</strong> 按钮。

![图片](img_008.webp)

从此配置中可以看出，组成员条件是基于虚拟机名称以 cda-web 开头。

单击 <strong>Apply</strong> 按钮。

![图片](img_009.webp)

单击 <strong>Save</strong> 按钮。

![图片](img_010.webp)

单击 <strong>Computer Members</strong> 下的 <strong>View Members</strong>，查看该组包含哪些虚拟机。

![图片](img_011.webp)

单击 <strong>Close</strong> 按钮。

重复上述步骤，为应用虚拟机 (cda-app)、数据库虚拟机 (cda-db) 和负载均衡虚拟机 (cda-lb) 创建组。

![图片](img_012.webp)

导航至 <strong>Security</strong> > <strong>Policy Management</strong> > <strong>Distributed Firewall</strong> > <strong>Category Specific Rules</strong>。

![图片](img_013.webp)

单击 <strong>Add Global Policy</strong>。提供一个有意义的名称。

![图片](img_014.webp)

选中新建的全局策略后，单击 <strong>Add Rule</strong> 链接。提供一个有意义的名称。

![图片](img_015.webp)

单击新规则的 <strong>Destinations</strong> 部分。找到并选择相应的组（在本例中为 <strong>LB VMs</strong>，因为规则为“Allow Any to LB”）

![图片](img_016.webp)

单击 <strong>Apply</strong> 按钮。

![图片](img_017.webp)

单击新规则的 <strong>Services</strong> 部分。找到并选择相应的服务（由于目标为 LB 虚拟机，因此选择 HTTP 和 HTTPS）。

![图片](img_018.webp)

单击 <strong>Apply</strong> 按钮。

![图片](img_019.webp)

根据需要创建更多规则。

完成规则创建后，单击 Publish 按钮。

![图片](img_020.webp)

![图片](img_021.webp)

在本地 NSX Manager 上，您可以看到这些相同的规则，并带有一个标识注明它们是在 NSX+ 中创建的。

![图片](img_022.webp)

您可以检查本地 NSX Manager 上的 `/var/log/proton/nsxapi.log` 文件，查看创建组和规则的依据记录。

```bash
2023-08-02T16:05:25.213Z  WARN Executors-1-1 Executors 4652 - [nsx@6876 comp="nsx-manager" level="WARNING" subcomp="manager"] ScheduledTaskQueue size getting large queue EventReportProcessor-1- size 205
2023-08-02T16:05:25.751Z  INFO nsxe-alarms-thread ComputeManagerFinderImpl 4652 FABRIC [nsx@6876 comp="nsx-manager" level="INFO" subcomp="manager"] Returning compute managers by VcLink having true, as 0
2023-08-02T16:05:25.943Z  INFO ClientReceiverFlowHandler-0 ClientDataReceiver 4652 - [nsx@6876 comp="nsx-manager" level="INFO" subcomp="manager"] processMessagesForSite: site=aa36902b-7317-4c29-b126-ddbf1f196577, flow=FlowIdentifier{role='Policy', nameSpace='GM_2_LM'}, message=Delta data. Source site=aa36902b-7317-4c29-b126-ddbf1f196577
   PUT:Table=GroupAttributes Key=/orgs/8f238d3d-ade7-4711-9f9d-d95e130d454b/projects/default--EPSG_Pre-Prod_Trial_Instance/infra/domains/global/groups/LB_VMs/attributes/LB_VMs
   PUT:Table=Group Key=/orgs/8f238d3d-ade7-4711-9f9d-d95e130d454b/projects/default--EPSG_Pre-Prod_Trial_Instance/infra/domains/global/groups/LB_VMs
   PUT:Table=Span Key=/orgs/8f238d3d-ade7-4711-9f9d-d95e130d454b/projects/default--EPSG_Pre-Prod_Trial_Instance/infra/span/orgs-8f238d3d-ade7-4711-9f9d-d95e130d454b-projects-default--EPSG_Pre-Prod_Trial_Instance-infra-domains-global-groups-LB_VMs, source ID=left: 2589930
right: 700027180670779424
, destination ID=left: 19031689
right: 700027181226524848
```

我还需要配置规则，以允许三层应用中的虚拟机能够连接到 DNS 和 NTP 服务器。设置这些规则的过程与其他规则相同。

![图片](img_023.webp)
