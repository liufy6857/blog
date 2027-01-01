---
title: "VxRail、vSAN ReadyNodes 和 PowerStore X！"
date: 2022-03-11T20:00:00Z
lastmod: 2022-03-11T20:00:00Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

随着业务的发展和客户新需求的不断增长，数据中心解决方案正以空前的速度发生变革，而传统解决方案已不再适用于当今的业务运营。企业需要开发新型、现代化、自动化且智能的解决方案，以紧跟业务需求的步伐。超融合基础架构（HCI）正是实现这一灵活性以满足业务连续性、容量扩展和灾难恢复需求的关键途径之一，它改变了传统的服务器、网络和存储三层架构模型，简化了环境中基础架构的部署和管理。

当我们谈论超融合基础架构解决方案时，意味着所面对的是一个原生集成了计算、存储和网络能力的综合解决方案，能够显著减少 IT 管理任务，并为业务发展提供灵活的基础架构选择。其中最受欢迎的 HCI 解决方案包括 VMware vSAN ReadyNodes 和 Dell EMC VxRail。我想详细分享一下这些解决方案及其优势，以及我个人更青睐哪一个！

## VMware vSAN ReadyNodes

VMware vSAN 是一种支持超融合基础架构（HCI）系统的企业级软件定义存储解决方案。vSAN 凭借企业级存储虚拟化软件降低了存储成本和复杂性，并带来了诸多优势，包括与 vSphere 的深度集成。VMware 业界领先的超融合基础架构解决方案由用于计算虚拟化的 vSphere、用于存储的 vSAN 以及用于虚拟基础架构管理的 vCenter 组成。

![图片](img_001.webp)

vSAN 可以安装在任何符合要求的硬件上，或者也可以使用 vSAN ReadyNode。vSAN ReadyNodes 是专为 VMware 超融合基础架构软件进行了预配置、验证和认证的服务器。

vSAN 本身是软件定义存储而非 HCI，但它是 VMware HCI 解决方案的一部分。它最适合已在使用 VMware、并希望在其基础架构中引入存储管理功能且将服务器用作共享存储的数据中心。另一方面，vSAN ReadyNodes 为构建基于 VMware vSAN 的超融合基础架构提供了最为灵活的服务器选择。https://www.peerspot.com/questions/what-is-the-biggest-difference-between-vsan-and-vxrail#

## VxRail

VxRail 是 Dell 提供的完全集成且预先配置的 VMware 超融合基础架构一体机（Appliance）。VxRail 是一种基于 VMware vSAN 的解决方案，它将硬件和软件组件打包在一起，能够以极少的工作量快速部署超融合解决方案。它能实现数据中心的现代化，帮助客户消除复杂性，并快速、轻松地交付 IT 服务。

![图片](img_002.webp)

VxRail Manager 是用于 HCI 生命周期管理、集群兼容性和版本控制的核心工具，可降低运维复杂性并实现软件升级的自动化。VxRail Manager 还提供服务与支持集成，帮助您充分发挥 VxRail 一体机的效能。事实上，该方案相较于 vSAN ReadyNodes 的优越之处主要就体现在 VxRail Manager 上。

## PowerStore X

PowerStore X 是 Dell 公司推出的下一代数据存储解决方案，它将企业级共享存储的核心优势与集成式 VMware Hypervisor 的功能相结合，可借助基于存储的虚拟化环境直接在 PowerStore 系统上托管数据密集型和高存储需求型应用。

每个 PowerStore 物理节点都包含一个 ESXi 主机和一个控制器虚拟机（controller VM），用于提供双活（active/active）冗余功能。为了确保 PowerStore 操作系统有足够的可用资源，ESXi 主机会为控制器虚拟机预留该节点 50% 的 CPU 和内存。因此，您只能将该节点剩余 50% 的资源用于计算。由于 PowerStore 平台包含两个物理节点，控制器虚拟机默认受到高可用性（HA）保护。

![图片](img_003.webp)

这款产品能被称为 <strong>HCI</strong> 吗？基本上，仅仅因为它在存储功能之外还提供了计算功能，并不能被视为 HCI 解决方案。它是一款价格高昂的专用存储设备，且其资源中只有 50% 可用于计算。这是一款中端存储产品，对于某些特定应用（例如数据库）可能很有帮助，通过将应用作为直接在 PowerStore 上运行的虚拟机，使其更靠近存储。例如，PowerStore 1000X 拥有 384GB 的内存，这意味着 ESXi 只能访问其中的 192GB 来托管其他虚拟机，而这种容量的内存即使对于中等规模的企业也是不够用的！

## vSAN ReadyNodes 还是 VxRail？

不过，这两种解决方案都是预先工程化设计的超融合基础设施（HCI），均由单一供应商提供支持服务，但在部署和维护方面有所不同。正如我之前提到的，VxRail Manager 是关键所在！VxRail Manager 简化了调配、配置和管理，使初始设置和日常运维更加轻松；但另一方面，如果您不想要专有解决方案（Dell EMC），并且对其他硬件厂商有良好的使用经验，vSAN ReadyNodes 也是一个不错的选择，但您必须自行处理所有事务！

## Dell EMC VxRail 与 Dell vSAN ReadyNodes

那么 Dell EMC vSAN ReadyNodes 又如何呢？在众多厂商中，我注意到 Dell EMC 也有 vSAN ReadyNodes！Dell vSAN ReadyNodes 和 Dell VxRail 之间有什么区别？它与其他厂商的 vSAN ReadyNodes 类似，只不过它是 Dell 出品的！这意味着，采用 Dell EMC 的 vSAN ReadyNodes 时，您需要与硬件成本分开单独购买所有许可证，例如 vCenter Server、vSphere、vSAN，而且您没有像 VxRail Manager 这样的集中式生命周期管理工具，每次更新和维护都必须由您自行负责，管理和升级到新的 vSphere 版本也相对复杂。

使用 VxRail 时，您可以根据自己的需求购买解决方案许可证，其软件许可包中包含了用于系统管理、运维和自动化的 VxRail HCI 系统软件。不过，您也可以使用可能已经购买过的 vSphere 许可证。VxRail 许可证包含以下 VMware 软件：

- VMware vCenter Server
- vSphere ESXi
- vSAN
- VMware vRealize Log Insight
- vSphere Replication

## 总结

哪种解决方案更适合我们的企业？要得出最终方案，您需要先回答这个问题！

1. 您的 IT 部门是否具备<strong>必要的技能</strong>和<strong>时间</strong>来验证、测试和升级 HCI 环境？
  - 如果您拥有一支庞大的专家团队，并且有充足的时间来选择合适的硬件，测试其兼容性、驱动程序与补丁的完整性，并在升级或更改软硬件之前对所有内容进行验证，那么 vSAN 是更为经济的选择。
  - 如果您现有的服务器组件（例如 RAID 控制器、磁盘、网络接口等）已被 vSAN 支持且列在 vSAN 兼容性列表中，并且您计划使用共享存储，在不购买集中存储设备的情况下直接利用现有服务器，这是一个不错的选择；但它的配置和维护较为复杂且耗费时间，可能会超出您的能力范围。
  - 如果您的预算有限，希望购买兼容 vSAN 的新服务器并受益于 HCI，那么使用 vSAN ReadyNode 是一个不错的选择。通过 vSAN ReadyNode，您可以自主选择心仪的硬件，且供应商会同时提供硬件和 HCI 支持。
  - 如果您预算充足，并希望在管理、自动化和升级方面省心省力，那么只有一个选择：Dell EMC VxRail。只需几次点击和输入，即可在几分钟内搭建好 HCI 环境。硬件、软件、驱动程序、固件等方面的验证工作均已由 Dell EMC 完成并将在未来持续提供，因此您无需担心未来的 vSphere 版本兼容性问题。

我可能没有列出所有的考量因素，但我已尽量做出简明扼要的解答，并涵盖了关键要点。
