---
title: "NSX-T 安装系列：开篇——从 VCP-NV 到 NSX-T 部署之旅"
date: 2020-03-02T16:26:07+00:00
lastmod: 2020-07-14T10:08:27+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "架构设计", "VCP-NV"]
series: ["NSX-T 安装系列"]
series_order: 1
---

![图片](img_001.webp)

作为一名 VMware NSX 布道者，我承诺撰写一个博客系列，鼓励大家开始使用 NSX-T，也就是尽我的一份力量，填补市场上的一些技术空白。在 PSO 出差、工作、假期以及与家人共度周末的忙碌中，我终于设法完成了该博客系列范围内的前两个阶段，即环境搭建和构建逻辑网络拓扑。

上周，我又获得了 2020 年度的 vExpert 徽章——我很荣幸也感到欣慰，能被认可为 vCommunity 的重要贡献者。我还要感谢我的家人，特别是我的另一半——感谢他们的鼓励与支持，因为我的大多数博客都是牺牲睡眠、假期和放弃观看一级方程式赛车的结果。

- 这是一篇面向 NSX-T 学习者的“快速跳转”博客，可作为书签/参考点，助你踏上“VCP-NV”之旅并<em>更进一步……</em>
- 本博客系列不仅是一份包含每张截图的逐步指南，帮助你入门，还会提供步骤本身背后的背景，即解释其含义、要点、限制、可扩展性等。
- 因此，你<strong>无需</strong>参考任何其他文档，只需依据下方总结的步骤及其中嵌入的链接即可入门。不过，假定你熟悉 VMware vSphere，并对网络概念有基本了解。

<strong>实验环境搭建与高层设计</strong>

- [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)
- [第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)

<strong>阶段 1：环境搭建</strong>

- [第 1 步 – 部署 NSX-T Manager](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-1-deploy-nsx-t-manager/)
- [第 2 步 – 添加计算管理器](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)
- [第 3 步 – 从 UI 部署其他 NSX-T Manager 节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-3-deploy-additional-nsx-t-manager-nodes-from-ui/)
- [第 4 步 – 配置 NSX-T 管理集群虚拟 IP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-4-configure-nsx-t-management-cluster-virtual-ip/)
- [第 5 步 – 创建 IP 池](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-5-create-ip-pool/)
- [第 6 步 – 创建传输区域](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-6-create-transport-zones/)
- [第 7 步 – 创建上行链路配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-7-create-uplink-profile/)
- [第 8 步 – 创建传输节点配置文件](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-8-create-transport-node-profile/)
- [第 9 步 – 配置主机传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-9-configure-host-transport-node/)
- [第 10 步（选项 1）– 使用 vSphere UI 在 ESXi 上安装 NSX-T Edge 虚拟机](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-1-install-nsx-t-edge-vm-on-esxi-using-vsphere-ui/)[第 10 步（选项 2）– 使用 NSX-T Manager UI 在 ESXi 上安装 NSX-T Edge 虚拟机](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-10-option-2-install-nsx-t-edge-vm-on-esxi-using-nsx-t-manager-ui/)
- [第 11 步 – 配置 Edge 传输节点](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-11-configure-edge-transport-node/)
- [第 12 步 – 创建 NSX Edge 集群](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-12-create-an-nsx-edge-cluster/)

<strong>阶段 2：构建逻辑网络拓扑</strong>

- [第 13 步 – 创建 T1（Tier-1）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-13-create-t1-tier-1-gateway/)
- [第 14 步 – 创建覆盖分段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-14-create-overlay-segments/)
- [第 15 步（选项 1）– 将虚拟机从 vDS 迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-1-migrate-vms-from-vds-to-n-vds/)
- [第 15 步（选项 2）– 将虚拟机从 vDS 批量迁移到 N-VDS](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-15-option-2-bulk-vm-migration-from-vds-to-n-vds/)
- [第 16 步 – 创建 VLAN 分段](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-16-create-vlan-segments/)
- [第 17 步 – 创建 T0（Tier-0）网关 \[双活\] 并配置 BGP](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-17-create-t0-tier-0-gateway-active-active-and-configure-bgp/)
- [第 18 步 – T0（Tier-0）网关：将 BGP 邻居映射到特定上行链路接口](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-18-t0-tier-0-gateway-map-bgp-neighbor-to-specific-uplink-interface/)
- [第 19 步 – 将 T1（Tier-1）网关连接到 T0（Tier-0）网关](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-19-connect-t1-tier-1-gateway-to-t0-tier-0-gateway/)
- [第 20 步 – 在 T0（Tier-0）网关上配置路由分发](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-20-configure-route-distribution-on-t0-tier-0-gateway/)
