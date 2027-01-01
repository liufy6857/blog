---
title: "使用 VMware Antrea 和 NSX 4.1 保障 OpenShift 集群安全——第一部分"
date: 2023-06-12T15:22:12Z
lastmod: 2023-06-12T15:22:12Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "Antrea", "OpenShift"]
---

## 概述

VMware Antrea 和 NSX 将先进的数据中心网络和安全功能扩展到容器化工作负载，并为企业提供单一口径的管理平台（single pane of glass），使安全管理员能够在同一个 NSX UI 中同时为容器和标准工作负载（虚拟机及裸机）配置微分段策略规则。VMware Antrea 与 NSX 的集成不受 Kubernetes 平台的限制，可与大多数现有的 Kubernetes 平台搭配使用，涵盖从原生（vanilla）K8s 到 Tanzu、OpenShift、Rancher 等各种环境。

在之前的博文中，我探讨了利用 VMware Antrea 和 NSX 来保护原生 K8s 工作负载的主题（参见[此处](https://nsxbaas.blog/2023/04/13/implementing-containers-networking-and-security-with-vmware-antrea-and-nsx-4-1-part-i/)和[此处](https://nsxbaas.blog/2023/04/27/securing-traffic-between-antrea-pods-and-vms-with-vmware-nsx-4-1/)），不过有几位客户向我提出请求，希望我也针对 OpenShift 介绍相同的主题。Red Hat OpenShift 是由 Red Hat 提供的 Kubernetes 平台，提供商业版和社区版，由于在容器领域起步较早而得到了广泛应用。虽然由于 VMware 围绕 Tanzu 构建了强大的企业级生态系统，我个人非常青睐 Tanzu，但我还是决定撰写这篇由两部分组成的博文，以介绍 VMware Antrea 和 VMware NSX 如何提升 OpenShift 工作负载的安全性。

在这篇分为两部分的博文中，第一部分我将介绍如何在 vSphere 云环境之上部署使用 VMware Antrea 作为 CNI 的 OKD 集群（OpenShift 社区版）；在第二部分中，我将把该 OKD 集群集成到 VMware NSX，并使用 NSX DFW（分布式防火墙）对运行在 OKD 集群之上的容器进行微分段并加以保护。

## 实验环境资产清单

软件版本方面，我使用了以下环境：

- VMware ESXi 8.0U1
- vCenter Server 版本 8.0U1a
- VMware NSX 4.1.0.2
- VMware Antrea 1.7.0
- 用于满足 OpenShift 集群负载均衡需求的 VMware NSX ALB 22.1.3
- 用于后端存储系统的 TrueNAS 12.0-U7
- 用作实验环境骨干路由器、NTP 和 DHCP 服务器的 VyOS 1.3
- 用作 Linux 跳板机的 Ubuntu 20.04 LTS
- 用作 DNS 服务器的 Windows Server 2019 R2 Standard
- 用作 UI 跳板机的 Windows 10 Pro

虚拟主机和设备规格方面，我使用了以下配置：

- 3 台虚拟化 ESXi 主机，每台配备 12 个 vCPU、2 张网卡和 128 GB 内存。
- 配备 2 个 vCPU 和 24 GB 内存的 vCenter Server 设备。
- NSX Manager 中型规格设备

## 部署工作流程

- 在 vSphere 云上部署带有 Antrea Operator 的 OKD 4.12 集群
- 将 OpenShift 集群连接至 NSX Manager
- 部署测试微服务应用

## 部署带有 Antrea Operator 的 OKD 4.12 集群

### OKD 部署方法简介

OpenShift 是一个 Kubernetes 平台，因此它具有相同的控制节点（称为 master）和工作节点（worker）结构，可以安装在不同的云平台和基础架构中，例如 vSphere、AWS、Azure 和裸机（Bare Metal）。如前所述，我将部署的是 OKD，即 Red Hat OpenShift 的社区支持版本；除了支持服务部分外，它与运行在 RHEL 上的 OpenShift 完全相同。我有点意外地发现，网络上几乎所有在 vSphere 上部署 OKD 的参考资料都采用了裸机部署方法，这基本上意味着你需要在 vSphere 中手动部署 master 和 worker 节点虚拟机，并在每个节点上手动安装 OKD 二进制文件，这是一个非常繁琐的过程。在这篇博文中，我将使用一种更加动态且简单得多的方法将 OKD 集群部署到 vSphere 环境中，即使用 openshift-install 配置文件。

OpenShift 会使用一台临时的引导（bootstrap）机器，该机器会首先启动并拉取 master 和 worker 节点所需的所有二进制文件/软件包，然后相应地创建 master 和 worker 节点；一旦 OKD 集群启动并正常运行，bootstrap 机器就会被自动删除。

### 步骤 1：下载 OpenShift OKD 软件包

为了准备部署，我们需要一台 Linux 机器（在我的家庭实验台中是一台 Fedora CoreOS，但如果您愿意也可以使用其他操作系统），并从 [OKD Github 代码仓库](https://github.com/okd-project/okd/releases) 下载并解压 “<strong>oc</strong>” 命令行工具和 OKD 4.12 二进制文件。我选择 OKD 4.12 是因为这是 VMware Antrea 1.7.0 目前支持的最高 OKD 版本。我将以下 tar 归档文件下载到了我的 Fedora 跳板机上：

![图片](img_001.webp)

第一个软件包（[openshift-client-linux-4.12.0-0.okd-2023-04-16-041331.tar.gz](https://github.com/okd-project/okd/releases/download/4.12.0-0.okd-2023-04-16-041331/openshift-client-linux-4.12.0-0.okd-2023-04-16-041331.tar.gz)）是 Openshift 命令行工具（其中也包含 Kubectl），而第二个软件包（[openshift-install-linux-4.12.0-0.okd-2023-04-16-041331.tar.gz](https://github.com/okd-project/okd/releases/download/4.12.0-0.okd-2023-04-16-041331/openshift-install-linux-4.12.0-0.okd-2023-04-16-041331.tar.gz)）包含 Openshift 安装脚本。

解压这两个 tar 归档文件，将第一个软件包的内容（oc 和 kubectl）添加到您的 PATH 中，并确保 oc 命令可以成功执行。

![图片](img_002.webp)

第二个 tar 包中应包含 openshift-install 脚本和 install 目录，其中包含位于 <strong>install</strong> 目录下的 openshift 部署文件

![图片](img_003.webp)

### 步骤 2：OKD 网络要求

Openshift 有一些严格的网络要求必须满足，以确保顺利部署，这些要求的摘要如下：

- Bootstrap、master 和 worker 节点都需要连接在同一个二层域（VLAN）中并可相互访问，这也适用于稍后为 OKD 集群端点创建的负载均衡器 VIP。
- 在部署 Openshift 集群之前，必须使用 bootstrap、master 和 worker 节点的 A 记录和 PTR 记录更新 DNS。
- 建议配置带租期/静态地址分配的 DHCP。
- 需要一个负载均衡器/HAProxy，为 Kube-API 以及 OKD master 和 worker 节点的配置端点提供 VIP 地址。
- 具备互联网连接或配置

#### OKD 集群部署的 DNS 和 DHCP 准备工作

在部署 OKD 集群之前，我们需要确保 DNS 已更新以下条目（包括 A 记录和 PTR 记录）

| api.ocp01.nsxbaas.homelab | 192.168.31.100 |
| --- | --- |
| api-init.ocp01.nsxbaas.homelab | 192.168.31.100 |
| *.apps.ocp01.nsxbaas.homelab | 192.168.31.101 |
| bootstrap.ocp01.nsxbaas.homelab | 192.168.31.1 |
| master1.ocp01.nsxbaas.homelab | 192.168.31.2 |
| master2.ocp01.nsxbaas.homelab | 192.168.31.3 |
| master3.ocp01.nsxbaas.homelab | 192.168.31.4 |
| worker1.ocp01.nsxbaas.homelab | 192.168.31.5 |
| worker2.ocp01.nsxbaas.homelab | 192.168.31.6 |

前 7 条是标准 A 记录（以及对应的 PTR 记录），指向将分配给 OKD 节点的 DHCP 地址。我在创建 OKD 集群之前添加了这些条目（这是一项硬性要求），并且由于 OKD 中的节点置备顺序始终是从 bootstrap 开始，然后是 master，最后是 worker 节点，因此我为 OKD 节点预留了上述 192.168.31.1 – 192.168.31.10 的地址范围。

最后 3 条是 OKD 所必需的条目，将用于访问托管 kube-api 和节点配置（例如）的 OKD 集群端点。这些条目的格式为 <em><endpoint name exactly as shown in above table>.<okd cluster name>.<domain-name></em>，因此在我的案例中，okd openshift 集群名为 <strong>ocp01</strong>，我的域名是 <strong>nsxbaas.homelab</strong>。

<strong>注意</strong>：由于我在环境中使用了 DHCP 服务器，并且使用的是 Openshift IPI 方法（自动化安装），我无法将虚拟机的 MAC 地址映射到特定的 DHCP 地址（因为我根本不知道它们），并且由于 openshift 使用的 bootstrap 机器在安装后将被删除，因此会发生一些重新编址，master 节点之间可能会出现地址重新洗牌的情况。这并不是问题，因为我们稍后会在 Avi 中将所有 master 节点都包含在我们的服务器池中。这也解释了为什么在 Avi 虚拟服务的屏幕截图中仍然存在 bootstrap 机器的 IP（192.168.31.1）。

#### OKD 集群部署的负载均衡器准备工作

与任何 Kubernetes 平台一样，Openshift 需要一个第 4 层负载均衡器用于集群访问。该负载均衡器的作用是提供一个虚拟 IP 地址（VIP），由 OKD 集群的 master 和 worker 节点提供后端支撑（具体取决于访问类型）。OKD 集群需要通过映射到上述最后 3 个 FQDN 的 VIP 进行访问，这在引导（bootstrap）阶段也至关重要，因为 bootstrap 机器将通过访问上面列出的 URL 来配置集群相关任务。

你可以使用任何 HAProxy 或负载均衡器来完成此任务。在我的环境中，我使用 NSX ALB (Avi) 来配置上面列出的 URL 所需的虚拟服务（virtual service）和 VIP。在开始部署 OKD 集群之前，我们需要创建以下虚拟服务、相应的池成员和 VIP。我不会详细介绍下面各项的创建步骤，否则这篇博文会变得冗长难读。你可以参考 VMware NSX ALB 和/或 Avi Networks 文档以了解如何创建虚拟服务、服务器池以及分配 VIP。

以下是 Openshift 所需的 NSX ALB 配置截图

<strong>常规负载均衡器配置</strong>

我将 vCenter Server 作为云添加到 NSX ALB (Avi) 中，并配置了 IPAM 和 DNS 配置文件（profile）。IPAM 用于以动态方式分配和管理 VIP 以及 Service Engine IP 地址；DNS 用于将我的 *.apps.ocp01.nsxbaas.homelab 通配符条目绑定到 Ingress VIP，Openshift 会在部署集群的过程中部署该 VIP。

![图片](img_004.webp)

![图片](img_005.webp)

![图片](img_006.webp)

<strong>api.okd01.nsxbaas.homelab</strong>

这是集群 API 的 URL，通过 TCP 端口 6443 访问。需要在负载均衡器虚拟服务的前端和后端端口，以及服务器池的后端端口上配置此端口。此处的服务器池由 bootstrap 机器和 master 节点组成，一旦 OKD 集群置备完成，请确保从服务器池中移除 bootstrap 机器（在我的环境中为 192.168.31.4）

![图片](img_007.webp)

以下是我分配给上述虚拟服务的 VIP，VIP 地址为 192.168.31.100。该地址将作为 VIP IP 添加到 OKD 集群部署清单 YAML 中，并由 Avi 从分配的 VIP 池中分配，如下所示：

![图片](img_008.webp)

服务器池配置也如下所示，请确保配置了<strong>健康探测（health probe）</strong>，以确保 VIP 地址不会将流量发送到离线服务器。对于健康探测，我使用了 <strong>System-TCP</strong>

![图片](img_009.webp)

以下是我环境中使用的虚拟服务配置截图

![图片](img_010.webp)

<strong>api-init.okd01.nsxbaas.homelab</strong>

与上一个 URL 相同，但该服务使用端口 <strong>22623</strong>（前端和后端），用于机器配置（machine configuration）

![图片](img_011.webp)

![图片](img_012.webp)

我们必须使用与上述虚拟服务相同的 VIP 地址（即 192.168.31.100），而虚拟服务将使用 TCP 端口 22623。我们还需要配置一个包含 master 节点的新服务器池，但这次监听端口为 22623。

<strong>*.apps.okd01.nsxbaas.homelab</strong>

这是一个通配符 DNS 记录，指向将流量转发至运行 Ingress 路由 Pod 的机器的负载均衡器，默认情况下这些机器是 worker 节点。该记录必须能够被集群外部的客户端以及集群内的所有节点解析。我们需要创建两个虚拟服务，分别指向端口 80 (HTTP) 和端口 443 (HTTPS) 上的两个服务器池。对于此 Ingress，我使用了 VIP 102.168.31.101

![图片](img_013.webp)

![图片](img_014.webp)

重复上述操作，但针对使用 HTTPS（端口 443）的 Ingress

![图片](img_015.webp)

![图片](img_016.webp)

### 步骤 3：OKD 平台部署

以下是我为将 OKD 集群部署到 vSphere 环境而修改的安装 YAML 文件

```yaml
additionalTrustBundlePolicy: Proxyonly
apiVersion: v1
baseDomain: nsxbaas.homelab
compute:
- architecture: amd64
  hyperthreading: Enabled
  name: worker
  platform:
    vsphere:
      cpus: 4
      coresPerSocket: 2
      memoryMB: 8192
      osDisk:
        diskSizeGB: 120
  replicas: 2
controlPlane:
  architecture: amd64
  hyperthreading: Enabled
  name: master
  platform:
    vsphere:
      cpus: 4
      coresPerSocket: 2
      memoryMB: 16384
      osDisk:
        diskSizeGB: 120
  replicas: 3
metadata:
  creationTimestamp: null
  name: ocp01
networking:
  clusterNetwork:
  - cidr: 10.128.0.0/14
    hostPrefix: 23
  machineNetwork:
  - cidr: 192.168.31.0/24
  networkType: antrea
  serviceNetwork:
  - 172.30.0.0/16
platform:
  vsphere:
    apiVIPs:
    - 192.168.31.100
    cluster: Twix
    datacenter: Homelab
    resourcePool: /Homelab/host/Twix/Resources/OKD
    folder: /Homelab/vm/OKD
    defaultDatastore: DS01
    diskType: thin
    ingressVIPs:
    - 192.168.31.101
    network: OKD
    password: VMware1!
    username: administrator@vsphere.local
    vCenter: vc-l-02a.nsxbaas.homelab
publish: External
pullSecret: #omitted
sshKey: |
  ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIG+QQFdso4r2OqnnQ25iWmZ7a3HwOLT8e6M3pvhseSck core@bootstrap.nsxbaas.homelab
```

![图片](img_017.webp)

<strong>Cluster Network</strong>：这是 Antrea 用于向 Pod 分配 IP 的 CIDR。

<strong>Machine Network</strong>：这是 bootstrap、master 和 worker 节点所连接的子网。

<strong>Network Type</strong>：这是要使用的 CNI，请务必将其更改为 <strong>antrea</strong>

<strong>Service Network</strong>：这是在 OKD 集群中为服务（Service）分配 IP 的 CIDR 地址块。

<strong>apiVIPs</strong>：这是我们之前创建的 VIP，并已分配给 <strong>api.ocp01.nsxbaas.homelab</strong> 和 <strong>api-init.ocp01.nsxbaas.homelab</strong>

<strong>IngressVIPs</strong>：这是我们之前创建的 VIP，并已分配给通配符 DNS 条目 <strong>*.apps.ocp01.nsxbaas.homelab</strong>

同时，请确保将您的 <strong>vCenter SSL 证书</strong> 添加到将要运行 openshift-install 的 Linux 跳板机（Jumpbox）上；您还可以生成 SSH 公私钥对，并将您计算机的公钥添加到部署文件中（如上所示），以便在集群部署完成后可以通过 SSH 登录到 OpenShift 节点（用户名为 <strong>core</strong>）。

文件准备就绪后，进入解压 openshift-install 脚本的目录，并运行以下命令：

```
./openshift-install create manifests
```

请确保 openshift-install.yaml 与您运行上述命令的位置在同一目录下。如果执行成功，您应该会看到 openshift-install 脚本已生成用于集群部署的 manifests YAML 文件

![图片](img_018.webp)

### 步骤 4：下载并配置 VMware Antrea OpenShift Operator

访问 [https://downloads.vmware.com](https://downloads.vmware.com/)，搜索“VMware Container Networking with Antrea”并选择“VMware Antrea 1.x Product Binaries”。下载以下内容：

-
  - VMware Container Networking with Antrea, K8s Operator Manifests

下载完成后，解压 tar 归档文件，您应该会看到如下所示的 Antrea OpenShift 部署清单（manifests）：

![图片](img_019.webp)

- 在 <strong>operator.yaml</strong> 中，将 antrea-operator 镜像更新为 <strong>Antrea <em>operator</em> 容器镜像</strong> 的 URI。

![图片](img_020.webp)

- 在 <strong>operator.antrea.vmware.com_v1_antreainstall_cr.yaml</strong> 中，将 antreaImage 更改为 <strong>Antrea 容器镜像</strong> 的 URI。

![图片](img_021.webp)

修改上述内容后，保存并退出这两个文件，然后将 <strong>所有 Antrea 清单文件复制</strong> 到之前由 openshift-install 脚本创建的 manifests 目录中。

### 步骤 5：完成 OpenShift 集群部署

将所有 Antrea 清单复制到用于 OKD 安装的主 manifest 目录下后，运行以下命令开始 OKD 集群部署

```
./openshift-install create cluster --log-level info
```

![图片](img_022.webp)

该过程大约需要 45 分钟到 1 小时，完成后，bootstrap 引导节点将被删除，您应该能够在 vCenter 中看到已创建并正在运行的 OKD master 和 worker 节点

![图片](img_023.webp)

在命令行中，您可以使用 oc cli 工具来验证节点状态。OC cli 工具使用与 kubectl 相同的参数和命令语法，您也可以使用 kubectl 与 OKD 集群进行交互

![图片](img_024.webp)

我们还可以验证 Antrea Pod 的部署情况

![图片](img_025.webp)

OKD 还提供了一个 UI 界面，可以使用集群成功创建后返回的 URL 和登录凭据（参见上面的 2 张屏幕截图）进行访问，在 Web 浏览器中您也应该能够登录到新部署的 OKD 集群

![图片](img_026.webp)

## 将 OpenShift 集群连接到 NSX Manager

VMware Antrea 需要在 NSX 侧拥有一个具备 Enterprise Admin（企业管理员）权限的主体身份（Principal Identity）账户，以便与 NSX Manager 建立连接。主体身份账户是 NSX 中基于证书的账户，因此我们需要在托管 Antrea Interworking Pod 的 Kubernetes 节点上生成 SSL 证书和密钥，并使用它们在 NSX Manager 侧创建企业管理员账户。

要在 Kubernetes 控制器上生成 SSL 证书，请使用以下命令集：

```
openssl genrsa -out antrea-cluster-private.key 2048
openssl req -new -key antrea-cluster-private.key -out antrea-cluster.csr -subj "/C=US/ST=CA/L=Palo Alto/O=VMware/OU=Antrea Cluster/CN=antrea-cluster"
openssl x509 -req -days 3650 -sha256 -in antrea-cluster.csr -signkey antrea-cluster-private.key -out antrea-cluster.crt
```

我们还需要从生成的私钥和证书中生成 base64 输出文件，因为在连接到 NSX Manager 时需要将它们添加到 bootstrap-config.yaml 中。你可以使用以下命令从这两个文件中生成 base64 输出：

```
cat antrea-cluster-private.key |base64 -w0 > antrea-cluster-key.base64
cat antrea-cluster.crt |base64 -w0 > antrea-cluster-crt.base64
```

导航至 NSX UI 以创建具有企业管理员角色的主体身份账户，Interworking Pod 将使用该账户将我们的 OpenShift 集群连接到 NSX Manager。

1. 在 NSX Manager UI 中，单击 <strong>System</strong>（系统）选项卡。
2. 在 <strong>Settings</strong>（设置）下，导航至 <strong>User Management</strong>（用户管理）> <strong>User Role Assignment</strong>（用户角色分配）。
3. 单击 <strong>Add</strong> <strong>Principal Identity</strong>（添加主体身份）。
4. 输入该主体身份用户的名称。

![图片](img_027.webp)

![图片](img_028.webp)

![图片](img_029.webp)

返回到你的跳板机（jumpbox），切换到之前解压 Antrea OpenShift 清单文件的目录，在该目录下我们需要编辑 2 个文件：

- operator.antrea.vmware.com_v1_antreainstall_cr.yaml
- nsx-cert.yaml

使用文本编辑器打开 <strong>operator.antrea.vmware.com_v1_antreainstall_cr.yaml</strong>，在 BootstrapConfig 部分下修改如下所示的高亮参数，保存并退出该文件。

![图片](img_030.webp)

打开 nsx-cert.yaml，在 tls.crt 和 tls.key 部分下，粘贴我们在本节中生成的 base64 编码证书和密钥的内容，保存并退出该文件。

![图片](img_031.webp)

然后，你需要将这两个文件应用到你的 OpenShift 集群：

```
oc apply -f operator.antrea.vmware.com_v1_antreainstall_cr.yaml -f nsx-cert.yaml
```

![图片](img_032.webp)

运行注册作业并下载 Antrea Interworking Pod 以连接到 NSX 可能需要长达 15 分钟的时间，但完成后，你应该能够在 NSX UI 中看到你的 OpenShift 集群。

![图片](img_033.webp)

## 部署测试微服务应用

为了测试 Ingress 并最终应用 NSX DFW（分布式防火墙）规则，我使用以下清单将一个测试微服务应用部署到名为 microservices 的命名空间中。

<strong>注意</strong>：我修改了此 YAML 以包含适用于 OpenShift 的 Pod 安全准入（Pod security admission）。如果你要部署到其他 Kubernetes 平台，可能需要修改 Deployments 和 containers 部分下与安全相关的参数

```yaml
# Copyright 2018 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# ----------------------------------------------------------
# WARNING: This file is autogenerated. Do not manually edit.
# ----------------------------------------------------------

# [START gke_release_kubernetes_manifests_microservices_demo]
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: emailservice
spec:
  selector:
    matchLabels:
      app: emailservice
  template:
    metadata:
      labels:
        app: emailservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/emailservice:v0.5.2
        ports:
        - containerPort: 8080
        env:
        - name: PORT
          value: "8080"
        - name: DISABLE_PROFILER
          value: "1"
        readinessProbe:
          periodSeconds: 5
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:8080"]
        livenessProbe:
          periodSeconds: 5
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:8080"]
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
          limits:
            cpu: 200m
            memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: emailservice
spec:
  type: ClusterIP
  selector:
    app: emailservice
  ports:
  - name: grpc
    port: 5000
    targetPort: 8080
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: checkoutservice
spec:
  selector:
    matchLabels:
      app: checkoutservice
  template:
    metadata:
      labels:
        app: checkoutservice
    spec:
      serviceAccountName: default
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: server
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop:
                - ALL
            privileged: false
            readOnlyRootFilesystem: true
          image: gcr.io/google-samples/microservices-demo/checkoutservice:v0.5.2
          ports:
          - containerPort: 5050
          readinessProbe:
            exec:
              command: ["/bin/grpc_health_probe", "-addr=:5050"]
          livenessProbe:
            exec:
              command: ["/bin/grpc_health_probe", "-addr=:5050"]
          env:
          - name: PORT
            value: "5050"
          - name: PRODUCT_CATALOG_SERVICE_ADDR
            value: "productcatalogservice:3550"
          - name: SHIPPING_SERVICE_ADDR
            value: "shippingservice:50051"
          - name: PAYMENT_SERVICE_ADDR
            value: "paymentservice:50051"
          - name: EMAIL_SERVICE_ADDR
            value: "emailservice:5000"
          - name: CURRENCY_SERVICE_ADDR
            value: "currencyservice:7000"
          - name: CART_SERVICE_ADDR
            value: "cartservice:7070"
          resources:
            requests:
              cpu: 100m
              memory: 64Mi
            limits:
              cpu: 200m
              memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: checkoutservice
spec:
  type: ClusterIP
  selector:
    app: checkoutservice
  ports:
  - name: grpc
    port: 5050
    targetPort: 5050
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: recommendationservice
spec:
  selector:
    matchLabels:
      app: recommendationservice
  template:
    metadata:
      labels:
        app: recommendationservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/recommendationservice:v0.5.2
        ports:
        - containerPort: 8080
        readinessProbe:
          periodSeconds: 5
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:8080"]
        livenessProbe:
          periodSeconds: 5
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:8080"]
        env:
        - name: PORT
          value: "8080"
        - name: PRODUCT_CATALOG_SERVICE_ADDR
          value: "productcatalogservice:3550"
        - name: DISABLE_PROFILER
          value: "1"
        resources:
          requests:
            cpu: 100m
            memory: 220Mi
          limits:
            cpu: 200m
            memory: 450Mi
---
apiVersion: v1
kind: Service
metadata:
  name: recommendationservice
spec:
  type: ClusterIP
  selector:
    app: recommendationservice
  ports:
  - name: grpc
    port: 8080
    targetPort: 8080
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: frontend
spec:
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
      annotations:
        sidecar.istio.io/rewriteAppHTTPProbers: "true"
    spec:
      serviceAccountName: default
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: server
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop:
                - ALL
            privileged: false
            readOnlyRootFilesystem: true
          image: gcr.io/google-samples/microservices-demo/frontend:v0.5.2
          ports:
          - containerPort: 8080
          readinessProbe:
            initialDelaySeconds: 10
            httpGet:
              path: "/_healthz"
              port: 8080
              httpHeaders:
              - name: "Cookie"
                value: "shop_session-id=x-readiness-probe"
          livenessProbe:
            initialDelaySeconds: 10
            httpGet:
              path: "/_healthz"
              port: 8080
              httpHeaders:
              - name: "Cookie"
                value: "shop_session-id=x-liveness-probe"
          env:
          - name: PORT
            value: "8080"
          - name: PRODUCT_CATALOG_SERVICE_ADDR
            value: "productcatalogservice:3550"
          - name: CURRENCY_SERVICE_ADDR
            value: "currencyservice:7000"
          - name: CART_SERVICE_ADDR
            value: "cartservice:7070"
          - name: RECOMMENDATION_SERVICE_ADDR
            value: "recommendationservice:8080"
          - name: SHIPPING_SERVICE_ADDR
            value: "shippingservice:50051"
          - name: CHECKOUT_SERVICE_ADDR
            value: "checkoutservice:5050"
          - name: AD_SERVICE_ADDR
            value: "adservice:9555"
          # # ENV_PLATFORM: One of: local, gcp, aws, azure, onprem, alibaba
          # # When not set, defaults to "local" unless running in GKE, otherwies auto-sets to gcp
          # - name: ENV_PLATFORM
          #   value: "aws"
          - name: ENABLE_PROFILER
            value: "0"
          # - name: CYMBAL_BRANDING
          #   value: "true"
          resources:
            requests:
              cpu: 100m
              memory: 64Mi
            limits:
              cpu: 200m
              memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: frontend
spec:
  type: ClusterIP
  selector:
    app: frontend
  ports:
  - name: http
    port: 80
    targetPort: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: frontend-external
spec:
  type: NodePort
  selector:
    app: frontend
  ports:
  - name: http
    port: 80
    targetPort: 8080
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: paymentservice
spec:
  selector:
    matchLabels:
      app: paymentservice
  template:
    metadata:
      labels:
        app: paymentservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/paymentservice:v0.5.2
        ports:
        - containerPort: 50051
        env:
        - name: PORT
          value: "50051"
        - name: DISABLE_PROFILER
          value: "1"
        readinessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:50051"]
        livenessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:50051"]
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
          limits:
            cpu: 200m
            memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: paymentservice
spec:
  type: ClusterIP
  selector:
    app: paymentservice
  ports:
  - name: grpc
    port: 50051
    targetPort: 50051
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: productcatalogservice
spec:
  selector:
    matchLabels:
      app: productcatalogservice
  template:
    metadata:
      labels:
        app: productcatalogservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/productcatalogservice:v0.5.2
        ports:
        - containerPort: 3550
        env:
        - name: PORT
          value: "3550"
        - name: DISABLE_PROFILER
          value: "1"
        readinessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:3550"]
        livenessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:3550"]
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
          limits:
            cpu: 200m
            memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: productcatalogservice
spec:
  type: ClusterIP
  selector:
    app: productcatalogservice
  ports:
  - name: grpc
    port: 3550
    targetPort: 3550
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cartservice
spec:
  selector:
    matchLabels:
      app: cartservice
  template:
    metadata:
      labels:
        app: cartservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/cartservice:v0.5.2
        ports:
        - containerPort: 7070
        env:
        - name: REDIS_ADDR
          value: "redis-cart:6379"
        resources:
          requests:
            cpu: 200m
            memory: 64Mi
          limits:
            cpu: 300m
            memory: 128Mi
        readinessProbe:
          initialDelaySeconds: 15
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:7070", "-rpc-timeout=5s"]
        livenessProbe:
          initialDelaySeconds: 15
          periodSeconds: 10
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:7070", "-rpc-timeout=5s"]
---
apiVersion: v1
kind: Service
metadata:
  name: cartservice
spec:
  type: ClusterIP
  selector:
    app: cartservice
  ports:
  - name: grpc
    port: 7070
    targetPort: 7070
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: loadgenerator
spec:
  selector:
    matchLabels:
      app: loadgenerator
  replicas: 1
  template:
    metadata:
      labels:
        app: loadgenerator
      annotations:
        sidecar.istio.io/rewriteAppHTTPProbers: "true"
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      restartPolicy: Always
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      initContainers:
      - command:
        - /bin/sh
        - -exc
        - |
          echo "Init container pinging frontend: ${FRONTEND_ADDR}..."
          STATUSCODE=$(wget --server-response http://${FRONTEND_ADDR} 2>&1 | awk '/^  HTTP/{print $2}')
          if test $STATUSCODE -ne 200; then
              echo "Error: Could not reach frontend - Status code: ${STATUSCODE}"
              exit 1
          fi
        name: frontend-check
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: quay.io/quay/busybox
        env:
        - name: FRONTEND_ADDR
          value: "frontend:80"
      containers:
      - name: main
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/loadgenerator:v0.5.2
        env:
        - name: FRONTEND_ADDR
          value: "frontend:80"
        - name: USERS
          value: "10"
        resources:
          requests:
            cpu: 300m
            memory: 256Mi
          limits:
            cpu: 500m
            memory: 512Mi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: currencyservice
spec:
  selector:
    matchLabels:
      app: currencyservice
  template:
    metadata:
      labels:
        app: currencyservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/currencyservice:v0.5.2
        ports:
        - name: grpc
          containerPort: 7000
        env:
        - name: PORT
          value: "7000"
        - name: DISABLE_PROFILER
          value: "1"
        readinessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:7000"]
        livenessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:7000"]
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
          limits:
            cpu: 200m
            memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: currencyservice
spec:
  type: ClusterIP
  selector:
    app: currencyservice
  ports:
  - name: grpc
    port: 7000
    targetPort: 7000
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shippingservice
spec:
  selector:
    matchLabels:
      app: shippingservice
  template:
    metadata:
      labels:
        app: shippingservice
    spec:
      serviceAccountName: default
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/shippingservice:v0.5.2
        ports:
        - containerPort: 50051
        env:
        - name: PORT
          value: "50051"
        - name: DISABLE_PROFILER
          value: "1"
        readinessProbe:
          periodSeconds: 5
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:50051"]
        livenessProbe:
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:50051"]
        resources:
          requests:
            cpu: 100m
            memory: 64Mi
          limits:
            cpu: 200m
            memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: shippingservice
spec:
  type: ClusterIP
  selector:
    app: shippingservice
  ports:
  - name: grpc
    port: 50051
    targetPort: 50051
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: redis-cart
spec:
  selector:
    matchLabels:
      app: redis-cart
  template:
    metadata:
      labels:
        app: redis-cart
    spec:
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: redis
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: redis:latest
        ports:
        - containerPort: 6379
        readinessProbe:
          periodSeconds: 5
          tcpSocket:
            port: 6379
        livenessProbe:
          periodSeconds: 5
          tcpSocket:
            port: 6379
        volumeMounts:
        - mountPath: /data
          name: redis-data
        resources:
          limits:
            memory: 256Mi
            cpu: 125m
          requests:
            cpu: 70m
            memory: 200Mi
      volumes:
      - name: redis-data
        emptyDir: {}
---
apiVersion: v1
kind: Service
metadata:
  name: redis-cart
spec:
  type: ClusterIP
  selector:
    app: redis-cart
  ports:
  - name: tcp-redis
    port: 6379
    targetPort: 6379
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: adservice
spec:
  selector:
    matchLabels:
      app: adservice
  template:
    metadata:
      labels:
        app: adservice
    spec:
      serviceAccountName: default
      terminationGracePeriodSeconds: 5
      securityContext:
        fsGroup: 1000
        runAsGroup: 1000
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: server
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
              - ALL
          privileged: false
          readOnlyRootFilesystem: true
        image: gcr.io/google-samples/microservices-demo/adservice:v0.5.2
        ports:
        - containerPort: 9555
        env:
        - name: PORT
          value: "9555"
        resources:
          requests:
            cpu: 200m
            memory: 180Mi
          limits:
            cpu: 300m
            memory: 300Mi
        readinessProbe:
          initialDelaySeconds: 20
          periodSeconds: 15
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:9555"]
        livenessProbe:
          initialDelaySeconds: 20
          periodSeconds: 15
          exec:
            command: ["/bin/grpc_health_probe", "-addr=:9555"]
---
apiVersion: v1
kind: Service
metadata:
  name: adservice
spec:
  type: ClusterIP
  selector:
    app: adservice
  ports:
  - name: grpc
    port: 9555
    targetPort: 9555
# [END gke_release_kubernetes_manifests_microservices_demo]
```

创建一个名为 microservices 的命名空间并将上述文件应用到其中，你应该会看到你的应用程序已部署完成

![图片](img_034.webp)

<strong>注意</strong>：如果你没有看到已部署的 Pod（即上述命令返回空命名空间），请对 microservices 命名空间应用以下准入控制命令

```
oc adm policy add-scc-to-user privileged -z default -n microservices
```

确认你可以从 NSX UI 中看到 microservices 命名空间和已部署的 Pod

![图片](img_035.webp)

本博客文章系列的第一部分到此结束。在第二部分中，我将在 OpenShift 集群上部署生产环境和开发环境应用程序，并使用 NSX DFW 来控制这两个命名空间对上述微服务应用程序的访问，敬请期待。

希望本篇博客文章对你有所帮助。
