---
title: "在无访问模式（No Access Mode）下通过 NSX ALB 为 Tanzu 部署 vSphere 8 可用区"
date: 2023-05-22T18:24:32Z
lastmod: 2023-05-22T18:24:32Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "NSX ALB", "Avi", "负载均衡", "Kubernetes"]
---

## 概述

vSphere 8 引入了 vSphere 可用区（Availability Zones），用于跨集群为 Tanzu 工作负载提供高可用性。集群会映射到可用区，它们不一定位于同一个物理数据中心，但必须归属于同一个逻辑数据中心结构下，且站点之间的延迟不得超过 100 毫秒。这为局部硬件和软件故障提供了故障转移能力和弹性。当某个可用区或 vSphere 集群脱机时，Supervisor 会检测到该故障并在另一个 vSphere 可用区上重新启动工作负载。只要不超过最大延迟限制，您就可以在跨远距离的环境中使用 vSphere 可用区。

去年我曾探讨过基于 NSX 网络和 NSX 标准负载均衡器的相同主题（参见博文[此处](https://nsxbaas.blog/2022/10/18/deploying-tanzu-workload-availability-zones-on-vsphere-8-with-nsx-t-networking/)和[此处](https://nsxbaas.blog/2022/10/20/deploying-tkg-workload-clusters-across-vsphere-8-availability-zones/)），但是基于 DVS 网络和 NSX Advanced Load Balancer (Avi) 实施相同的解决方案会带来一些挑战，特别是在可用区感知能力方面，以及如何分配/部署 NSX ALB 服务引擎（Service Engine），以确保在站点/集群发生故障时，始终有一个处于启动状态的站点中存在“幸存”的服务引擎，从而使发生故障的站点中的 Tanzu 工作负载能够切换到另一个站点并仍然可访问。

<strong>我尝试解决的挑战：</strong> 当部署 NSX ALB (Avi) 作为 vSphere with Tanzu (TKGS) 的负载均衡器提供程序时，通常以写入访问（Write-Access）模式部署。这意味着 NSX ALB 控制器将拥有对 vCenter 的写入访问权限，并会在任何主机/集群上部署服务引擎，因此很有可能两个服务引擎最终落入同一个集群。如果不巧该集群发生故障，那么您的 Tanzu 集群（即使切换到了幸存站点）也将无法访问，因为两个服务引擎（负载均衡器）都已宕机。

上述挑战可以通过以下方式解决：

- 服务引擎必须由 vCenter 管理员手动部署，这意味着 NSX ALB 控制器需要以无访问权限（No Access）模式（无编排器）连接到 vCenter 云。
- vCenter 管理员需要确保将服务引擎部署在两个独立的集群中，并必须确保它们始终保持这种分布，永远不会位于同一个集群中。这可以通过使用虚拟机到主机的“必须”（Must）关联性规则来实现。

## 参考架构

下面的屏幕截图展示了 vSphere 可用区的部署方式，以及最终跨三个可用区部署的多集群 Tanzu 工作负载集群。

![图片](img_001.webp)

来源：VMware Tech Zone

下表是本篇博文中所用环境的集群/可用区定义

![图片](img_002.webp)

## 实验环境清单

软件版本方面，我使用了以下环境：

-
  - VMware ESXi 8.0U1
  - vCenter Server 版本 8.0U1
  - VMware NSX ALB (Avi) 22.1.3
  - TrueNAS 12.0-U7，用于向 ESXi 主机配置 NFS 数据存储。
  - VyOS 1.3，用作实验室骨干路由器和 DHCP 服务器。
  - Windows Server 2019 作为 DNS 服务器。
  - Windows 10 专业版作为用于 UI 访问的管理主机。

虚拟主机和设备规格配置如下：

-
  - 6 台 ESXi 主机，每台配置 12 个 vCPU、2 张网卡和 128 GB 内存。
  - vCenter Server 设备，配置 2 个 vCPU 和 24 GB 内存。

## 部署工作流程

- 创建 vSphere 可用区和可用区分区存储策略（Zonal Storage Policy）。
- 在无编排器云中配置 NSX ALB (Avi) 并手动安装 NSX ALB 服务引擎。
- 启用可用区工作负载管理（Zonal Workload Management），同时配置可用区命名空间（Zonal Namespace）和可用区工作负载 Tanzu 集群。
- 为服务引擎配置关联性规则以进行按集群放置。
- 安装 AKO，部署测试应用程序并配置 Ingress。
- 模拟容灾场景并验证高可用区（HA Zones）的运行状态。

## 创建 vSphere 可用区和可用区分区存储策略

首先，我们需要创建 3 个可用区，对应我们拥有的 3 个集群。在 vCenter 界面中，点击清单列表左上方的 vCenter Server 名称 > 配置（Configure）> 从左侧窗格中选择 vSphere Zones，然后点击“+”号开始添加 vSphere 区域，为拥有的每个集群添加一个。在我的环境中，有 3 个区域对应 3 个集群，如前所示

![图片](img_003.webp)

作为启用工作负载管理（Workload Management，即为 TKGS 部署 Supervisor 集群）的一部分，我们需要定义一个存储策略，Tanzu 将使用该策略来识别应使用哪些数据存储来存放 TKC 卷。在 vSphere 8 区域中，VMware 定义了一种名为区域存储策略（Zonal Storage Policy）的新存储策略类型，用于跨可用区定义存储策略。为了能够在多区域 Tanzu 集群中使用我们的数据存储，我们需要创建的正是这种类型。为了创建区域存储策略，必须满足以下要求：

- 站点（集群）之间不得共享数据存储，这意味着每个集群都需要拥有自己独立的数据存储。
- 要用作区域存储的数据存储（区域存储策略将应用该存储）需要打上标记，并且在创建区域存储策略时需要使用这些标记，以便区域存储策略能够识别可以使用的兼容数据存储。

以下屏幕截图显示了我的 3 个集群（区域），每个集群都有一个专用数据存储，将用于我即将创建的区域存储策略

![图片](img_004.webp)

![图片](img_005.webp)

![图片](img_006.webp)

要创建区域存储策略，我们首先需要为每个要使用的数据存储打上标记。在我的环境中，我创建了一个名为 <strong>storage</strong> 的标记类别，并定义了一个标记 <strong>k8s-storage</strong>，我将把该标记分配给上面突出显示的每个数据存储。要创建新类别和标记，请导航至数据存储并点击 <strong>ACTIONS</strong> > <strong>Tags & Custom Attributes</strong> > <strong>Assign Tag</strong>

![图片](img_007.webp)

接着会弹出“Create Tag”窗口，点击“<strong>Create New Category</strong>”创建存储类别，然后在该类别下创建标记 <strong>k8s-storage</strong>，如下所示

![图片](img_008.webp)

然后点击区域数据存储，在右侧窗格的 Tags 下点击 ASSIGN，然后为我们拥有的 3 个数据存储分配标记 k8s-storage

![图片](img_009.webp)

![图片](img_010.webp)

对所有 3 个数据存储重复上述步骤。分配完所有标记后，就可以创建区域存储策略了。在 vCenter 界面中，导航至 <strong>Policies and Profiles</strong> > <strong>VM Storage Policies</strong> 并点击 <strong>CREATE</strong>

![图片](img_011.webp)

![图片](img_012.webp)

为您的存储策略指定一个名称，然后点击 NEXT

![图片](img_013.webp)

选择 <strong>Enable tag based placement rules</strong> 和 <strong>Enable consumption domain</strong> 选项，这会指示 vSphere 我们正在创建区域存储策略

![图片](img_014.webp)

点击 NEXT，然后从标记类别中选择 storage，并选择存储策略将要匹配的 k8s-storage 标记

![图片](img_015.webp)

点击 NEXT，将 Storage topology type 保持为 zonal

![图片](img_016.webp)

点击 NEXT，您应该会看到兼容数据存储列表，其中显示了我们之前打上 k8s-storage 标记的数据存储

![图片](img_017.webp)

点击 <strong>NEXT</strong> 并核对参数，然后点击 <strong>FINISH</strong>

![图片](img_018.webp)

我们的可用区和区域存储策略现已创建完成。

## 在 No Orchestrator Cloud 中配置 NSX ALB (Avi) 并部署 Service Engine

登录您的 NSX ALB 界面并导航至 <strong>Infrastructure</strong> > <strong>Clouds</strong>。默认云的类型默认为 No Orchestrator，由于我们需要使用 Default-Cloud 在 vSphere 中启用工作负载管理，因此无需更改默认云，只需要下载我们将手动跨可用区部署的 Service Engine 的 OVA 即可。要下载 Service Engine OVA，只需点击默认云右侧的小圆圈图标并选择镜像类型 OVA。

![图片](img_019.webp)

NSX ALB 将构建 Service Engine OVA，准备就绪后便会下载到您的本地机器。

![图片](img_020.webp)

下载完成后，我们需要在 zone01 和 zone02 中各部署一个 Service Engine OVA，总共部署两个 Service Engine。在 vCenter UI 中，右键单击任一集群并选择 <strong>Deploy OVF Template</strong>，然后按照步骤部署 Service Engine

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

![图片](img_024.webp)

![图片](img_025.webp)

![图片](img_026.webp)

NSX ALB Service Engine 具有 10 个网络接口，第一个是管理接口，NSX ALB Controller 将通过该接口管理 Service Engine，其余 9 个网卡则用作数据接口。

![图片](img_027.webp)

在进入 OVF 部署工作流的下一步之前，我们需要从 NSX ALB Controller Cloud 生成一个身份验证令牌（Authentication Token）。Service Engine 将使用此身份验证令牌连接到 ALB Controller，其有效期仅为一小时。如果您有多个 ALB Controller 集群，则还需要为 Service Engine 指定集群 UUID。

![图片](img_028.webp)

将上述身份验证令牌复制并粘贴到下方屏幕截图对应的字段中，并填写其余配置参数。请注意，在屏幕截图中我指定了管理 IP 配置，但随后我决定对所有 Service Engine 接口都使用 DHCP。在本博文的后续部分中，所有 Service Engine 接口（包括管理和数据接口）都将使用 DHCP。

![图片](img_029.webp)

检查以下详细信息，确认无误后单击 <strong>FINISH</strong> 开始部署 Service Engine。

![图片](img_030.webp)

重复相同的流程部署第二个 Service Engine。如果一切正常，您应该会在 NSX ALB UI 的 Infrastructure > Cloud Resources > Service Engines 下看到显示的 Service Engine 及其管理 IP；另外，您无法在 NSX ALB UI 中更改 Service Engine 名称的显示方式。

<strong>注意</strong>：如果您使用的是安装了补丁版本的 NSX ALB Controller（例如 22.1.32p4），Service Engine 的注册可能会需要更长的时间，因为 NSX ALB Controller 生成的 OVA 镜像始终基于基础版本（即 22.1.3）；一旦部署完成，NSX ALB Controller 将对 Service Engine 执行升级，因此注册耗时会更长。

![图片](img_031.webp)

### 从 NSX ALB Controller 配置 Service Engine

接下来，我们需要从 NSX ALB Controller 配置并准备已部署的两个 Service Engine，以便它们可以托管虚拟服务（Virtual Service）。在 NSX ALB UI 中，导航至 <strong>Infrastructure</strong> > <strong>Cloud Resources</strong> > <strong>Service Engine</strong>，然后单击其中一个 Service Engine 右侧的小画笔图标

![图片](img_032.webp)

在下方屏幕截图中，您可以看到我将 DHCP 设置为所有 Service Engine 数据接口的 IP 地址管理方案。如果您使用的是静态 IP 地址分配，则需要将此处列出的接口 MAC 地址与 vCenter 中的 MAC 地址进行比对记录，以确保在正确的 Service Engine 接口和对应的端口组上设置了正确的 IP 地址。在 WRITE-ACCESS 云模式下不需要这样做，因为在该模式下 NSX ALB Controller 可以访问 vCenter 并检索此类信息；但在 NSX ALB Controller 运行于 No Orchestrator (no Access) 模式时并非如此。

![图片](img_033.webp)

单击 <strong>Save</strong>。接下来，我们需要为 NSX ALB 配置一个“可用”（usable）网络，以便使用它来放置虚拟服务的 VIP。VIP 无法通过 DHCP 分配，因此我们需要为 VIP 分配创建一个静态 IP 地址池。请记住，我们的 NSX ALB Controller 无法访问 vCenter，因此无法检索任何网络或端口组，我们需要手动创建一个可用网络，并在该网络下定义一个用于 VIP 放置的静态 IP 地址池。

在 ALB Controller UI 中，导航至 <strong>Infrastructure</strong> > <strong>Cloud Resources</strong> > <strong>Networks</strong> 并单击 <strong>CREATE</strong>

![图片](img_034.webp)

我创建了一个名为 se-data-vips 的网络，并将 DHCP 作为 IP 地址管理方案，然后添加了子网 192.168.26.0/24，并为 VIP 的 IP 分配定义了 IP 地址池范围

![图片](img_035.webp)

![图片](img_036.webp)

### 创建 IPAM 并完成 NSX ALB Controller 配置

ALB 配置的最后一步是创建 IPAM 配置文件并将其添加到 Default-Cloud 中，这是必需的，以便 ALB 知道可以使用哪些可用网络来放置为后续虚拟服务（Virtual Services）创建的 VIP。在 ALB UI 中，导航至 <strong>Templates</strong> > <strong>IPAM/DNS Profiles</strong>，然后点击 <strong>CREATE</strong>，以下是我的 IPAM 配置文件设置：

![图片](img_037.webp)

保存 IPAM 配置，然后导航至 Infrastructure > Clouds > Default-Cloud，点击 Default-Cloud 右侧的铅笔图标以编辑云参数，并添加我们刚刚创建的 IPAM。

![图片](img_038.webp)

点击 <strong>SAVE</strong>，现在我们的 NSX ALB 和 Service Engine 已准备就绪，可以使用了。

## 启用按区域的工作负载管理并创建按区域的命名空间

在本节中，我们需要在 3 个可用区（Zone）上启用工作负载管理（Workload Management），这将在 3 个可用区/站点之间创建一个延伸 Supervisor 集群（Stretched Supervisor Cluster）。在此过程中，我们将提供 NSX ALB 凭据，以便 vCenter 能够连接到它，并利用 NSX ALB 配置用于访问 Supervisor 集群的 cluster-api 地址。该地址将从我们之前在 se-data-vips 网络（192.168.26.0/24）下为 VIP 创建的静态 IP 池中分配。

在 vCenter UI 中，点击屏幕左上方，然后点击 Workload Management

![图片](img_039.webp)

您应该会看到如下界面

![图片](img_040.webp)

点击 <strong>GET STARTED</strong>，在接下来的界面中选择 vSphere Distributed Switch 作为网络层

![图片](img_041.webp)

在第 2 步中，我们需要选择之前定义的 3 个可用区，以便在其上部署延伸 Supervisor 集群

![图片](img_042.webp)

接下来是存储策略的选择，不过下方截图中的存储策略与我之前在本文中创建的有所不同，但概念是一样的

![图片](img_043.webp)

之后，您需要设置 NSX ALB 参数

![图片](img_044.webp)

第 5 步是 Supervisor 虚拟机的 IP 配置

![图片](img_045.webp)

第 6 步是工作负载网络，Tanzu 工作节点虚拟机将在此处获取分配的 IP 配置

![图片](img_046.webp)

选择 Supervisor 虚拟机的规格大小（Form Factor），然后点击 FINISH

![图片](img_047.webp)

部署完成后，您的 Supervisor 集群应该会从我们之前为 VIP 分配的 NSX ALB se-data-vips IP 池中获取一个 IP。随后我创建了一个名为 stretched-homelab 的命名空间，并在其中创建了一个 Tanzu 工作负载集群用于测试，以下是我的最终环境状态以及用于部署按区域工作负载 Tanzu 集群的部署 YAML

![图片](img_048.webp)

![图片](img_049.webp)

```yaml
apiVersion: cluster.x-k8s.io/v1beta1
kind: Cluster
metadata:
  name: zonal-cluster01
  namespace: stretched-homelab
spec:
  clusterNetwork:
    services:
      cidrBlocks: ["198.51.100.0/12"]
    pods:
      cidrBlocks: ["192.0.2.0/16"]
    serviceDomain: "cluster.local"
  topology:
    class: tanzukubernetescluster
    version: v1.23.8+vmware.2-tkg.2-zshippable
    controlPlane:
      replicas: 3
    workers:
      machineDeployments:
        - class: node-pool
          name: node-pool-1
          replicas: 2
          #failure domain the machines will be created in
          #maps to a vSphere Zone; name must match exactly
          failureDomain: zone01
        - class: node-pool
          name: node-pool-2
          replicas: 2
          failureDomain: zone02
        - class: node-pool
          name: node-pool-3
          replicas: 2
          failureDomain: zone03
    variables:
      - name: vmClass
        value: best-effort-medium
      - name: storageClass
        value: zonal-sp
```

## 为每个集群的 Service Engine 放置配置关联性规则

为了完成多可用区 Supervisor 和工作负载 Tanzu 集群的可用区设置，我将配置虚拟机/主机（VM/Host）关联性规则，以确保我的 Service Engine 始终运行在其创建时所在的集群/可用区中且永不漂移。同样，这是为了确保 Service Engine 绝不会全部运行在同一个集群/可用区中，从而避免在站点发生故障时影响高可用性（HA）。

配置虚拟机/主机关联性对于 Tanzu 或可用区而言并没有什么特殊之处，详细的配置步骤和说明可在 [VMware 文档](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-resource-management/GUID-0591F865-91B5-4311-ABA6-84FBA5AAFB59.html) 中找到，但为了方便起见，我附上了实验室环境中配置虚拟机/主机关联性规则的截图。

选择您的集群 > Configure > VM/Host Groups，创建一个包含要将 Service Engine 限制在其上的主机的主机组（Host Group），再创建一个包含您的 Service Engine 的虚拟机组（VM Group），然后为您创建的主机组和虚拟机组分配一个“Must run on”规则，详细截图如下。

![图片](img_050.webp)

![图片](img_051.webp)

![图片](img_052.webp)

![图片](img_053.webp)

![图片](img_054.webp)

对在 zone02 上运行的 Service Engine 重复相同操作。

## 安装 AKO、部署测试应用程序并配置 Ingress

通常，将 NSX ALB 用作 Tanzu 工作负载第 4 层负载均衡器的客户，也会将其用于容器化应用程序的第 7 层 Ingress 需求。本节的核心思路是为部署在多可用区工作负载集群上的测试微服务应用程序创建 Ingress 资源，然后模拟站点故障，并测试通过该 Ingress 访问应用程序是否依然可用。

在这一步中，我在多可用区集群中部署了 AKO、从 GitHub 下载的微服务应用程序以及 Ingress 资源。这篇博文篇幅已经很长，因此我不会详细介绍如何部署这些组件，但我之前的一篇博文中已对所有这些内容进行了详细说明和记录，可点击[此处](https://nsxbaas.blog/2023/03/22/designing-deploying-multi-site-tkg-clusters-using-federated-amko-and-avi-gslb/)查看。

在跳板机上，我登录到了多可用区工作负载集群，并验证了 Ingress 是否已从 VIP 池中分配到 IP 地址

![图片](img_055.webp)

在 NSX ALB UI 中，我还可以看到 Ingress 映射到了一个虚拟服务（Virtual Service），该服务由多可用区集群中的所有 6 个工作节点提供支持（显示控制平面节点是因为我将 AKO 的服务类型配置为 NodePort）

![图片](img_056.webp)

![图片](img_057.webp)

## 模拟容灾场景并验证高可用性区域（HA Zones）的运行

最后一步是验证 vSphere 可用区是否能为我们的多可用区 Tanzu 工作负载提供预期的高可用性（HA）。测试很简单：我将关闭托管前端容器的整个站点，这些容器运行着我的应用程序主页，且可通过 Ingress 主机地址（见上一节）http://onlineshop.zonal.nsxbaas.homelab 进行访问

让我们先检查一下哪些节点托管了我的前端 Pod

![图片](img_058.webp)

上面高亮显示的工作节点位于集群 Twix (zone03) 下，请参见下方屏幕截图

![图片](img_059.webp)

因此，为了模拟故障场景，我将关闭主机 esx04 和 esx06 的电源，并查看是否仍然可以访问位于 http://onlineshop.zonal.nsxbaas.homelab 上的应用程序。以下屏幕截图是关闭两台主机电源后的状态：

![图片](img_060.webp)

从命令行中我们也可以看到，控制平面和 2 个工作节点均处于 NotReady 状态

![图片](img_061.webp)

你可以注意到，运行在故障节点上的 Pod 已进入 Terminating 状态，而新的 Pod 正在其他可用区下的节点上启动

![图片](img_062.webp)

在灾难恢复（DR）事件完成后，我也能从 Web 浏览器成功访问我的应用程序

![图片](img_063.webp)

你还可以看到 ALB 已经检测到了故障场景，但在切换事件发生后，用于 Ingress 的第 7 层 VS 仍然处于运行状态

![图片](img_064.webp)

希望这篇博文对你有所帮助！
