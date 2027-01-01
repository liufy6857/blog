---
title: "vSAN 环境中的安全功能"
date: 2024-01-09T10:34:18Z
lastmod: 2024-01-09T10:34:18Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "安全"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以使用以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在这篇博文中，我将探讨 vSAN 安全功能，以保护您的数据免受内部和外部威胁，并增强 vSAN 集群的安全性。我已经在之前的文章中提到过其中的一些内容，但在这篇博文中，我将把它们汇总在一起，提供一个全面的概述。

- 传输中数据加密（Data-In-Transit encryption）
- 静态数据加密（Data-at-Rest encryption）
- vSAN 密钥提供程序（Key Providers）
- 加密密钥类型
- 可信平台模块（Trusted Platform Module）
- vSAN 数据存储加密对比虚拟机加密

### 传输中数据加密

<strong>传输中数据加密</strong>是一项旨在保护在 vSAN 集群内传输中的数据的功能。主机之间的所有数据和元数据流量都会被加密。这种加密可确保即使数据在没有解密密钥的情况下被截获，也依然无法读取。

![图片](img_001.webp)

在 <strong>vSAN ESA</strong> 中，加密和压缩等数据服务已移至 vSAN 堆栈的顶层。因此，当客户机虚拟机发出写入操作时，它会在堆栈顶层对该数据进行加密，然后将其发送给其他主机。通过这种方式，消除了在保存该对象的其他主机上对数据进行加密的需要，并消除了解密/重新加密过程，与 <strong>vSAN OSA</strong> 相比，从而降低了整个集群中的 CPU 和网络资源消耗。

![图片](img_002.webp)

您可能还记得，我是在最初进行集群配置时在我们的实验环境中启用它的，并且后续无法禁用。

> 目前，ESA 中的这种加密类型必须在初始集群配置时进行配置

### 静态数据加密

<strong>静态数据加密</strong>是一项旨在在数据可能泄露的情况下（例如磁盘被盗，或者磁盘/主机停用时）保护数据的功能。该加密过程涉及使用加密密钥在数据写入磁盘之前对其进行加密，并在读取时进行解密。这确保了即使有人获得了对底层存储的访问权限，在没有正确解密密钥的情况下，数据依然无法读取。

![图片](img_003.webp)

> 静态数据加密需要密钥管理服务 (KMS) 或 vSphere 原生密钥提供程序 (vSphere Native Key Provider)。

![图片](img_004.webp)

### vSAN 密钥提供程序

vSAN 静态数据加密需要密钥来提供加密服务，这些密钥可以存储在外部<strong>密钥管理服务 (KMS)</strong> 或 <strong>vSphere 原生密钥提供程序 (NKP)</strong> 中。如果您的环境中已经建立了 KMS，则可以直接使用它。但是，对于缺少外部 KMS 的环境，VMware 自 vSphere 7.0 U2 起提供了原生密钥提供程序。该功能专门支持 vSphere 产品，如静态数据加密、虚拟机加密和 vTPM。

![图片](img_005.webp)

这种集成解决方案不需要单独的许可证，并且可以与 vCenter 无缝集成。如果您只需要用于 vSAN 目的的密钥提供程序，强烈建议使用 vSphere 原生密钥提供程序。

### 加密密钥类型

用于 vSAN 安全操作的密钥共有三种类型：

- <strong>密钥加密密钥 (KEK)：</strong>密钥加密密钥由 ESXi 主机用于加密其磁盘加密密钥 (<strong>DEK</strong>)，每个 vSAN 集群唯一。
- <strong>数据加密密钥：</strong>ESXi 主机会生成并使用内部密钥（<strong>数据加密密钥</strong>）来加密虚拟机和磁盘。
- <strong>主机加密密钥：</strong>主机密钥仅用于加密核心转储（core dump），不用于加密数据，并且在同一集群的主机之间是唯一的。

![图片](img_006.webp)

#### vSAN 静态数据加密的工作原理

1. vCenter 向 KMS 或 NKP 请求密钥加密密钥 (KEK)。
2. vCenter 仅接收并存储 KEK 的 ID，然后将该 KEK ID 发送给所有主机。
3. ESXi 主机使用该 KEK ID 从 KMS 或 NKP 请求 KEK 并接收它。
4. 每台 ESXi 主机为每个磁盘创建一个唯一且随机的 DEK。
5. 每个磁盘均使用其对应的 DEK 进行加密。
6. 每台 ESXi 使用 KEK 加密其各个 DEK，并将其存储在磁盘上。

![图片](img_007.webp)

主机不会将<strong>KEK 存储在磁盘上</strong>，因此如果主机重启，它需要根据 KEK ID 从 KMS 获取 KEK，并且在收到 KEK 之前不会挂载其磁盘。因此，如果密钥服务器（KMS 或 NKP）暂时离线或不可用，只要主机仍在运行且未重启或关机，它就会继续正常工作；但一旦重启主机，就会出现问题。所以如果在 KMS 方面遇到故障，请先将 KMS 恢复联机，然后再重启主机！实际上，解密磁盘并挂载磁盘的过程如下。

1. ESXi 主机启动
2. ESXi 主机根据 KEK ID 联系 KMS 或 NKP 以获取 KEK
3. ESXi 主机使用 KEK 解密 DEK
4. 可以使用 DEK 挂载磁盘。

![图片](img_008.webp)

那么，针对这种场景的解决方案是什么？有时可能会遇到 KMS 或 NKP 不可用而主机需要启动的情况。在这种情况下，我们需要依赖 TPM，由它来存储密钥。下面我们来了解什么是 TPM 以及它能提供哪些帮助。

### 可信平台模块 (Trusted Platform Module)

可信平台模块 (TPM) 是一种安装在服务器硬件上的硬件模块，通过集成的加密密钥来保护硬件安全。在 vSAN 中，TPM 会在本地存储加密密钥，因此当主机启动时，无需通过网络从 KMS 或 NKP 拉取密钥。

如果未安装 TPM 且 NKP/KMS 不可用，则主机将无法挂载其磁盘。实际上，通过 TPM 解密磁盘并挂载磁盘的过程如下。

1. ESXi 主机启动并访问 TPM 获取 KEK
2. ESXi 主机使用 KEK 解密 DEK
3. 可以使用 DEK 挂载磁盘并准备提供服务。

![图片](img_009.webp)

> 您计划使用外部 KMS 服务器在某个 vSAN 数据存储上启用静态数据加密。您认为是否应该将 KMS 服务器部署在计划加密的同一个 vSAN 数据存储上？

### 浅层重加密 (Shallow Rekey)

是指更改与 vSAN 集群关联的 KEK 的过程。vCenter 请求<strong>密钥提供程序 (Key Provider)</strong>生成新的 KEK，随后<strong>密钥提供程序</strong>生成新的 KEK 和 KEK_ID。

### 深层重加密 (Deep Rekey)

此过程与“<strong>浅层重加密 (Shallow Rekey)</strong>”相同，但增加了一个步骤：更改每个设备的 DEK，并使用每个设备的新 DEK 重新加密所有数据。

### vSAN 数据存储加密 vs 虚拟机加密

我经常遇到关于 vSAN 数据存储加密与虚拟机加密之间区别的常见问题。这两项功能在很多方面存在显著差异，下表总结了它们的主要区别。

| <strong>特性/功能</strong> | <strong>vSAN 加密</strong> | <strong>虚拟机加密</strong> |
| --- | --- | --- |
| 使用外部密钥管理服务器 (KMS) | <strong>√</strong> | <strong>√</strong> |
| 按虚拟机加密 | X | √ |
| 整个数据存储加密 | √ | X |
| 静态数据加密 | √ | √ |
| 端到端加密 | X | √ |
| 虚拟机加密方式 | 放置在数据存储上 | 存储策略 |

### 参考资料

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-10099331-92E7-41AF-BCAA-88DB4B4A4B7B.html

https://kb.vmware.com/s/article/2148947

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-37F9636A-7481-4486-AAA9-E0A1A49343A1.html
