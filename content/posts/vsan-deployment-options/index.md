---
title: "vSAN 部署选项"
date: 2023-07-11T23:10:00Z
lastmod: 2023-07-11T23:10:00Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多主题。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在本系列的前两篇博文中，我们探索了 VMware vSAN 的世界，并熟悉了与该产品相关的关键术语。现在，让我们更进一步，来探讨几个核心问题：如果您有意部署 vSAN，可能会想了解有哪些不同类型的部署方式。此外，您可能也想知道哪种部署选项最符合您组织的特定需求。不仅如此，理解每种部署类型相关的优势和注意事项也至关重要。请跟随本指南，一同探索各种 vSAN 部署选项。

正如前文所述，vSAN 通过聚合本地存储设备，创建一个在 <strong>vSAN 集群</strong>中<strong>所有主机</strong>之间共享的<strong>单一存储池</strong>。要使用此功能，必须先<strong>创建一个集群</strong>并在其上<strong>启用 vSAN</strong>。现在，让我们来了解构建 vSAN 集群的各种方法。

构建 vSAN 集群有两种方式：既可以使用 <strong>vSAN ReadyNode</strong>，也可以通过挑选单独的软硬件组件（包括驱动程序、固件、存储 I/O 控制器等）来构建<strong>用户自建型（User-Defined）vSAN</strong> 集群。

### 1- vSAN ReadyNode

vSAN ReadyNode 是由 Cisco、Dell、Fujitsu、IBM 和 Supermicro 等 VMware 合作伙伴提供的<strong>预配置</strong>解决方案。这些合作伙伴与 VMware 展开合作，提供专门针对 vSAN 部署而设计并经过<strong>测试</strong>的<strong>经验证服务器配置</strong>。选择 vSAN ReadyNode，您可以享受到同时获得<strong>服务器 OEM 厂商</strong>与 <strong>VMware</strong> 推荐的硬件配置方案。

使用 vSAN ReadyNode 的优势在于，它为部署 vSAN 提供了<strong>精简</strong>且<strong>简化</strong>的途径。其软硬件组件均已完成<strong>预先验证</strong>，以<strong>确保与 vSAN 的兼容性</strong>及<strong>最佳性能</strong>。这免去了您挑选各独立硬件组件的时间和精力，并确保了部署过程的顺畅与高效。

若要了解各合作伙伴提供的具体产品和配置，您可以访问 VMware vSAN ReadyNode Sizer 网站。该评估工具（Sizer）能够将存储、计算、内存和 IOPS 等因素纳入计算逻辑，从而为您提供最优化的 vSAN 建议。

https://vsansizer.esp.vmware.com/

![图片](img_001.webp)

vSAN ReadyNode Sizer 工具可根据工作负载需求、性能目标和预算限制等因素，协助管理员确定适合其 vSAN 部署的硬件配置。它会综合考量虚拟机数量、存储容量、IOPS（每秒输入/输出操作次数）需求以及冗余级别等因素，以推荐合适的硬件配置方案。

借助 vSAN ReadyNode Sizer 工具，管理员可以确保所选硬件完全符合 vSAN 的兼容性和性能要求，从而为其虚拟化环境打造一个经过优化且容量合理的底层架构。该工具能够就 VMware 针对 vSAN 认证并推荐的具体服务器型号、CPU、内存、存储设备和网络适配器提供指导。

![图片](img_002.webp)

vSAN ReadyNode Sizer 简化了为 vSAN 部署设计和挑选硬件组件的过程，帮助管理员做出明智的决策，为其虚拟化存储基础设施实现最优的性能和可扩展性。

使用 vSAN ReadyNode 的部分重要优势如下：

1. <strong>兼容性与认证</strong>：vSAN Ready Node 经过 VMware 严格的测试与认证流程。这确保了软硬件组件与 vSAN 完全兼容，并符合所需的性能标准。
2. <strong>简化部署：</strong>由于 vSAN Ready Node 经过预配置和认证，部署过程更加简化顺畅。这减少了硬件选型、兼容性测试和系统集成所需的时间与精力。
3. <strong>性能优化：</strong> vSAN Ready Node 专为虚拟化环境提供高性能存储而设计和优化。硬件配置经过精心挑选，以最大化 vSAN 的性能并提供高效的存储操作。
4. <strong>可扩展性与灵活性：</strong> vSAN Ready Node 提供从入门级到高性能系统的多种配置选择。这使企业能够选择满足其特定要求的适当硬件，并根据需要轻松扩展其存储基础架构。
5. <strong>供应商支持：</strong>通过使用 vSAN Ready Node，企业可以同时获得 VMware 及硬件供应商的支持。这确保了在发生任何问题时，有协调一致的支持机制来予以解决。

> 在撰写本博文时，<strong>vSAN ESA（Express Storage Architecture）唯一受支持的部署方式是 vSAN ReadyNode</strong>

如果企业计划部署 VMware vSAN 作为其存储解决方案，应当考虑使用 vSAN Ready Node。该方案提供了经过验证和优化的硬件平台，简化了部署流程，并确保了兼容性与性能。这有助于在实施软件定义存储解决方案时<strong>更快实现价值</strong>、提高<strong>运维效率</strong>并<strong>降低风险</strong>。

### 2-用户自定义 vSAN 集群

第二种选择是通过挑选各独立的软硬件组件（如驱动程序、固件和存储 I/O 控制器）来构建 vSAN 集群。实际上，这涉及使用<strong>自行选择</strong>的各独立服务器硬件组件来构建存储基础架构。与使用 vSAN Ready Node 不同，你需要根据具体的业务需求和偏好，自主选择和配置服务器、CPU、内存、网络适配器以及存储设备。

用户自定义 vSAN 集群的主要优势包括：

- <strong>灵活性</strong>：你拥有对硬件选择的完全控制权，可以根据具体的性能、容量和预算要求量身定制配置。
- <strong>可扩展性</strong>：你可以根据自身需求通过添加服务器和存储设备来扩展集群，而不受预定义配置的限制。
- <strong>成本优化</strong>：用户自定义集群可以通过选择具有竞争力的硬件组件或复用现有基础架构来节约成本。

但是，搭建用户自定义 vSAN 的难点之一在于确保所有软硬件组件的兼容性。在开始构建集群之前，彻底检查并验证每个组件的兼容性至关重要，包括驱动程序、固件、存储 I/O 控制器、服务器、内存和闪存设备。该验证过程可确保这些组件已通过测试并认证与 vSAN 兼容。

> 要获取全面的兼容性信息，你可以访问 vSAN 兼容性指南（Compatibility Guide）网站：http://www.vmware.com/resources/compatibility/search.php.

务必在 VMware 兼容性指南（VMware Compatibility Guide）网站上查阅这些信息，以确保您选择的组件获得 vSAN 的官方支持。遵循这些指导原则并从兼容性列表中选择组件，您可以构建出完全契合特定需求的 vSAN 集群。这也是您应当考虑使用 vSAN ReadyNode 的重要原因之一。

> 请注意，vSAN Express Storage Architecture (ESA) 目前在官方层面上不支持用户自定义构建的集群。唯一的可用选项是使用 vSAN ReadyNode！

既然您已经了解了一种构建集群的方法，现在就该确定哪种部署方式最适合您所在的企业和需求了。vSAN 集群支持以下三种不同的部署选项：

- 标准 vSAN 集群（Standard vSAN Cluster）
- 双节点 vSAN 集群（Two-Node vSAN Cluster）
- vSAN 延伸集群（vSAN Stretched Cluster）

### 标准 vSAN 集群

标准 vSAN 集群是大多数企业最基础的部署类型。它至少由位于<strong>同一站点</strong>且<strong>通过二层网络连接</strong>的<strong>三台主机</strong>组成。假设您有一个拥有三台 VMware 主机的数据中心，每台主机都配置了本地存储。通过将它们配置为标准 vSAN 集群，您可以将其存储资源聚合成一个共享的、高可用的存储池。

![图片](img_003.webp)

这种部署类型非常适合通用工作负载，因为它能在<strong>单个站点</strong>内提供<strong>可扩展性</strong>、<strong>高性能</strong>和容错能力。但是需要注意的是，由于所有主机都位于<strong>同一位置</strong>，标准 vSAN 集群缺乏<strong>地域冗余</strong>，因此容易受到<strong>站点级故障</strong>的影响。

### 双节点 vSAN 集群

双节点 vSAN 集群专为远程办公室/分支机构 (ROBO) 环境设计，可在有限的基础架构内提供高可用性。这种部署类型由位于同一站点的两台主机组成，两台主机可以通过网络交换机连接，也可以直接互连。假设您有一个空间和资源有限的小型分支机构。您可以使用分支机构内的两台主机，并在主数据中心部署第三台主机作为见证（Witness）节点，从而搭建一个双节点 vSAN 集群。这种配置为分支机构的关键工作负载提供了高可用性。

![图片](img_004.webp)

这种部署类型适用于 ROBO 环境或基础架构受限的场景（例如零售店和分支机构）。它对于较小规模的工作负载尤为有利，因为所需的主机更少，从而降低了基础架构成本。见证主机发挥着至关重要的作用，它为位于远程办公室的集群双节点提供仲裁（Quorum），且仅需极低的带宽即可运行。

但是需要注意的是，双节点集群在应对显著的工作负载增长进行横向扩展时可能存在局限性。该集群无法直接添加更多主机，因此，若要进一步提高可扩展性，就必须从双节点集群过渡到包含三台或更多节点的集群。

### vSAN 延伸集群

vSAN 延伸集群跨越两个地理位置分离的站点，可针对整个站点的宕机提供恢复能力。主机平均分布在两个站点之间，而见证主机位于第三个站点以提供见证功能。vSAN 延伸集群非常适合需要跨多个站点实现数据可用性的企业。

想象一下，你在不同城市拥有两个数据中心，并且希望在一个站点发生故障时确保业务持续可用性和数据保护。通过部署 vSAN 延伸集群（stretched cluster），你可以将主机和存储资源分布在两个站点之间，同时保持同步与故障转移能力。

![图片](img_005.webp)

这种部署类型非常适合对高可用性和灾难恢复至关重要的场景。它通过将主站点的数据复制到备用站点来确保数据保护。为实现这一点，两个数据站点之间需要高网络带宽和低网络延迟（5 毫秒以内）。由于见证主机（witness host）仅作为仲裁者且只存储元数据，因此仅需要极低的带宽。

### 总结

至此，我们已经了解了各种 vSAN 部署类型。每种 vSAN 部署类型都具有独特的优势和考量因素，例如可扩展性、性能、地理冗余和灾难恢复，你应该综合考虑这些特性，以确定最适合的 vSAN 部署选项。

> 由于我在实验环境中无法使用 vSAN ReadyNode，我将选择第二种方案，即用户定义的 vSAN 集群。

在下一篇文章中，我将更深入地探讨每种部署类型的需求和注意事项。

敬请期待更多更新！
