---
title: "HCIE-Cloud 云计算运营 - KVM 虚拟化技术"
date: 2021-04-16T20:12:00+08:00
lastmod: 2021-06-28T20:20:00+08:00
categories:
  - "virtualization"
tags: ["华为", "HCIE", "KVM", "虚拟化", "QEMU", "Libvirt"]
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/14668606.html"
---
<strong>参考：</strong>

[https://www.cnblogs.com/qiaoyanlin/p/6888408.html深入浅出](https://www.cnblogs.com/qiaoyanlin/p/6888408.html%E6%B7%B1%E5%85%A5%E6%B5%85%E5%87%BA) kvm qemu libvirt 的说明

## KVM 发展背景

### KVM 发展史

- KVM（Kernel-based Virtual Machine）
  - 开源全虚拟化方案——KVM
    - 支持体系结构：
      - X86、IA64、PowerPC、S390
    - 依赖 x86 硬件支持：Intel VT-X / AMD-V
    - 内核模块，使得 Linux 内核成为 Hypervisor
  - KVM 历史
    - 2006 年 10 月——以色列公司 qumranet 发布 KVM
    - 2006 年 12 月——KVM 合入内核（Linux 2.6.2orc）
      - 2007 年 2 月——Linux2.6.20 正式版发布
    - 2008 年 9 月——红帽收购 KVM
    - 2009 年 9 月——RHEL5.4 开始支持 KVM（同时支持 Xen）
    - 2010 年 11 月——RHEL6.0 仅支持 KVM
  - 云平台对 KVM 支持
    - OpenStack、Eucalyptus、AbiCloud 等同时支持 KVM 和 Xen

### 虚拟化本质

- 分区：
  - 可在单一物理服务器上同时运行多个虚拟机。
- 隔离：
  - 虚拟机之间相互隔离，单个虚拟机之间的故障不会影响其他虚拟机。
- 封装：
  - 整个虚拟机保存在文件中，可通过移动和复制这些文件的形式来移动和复制虚拟机。
- 相对于硬件独立：
  - 无需修改既可以在任何服务器上运行虚拟机。

## KVM 功能简介

### Xen 架构

![图片](img_001.webp)

| 组件 | 功能 |
| --- | --- |
| Xen Hypervisor | 虚拟化监视层 |
| Domain U | 运行在非特权级别的用户虚拟机 |
| Domain 0 | 运行在特权级别的用户虚拟机<br>1. 最先启动的虚拟机<br>2. 管理着其他的用户虚拟机<br>3. 实现 IO 虚拟化，控制 IO 资源（安装了设备驱动） |

### KVM 架构

![图片](img_002.webp)

| 组件 | 功能 |
| --- | --- |
| kvm.ko | 安装在 Linux 内核的模块，可实现 CPU 和内存虚拟化 |
| qemu-kvm | 基于开源的 qemu 改进，可实现 IO 虚拟化 |
| libvirt | 向下对接不同的 Hypervisor，向上提供统一的接口，实现对不同虚拟化平台的纳管 |
| virt-manager | 提供 KVM 的图形化管理界面 |
| virt-viewer | 通过控制台的方式连接虚拟机 |
| virsh | kvm 管理的命令集 |

### KVM/Qemu/Libvirt 的关系

![图片](img_003.webp)

#### 三者关系

- 在所谓的 kvm 技术中，应用到的其实有 2 个东西：Qemu+KVM
  - KVM 负责 cpu 虚拟化+内存虚拟化，实现了 cpu 和内存的虚拟化，但 KVM 不能模拟其他设备；
  - Qemu 是模拟 IO 设备（网卡，磁盘），KVM 加上 Qemu 之后就能实现真正意义上服务器虚拟化。
  - 因为用到了上面两个东西，所以一般都称之为 Qemu-KVM。
- Libvirt 则是调用 KVM 虚拟化技术的接口用于管理的，用 Libvirt 管理方便，直接用 Qemu-KVM 的接口太繁琐。

#### KVM

- KVM 是 Linux 内核的模块，它需要 CPU 的支持，采用硬件辅助虚拟化技术（Intel-VT/AMD-V），内存相关的如 EPT 和 AMD 的 RVI 技术，Guest OS 的 CPU 指令不再经过 Qemu 转译，而是直接运行，大大提高了速度，KVM 通过/dev/kvm 暴露接口，用户态程序可以通过 ioctl 函数来访问这个接口。

#### Qemu

- Qemu 是一个主机上的 VMM，通过动态二进制转换来模拟 CPU，并提供一系列的硬件模型，使得 Guest OS 认为自己和硬件直接打交道，其实是和 Qemu 模拟出的硬件在打交道，Qemu 再将这些指令翻译给真正的硬件进行操作。

#### Qemu-KVM

- Qemu 将 KVM 整合进来，通过 ioctl 调用/dev/kvm 接口，将有关 CPU 指令的部分交由内核模块来做，KVM 负责 CPU 和内存虚拟化，但是 KVM 无法模拟其他设备。Qemu 模拟 IO 设备（网卡、磁盘等），KVM 加上 Qemu 之后才能真正意义上实现服务器虚拟化，整套解决方案就叫做 Qemu-KVM。
- Qemu 模拟其他的硬件会影响这些设备的性能，因此就产生了 pass through 半虚拟化设备，直接将物理设备透传给虚拟机用，提高设备性能。

#### Libvirt

- Libvirt 是用于管理虚拟化平台的开源的 API，后台程序和管理工具。
- Libvirt 是提供了一个方便的方式来管理虚拟机和其他虚拟化功能的软件的集合，如存储和网络接口管理。
- 这些软件包括了一个 API 库，一个守护进程（Libvirtd），和一个命令行实用程序（virsh）
- 可用于纳管 KVM、Xen、VMware ESXi、Qemu 等虚拟化技术。

### KVM - CPU 虚拟化

Native 操作系统对 CPU 的认识与管理达成以下两点共识：

- CPU 资源永远就绪。
- OS 对 CPU 具有最高权限。

引入虚拟化之后出现的问题：

- 如何让多个 VM 之间共享 CPU 资源？
  - 解决：VM 使用 vCPU，Hypervisor 将 vCPU 调度到 pCPU 上运行，实现物理 CPU 资源的分时复用（时间片）。
- 如何模拟 CPU 指令（所有敏感指令）？
  - 解决：硬件辅助虚拟化技术（root-nonroot 间切换）

> 敏感指令：可以读写系统关键资源的指令，绝大多数的敏感指令是属于特权指令，也就是说存在极少数的敏感-非特权指令（CPU 虚拟化漏洞）。
>
> 经典的虚拟化主要使用以下方式：
>
> - 特权-解除：将 Guest OS 运行在非特权级，将 VMM 运行在高特权级（控制系统资源）
> - 陷入-模拟：解除了 Guest OS 的特权后，Guest OS 的大部分指令仍然可直接在硬件上运行，只有当执行到特权指令时，才会陷入 VMM 模拟执行。

![图片](img_004.webp)

硬件辅助虚拟化（Root 与 Non-Root 之间切换）：

- 以 Intel-VT 为例，在 Ring0~Ring3 的基础上，增加了 VMX 模式，其包含 VMXroot 和 VMXnon-root 模式，VMXroot 模式是提供给 VMM 使用的，在该模式下可以调用 VMX 指令集，VMM 用以创建和管理虚拟机。而 VMXnon-root 模式就是虚拟机运行的模式，这种模式不支持 VMX 指令集。

![图片](img_005.webp)

参考：https://www.cnblogs.com/Bozh/p/5757274.html

KVM CPU 虚拟化三种运行模式：

- 用户态模式
- 内核态模式
- 客户模式

VMM 完成 vCPU 和内存的初始化后，通过 ioctl 调用 KVM 的接口，完成虚拟机的创建，并创建一个线程来运行 VM，由于 VM 在前期初始化的时候会设置各种寄存器来帮助 KVM 查找到需要加载的指令的入口（main 函数）。所以线程在调用了 KVM 接口后，物理 CPU 的控制权就交给了 VM。VM 运行在 VMX non-root 模式（Intel-VT 或 AMD-V 提供的一种特殊的 CPU 执行模式）。然后当 VM 执行了特殊指令的时候，将执行权切换到 VMM。VMM 获取 VM 返回，并作处理。如果是 IO 请求，VMM 可以直接读取 VM 并将 IO 操作模拟出来，在 VM 看来，IO 操作的指令是被 CPU 执行的。

虚拟化层的开销：

- VMM 处理开销
- Root 与 Non-Root 切换开销

### KVM - 内存虚拟化

Native 操作系统对内存的认识与管理达成以下两点共识：

- 内存都是从物理地址 0 开始的
- 内存都是连续的

引入虚拟化后出现的问题：

- 从物理地址 0 开始的：物理地址 0 只有一个，无法同时满足所有客户机从 0 开始的需求。
- 地址连续：虽然可以分配连续的物理地址，但是内存使用效率不高，缺乏灵活性。

VMM 需要处理以下两个问题：

- 维护客户机物理地址到宿主机物理地址之间的映射关系。
- 截获虚拟机对客户机物理地址的访问，并根据映射关系转换为宿主机物理地址。

![图片](img_006.webp)

![图片](img_007.webp)

相关技术：

- 内存管理单元 MMU（Memory Management Unit）
- 页表转换缓冲 TLB（Translation Lookaside Buffer）

<strong>MMU 虚拟化</strong>

相关概念：

GVA：Guest Virtual Address，通过 MMU 技术所抽象的客户虚拟地址。

GPA：Guest Physical Address，分配给虚拟机的物理地址。

HVA：Host Virtual Address，通过 MMU 技术所抽象的主机虚拟地址，可以是内存，也可以是硬盘。

HPA：Host Physical Address：主机物理地址。

- 虚拟机内存分配：
  - Guest 的物理内存在 Qemu-KVM 进程虚拟地址空间中
  - Guest 的物理内存页由 Host 按需分配
- MMU 虚拟化（两种）：
  - 软件：Shadow Page Table（影子页表）
  - 硬件：EPT（Intel）

<strong>影子页表</strong>

![图片](img_008.webp)

- Guest Page Table 设为写保护，以保持 Guest Pages Table 与影子页表之间的一致性；
- 如果 Guest PTE 的 Dirty 位未设置，则删除影子 PTE 的可写位。

<strong>EPT/NPT</strong>

![图片](img_009.webp)

- 减少了 VM exits 次数
- 性能比影子页表好
- 将 GPA 转换为 HPA

### KVM - I/O 虚拟化

I/O 虚拟化需要解决两个问题：

- 设备发现：
  - 需要控制各虚拟机能够访问的设备
- 访问截获：
  - 通过 I/O 端口或者 MMIO 对设备的访问
  - 设备通过 DMA 与内存进行数据交换

<strong>全模拟</strong>

- 用软件完全模拟一个特定的设备
  - 保持一样的软件接口，如：PIO、MMIO、DMA、中断等
  - 可以模拟出跟系统中的物理设备不一样的虚拟设备
- 每次 I/O 操作需要多次上下文切换
  - VM < --- > Hypervisor
  - Qemu < --- > Hypervisor
- 软件模拟的设备对不影响虚拟机中的软件栈
  - 原生驱动

<strong>virtio</strong>

- 虚拟出特殊的设备
  - 特殊的设备，包括 VM 中的 Front-end 驱动和主机上的 Back-end 驱动
  - Front-end 和 Back-end 驱动之间的高效通信
- 减少 VM 和主机的数据传输开销
- 高效的标准化 PV Driver
  - 兼容 PCI：设备发现，配置
  - 支持多种虚拟化平台
  - 设备种类：
    - Virtio-blk, virtio-net, virtio-balloon, virtio-console、virtio-scsi、virtio-9p

<strong>vhost</strong>

- vhost-block、vhost-net、vhost-scsi
- 从 VM 来的 io 请求会被直接 map 成 host 上的 bio，可以有效减少虚拟机中的 I/O 的执行，性能更好，前端完全兼容 vhost

<strong>vhost-net</strong>

- virtio 网络后端移到内核中
- 更高效率

## KVM 特性功能

### QoS

- Cgroups 是 Control Groups 的缩写，是 Linux 内核提供的一种可以限制、记录、隔离进程组（Process Groups）所使用的物理资源的机制。
- Cgroups（Control Groups）
  - Linux 内核对进程进行资源控制
    - 设置资源配额，建立分组
    - 将进程加入资源配额分组
  - 价值：虚拟机 QoS 资源配额分组
  - 资源控制类型：
    - CPU 资源（用于控制 Cgroup 中所有进程可以使用的 CPU 时间片）
    - 内存资源（可以设定 Cgroup 中任务使用的内存限制）
    - 磁盘 IO 带宽（基于权重和速度控制磁盘 IO）
    - 网络带宽（控制带宽速度）

### THP

- THP（Transparent Hugepage）
  - 页大小 2MB
    - 提高 tlb 命中率（tlb 每一项访问范围 4k→2M）
    - 减少访问时间（tlb 不命中时 访存次数 4 次→3 次）
    - 申请大内存区，效率更高
    - 访问大内存区，减少页表项大小（提高 cpu cache 效率）
  - 透明
    - 对使用者完全透明，不依赖任何库
    - 兼容 ksm，swap
    - 兼容 EPT/NPT，兼容影子页表

### KSM

- KSM（Kernel Samepages Merging）
  - 扫描内存页面，相同内容页面只读共享
    - 支持普通进程（非虚拟机）
    - 对于 2M 大内存页
    - Windows 零页内存
  - 价值：节省内存，提高虚拟机密度
  - Tradeoff：CPU vs Memory space
    - 扫描内存消耗 CPU
    - 与不启用 KSM 相比：访存稍慢

### Vhost over SR-IOV

![图片](img_010.webp)

### 本地存储热迁移

- 本地存储与 vm 热迁移
  - 虚拟化平台大多支持 VM 热迁移
    - 但要求共享存储支持
  - SAN 等共享存储价格昂贵
  - 许多中小企业没有共享存储环境
- Block migration
  - 2009 年 11 月 kvm-qemu 0.12 由 IBM 加入特性
  - 虚拟机镜像从源主机迁移到目的主机
  - 迁移时间较长
    - 需要同时迁移内存状态和磁盘镜像
    - 存储空间一般比内存大
  - 价值：扩展了虚拟机热迁移的范围
  - 共享存储不再是必要条件
