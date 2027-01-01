---
title: "VMware vSAN – 学习指南"
date: 2023-06-25T00:12:44Z
lastmod: 2023-06-25T00:12:44Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

我与 vSAN 的初次接触可以追溯到 2019 年，当时我在伊朗的 APK 担任虚拟化顾问。在那段时期，我有机会参与了多个涉及 vSAN 的项目，那是一段非常棒的经历。正是这次良好的体验激励着我考取了 vSAN 2017 认证，并不断努力跟进和拓展关于该产品的知识，前几个月我也顺利通过了最新的 vSAN 考试（vSAN 2023）。为了确保自己紧跟最新版本 vSAN 的步伐，这次认证更新是必不可少的，因为新版本引入了许多令人振奋的新特性。

从较旧版本（即 vSAN 6.7 和 vSAN 7）向全新 vSAN 8 的过渡十分显著，大幅提升了系统的易用性与智能化水平。虽然我还没有机会在客户的实际生产环境中部署 vSAN 8，但我已经积累了丰富的旧版本经验。我在自己的实验环境中搭建了 vSAN 8，并严格遵循最佳实践，模拟了生产环境中可能遇到的各种日常任务。

在这些年以及备考过程中，我遇到了各种挑战、问题和故障。我发现把这些经历以及我所使用的知识和参考资料记录下来非常有价值。通过分享这些信息，我希望能够帮助到那些对新版 vSAN 感兴趣的人，以及正在备战 vSAN 2023 考试的朋友们。

本学习指南旨在全面概述 VMware vSAN，特别侧重于全新的 vSAN 8。它将涵盖 VMware 官方考试参考资料中所列出的核心目标和主题。无论你是 vSAN 管理员，还是希望提升虚拟化技能的技术人员，我相信本指南都将成为你理解和实施 vSAN 集群的宝贵资源。

VMware vSAN 学习指南包含十三个综合目标，旨在为学习者提供有效规划、部署和管理 VMware vSAN 集群所需的基本知识、技能和工具。本系列不仅涉及安装和配置，还着重强调了关键的 Day-2 vSAN 管理员任务，包括集群维护、安全运维、故障排查以及高级 vSAN 运维操作。

> 在撰写过程中，我可能会增加一些子目标，以帮助更好地理解相关内容。因此，此目录并非固定不变，后续可能会有所调整。

- 目标 1 – vSAN 简介
  - [vSAN 及其在虚拟化环境中的作用](https://blog.yahyazahedi.com/2023/06/30/vsan-and-its-role-in-virtualized-environments/)
  - [vSAN 架构与基本术语](https://blog.yahyazahedi.com/2023/07/06/vsan-8-architecture-and-essential-terminology/)

- 目标 2 – 规划 vSAN 集群
  - [vSAN 部署选项](https://blog.yahyazahedi.com/2023/07/11/vsan-deployment-options/)
  - [vSAN 需求与注意事项](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)

- 目标 3 – 部署 vSAN 集群
  - [配置 vSAN 双节点集群 (ESA)](https://blog.yahyazahedi.com/2023/07/21/configure-2-node-vsan-cluster-esa/)
  - [配置 vSAN 单站点集群 (ESA)](https://blog.yahyazahedi.com/2023/07/28/configure-a-standard-vsan-cluster-esa/)

- 目标 4 – vSAN 存储策略
  - [vSAN 存储策略 – 第 1 部分](https://blog.yahyazahedi.com/2023/08/06/vsan-storage-policy-part-1/)
  - [vSAN 存储策略 – 第 2 部分](https://blog.yahyazahedi.com/2023/08/14/vsan-storage-policy-part-2/)
  - [管理 vSAN 存储策略](https://blog.yahyazahedi.com/2023/08/23/manage-vsan-storage-policy/)

- 目标 5 – vSAN 弹性与数据可用性
  - [vSAN 的弹性特性与数据可用性](https://blog.yahyazahedi.com/2023/09/04/vsans-resilience-features-and-data-availability/)

- 目标 6 – 管理 vSAN 存储空间效率
  - [用于优化存储利用率的 vSAN 特性](https://blog.yahyazahedi.com/?p=4487)

- 目标 7 – vSAN 安全运维
  - [vSAN 中的安全特性](https://blog.yahyazahedi.com/2024/01/09/security-features-in-a-vsan-environment/)
  - [在 vSAN 中配置安全特性](https://blog.yahyazahedi.com/2024/02/28/configure-security-features-in-vsan/)

- 目标 8 – vSAN HCI Mesh 与延伸集群 (Stretched Cluster)
  - vSAN HCI Mesh 及其优势

- 目标 9 – vSAN 文件服务与 iSCSI 目标服务
  - vSAN 文件服务及其功能
  - 配置 vSAN 文件服务与 iSCSI 目标

- 目标 10 – vSAN 延伸集群与两节点集群
  - vSAN 延伸集群及其配置
  - 配置 vSAN 延伸集群并模拟故障场景
  - 配置双节点 vSAN 集群并分析自适应仲裁控制 (adaptive quorum control)

- 目标 11 – vSAN 集群维护：
  - [扩展 vSAN ESA 集群容量](https://blog.yahyazahedi.com/2023/06/09/expanding-vsan-esa-cluster-capacity/)
  - [更新 vSAN 集群](https://blog.yahyazahedi.com/2024/04/22/updating-the-vsan-cluster/)
  - 使用 vSphere Lifecycle Manager 升级 HCI 环境
  - 管理（创建、扩展、重新配置和移除）磁盘组和存储池
  - 使用 Skyline Health 管理固件和驱动程序版本
  - [关闭和开启 vSAN 集群电源](https://blog.yahyazahedi.com/2024/04/04/shutting-down-and-power-on-vsan-cluster/)

- 目标 12 – vSAN 集群监控：
  - [vSAN 监控与故障排除工具 – 第 1 部分](https://blog.yahyazahedi.com/2024/04/28/vsan-monitoring-and-troubleshooting-tools-part-1/)
  - [vSAN 监控与故障排除工具 – 第 2 部分](https://blog.yahyazahedi.com/2024/05/06/vsan-monitoring-and-troubleshooting-tools-part-2/)

- 目标 13 – vSAN 故障排除
  - vSAN 组件（主机、存储、网络）故障的影响
  - 性能调优（在 UI 中或使用 vsantop 收集 vSAN 性能信息）
  - [移除 vSAN 中无法访问的对象](https://blog.yahyazahedi.com/2024/04/18/removing-inaccessible-object-in-vsan/)

结束！
