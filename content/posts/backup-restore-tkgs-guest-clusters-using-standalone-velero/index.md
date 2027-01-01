---
title: "使用独立 Velero 备份和恢复 TKGS 置备群集 (Guest Clusters)"
date: 2023-08-17T17:45:56Z
lastmod: 2023-08-17T17:45:56Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "Velero", "备份"]
---

## 概述

备份和恢复是任何组织灾难恢复策略的核心基石。随着容器化工作负载不再只是运行在开发环境中的短期工作负载，而是几乎成为运行生产应用程序的标准，如今为 Kubernetes 设计并实施稳健的备份和恢复解决方案变得至关重要。

面临的挑战在于，传统的备份和恢复工具旨在处理物理机/传统虚拟机，根本没有机制来应对 Kubernetes、容器、持久卷（Persistent Volumes）以及现代容器化工作负载的其他构建块。在这篇博文中，我将探讨组织如何实施和使用 Velero 作为其 Tanzu Kubernetes 工作负载的备份/恢复解决方案，并将尝试总结使用 Velero 时的不同可用选项（以及它们之间的差异）。

## 什么是 Velero？

Velero（以前称为 Heptio Ark）是一个开源项目，为组织提供备份和恢复 Kubernetes 集群资源以及持久卷的工具。Velero 可以与为您的组织提供 Kubernetes 平台的云提供商集成，也可以作为本地部署的一部分实施。Velero 的部分用例包括：

- 备份集群并在发生故障时进行恢复。
- 将集群资源迁移到其他集群。
- 将生产集群复制到开发和测试集群。

Velero 由一个在 Kubernetes 集群中以 Deployment 形式运行的服务器端组件，以及一个用于与 Velero 服务器 API 交互的命令行工具组成。

## Velero 与 VMware Tanzu

Velero 可用于备份 VMware Tanzu Kubernetes Grid Services 客户机集群 (TKGS) 以及 Tanzu Kubernetes Grid 工作负载集群 (TKGm)，但这两种情况下备份和恢复的工作机制及所提供的功能存在重大差异。如果您决定使用 Velero 备份 Tanzu 集群，以下列出了一些主要差异和核心要点。

### Tanzu Kubernetes Grid Services (vSphere with Tanzu) 中的 Velero

实施 Tanzu Kubernetes Grid Services 工作负载（即 vSphere with Tanzu/工作负载管理）的客户可以使用以下方法之一，通过 Velero 备份其 Tanzu 工作负载：

#### <strong>使用 Velero Plugin for vSphere 在 Supervisor 上备份和恢复 TKG 集群工作负载</strong>

此方法要求客户在 NSX 网络之上启用了工作负载管理（Supervisor 集群），因为在此模式下，Velero Pod 将部署为 vSphere Pod，而这仅在基于 NSX 网络启用了 vSphere with Tanzu 时才支持，在 VDS 网络上<strong>不支持</strong>。

使用 vSphere Velero 插件的优势在于客户可以执行以下备份和恢复操作：

- 客户可以利用 vSphere 快照为其工作负载集群中存在的持久卷创建快照。对于每个卷快照，都会在创建快照的持久卷声明 (PVC) 所在的相同命名空间中创建一个 Snapshot 自定义资源 (CR)。

该场景下的注意事项包括：

1. 您的 Supervisor 集群和 vSphere 命名空间必须运行在 NSX 网络上，而并非所有 Tanzu 部署都使用该网络。
2. 您的恢复操作也必须在运行于 NSX 网络的 Tanzu 集群上完成，即必须安装了该 Velero 插件。

如果在您的 Tanzu 部署中无法满足上述条件，您需要考虑以下选项。

#### <strong>使用独立 Velero 在 Supervisor 上备份和恢复 TKG 集群工作负载</strong>

如果客户没有将 NSX 用作其 Tanzu 集群的网络提供商，仍可使用 [<strong>restic</strong>](https://restic.net/#:~:text=Restic%20is%20a%20modern%20backup,a%20server%20or%20complex%20setup) 开源备份模块，借助 Velero 来执行 Tanzu 工作负载的备份和恢复。当您部署 Velero 并指示其使用 restic 作为备份模块时，Velero 将对您要备份的集群/命名空间中现有的持久卷（Persistent Volumes）执行文件系统级备份（File System Backup）。

世间万物皆有利弊，文件系统备份（File System Backup）同样如此。我们先来看一下使用独立 Velero 和 Restic 文件系统备份来备份 Tanzu Grid 集群的优势：

- 备份和恢复的可移植性：这意味着您可以将备份恢复到任何运行 Velero 的 Kubernetes 平台上。
- 文件系统备份能够备份和恢复任何类型的 Kubernetes 卷，这意味着如果您的卷没有原生快照机制，FSB 就是理想的解决方案。
- 它不与特定的存储平台绑定，因此备份可以保存在与支持 Kubernetes 卷的存储类型不同的其他存储中。

至于劣势，您可能需要考虑以下几点：

- 独立 Velero 无法备份 Supervisor 虚拟机。
- Restic FSB 从活动文件系统中备份数据，没有静默（quiescing）机制，因此备份的数据一致性低于快照方式。
- FSB 需要从挂载的 hostpath 目录获得 root 访问权限，因此 Pod 需要以 root 用户身份运行，而在某些环境中这可能是被禁止的。

#### <strong>使用独立 Velero 备份和恢复 TKGm 集群工作负载</strong>

对于 Tanzu Kubernetes Grid 集群（管理集群和工作负载集群），唯一的可行方案是利用独立 Velero 和 Restic 来执行备份和恢复操作，不过在此场景下，Tanzu 管理集群可以使用 Velero 模块进行备份。

## 实验环境清单

软件版本方面，我使用了以下配置：

-
  - VMware ESXi 8.0U1
  - vCenter Server 版本 8.0U1
  - Velero 1.9.7
  - TrueNAS 12.0-U7，用于向 ESXi 主机置备 NFS 数据存储。
  - VyOS 1.3，用作实验室骨干路由器和 DHCP 服务器。
  - Windows Server 2019，作为 DNS 服务器。
  - Windows 10 专业版，作为用于访问界面的管理主机。

虚拟主机和设备规格方面，我使用了以下配置：

-
  - 6 台 ESXi 主机，每台配备 12 个 vCPU、2 块网卡和 128 GB 内存。
  - vCenter Server 设备，配备 2 个 vCPU 和 24 GB 内存。

## 部署工作流

- 部署一个对象存储作为 Velero 的备份位置。
- 安装 Velero CLI 并在 TKGS 客户集群（guest cluster）中部署 Velero 资源。
- 执行并验证针对某个命名空间的备份操作。
- 模拟灾难恢复（DR）场景并验证恢复的数据。

## 部署用于 Velero 备份的对象存储

Velero 需要类似 S3 的对象存储来保存备份，这并不意味着您必须使用 AWS S3，任何对象存储都可以。在我的环境中，我使用了 [MinIO](https://min.io/docs/minio/container/index.html)，它提供了类似 S3 且与之兼容的 API。您可以使用二进制文件将 MinIO 直接部署到服务器/本地机器上，也可以将其作为容器镜像部署在 Docker 或 Podman 中，关于如何安装 MinIO 的详细信息请参见[此处](https://min.io/docs/minio/container/operations/installation.html)。

在我的实验环境中，我使用以下 Docker Compose YAML 将 MinIO 部署为 Docker 镜像（在运行以下文件之前，您需要先安装 docker 和 docker-compose）：

```yaml
version: '3'

services:
  minio:
    image: minio/minio
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_storage:/home/nsxbaas/minio/data #this is a pre-created directory which is used by MinIO to store backups
    environment:
      MINIO_ROOT_USER: nsxbaas
      MINIO_ROOT_PASSWORD: password_of_your_choice
    command: server --console-address ":9001" /data

volumes:
  minio_storage: {}
```

将上述配置作为 Docker 镜像部署完成后，我便可以使用上述凭据访问 MinIO 的 Web 界面

![图片](img_001.webp)

之后，您需要创建一个读写存储桶（R/W bucket，在我的配置中，我创建了一个名为 tanzu 的存储桶）

![图片](img_002.webp)

您还需要生成访问密钥，Velero 将使用这些密钥向 MinIO 进行身份验证，以执行备份和恢复操作。您可以在左侧窗格的 <strong>User</strong> 下，通过 <strong>Access Keys</strong> 选项创建访问 ID/密钥对。

至此，MinIO 已准备就绪，可用作我们的对象存储。

## 安装 Velero CLI 并在 TKGS 客户机集群中部署 Velero

### 步骤 1：下载 Velero CLI

从 [VMware Customer Connect 门户](https://customerconnect.vmware.com/downloads/details?downloadGroup=TKG-220&productId=1400&rPId=105436)上的 Tanzu Kubernetes Grid 产品下载页面下载 Velero。然后，您需要将 gzip 归档文件上传到 Linux 机器（在我的配置中使用了一台 Linux 跳板机），并按照 [VMware 文档](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-with-tanzu-tkg/GUID-6CC3E1B5-CDAB-453C-98FE-CB579BC6AAF0.html)中的说明解压并将 Velero CLI 复制到本地 PATH 中。

如果 Velero CLI 安装正确，您应该会看到类似如下的输出

![图片](img_003.webp)

### 步骤 2：在您的客户机集群中部署 Velero

对于此步骤，您需要创建一个名为 <strong>credentials-minio</strong> 的文件（名称必须完全一致），并在其中粘贴我们之前在 MinIO 界面中生成的 S3 Access ID/Key

```
[default]
aws_access_key_id =  1K7OupGVfoaWYfmHs23i
aws_secret_access_key =  by4mECTMyMRei1yukHjPUfXcuChINYNp80tlHVn3
```

![图片](img_004.webp)

此时，我们已准备好开始在 TKGS 客户机集群中部署 Velero。<strong>请注意</strong>，我下面使用的命令语法适用于 Velero 1.9.7 及更早版本；从 Velero 1.10.x 开始，语法发生了变化，尤其是命令中与 restic 相关的部分。最新的命令语法请参考 Velero 开源文档。

要开始部署 Velero，请登录到您的 TKG 客户机集群，并在修改 URL 地址以匹配您的环境后运行以下命令：

```
velero install \
--provider aws \
--plugins velero/velero-plugin-for-aws:v1.0.0 \
--bucket tanzu \
--secret-file ./credentials-minio \
--use-volume-snapshots=false \
--use-restic \
--backup-location-config \
region=minio,s3ForcePathStyle="true",s3Url=http://services-linux.nsxbaas.homelab:9000,publicUrl=http://services-linux.nsxbaas.homelab:9000
```

这将启动 Velero 部署，您应该会看到类似如下的输出

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

如您所见，Velero 和 restic Pod 均处于运行状态（忽略处于 Pending 状态的那个 Pod，这是由于我实验室中的资源不足导致的，但对备份或恢复操作没有影响）。

## 为命名空间执行备份和恢复操作

在直接进入命令行之前，了解一下 Velero 如何为命名空间或集群执行备份操作可能会有所帮助。Velero 可以为您的 Kubernetes 资源执行按需备份和/或计划备份，两者的工作流程相同，由 velero backup 命令（按需）或预配置的计划触发。两者的工作流程可归纳如下：

1. Velero CLI backup 命令向 KubeAPI 服务器发起 API 调用，以创建 backup 对象。
2. Velero 备份控制器（模块）检测到已创建的 backup 对象并执行验证。
3. 然后 Velero 开始备份过程。它通过向 API 服务器查询资源来收集要备份的数据。
4. Velero 备份模块向对象存储（本例中为 MinIO）发起调用以上传备份文件。

### 步骤 1：为 microservices 命名空间执行备份操作

我将使用以下命令为名为 microservices 的命名空间执行备份操作：

```
velero backup create velero-backup01 --include-namespaces microservices
```

如果备份操作成功，当您使用命令 <strong>velero backup describe</strong> <em><backup job name></em> 时，应该会看到类似如下的输出

![图片](img_008.webp)

![图片](img_009.webp)

从上面的输出可以看出，备份作业已成功完成。

### 步骤 2：删除 microservices 命名空间并从备份中恢复

为了模拟容灾（DR）场景，我将删除 microservices 命名空间，并使用 Velero 从备份中恢复它

![图片](img_010.webp)

在上面的屏幕截图中，请注意 microservices 命名空间的 AGE（存在时间）为 88 天。在我执行恢复操作后，它将以秒为单位显示 AGE，因为我已经删除了该命名空间并从备份中恢复了它，这也如屏幕截图所示。

![图片](img_011.webp)

![图片](img_012.webp)

上面的输出是在恢复操作之后截取的，从中可以看到 microservices 命名空间在 87 秒前被重新创建，并且可以看到 Pod/容器的状态为正在创建和部署。

希望您觉得这篇博文对您有所帮助！
