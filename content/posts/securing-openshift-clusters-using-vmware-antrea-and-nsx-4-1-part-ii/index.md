---
title: "使用 VMware Antrea 和 NSX 4.1 保障 OpenShift 集群安全——第二部分"
date: 2023-06-22T12:50:51Z
lastmod: 2023-06-22T12:50:51Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "Antrea", "OpenShift"]
---

## 概述

在本篇博文的第二部分中，我们将使用 NSX DFW 对运行在基于 OKD 4.12 的 OpenShift 集群中的容器化应用程序进行微隔离（micro-segmentation）。在[第一部分](https://nsxbaas.blog/2023/06/12/securing-openshift-clusters-using-vmware-antrea-and-nsx-4-1-part-i/)中，我们已经使用 VMware Antrea 将该集群与 NSX 进行了集成。

这篇博文篇幅较短，因为大部分准备工作已在第一部分中完成。在本文中，我将介绍以下要点：

- 部署开发（Developers）和生产（Production）命名空间
- 创建 NSX Antrea 安全组
- 配置 NSX DFW 微隔离规则
- 验证微隔离规则

## 实验清单

使用的软件版本如下：

- VMware ESXi 8.0U1
- vCenter Server 版本 8.0U1a
- VMware NSX 4.1.0.2
- VMware Antrea 1.7.0
- VMware NSX ALB 22.1.3，用于满足 OpenShift 集群负载均衡需求
- Redhat OKD 4.12
- TrueNAS 12.0-U7 作为后端存储系统
- VyOS 1.3 用作实验环境骨干路由器、NTP 和 DHCP 服务器
- Ubuntu 20.04 LTS 作为 Linux 跳板机
- Windows Server 2019 R2 Standard 作为 DNS 服务器
- Windows 10 Pro 作为 UI 跳板机

虚拟主机和设备规格配置如下：

- 3 台虚拟化 ESXi 主机，每台配备 12 个 vCPU、2 块网卡和 128 GB 内存。
- vCenter Server Appliance 配备 2 个 vCPU 和 24 GB 内存。
- NSX Manager 中型规格设备（medium appliance）

## 部署开发和生产命名空间

在此步骤中，我将在 OpenShift 集群中创建两个命名空间：Developers 和 Production，并在每个命名空间中部署一个 cURL Pod。目标是允许开发 Pod 访问我在博文第一部分中部署的微服务应用，同时拒绝生产命名空间对该应用的访问。

### 步骤 1：部署命名空间和 cURL Pod

在我的跳板机上，我部署了以下命名空间和 Pod

![图片](img_001.webp)

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: curl
spec:
  containers:
  - name: curl
    image: curlimages/curl
    command: ["/bin/sh", "-c", "while true; do sleep 3600; done"]
    ports:
    - containerPort: 80
```

为了进行测试，我在两个命名空间下分别部署了简单的 cURL Pod。稍后为了验证微隔离规则，我将从这两个 Pod 发起到微服务应用中某个 Pod 的 HTTP 会话。目前，我们先确保这两个 Pod 都能访问微服务的前端服务。以下是部署在 microservices 命名空间中的服务：

![图片](img_002.webp)

高亮显示的是一个集群服务，它映射到运行测试应用主页的后端 Pod。我将从 developers 和 production 命名空间下的两个 Pod 对其发起 curl 请求，应该都能收到响应

![图片](img_003.webp)

## 创建 NSX Antrea NSX 安全组

在对命名空间/Pod 创建并应用 NSX DFW 规则之前，我们需要创建三个 NSX Antrea 安全组。在 NSX UI 中导航至 <strong>Inventory</strong> > <strong>Groups</strong> > <strong>ADD GROUP</strong>，添加 3 个组，其中一个用于 developers，成员资格标准（membership criteria）为命名空间名称 developers：

![图片](img_004.webp)

![图片](img_005.webp)

对 production 命名空间重复相同的操作

![图片](img_006.webp)

对于微服务，我使用的成员资格标准基于集群服务名称（名为 frontend，端口为 80，参见上一节中 <em>oc get svc -n microservices</em> 的输出），该服务映射到托管应用网页的后端 Pod 的 8080 端口

![图片](img_007.webp)

点击 <strong>APPLY</strong>，随后应能看到所有 3 个组均已创建。重要提示：如果在当前阶段尝试查看 Antrea 组的成员，它们将显示为空，因为我们需要先为这些组创建 DFW 规则，组内成员才会填充显示在清单视图中。

![图片](img_008.webp)

## 创建 NSX Antrea DFW 微分段规则

在 NSX UI 中，导航至 <strong>Security</strong> > <strong>Distributed Firewall</strong>，然后在 <strong>Category Specific Rules</strong> 下添加名为 Antrea-OCP 的策略，并确保在 <strong>Applied To</strong> 字段中选择您的 Antrea OCP 集群，如下所示

![图片](img_009.webp)

![图片](img_010.webp)

向新创建的 Antrea DFW 策略中添加 2 条 DFW 规则，如下所示。请注意，我专门在端口 8080 上创建了一个服务，因为从测试 Pod 发往前端服务的 HTTP 流量最终会映射到在端口 8080 上提供网页服务的端点 Pod，因此我们需要对该端口进行过滤，而不是 HTTP (TCP 80)。

![图片](img_011.webp)

DFW 策略和规则就绪后，点击 <strong>PUBLISH</strong> 以应用 DFW 更改。

## 验证 NSX DFW 微分段规则

切换回我们的 OpenShift 集群，我将重新从开发人员 cURL Pod 和生产环境 cURL Pod 分别运行 cURL 命令：

![图片](img_012.webp)

正如预期，来自开发人员 Pod 的 cURL 请求成功，而来自生产环境 Pod 的相同命令失败，这是由于我们之前应用的 NSX DFW 规则所致。

![图片](img_013.webp)

我们还可以通过在 Antrea 控制器 Pod 内部使用 antctl 命令行工具查看 Antrea 控制器 Pod，来验证 NSX 应用到 Antrea Agent 的网络策略

![图片](img_014.webp)

antctl 是 Antrea CNI 的命令行工具，可用于检索有关各种 Antrea featureGates、配置参数和网络策略的信息。以下是两条命令 <em><strong>antctl get networkpolicy</strong></em> 和 <em><strong>antctl get networkpolicy</strong> <network_policy_name></em> 的输出

![图片](img_015.webp)

上面是我们 NSX DFW 规则转换后的网络策略 YAML 输出，此外我们还可以检查上述屏幕截图中突出显示的应用目标组（applied to groups），这也可以在控制器 Pod 内使用 antctl 命令行工具来完成

![图片](img_016.webp)

希望您觉得这篇文章有所帮助。
