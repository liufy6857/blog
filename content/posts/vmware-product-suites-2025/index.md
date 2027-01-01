---
title: "【VMware by Broadcom】VMware 产品套件（2025）"
date: 2025-03-06T12:32:00+08:00
lastmod: 2026-01-07T11:49:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "Broadcom", "虚拟化", "产品套件"]
---

VMware 被 Broadcom 收购后（现为 VMware by Broadcom），重新调整了其产品部门并最终优化为了四个，分别是：VMware Cloud Foundation（VCF）部门、Application & Network Security（ANS）部门、VMware Tanzu 部门以及 VeloCloud 部门([该部门及产品已被收购](https://www.arista.com/en/company/news/press-release/21646-pr-07012025))。VMware Cloud Foundation（VCF）部门应该是接触最多的，像最熟悉的 vSphere、vSAN 以及 NSX 等产品组件都属于该部门负责；Application & Network Security（ANS）部门主要负责比如像 VMware vDefend 安全解决方案以及 Avi Load Balancer 负载均衡等产品；VMware Tanzu 部门面向开发人员提供应用交付平台，以便可以加速应用程序开发和交付并专注于构建出色的应用程序，代表产品有 Tanzu Platform for Kubernetes/Cloud Foundry 以及 Tanzu Spring 等；VeloCloud 部门专注于软件定义边缘（SDE）解决方案，主要产品组件有 SD-WAN 以及 SASE 等。

除了 VMware 产品部门发生重大变化以外，另外就是 VMware 产品组件被彻底进行了简化和重新组合，现在由 VMware Cloud Foundation（VCF）部门提供的主要有四个产品套件，分别是两个主推的核心套件 VMware vSphere Foundation（VVF） 和 VMware Cloud Foundation（VCF） 以及另外两个专注于计算虚拟化的 VMware vSphere Standard（VVS） 和 VMware vSphere Enterprise Plus（VVEP）产品套件。同时，针对这些产品套件，还额外提供更多高级服务的附加组件（Add-Ons）来单独购买，以增强或扩展常规产品套件中的功能和属性，比如 VMware Live Recovery（VLR）以及 Private AI Foundation with NVIDIA （PAIF-N）等，不过有部分附加组件仅适用于 VCF 或 VVF 产品套件使用。

![图片](img_001.webp)

对于客户来说，现在只能按照这四个产品套件进行购买，因此，有必要简单了解一下 VMware by Broadcom 这些产品套件的组成信息。

## VMware vSphere Essentials Plus

VMware vSphere Essentials Plus 产品套件包含 vSphere『ESXi（vSphere Essentials Plus 版本）、vCenter（Essentials 版本） 』产品组件，适合专注于计算虚拟化的小微型客户使用。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，一套按 96 Core 出售，每个客户最多可以购买 2 个套件（最多 192 Core），最多支持 3 台物理主机，物理主机的每个物理 CPU 至少具有 16 Core（没有按 16 Core 算）。

注意：由于 VMware vSphere Essentials Plus 和 VMware vSphere Standard 产品的价格和功能非常地相似，所以 VMware by Broadcom 已经终止该产品销售（EOS on 2024年11月11日）。当然，对于已经拥有该套件且购买了 SnS 支持服务的客户，许可证订阅到期前或者 SnS 支持服务到期前依然受官方支持，但是一旦结束后，客户需要迁移到一个当前可用且受支持的产品套件或 SKU 当中。

![图片](img_002.webp)

## VMware vSphere Standard

VMware vSphere Standard 产品套件包含 vSphere『ESXi（vSphere Standard 版本）、vCenter（Standard 版本）』产品组件，适合专注于计算虚拟化的小型客户使用。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，物理主机的每个物理 CPU 至少具有 16 Core（没有按 16 Core 算）。

更新1：2025年4月10日起，VMware vSphere Standard 产品套件在 APJ 亚太地区（包含<strong>中国</strong>）停止销售，所有产品套件的每个销售合同最低购买量调整为 72 Core，如果是在合同基础之上增购则不受限制，原来每 CPU 最低 16 Core 保持不变。

![图片](img_003.webp)

## VMware vSphere Enterprise Plus

VMware vSphere Enterprise Plus 产品套件包含 vSphere『ESXi（vSphere Enterprise Plus 版本）、vCenter（Standard 版本）』产品组件，适合专注于计算虚拟化的中小型客户使用。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，物理主机的每个物理 CPU 至少具有 16 Core（没有按 16 Core 算）。这是一个新产品，于2024年11月11日之后正式受支持。

更新3：请注意，vSphere Enterprise Plus 产品套件从2025年11月3日开始不再单独销售。

更新2：请注意，vSphere Enterprise Plus 仅提供到 vSphere 8 Update 3 版本，vSphere 9.0 的功能仅作为 VMware vSphere Foundation 9.0 和 VMware Cloud Foundation 9.0 的一部分提供，详见[此处](https://www.vmware.com/docs/vmw-datasheet-vsphere-product-line-comparison)。

更新1：2025年4月10日起，所有产品套件的每个销售合同最低购买量调整为 72 Core，如果是在合同基础之上增购则不受限制，原来每 CPU 最低 16 Core 保持不变。

![图片](img_004.webp)

## VMware vSphere Foundation

VMware vSphere Foundation 产品套件包含 vSphere『ESXi（vSphere Enterprise Plus 版本）、vCenter（Standard 版本）、vSphere Kubernetes Service（VKS）』产品组件、vSAN（Enterprise 版本）产品组件以及 Aria Suite（Standard 版本）产品组件，适合需要计算+存储虚拟化（超融合 HCI 解决方案）和云管平台（CMP）的中型客户使用。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，物理主机的每个物理 CPU 至少具有 16 Core（没有按 16 Core 算）。

默认情况下，VVF 产品套件自带 vSAN 产品组件，每核（Core）可免费获得 0.25 TiB 的容量空间，如果环境中的 vSAN 总容量大小超出了免费容量累计计算的大小，则需要以 Add-on 方式单独购买超出部分的 vSAN 容量。注意，vSAN 容量计算方式是根据“容量盘”的大小进行计算，vSAN OSA 架构中只计算容量盘而不计缓存盘；vSAN ESA 架构不区分缓存盘，计算所有容量盘。购买了 vSAN 产品组件后不区分使用方式，根据需要可选择使用 vSAN HCI 超融合架构或者 vSAN Max 分解存储架构。这里有必要说的是，由于 vSAN 免费容量增加了 2.5 倍（0.1 TiB -> 0.25 TiB），所以 VVF 的定价上涨了。Aria Suite 云管解决方案为 Standard 标准版，主要包含 Aria Suite Lifecycle、Aira Operations 以及 Aria Operations for Logs 产品组件。

更新2：2025年12月1日起，VMware vSphere Foundation 产品套件停售。

更新1：2025年4月10日起，所有产品套件的每个销售合同最低购买量调整为 72 Core，如果是在合同基础之上增购则不受限制，原来每 CPU 最低 16 Core 保持不变。

![图片](img_005.webp)

## VMware Cloud Foundation

VMware Cloud Foundation 产品套件包含 vSphere『ESXi（vSphere Enterprise Plus 版本）、vCenter（Standard 版本）、vSphere Kubernetes Service（VKS）』产品组件、vSAN（Enterprise 版本）产品组件、NSX（Networking） 产品组件、Aria Suite（Enterprise 版本）产品组件、Aria Operations for Networks（Enterprise 版本）产品组件、HCX 产品组件、Data Services Manager（DSM） 产品组件以及 SDDC Manager 产品组件等，适合需要计算+存储+网络虚拟化和云管平台（CMP）等 SDDC 全栈解决方案的大型客户使用。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，物理主机的每个物理 CPU 至少具有 16 Core（没有按 16 Core 算）。

默认情况下，VCF 产品套件自带 vSAN 产品组件，每核（Core）可免费得到 1 TiB 的容量空间，如果环境中的 vSAN 总容量大小超出了免费容量累计计算的大小，则需要以 Add-on 方式单独购买超出部分的 vSAN 容量。注意，vSAN 容量计算方式是根据“容量盘”的大小进行计算，vSAN OSA 架构中只计算容量盘而不计缓存盘；vSAN ESA 架构不区分缓存篇，计算所有容量盘。购买了 vSAN 产品组件不区分使用方式，根据需要选择使用 vSAN HCI 超融合架构或者 vSAN Max 分解存储架构。NSX 产品仅包含 Networking 功能，像安全功能、负载均衡、网关防火墙和分布式防火墙（微分段）服务需要单独购买 vDefend Firewall Add-on。Aria Suite 云管解决方案为 Enterprise 企业完整版，包含 Aira Operations、Aira Operations for Networks 和 Aira Automation 等产品组件全部功能。 VCF 解决方案本身其实可以无需 SDDC Manager 亦可运行，但是建议部署 SDDC Manager 以实现 VCF 环境的全生命周期管理。

更新1：2025年4月10日起，所有产品套件的每个销售合同最低购买量调整为 72 Core，如果是在合同基础之上增购则不受限制，原来每 CPU 最低 16 Core 保持不变。

![图片](img_006.webp)

## VMware Cloud Foundation Edge

VMware Cloud Foundation Edge 产品套件是一种新产品，包含 VMware Cloud Foundation 产品套件的所有组件，除此之外，VCF Edge 是唯一包含 vSphere for vSAN Witness 许可证的产品，以支持在本地部署 vSAN 见证虚拟机，该产品套件适合所有应用边缘计算的用例，比如零售、配送中心以及分支机构等。产品套件采用订阅方式购买，支持 1-3-5 年订阅期限。售后服务由 Broadcom 维护支持。该套件按 Core 内核计费，但是比常规 VCF 产品更低的每个内核定价，对于 VCF 来说每个处理器至少 16 个内核，对于 VCF Edge 来说每个处理器至少 8 个内核。

使用 VCF Edge 产品具有注意事项，它只能用于边缘场景，在初始部署 VCF Edge 后的 1 年内至少有 10 个边缘站点（2025年1月21日之后），每个边缘站点最多有 256 个内核。对于像 vSphere / vSAN / NSX ROBO 场景来说可以购买 VCF Edge 产品套件，因为 VCF Edge 可以不用部署完整的 VCF 堆栈，可以部署单个组件。vSphere for vSAN Witness 许可证只能用于 vSAN 见证虚拟机，并且不能被部署到物理主机上，否则需要单独许可证。获得的免费 vSAN 容量与 VCF 套件一样（1 TiB/Core），如果环境中的 vSAN 总容量大小超出了免费容量累计计算的大小，不能以 Add-on 方式单独购买 vSAN 容量，可以购买更多的 Core 数量以获得更多的 vSAN 容量，VCF Edge 只能用于边缘场景。

更新1：2025年4月10日起，所有产品套件的每个销售合同最低购买量调整为 72 Core，如果是在合同基础之上增购则不受限制，原来每 CPU 最低 16 Core 保持不变。

![图片](img_007.webp)

## Add-ons

除了标准 VMware 产品套件所提供的功能组件以外，VMware 还提供 Advanced Services 组件，这些附加组件（Add-ons）可以作为以上产品套件的附加产品进行添加并功能扩展，不过这些解决方案都需要单独购买。默认情况下，VVF 和 VCF 套件免费提供一部分 vSAN 容量许可（VVF 是 0.25 TiB/Core，VCF 是 1 TiB/Core），不过，如果客户环境所使用的 vSAN 容量超过这两个套件自身免费的 vSAN 容量，则需要单独购买超出部分的 vSAN 容量，但是对于额外购买 vSAN 容量的大小没有限制（1 TiB 为单位）。注意，vSAN Add-on 仅适用于 VVF 和 VCF 套件用户购买，VCF Edge 不支持 vSAN Add-on。VMware vDefend 和 VMware Private AI Foundation 解决方案作为 Add-on 附加组件只能被用于 VCF 产品套件使用，VMware Live Recovery 和 Avi Load Balancer 解决方案可以被应用于以上所有产品套件。其实，还有部分 Tanzu 产品可以作为 Add-on 附加组件用于 VVF 和 VCF 产品套件。

![图片](img_008.webp)

## Links & Resources

下面分享一些有用的链接和资源，以供大家查阅和参考。比如，上述产品套件配置了产品组件的不同版本，这些不同产品套件不同版本之间的功能区别。比如，从 vSphere 8.0 U2b 开始支持解决方案许可证密钥（vSphere 8 Enterprise Plus for vSphere Foundation）来解锁 VMware vSphere Foundation 组件所有功能；从 VCF 5.1.1 开始支持解决方案许可证密钥（vSphere 8 Enterprise Plus for VCF）来解锁 VMware Cloud Foundation 组件所有功能；不过 vSAN 授权除外并且任然需要单独应用。比如，使用 PowerCLI 工具来计算环境中物理主机 CPU 的 Core 内核数以及 vSAN 的磁盘容量 TiB 的大小，这样客户可以清楚的了解当前环境到底适合那种产品套件。

• VMware Cloud Foundation and VMware vSphere Foundation: Feature Comparison & Upgrade Paths

https://www.vmware.com/docs/feature-comparison-and-upgrade-paths-vcf-and-vvf

• VMware vSphere Product Line Comparison

https://www.vmware.com/docs/vmw-datasheet-vsphere-product-line-comparison

• VMware vSphere Foundation Frequently Asked Questions (FAQs)

https://www.vmware.com/docs/vmw-vpshere-foundation-5.2-faqs

• VMware Cloud Foundation Frequently Asked Questions (FAQs)

https://www.vmware.com/docs/vmw-cloud-foundation-faqs

• VMware Live Recovery Frequently Asked Questions (FAQs)

https://www.vmware.com/docs/vmware-live-recovery-faq

• VMware Cloud Foundation Operations

https://www.vmware.com/docs/vmw-vcf-operations-datasheet

• VMware Cloud Foundation Edge

https://www.vmware.com/docs/vmware-cloud-foundation-edge-datasheet

• VMware Cloud Foundation and vSphere Foundation Solution License Key

https://knowledge.broadcom.com/external/article/319282/vmware-cloud-foundation-and-vsphere-foun.html

• Counting Cores for VMware Cloud Foundation and vSphere Foundation and TiBs for vSAN

https://knowledge.broadcom.com/external/article?legacyId=95927

• License Calculator for VMware Cloud Foundation, VMware vSphere Foundation and VMware vSAN

https://knowledge.broadcom.com/external/article?legacyId=96426

• What's in the new VMware vSphere Foundation (VVF) and VMware Cloud Foundation (VCF) offers?

https://williamlam.com/2024/01/whats-in-the-new-vmware-vsphere-foundation-vvf-and-vmware-cloud-foundation-vcf-offers.html

产品既然是订阅，就肯定会有有效期，如果产品订阅到期会发生什么？订阅到期后，环境将继续保持不变，但管理员访问权限将受到限制。客户工作负载不会受到影响，并将继续运行，但客户无法对其工作负载或基础设施进行任何更改。特别是对于 vSphere 组件，ESXi 主机将与 vCenter 断开连接，并且需要使用新的许可证密钥重新连接。此外，由于虚拟机一旦停机就无法重新创建，因此高可用性（HA）也会受到影响。订阅到期时没有宽限期，所以客户必须及时续订，以避免支付逾期续订费用。
