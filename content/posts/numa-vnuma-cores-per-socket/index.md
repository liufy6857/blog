---
title: "NUMA 与 vNUMA：vSphere 虚拟机配置中是否需要关注“每插槽核心数”"
date: 2020-04-06T01:12:44+00:00
lastmod: 2020-04-06T02:02:45+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "vSphere", "NUMA", "vNUMA", "CPU", "内存", "虚拟机"]
---

关于 NUMA 的实现，处理器制造商和软件供应商提供了大量信息，有时这会带来挑战，你最终不得不反复查阅多个博客和 VMware PDF 文件——本博客是对 NUMA、vNUMA 的整合（一个参考点），涵盖“为什么它在虚拟化世界中如此重要？”、vSphere v6.5 起 vNUMA 的变化、配置覆盖、经验法则、对 vSphere v6.7 和 v7.0 中“Cores per Socket”配置的建议。

### <strong>什么是 NUMA？</strong>

让我们从<strong>“UMA”（Uniform Memory Architecture，统一内存架构）</strong>架构开始，它被描述为所有处理器通过共享总线（或其他类型的互连）访问内存。<strong>NUMA</strong>（<strong>Non-Uniform Memory Access，非统一内存访问</strong>）也是一种共享内存架构，但它描述了多处理器系统中主内存模块相对于处理器的位置，即每个处理器都有它可以直接访问的本地内存模块，具有独特的性能优势。同时，它也可以使用共享总线访问属于另一个处理器的任何内存模块。

![图片](img_001.webp)

<strong>为什么它在虚拟化的世界中很重要？</strong>

一般来说，当你使用支持两个或更多物理处理器插槽的服务器时，NUMA 感知就很重要。例如，在双插槽服务器中<em>（上图）</em>，处理器 1 访问直接连接到处理器 0 的内存会比处理器 1 访问直接连接到自己的内存更慢，因为处理器 1 必须跨越处理器间总线。这种访问是“非统一的”，因为由于访问距离更长，处理器 0 访问该内存<em>比</em>处理器 1 更快。

NUMA 节点是指带有直接连接内存的处理器。在某些（但并非所有）情况下，跨 NUMA 边界访问内存或设备会导致性能下降。

这一点对于虚拟机而言很明显，虚拟机应利用其所运行处理器直接连接的内存，否则（在某些情况下）运行中的虚拟机会遭受某种形式的性能损失。

<strong>vSphere 上的 NUMA：</strong>

对于 ESXi，确定系统是否表现为 NUMA 是通过 BIOS 中的一项设置来完成的，称为“node interleaving”（也称为 interleaved memory，交错内存）。如果禁用 node interleaving，ESXi 会将系统检测为 NUMA 并应用 NUMA 优化。如果启用 node interleaving，ESXi 不会将系统检测为 NUMA。有关更多信息，请参阅服务器的文档。

从 vSphere 4.1 开始，首次引入了定义 vCPU Cores 和 Socket 的选项。在 vSphere 5 中，该配置决定了暴露给操作系统的 vNUMA 拓扑。

ESXi 中智能、自适应的 NUMA 调度和内存放置策略可以透明地管理所有虚拟机，因此管理员无需手动处理在节点之间平衡虚拟机的复杂性。

默认情况下，ESXi NUMA 调度及相关优化仅在总 CPU 核心数至少为四个且每个 NUMA 节点至少有两个 CPU 核心的系统上启用。

<strong>NUMA 覆盖 / 高级配置：</strong>

- 可以使用手动控制来覆盖此默认行为，不过高级管理员可能更愿意通过在虚拟机配置文件中添加设置来手动设置 NUMA 放置：

<em>numa.nodeAffinity = 0,1</em>

值 0 和 1 将虚拟机的资源调度限制到 NUMA 节点 0 和 1。

- 在超线程系统上，如果虚拟机的 vCPU 数量大于 NUMA 节点中的核心数但小于每个物理 NUMA 节点中的逻辑处理器数量，则使用带有本地内存的逻辑处理器而不是带有远程内存的完整核心，可能对虚拟机更有利。可以使用以下设置针对特定虚拟机或物理主机上运行的所有虚拟机配置此行为：

– 对于特定虚拟机，在 .vmx 文件中添加以下配置（或在 GUI 中使用高级配置）

<em>numa.vcpu.preferHT=True</em>

– 要使所有虚拟机都使用带 NUMA 的超线程，请在 ESXi 主机的 Advanced settings 中添加以下配置：

<em>numa.PreferHT=1</em>

<em>这些是高级设置，旨在帮助缓存密集型而非 CPU 密集型的工作负载。</em>

### <strong>vSphere 上的 vNUMA</strong>

虚拟 NUMA（vNUMA）将 NUMA 拓扑暴露给客户机操作系统，使支持 NUMA 的客户机操作系统和应用程序能够最高效地利用底层硬件的 NUMA 架构。

虚拟 NUMA 需要虚拟硬件版本 8 或更高版本，在某些情况下可为宽虚拟机（即 vCPU 数量多于每个物理 NUMA 节点核心数的虚拟机）带来显著的性能优势，不过收益在很大程度上取决于客户机操作系统和应用程序中 NUMA 优化的程度。

在优化线程放置之后，操作系统和应用程序在期望本地内存延迟时可能会遇到远程内存访问延迟。建议将虚拟机的“Cores per Socket”配置配置为与 CPU 封装的物理边界对齐。

<strong>vSphere 6.5 及更高版本中的 vNUMA：</strong>

从 vSphere v6.5 及更高版本开始，vNUMA 处理得到了改进——它会根据底层 ESXi 主机自动确定要向客户机操作系统呈现的适当 vNUMA 拓扑。“Cores per Socket”不再影响 vNUMA 或 vNUMA 拓扑的配置。配置“Cores per Socket”现在仅影响向客户机操作系统呈现虚拟处理器的方式，这可能与软件许可相关。

<em>例如：</em>在 vSphere v6.5 之前，在一个双插槽物理 ESXi 主机上，每个插槽 16 个核心（共 32 个物理核心）——如果你创建一台四个 vSocket 的虚拟机并将每插槽核心数设置为四（共 16 个 vCPU），vNUMA 会根据 corespersocket 设置创建四个 vNUMA 节点。在 vSphere 6.5 及更高版本中，客户机操作系统仍将看到四个插槽且每插槽四个核心，但 vNUMA 现在将为整个虚拟机仅创建一个 16 核心的 vNUMA 节点，因为该虚拟机可以放置在单个物理 NUMA 节点中<em>——但等等，请参见下方博客中的“The Caveat”。</em>

这种将 corespersocket 设置与 vNUMA 解耦的新方式允许 vSphere 自动确定最佳的 vNUMA 拓扑，除非虚拟机[高级虚拟 NUMA 属性](https://docs.vmware.com/en/VMware-vSphere/6.7/com.vmware.vsphere.resmgmt.doc/GUID-89C52376-60C3-452A-A269-9F4F7FE489C6.html)。

<strong>注意事项：</strong>

- “CPU Hot Add”或“CPU Hot Plug”是一项允许向运行中的虚拟机添加 vCPU 的功能。启用此功能会禁用相应虚拟机的 vNUMA，导致客户机操作系统只看到一个 vNUMA 节点。这反过来可能导致客户机操作系统做出次优的调度决策，从而降低大型虚拟机中运行应用程序的性能。因此，仅在你确实需要时才考虑使用此选项。
- 默认情况下，仅对 vCPU 数量超过八个的虚拟机启用 vNUMA。可以为较小的虚拟机启用此功能，同时仍允许 ESXi 自动管理 vNUMA 拓扑。这对于 vCPU 数量为八个或更少的宽虚拟机（即 vCPU 数量多于每个物理 NUMA 节点核心数的虚拟机）可能很有用。

<strong>vNUMA 覆盖 / 高级配置：</strong>

- 要为 vCPU 数量为八个或更少的虚拟机启用 vNUMA，可在 .vmx 文件中添加以下配置值：

<em>numa.vcpu.min=X</em>

注意：X 是虚拟机中的 vCPU 数量。

- 要将自动 vNUMA 拓扑恢复为旧行为并直接控制与 cpuid.coresPerSocket 绑定的 vNUMA 节点大小，可在 .vmx 文件中添加以下配置值：

<em>numa.vcpu.followcorespersocket=1</em>

### <strong>The Caveat：</strong>

从 vSphere v6.5 及更高版本开始的自动 vNUMA 节点确定是处理虚拟机 CPU 和内存以与 pNUMA 对齐的优秀优化，但是虚拟插槽数量没有考虑“<em>缓存地址空间”</em>即 L3 缓存。因此，建议在配置“Cores per Socket”时要谨慎，并应考虑物理 CPU 的边界来进行对齐以获得最佳性能。有关更多信息和深入探讨，请参见 <em>Frank Denneman</em> 的博客[此处](https://frankdenneman.nl/2016/12/12/decoupling-cores-per-socket-virtual-numa-topology-vsphere-6-5/)。

<strong>经验法则</strong>（<em>由“Mark Achtemichuk”提供</em>），仍然适用于 vSphere v6.7 和 7.0：

1. 虽然有许多高级 vNUMA 设置，但只有在极少数情况下才需要从默认值进行更改。
2. 始终将虚拟机的 vCPU 数量配置为 Cores per Socket，直到超过单个物理 NUMA 节点的物理核心数，或者直到超过单个物理 NUMA 节点上可用的总内存。
3. 当你需要配置的 vCPU 数量多于 NUMA 节点中的物理核心数，或者分配的内存多于 NUMA 节点所拥有的内存时，将 vCPU 数量平均分配到最少数量的 NUMA 节点上。
4. 当虚拟机的规模（以 vCPU 数量或已配置内存衡量）超过一个物理 NUMA 节点时，不要分配奇数个 vCPU。
5. 除非你能接受[vNUMA 被禁用](https://kb.vmware.com/kb/2040375)，否则不要启用 vCPU Hot Add。
6. 不要创建比主机物理核心总数更大的虚拟机。

下表概述了如果虚拟机的内存配置<em>小于或等于</em>pNUMA 节点内存，应如何配置虚拟机，以确保无论 vSphere 版本如何都能获得最佳的 vNUMA 拓扑和性能：

![图片](img_002.webp)

<em>图片/表格来源 – [VMware Blog](https://blogs.vmware.com/performance/2017/03/virtual-machine-vcpu-and-vnuma-rightsizing-rules-of-thumb.html)</em>

下表概述了如果虚拟机的内存配置<em>大于</em>pNUMA 节点内存，应如何配置虚拟机，以确保无论 vSphere 版本如何都能获得最佳的 vNUMA 拓扑和性能：

![图片](img_003.webp)

<em>图片/表格来源 – [VMware Blog](https://blogs.vmware.com/performance/2017/03/virtual-machine-vcpu-and-vnuma-rightsizing-rules-of-thumb.html)</em>

我用来整合本博客的信息来源：
————————————————————————————————————–

- https://software.intel.com/en-us/articles/optimizing-applications-for-numa
- https://software.intel.com/en-us/articles/use-intel-quickassist-technology-efficiently-with-numa-awareness
- https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/techpaper/performance/vsphere-esxi-vcenter-server-67-performance-best-practices.pdf
- https://blogs.vmware.com/performance/2017/03/virtual-machine-vcpu-and-vnuma-rightsizing-rules-of-thumb.html
- https://docs.vmware.com/en/VMware-vSphere/6.7/vsphere-esxi-vcenter-server-67-resource-management-guide.pdf
- https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/techpaper/performance/vsphere-esxi-vcenter-server-67-performance-best-practices.pdf
- https://frankdenneman.nl/2016/12/12/decoupling-cores-per-socket-virtual-numa-topology-vsphere-6-5/
- https://frankdenneman.nl/2010/12/28/node-interleaving-enable-or-disable/
