---
title: "vSAN 存储策略 – 第 2 部分"
date: 2023-08-14T23:09:57Z
lastmod: 2023-08-14T23:09:57Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "存储策略"]
---

这是 VMware vSAN 指南系列博文的一部分。通过以下链接，您可以访问并了解 VMware vSAN 学习指南中的更多考点/目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在上一篇文章中，我介绍了 [VM Storage policy](https://blog.yahyazahedi.com/2023/08/06/vsan-storage-policy-part-1/)（虚拟机存储策略）的第一个选项卡，现在我想继续讲解 <strong>VM Storage Policy</strong> 的其余部分，并探讨其提供的各种选项。

![图片](img_001.webp)

在 <strong>Storage Rules</strong>（存储规则）选项卡中，您可以针对加密、空间利用效率和存储层首选项设置相应的规则。

### 加密服务 (Encryption Services)

vSAN 的优势不仅在于性能和可扩展性，它还提供了一套安全功能，以保护您的数据免受内部和外部威胁。vSAN 加密旨在为存储在 vSAN 数据存储上的数据提供<strong>静态数据 (data-at-rest)</strong>加密和<strong>传输中数据 (data-in-transit)</strong>加密。

- <strong>静态数据加密 (Data-at-rest encryption)</strong>是一项旨在数据可能泄露的情况下（例如磁盘被盗，或磁盘、主机停用报废时）保护数据安全的功能。该加密过程使用加密密钥在数据写入磁盘前对其进行加密，并在读取时解密。这确保了即使有人获得了对底层存储的访问权限，如果没有适当的解密密钥，数据仍然无法被读取。

![图片](img_002.webp)

- <strong>传输中数据加密 (Data-in-transit encryption)</strong>旨在保护在 vSAN 集群中流动的数据。主机之间的所有数据和元数据流量都会被加密。该加密可确保数据即使在没有解密密钥的情况下被截获，也依然保持不可读状态。

![图片](img_003.webp)

您可以从以下三个加密选项中进行选择，以定义此虚拟机存储策略所需的目标数据存储。

- <strong>静态数据加密 (Data-At-Rest encryption)</strong>：对您的数据应用加密。
- <strong>不加密 (No encryption)</strong>：不对您的数据应用任何加密。
- <strong>无偏好 (No preference)</strong>：使策略与这两种选项均兼容

![图片](img_004.webp)

您无法在此处启用或禁用静态数据加密或传输中数据加密。这些选项可以在 vSAN Cluster（集群）设置中启用。不过，如果您一直在关注我的系列博客，您可能已经知道我在创建集群时就已启用了静态数据加密。

![图片](img_005.webp)

### 空间利用效率 (Space Efficiency)

以下设置包含各种存储效率设置，用于定义此虚拟机存储策略所需的目标数据存储。

- <strong>重复数据消除和压缩 (Deduplication and compression)：</strong>对数据同时应用重复数据消除和压缩。
- <strong>仅压缩 (Compression only)：</strong>仅对数据应用压缩。
- <strong>无空间效率设置 (No space efficiency)：</strong>不对您的对象应用任何空间效率优化。
- <strong>无偏好 (No preference)：</strong>使策略与所有选项均兼容

![图片](img_006.webp)

<strong>重复数据消除 (Data deduplication)</strong>是一种识别数据中的重复数据块并利用哈希表指向该数据块单一实例的方法，从而避免了多次存储相同数据块的需要。

![图片](img_007.webp)

另一方面，<strong>数据压缩 (data compression)</strong>侧重于通过采用编码方法，在给定量的数据中更高效地表示信息，从而优化数据存储。

![图片](img_008.webp)

这两种技术互不相关，但旨在实现类似的目标：<strong>提高空间利用效率。</strong>

> vSAN ESA 目前尚不支持重复数据消除，但已在路线图中！

### 存储层 (Storage Tier)

下一步是为此存储策略指定存储层。在 <strong>vSAN ESA</strong> 中，混合模式 (hybrid mode) 已不再可用。因此，您应该选择全闪存 (all-flash) 选项。

- <strong>All Flash（全闪存）：</strong>如果您希望策略兼容全闪存 vSAN。
- <strong>Hybrid（混合）</strong>：如果您希望策略仅兼容混合环境。
- <strong>No preference（无首选项）：</strong>使策略同时兼容混合和全闪存环境。

![图片](img_009.webp)

### 高级策略规则 (Advanced Policy Rules)

下一个选项卡是 <strong>Advanced Policy Rules（高级策略规则）</strong>，您可以在其中为虚拟机存储策略定义一些高级配置。

![图片](img_010.webp)

- <strong>每个对象的磁盘条带数 (Number of disk stripes per object)</strong>：将对象分割为数据块并分布在更多容量设备上。允许您指定每个对象在存储到 vSAN 集群时应划分为多少个条带（最大值为 12）。通过将对象的数据分布在不同物理磁盘上的多个磁盘条带中，vSAN 可以利用读写操作中的并行性，从而提高 I/O 性能。例如，如下面的 GIF 所示，我应用了包含 4 个磁盘条带的 vSAN 策略，并将每个对象分为了 4 个组件。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="464" role="img" aria-label="图片"><source src="img_011.mp4" type="video/mp4"></video>

如下面的屏幕截图和上面的 GIF 所示，只有 <strong>性能分支 (performance leg)</strong> 为每个对象创建了四个组件。在 <strong>容量分支 (capacity leg)</strong> 中，我使用的是 RAID-5 纠删码，该部分保持不变。这种行为是由于条带宽度策略发生变更而引起的，该变更自 vSAN 7 Update 1 起实施。但如果在类似情况下使用 RAID 1，则会在容量分支内为每个对象创建四个组件。如需了解更多信息，建议阅读以下博文。

https://core.vmware.com/blog/stripe-width-improvements-vsan-7-u1

![图片](img_012.webp)

> 使用 vSAN OSA 时，大于 1 的值可能会带来更好的性能，但使用 vSAN ESA 时，请保留为 <strong>默认值 1</strong>。

- <strong>对象的 IOPS 限制 (IOPS limit for object)</strong>：对象（如 VMDK）的 I/O 操作次数限制。vSAN 允许对象在操作的第一秒内或处于一段空闲时间之后，达到 IOPS 限制的两倍速率。
- <strong>对象空间预留 (Object space reservation)</strong>：定义部署虚拟机时必须预留的对象大小百分比。提供以下选项：
  - 精简置备 (Thin provisioning)（默认）
  - 25% 预留
  - 50% 预留
  - 75% 预留
  - (100%) 厚置备 (Thick provisioning)

- <strong>闪存读取缓存预留 (%) (Flash read cache reservation (%))</strong>：SSD 上作为读取缓存的虚拟机磁盘 (vmdk) 对象逻辑大小的百分比。此策略在 vSAN OSA 中仅支持混合存储，对于全闪存和 <strong>vSAN ESA，请勿使用此选项</strong>。

- <strong>禁用对象校验和 (Disable Object checksum)</strong>：默认情况下，校验和始终处于启用状态；如果启用此选项（禁用校验和），它将不再计算校验和信息来通过确认文件的每个副本与源文件完全相同以确保数据完整性。
- <strong>强制置备 (Force provisioning)</strong>：如果启用此选项，即使数据存储无法满足存储策略，也会置备该对象。

### 标签 (Tags)

您可以利用标签建立个性化的存储功能，并在为虚拟机制定存储策略时将它们作为参考。假设您的数据中心包含两个 vSAN 集群。当您构建存储策略时，它可能同时匹配这两个 vSAN 集群。但是，如果您的意图是为每个 vSAN 数据存储创建不同的策略，则可以采用基于标签的方法。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="544" role="img" aria-label="图片"><source src="img_013.mp4" type="video/mp4"></video>

在这种情况下，您可以为每个 vSAN 数据存储分配一个唯一的标签并进行相应的关联。随后，您可以选择在虚拟机存储策略中包含此特定标签，从而确保策略与目标 vSAN 数据存储完全对齐。这种对标签的策略性利用可以实现对存储策略分配的更大控制权，从而优化您的虚拟机存储管理。

### 总结

vSAN 存储策略功能使企业能够在性能、可用性和容量利用率之间实现完美平衡。通过自定义存储设置以精准满足其工作负载的需求，管理员可以优化资源使用、降低存储成本并确保数据弹性。随着虚拟化环境变得日益复杂，vSAN 存储策略已成为构建敏捷、高效且面向未来的基础架构的得力工具。

在接下来的文章中，我将讲解如何创建、应用和修改 vSAN 存储策略。敬请期待！

<strong>参考资料：</strong>

[https://core.vmware.com/resource/vsan-encryption-services](https://core.vmware.com/resource/vsan-encryption-services#section2)

https://core.vmware.com/blog/cluster-level-encryption-vsan-express-storage-architecture

https://core.vmware.com/blog/vsan-8-compression-express-storage-architecture

https://core.vmware.com/blog/stripe-width-storage-policy-rule-vsan-esa

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-C8E919D0-9D80-4AE1-826B-D180632775F3.html

https://core.vmware.com/blog/stripe-width-improvements-vsan-7-u1
