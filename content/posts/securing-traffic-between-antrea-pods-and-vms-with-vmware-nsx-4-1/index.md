---
title: "使用 VMware NSX 4.1 保障 Antrea Pod 与虚拟机之间的流量安全"
date: 2023-04-27T19:04:09Z
lastmod: 2023-04-27T19:04:09Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "Antrea", "安全"]
---

## 概述

这是我撰写的博客系列的第二部分，旨在介绍 VMware Antrea 1.6.0（基于 Antrea 1.9.0 项目）和 NSX 4.1 中引入的最新安全功能。我认为 VMware Antrea 和 NSX 的这一版本通过引入保护 Pod 与非容器化工作负载（虚拟机）之间流量的能力，将企业级容器安全提升到了一个更高的水平。

VMware Antrea 和 NSX 4.1 利用 DFW 和通用组（Generic groups）来过滤进出 Antrea Pod 的流量。其核心思想是在动态成员资格标准中创建包含 Kubernetes 成员类型（资源）的 NSX 安全组，以匹配进出 Antrea Kubernetes 集群的流量。随后，这些通用组可用于分布式防火墙（DFW）规则或网关防火墙规则，从而保护 NSX 环境中的虚拟机与 Antrea Kubernetes 集群中的 Pod 之间的流量。

以下是可以在通用安全组中定义并用于 DFW 的 Kubernetes 资源类型/对象列表：

![图片](img_001.webp)

参考链接：https://docs.vmware.com/en/VMware-NSX/4.1/administration/GUID-946E3B9F-69AE-4D1C-8F7D-2896B294427A.html

## 实验环境清单

软件版本方面，我使用了以下配置：

- VMware ESXi 8.0
- vCenter Server 版本 8.0
- VMware NSX 4.1.0
- VMware Antrea 1.6.0
- VMware NSX ALB (Avi) AKO，用于 Ingress 配置。
- TrueNAS 12.0-U7 作为后端存储系统。
- VyOS 1.3 用作实验环境骨干路由器、NTP 和 DHCP 服务器。
- Ubuntu 20.04 LTS 作为 Linux 跳板机。
- Windows Server 2019 R2 Standard 作为 DNS 服务器。
- Windows 10 专业版作为 UI 跳板机。
- 3 台 Ubuntu 18.04 虚拟机，分别作为 1 个 Kubernetes 控制器和 2 个工作节点。

虚拟主机和设备规格方面，我使用了以下配置：

- 3 台虚拟化 ESXi 主机，每台配置为 12 个 vCPU、2 个网卡和 128 GB 内存。
- vCenter Server 设备，配置为 2 个 vCPU 和 24 GB 内存。
- NSX Manager 中型（medium）设备

## 参考架构

下图是本篇博文中所用环境的参考架构。左侧部分是我的 NSX 环境，包含 2 台虚拟机，一台连接到开发（Dev）网段，另一台连接到生产（Prod）网段，并分别连接到各自的 T1。路由已正确配置，并从我的 T0 网关分发到实验网络。右侧（浅绿色背景）是我的 Kubernetes 集群，它运行 VMware Antrea 1.6.0 作为 CNI，并与左侧域中的 NSX Manager 进行了集成。

我的 Kubernetes 集群为名为 Developers 的命名空间配置了 Antrea Egress，以指定 Pod 与外部网络通信时应使用的 IP 子网（稍后会详细介绍），并将 Kube-Worker02 配置为我的 Egress 网关。这意味着在 Developers 命名空间下运行的任何需要连接到外部网络资源的 Pod，都将使用来自该 Egress IP 池的 IP。

为了测试从虚拟机到 Antrea Pod 的入站流量，我创建了一个微服务演示应用，该应用通过借助 AKO 配置的第 7 层 Ingress 暴露在 URL http://shop.alb.nsxbaas.homelab 上。在入站流量过滤场景中，该应用应仅允许从 WebProd 虚拟机访问，而不允许从 WebDev 访问。

![图片](img_002.webp)

## 保护从 Antrea Kubernetes 集群到 NSX 虚拟机的出站流量

该场景的核心思想是匹配从 Antrea Kubernetes 集群生成并流向 NSX 的流量。在此场景中可以添加到 NSX 中并在 DFW 规则中使用的通用组成员可以是 Kubernetes Node、Antrea Egress（需要指定 Egress 名称）或 Antrea IP Pool。在我的环境中，我使用了 Antrea Egress，并将节点 Kube-Worker02 指定为 Egress 网关。

### 验证 Antrea Kubernetes 集群、Egress 和 NSX 配置

首先，我们来验证集群中的所有节点是否均在正常运行。我还为 kube-worker02 打上了 type=egress-gw 标签，以便在 Antrea Egress 中使用该标签强制所有出站 Pod 流量均从该节点流出。此外，我还在 developers 命名空间下创建了一个名为 mycurlpod 的简单 curl Pod，以便可以从该 Pod 内部对外部的 DevWeb 虚拟机发起 curl 请求（请参阅参考架构）。

![图片](img_003.webp)

随后，我部署了以下 Egress YAML 来创建我们的 egress 对象

```yaml
apiVersion: crd.antrea.io/v1alpha2
kind: Egress
metadata:
  name: egress-dev-web
spec:
  appliedTo:
    namespaceSelector:
      matchLabels:
        env: dev
    podSelector:
      matchLabels:
        app: dev
  externalIPPool: dev-external-ip-pool
```

在上述 Egress YAML 中，我匹配了任何带有 env=dev 标签的命名空间，并相应地匹配所有具有相同标签的 Pod，这意味着源自这些 Pod 的流量将使用名为 dev-external-ip-pool 的外部 IP 池（External IP Pool）中的任一 IP 地址进行 SNAT 转换，该 IP 池通过以下 YAML 定义

```yaml
apiVersion: crd.antrea.io/v1alpha2
kind: ExternalIPPool
metadata:
  name: dev-external-ip-pool
spec:
  ipRanges:
  - start: 10.110.0.2
    end: 10.110.0.10
  - cidr: 10.110.0.0/24
  nodeSelector:
    matchLabels:
      type: egress-gw
```

该 IP 池的范围为 10.110.0.2 – 10.110.0.10，并分配给带有标签 <strong>type=egress-gw</strong> 的任何节点，在我的环境中该节点是 kube-worker02（参见 kubectl get nodes kube-worker02 –show-labels 的输出）。

为了在虚拟机与 Antrea 集群 Pod 之间相互生成外部流量，我部署了 2 台连接到 NSX 分段（NSX segments）的 Ubuntu 虚拟机，一台模拟生产服务器，另一台模拟开发服务器。

![图片](img_004.webp)

从 NSX 拓扑视图来看，我的环境结构如下

![图片](img_005.webp)

### 配置 VMware NSX DFW 策略以过滤 Antrea 集群出站（Egress）流量

我这个方案的设想是：仅允许 developers 命名空间下一个名为 <strong>mycurlpod</strong> 的开发 Pod 发出的 HTTP 流量访问连接在 NSX 分段上名为 <strong>WebDev</strong> 的虚拟机所托管的网页。具体实现方法是：首先定义一个匹配 mycurlpod 出站流量的通用 NSX 安全组（generic NSX security group），并将 HTTP 流量严格限制在 WebDev 虚拟机上，该虚拟机将属于另一个名为 <strong>Dev Webservers</strong> 的通用 NSX 安全组。

#### 步骤 1：为 Antrea Egress 和 WebDev 虚拟机创建通用 NSX 安全组

要添加通用 NS 安全组，请登录 <strong>NSX UI</strong> > <strong>Inventory</strong> > <strong>Groups</strong>，然后点击 <strong>ADD GROUP</strong>

![图片](img_006.webp)

在 Compute Members 下，点击 SET 来定义选择标准（在我的环境中已经定义完成），在我的环境中我已经按如下方式定义了一个：

![图片](img_007.webp)

名称应为 (kubectl get egress) 输出中的 egress CRD 名称

## ![图片](img_008.webp)

接下来，重复相同的步骤为名为 Dev Webservers 的 WebDev 虚拟机创建一个安全组

![图片](img_009.webp)

#### 步骤 2：创建 DFW 策略以仅允许开发 Pod 访问 Dev Webservers

为了让我名为 mycurlpod 的开发 Pod 只能访问我的开发 Web 服务器虚拟机 (WebDev)，我在 NSX 中配置了如下 DFW 策略

![图片](img_010.webp)

需要“允许 DNS (allow DNS)”规则，以便 mycurlpod（使用 Antrea Egress 组）可以联系我的 DNS 来解析主机名；其下方的规则是仅允许发往 DevWeb 虚拟机（NSX 通用组 Dev Webservers 的成员）的 HTTP 流量；最后一条规则是 drop any any，用于阻止所有其他流量。

为了验证这一点，我将从 Kubernetes 集群登录到 mycurlpod 的 shell 中，并使用 cURL 命令分别请求我的 WebDev 虚拟机 (http://webdev.nsxbaas.homelab) 以及 WebProd (http://webprod.nsxbaas.homelab)——后者是另一台与 WebDev 运行完全相同 HTTP 服务的虚拟机：

![图片](img_011.webp)

从上面的截图中可以看出，cURL 访问 http://webdev.nsxbaas.homelab 返回了响应，而 cURL 访问 http://webpeod.nsxbaas.homelab 则没有响应且终端一直挂起，这是由于 NSX DFW 规则仅允许发往 WebDev 虚拟机的出站 HTTP 流量。

### 配置 VMware NSX DFW 策略以过滤从虚拟机进入 Antrea 集群 Pod 的入站（Ingress）流量

在本节中，我将使用 NSX DFW 策略仅允许源自生产虚拟机 (WebProd) 的 HTTP 请求访问托管在 Antrea 集群上的微服务应用程序。该微服务应用程序通过由 AKO 调配的第 7 层 Ingress 对外公开，并且可在 http://shop.alb.nsxbaas.homelab 上访问，如下方 kubectl get ingress 的输出所示

![图片](img_012.webp)

#### 步骤 1：创建匹配 Kubernetes Ingress 和 WebProd 虚拟机的通用 NSX 安全组

与我们之前所做的一样，我们需要定义包含动态条件的 NSX 通用组（generic groups），分别匹配上述 Kubernetes Ingress 服务，以及代表生产服务器的 WebProd 虚拟机组。该生产虚拟机可以通过 HTTP 访问托管在 Antrea 集群 Pod 内的 Web 应用程序，并通过 Ingress 暴露在 URL http://shop.alb.nsxbaas.homelab 上。

在 <strong>NSX UI</strong> > <strong>Inventory</strong> > <strong>Groups</strong> 中，点击 <strong>ADD GROUP</strong> 添加一个名为 Prod Server 的组，该组匹配名称中包含“prod”的所有虚拟机：

![图片](img_013.webp)

然后我将重复相同的操作来创建一个名为“Prod WebApp”的组，该组匹配托管了我演示微服务应用的 microservices 命名空间下名为 onlineshop-ingress 的 Kubernetes Ingress（参见 kubectl get ingress 的输出结果）

![图片](img_014.webp)

#### 步骤 2：创建 DFW 策略，仅允许 Prod 服务器虚拟机通过 Ingress 访问微服务应用

最后一步是创建一条 DFW 策略，仅允许从 Prod 虚拟机到 WebApp Ingress 的 HTTP 流量，如下所示：

![图片](img_015.webp)

为了验证上述 DFW 策略，我将通过 SSH 连接到我的 prod 虚拟机，并 cURL 访问 Ingress http://shop.alb.nsxbaas.homelab，该流量应被 NSX DFW 允许，并应看到返回的输出：

![图片](img_016.webp)

然后我将通过 SSH 连接到我的 Dev 服务器并 cURL 相同的 URL，这一次由于上面突出显示的 DROP 规则，NSX DFW 应该会阻止该 HTTP 请求

![图片](img_017.webp)

希望您觉得这篇博文有所帮助！
