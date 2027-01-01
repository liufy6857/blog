---
title: "在单可用区和多可用区 TKGS 集群中启用 Antrea NodePortLocal"
date: 2023-07-03T10:30:51Z
lastmod: 2023-07-03T10:30:51Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "Antrea", "TKGS"]
---

## 概述

NodePortLocal 是 Antrea Agent 的一项功能，通过该功能，外部网络可以使用运行 Pod 的 Node 上的某个端口直接访问后端 Pod。默认情况下，Kubernetes 提供 NodePort 服务将 Pod 流量暴露到外部网络，但使用 NodePort 服务时，Kubernetes 会为后端 Pod 分配一个特定端口，并在集群中的所有 Worker 节点上监听（开放）该端口，无论该节点是否托管该 Pod。由于 Worker 节点会监听未使用的端口，这带来了一定的安全风险。相比之下，NodePortLocal 提供了更好的安全性，并能够更好地与外部负载均衡器集成以利用该功能：外部负载均衡器无需依赖 kube-proxy 实现的 NodePort Service，而是可以直接使用 Antrea 发布的 NPL 端口映射，将 Service 流量直接负载均衡到后端 Pod。

下面是一张 L7 Ingress 的屏幕截图，该 Ingress 使用了基于默认 Cluster/NodePort Kubernetes 服务的后端负载均衡器服务

![图片](img_001.webp)

通过集群命令行，我们可以查看 Pod 实际运行在哪个节点上。在下面的截图中，我们可以看到负载均衡器服务映射到了 TCP 30307 端口上的后端服务，该服务有一个 IP 地址为 192.0.5.2 且监听在 8080 端口的端点 Pod

![图片](img_002.webp)

现在让我们验证 Pod 实际运行在哪个 Worker 节点上

![图片](img_003.webp)

从上面的截图中可以看出，我们的 Pod 运行在 IP 为 192.168.28.9 的 Worker 节点上，但正如在第一张负载均衡器截图中看到的那样，默认的 Kubernetes NodePort 服务在所有 Worker 节点上都暴露了 TCP 30307 端口，而不仅仅是托管该 Pod 的节点，而这正是 NodePortLocal 要解决的问题。

## 实验环境清单

软件版本方面，我使用了以下配置：

- VMware ESXi 8.0U1
- vCenter Server 版本 8.0U1a
- 多区域（Multi-Zone）TKGS 集群
- VMware NSX ALB 22.1.3，用于 L4 和 L7 Tanzu 集群负载均衡。
- TrueNAS 12.0-U7 作为后端存储系统。
- VyOS 1.3 用作实验环境骨干路由器、NTP 和 DHCP 服务器。
- Ubuntu 20.04 LTS 作为 Linux 跳板机。
- Windows Server 2019 R2 Standard 作为 DNS 服务器。
- Windows 10 Pro 作为图形界面跳板机。

虚拟主机和设备规格配置如下：

- 6 台虚拟化 ESXi 主机，每台配备 12 个 vCPU、2 个网卡和 128 GB 内存。
- vCenter Server 设备，配备 2 个 vCPU 和 24 GB 内存。

## 在现有大多区集群上启用 NodePortLocal

注意：尽管我在本博文中使用了多 vSphere 区域的 TKG 集群，但所述步骤同样适用于单 vSphere 区域集群。

在 Antrea 中启用功能是通过 FeatureGates 控制的，它实际上就是可用 Antrea 功能的列表、它们的状态（启用/禁用）以及与该功能相关的特定配置。为了在 vSphere with Tanzu TKG 2.0（这是随 vSphere 8.0U1 一起发布、且将 Antrea 1.6 版本作为客户机 TKC 集群默认 CNI 的 TKGS 版本）中启用 NodePortLocal 功能，我们首先需要了解名为 AntreaConfig CRD 的内容。

### 步骤 1：验证 AntreaConfig CRD 和 NodePortLocal 状态

在当前的实验环境中，我已经部署了如下多 vSphere 区域的 Tanzu 集群，有关 vSphere 多区域集群的部署步骤，您可以参考我之前的博文：[点击这里](https://nsxbaas.blog/2023/05/22/deploying-vsphere-8-availability-zones-for-tanzu-with-nsx-alb-in-no-access-mode/)。

![图片](img_004.webp)

![图片](img_005.webp)

上述客户机 TKC 集群是使用 v1beta1 API 和 ClusterClass YAML 部署的，这使我们能够直接从 Supervisor 集群查看和修改 Antrea Config CRD，从而在现有集群上启用/禁用 Antrea 特性门控（Feature Gates）。要查看集群当前的 antreaConfig CRD，您需要退出 TKC 集群并登录到 Supervisor 集群，如下所示

![图片](img_006.webp)

<strong>注意</strong>：antreaConfig CRD 的命名必须为 <strong><em><clustername></em>-antrea-package</strong>，其中 <<em>clustername></em> 是您为客户机 TKC 集群（Guest TKC Cluster）指定的名称（在我的环境中名为 <strong>zonal-cluster01</strong>）。如果您要自行创建 antreaConfig CRD，务必严格遵循此命名规范，这一点至关重要。

列出可用 antreaConfig CRD 的命令为

```
kubectl get antreaconfigs.cni.tanzu.vmware.com
```

该命令需要在 Supervisor 集群上执行，而不是在客户机 TKC 上执行。如果您随后运行以下命令

```
kubectl describe antreaconfigs.cni.tanzu.vmware.com zonal-cluster01-antrea-package
```

在输出的底部，您将看到可用特性门控（featuregates）的列表以及各自的状态，如您所见，NodePortLocal 默认设置为 false（已禁用）。

![图片](img_007.webp)

### 步骤 2：在 AntreaConfig CRD 中启用 NodePortLocal

对于此步骤，我们需要登录到 Supervisor 集群，而不是客户机 TKC 集群，因为 antreaConfig CRD 是由 Supervisor 集群为每个客户机 TKC 集群创建的。我们可以使用以下命令编辑 antreaConfig CRD，并将 <strong>NodePortLocal</strong> 规范设置为 <strong>true</strong>

```
kubectl edit antreaconfigs.cni.tanzu.vmware.com zonal-cluster01-antrea-package
```

![图片](img_008.webp)

保存并退出上述文件，然后需要重启客户机 TKC 集群内部的 Antrea Agent，因此我们需要登录到目标客户机 TKC 集群 zonal-cluster01

```
k vsphere login --vsphere-username administrator@vsphere.local --server=https://192.168.26.51 --insecure-skip-tls-verify --tanzu-kubernetes-cluster-namespace stretched-homelab --tanzu-kubernetes-cluster-name zonal-cluster01
```

然后使用以下命令滚动重启（rollout restart）Antrea Agent：

```
kubectl rollout restart ds/antrea-agent -n kube-system
```

### 步骤 3：在客户机集群中调整 NSX ALB AKO ConfigMap 并验证 NPL

如果您未使用 AKO，或者尚未在客户机 TKC 中部署 AKO，则此步骤并非必选。在我当前的环境中，我已经部署了一个将 AKO 设置为 NodePort 的客户机集群 (zonal-cluster01)，以用于为该集群提供 L4 和 L7 负载均衡，因此需要修改 AKO ConfigMap 中的 AKO 参数以启用 NodePortLocal。您可以按如下所示编辑 AKO ConfigMap

![图片](img_009.webp)

这会打开您的默认文件编辑器，在 ConfigMap 中请确保按如下所示设置高亮显示的参数

![图片](img_010.webp)

<strong>注意</strong>：您必须显式将 antrea 添加为 cniPlugin，否则 AKO 将无法应用 NodePortLocal 配置。

保存并退出该文件，然后需要删除 AKO Pod ako-0 以使更改生效

```
kubectl delete pod ako-0 -n avi-system
```

AKO Pod 重启后，您应该能够看到所有 4 层或 7 层虚拟服务仅指向实际托管已公开 Pod 的节点。请同时注意节点端口的变化 (61003)，这是从 Antrea ConfigMap 中为 NPL 特性分配的默认端口。

![图片](img_011.webp)

在命令行中，我们还可以验证前端 Pod 正在节点 192.168.28.15 上运行，并且已被 Antrea 自动打上了 nodeportlocal 注解

![图片](img_012.webp)

## 在新部署的多可用区集群上启用 NodePortLocal

### 步骤 1：部署已启用 NPL 的全新多可用区客户机 TKC

对于新集群部署，需要预先在 Supervisor 集群下的 antreaConfig CRD 中启用 NodePortLocal。您可能还记得，antreaConfig CRD 是 Supervisor 集群默认为每个使用默认 Antrea 设置部署的客户机 TKC 集群创建的自定义资源（默认情况下 NPL 处于禁用状态）。由于我们希望在部署集群时将 Antrea 作为 CNI 并启用 NPL，因此需要<strong>登录到 Supervisor 集群</strong>并应用以下 antreaCRD YAML

```yaml
apiVersion: cni.tanzu.vmware.com/v1alpha1kind: AntreaConfigmetadata:name: zonal-cluster02-antrea-packagespec:antrea:config:defaultMTU: ""disableUdpTunnelOffload: falsefeatureGates:AntreaPolicy: trueAntreaProxy: trueAntreaTraceflow: trueEgress: falseEndpointSlice: trueFlowExporter: falseNetworkPolicyStats: falseNodePortLocal: truenoSNAT: falsetlsCipherSuites: TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256,TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_RSA_WITH_AES_256_GCM_SHA384trafficEncapMode: encap
```

请注意，metadata 下的 name 字段必须包含“待部署”集群的确切名称，后跟 -antrea-package。保存并退出上述文件，然后将其应用到 Supervisor 集群，您应该能够在 Supervisor 中看到列出的新建 antreaConfig CRD

![图片](img_013.webp)

现在我们需要部署集群 zonal-cluster02，为此我将使用以下 YAML

```yaml
apiVersion: cluster.x-k8s.io/v1beta1
kind: Cluster
metadata:
  name: zonal-cluster02
  namespace: stretched-homelab
spec:
  clusterNetwork:
    services:
      cidrBlocks: ["198.52.100.0/12"]
    pods:
      cidrBlocks: ["192.1.2.0/16"]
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

这是我新部署的分区集群（zonal cluster）zonal-cluster02

![图片](img_014.webp)

集群部署完成后，可以在 Supervisor 集群中验证 antreaConfig CRD 是否已成功分配给它

![图片](img_015.webp)

### 第 2 步：验证 NPL 设置和功能

在这一步中，我将部署一个测试用微服务应用，并使用 Avi AKO 作为 L4/L7 负载均衡器。如果您也使用 NSX ALB (Avi) 且想要使用 NodePortLocal，请确保 AKO values 部署 YAML 中正确设置了以下突出显示的参数：

![图片](img_016.webp)

我使用以下命令部署了 AKO

```
helm install ako/ako --generate-name --version 1.9.3 -f ako-zonal-cluster02-values.yaml --namespace=avi-system
```

在我的演示应用中，有一个名为 frontend 的 ClusterIP 服务在端口 80 上公开网页，该服务映射到在端口 8080 上公开网页的名为 frontend 的后端 Pod

![图片](img_017.webp)

然后，我部署了以下 Ingress L7，以使用 AKO 公开该 ClusterIP 服务

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: onlineshop-ingress
  labels:
    app: frontend
spec:
  rules:
  - host: onlineshop.zonal.nsxbaas.homelab
    http:
      paths:
      - pathType: Prefix
        path: /
        backend:
          service:
            name: frontend
            port:
              number: 80
```

应用上述 Ingress CRD 后，Avi 上创建了一个虚拟服务（Virtual Service），该服务仅指向托管 frontend Pod 的单个节点 (192.168.28.21)

![图片](img_018.webp)

我们也可以通过 CLI 验证 Pod/节点的分配情况

![图片](img_019.webp)

希望您觉得这篇文章有所帮助。
