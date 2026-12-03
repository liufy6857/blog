---
title: "搞懂什么是Tanzu、TKG、TKGS、TKGI"
date: 2025-01-06T16:02:58
categories:
  - "cloud-native"
tags: ["kubernetes", "虚拟化", "K8S", "Tanzu", "VCF", "容器"]
params:
aliases:
  - "/posts/搞懂什么是tanzu-tkg-tkgs-tkgi/"
---
VMware Tanzu 是一款产品组合、可帮助企业实现应用程序及其运行基础架构的现代化。VMware Tanzu 的全套功能将开发和 IT 运营团队整合在一个平台上、在内部和混合云环境中统一地在其应用程序和基础架构中实现现代化、从而持续为生产提供更好的软件。
![](img_001.webp)
要详细了解 Tanzu 产品组合中的不同产品和功能、请访问相关文档 "[此处](https://techdocs.broadcom.com/us/en/vmware-tanzu.html)"。
关于 Tanzu 的 Kubernetes Operations 目录、VMware 针对 Tanzu Kubernetes Grid 实施了多种方案、所有这些方案都可以在各种平台上配置和管理 Tanzu Kubernetes 集群的生命周期。Tanzu Kubernetes 集群是由 VMware 构建并支持的成熟的 Kubernetes 分发版。
## VMware Tanzu Kubernetes Grid (TKG)概述
VMware Tanzu Kubernetes Grid 也称为 TKG、可用于在混合云或公有 云环境中部署 Tanzu Kubernetes 集群。TKG 作为管理集群进行安装、该集群本身就是 Kubernetes 集群、用于部署和操作 Tanzu Kubernetes 集群。这些 Tanzu Kubernetes 集群是部署了实际工作负载的工作负载 Kubernetes 集群。

Tanzu Kubernetes Grid 基于一些前景广阔的上游社区项目构建、并提供由 VMware 开发、营销和支持的 Kubernetes 平台。除了 Kubernetes 分发版之外、Tanzu Kubernetes Grid 还提供了其他附加组件、这些附加组件是重要的生产级服务、例如注册表、负载平衡、身份验证等。具有管理集群的 VMware TKG 在 vSphere 6.7 环境中广泛使用、尽管它受支持、但不建议在 vSphere 7 环境中部署、因为 TKGS 具有与 vSphere 7 的原生 集成功能。
![](img_002.webp)
有关 Tanzu Kubernetes Grid 的详细信息、请参见文档 "[此处](https://techdocs.broadcom.com/us/en/vmware-tanzu/standalone-components/tanzu-kubernetes-grid/2-5.html)"。

## VMware Tanzu Kubernetes Grid Service (TKGS)概述
VMware Tanzu Kubernetes Grid Service (也称为 vSphere with Tanzu)可让您在 vSphere 中本机创建和操作 Tanzu Kubernetes 集群、还可以直接在 ESXi 主机上运行一些较小的工作负载。通过它、您可以将 vSphere 转换为一个平台、以便在虚拟机管理程序层本机运行容器化工作负载。Tanzu Kubernetes Grid Service 启用后、会在 vSphere 上部署一个监控集群、用于部署和运行工作负载所需的集群。它与 vSphere 7 本机集成、并利用 vCenter SSO、内容库、vSphere 网络、vSphere 存储、vSphere HA 和 DRS 以及 vSphere 安全性等多种可靠的 vSphere 功能、提供更加无缝的 Kubernetes 体验。

采用 Tanzu 的 vSphere 为混合应用程序环境提供了一个平台、您可以在容器或 VM 中运行应用程序组件、从而为开发人员、开发运营工程师和 vSphere 管理员提供了更好的可见性和易操作性。VMware TKGS 仅支持 vSphere 7 环境、是 Tanzu Kubernetes 操作产品组合中唯一允许您直接在 ESXi 主机上运行 Pod 的产品。
![](img_003.webp)
有关 Tanzu Kubernetes Grid Service 的详细信息、请按照文档进行操作 "[此处](https://docs.vmware.com/en/VMware-vSphere/7.0/vmware-vsphere-with-tanzu/GUID-152BE7D2-E227-4DAA-B527-557B564D9718.html)"。
## VMware Tanzu Kubernetes Grid Integrated Edition (TKGI)概述
VMware Tanzu Kubernetes Grid Integrated (TKGI) Edition (以前称为 VMware Enterprise PKS)是一个基于 Kubernetes 的独立容器编排平台、具有生命周期管理、集群运行状况监控、高级网络连接、容器注册表等功能。TKGI 使用由 Bossh 和 Ops Manager 组成的 TKGI 控制平面来配置和管理 Kubernetes 集群。

TKGI 可以在内部 vSphere 或 OpenStack 环境中安装和操作、也可以在其各自 IaaS 产品上的任何主要公有 云中安装和操作。此外、通过将 TKGI 与 NSX-T 和港口相集成、企业工作负载的使用情形也会更加广泛。要了解有关 TKGI 及其功能的更多信息、请访问相关文档 "[此处](https://techdocs.broadcom.com/us/en/vmware-tanzu/standalone-components/tanzu-kubernetes-grid-integrated-edition/1-20.html)"。
![](img_004.webp)
根据不同的用例和设计、TKGI 安装在多种平台上。按照指南进行操作 "[此处](https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.14/tkgi/GUID-index.html)" 安装和配置 TKGI 及其前提条件。TKGI 使用 Bossh VM 作为 Tanzu Kubernetes 集群的节点、这些集群运行不可变的配置映像、并且在 Bossh VM 上进行的任何手动更改在重新启动后都不会保持持久性。
![](img_005.webp)
