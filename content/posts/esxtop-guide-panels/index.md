---
title: "ESXTOP 各面板指标详解"
date: 2016-10-25T20:15:45+02:00
lastmod: 2019-06-20T15:25:14+02:00
categories:
  - "virtualization"
tags: ["ESXTOP", "ESXi", "性能", "监控", "VMware"]
aliases:
---
esxtop 可以详细查看 ESXi 如何实时使用资源，它可能是排查 ESXi 主机性能问题最有用的工具。既可以在 ESXi 主机上直接运行（`# esxtop`），也可以在 vMA 等远程系统中运行（`# resxtop`）。

在 vSphere 6.5 中，esxtop 共有 9 个面板，可通过以下快捷键切换：

- **c**：CPU
- **m**：内存
- **v**：磁盘（虚拟机）
- **u**：磁盘（设备）
- **d**：磁盘（适配器）
- **n**：网络
- **i**：中断
- **p**：电源管理
- **x**：vSAN

### CPU 面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | ID | ID | 正在运行的 world ID。world ID 通常会被隐藏，默认显示组 ID；除非使用 `e` 命令展开组。只有单个 world 的组也一样。ID 永远不会与 GID 相同。 |
| B | GID | 组 ID | 正在运行的 world 的组 ID。组有时也被称为资源池（Resource Pool），这与 DRS 集群中配置的资源池没有任何关系。<br><br>按 **N** 可按 GID 列排序。 |
| C | LWID | Leader World ID | Leader World ID，对于虚拟机来说也称为 VMX Cartel ID。LWID 通常是组中第一个启动的 world。 |
| D | NAME | 名称 | world 所属组的名称。名称后面追加的数字就是 LWID。使用 `e` 命令展开组后，会显示各个 world 的名称。 |
| E | NWLD | World 数量 | 组内正在运行的 world 数量。当组作为单个进程运行，或使用 `e` 命令展开组时，NWLD 为 1。 |
| F | %USED | 已用 | world 或组使用的物理 CPU 核心周期百分比。%USED 取决于 CPU 核心运行频率，当标称（额定）频率不同的时候，可能高于或低于 %RUN。配置了更多 vCPU 或 %SYS 使用率较高时，组的值也可能超过 100%。<br>%USED = %RUN + %SYS - %OVRLP<br><br>按 **U** 可按 %USED 列排序。 |
| F | %RUN | 运行 | world 实际运行时间占总调度时间的百分比。%RUN 不包含超线程和系统时间。在启用超线程的服务器上，%RUN 可能是 %USED 的两倍。<br>%RUN 与 %USED 的主要区别是 %RUN 不计入系统时间。 |
| F | %SYS | 系统 | ESXi VMkernel 代表该 world 处理中断及执行其他系统活动所花费的时间百分比。%SYS 较高通常意味着 IO 较高。 |
| F | %WAIT | 等待 | world 处于阻塞或忙等待状态的时间百分比。该百分比也包含 %IDLE。%WAIT 的理论最大值为（NWLD × 100）。数值较高并没有问题，因为空闲时间包含在 %WAIT 中。<br>100% = %WAIT + %RDY + %CSTP + %RUN |
| F | %VMWAIT | 虚拟机等待 | world 处于阻塞状态、等待事件的时间百分比。%VMWAIT 仅适用于 vCPU，或在 VM 组中合并显示。<br>对 vCPU 使用 `e` 命令展开虚拟机后：%WAIT = %VMWAIT + %IDLE + %SWPWT |
| F | %RDY | 就绪 | world 已准备好运行、但在队列中等待调度的时间百分比。即使有大量空闲 CPU 周期，只要 VM 的 CPU 被管理员限制，也可能出现这种情况，此时会显示在 %MLMTD 中。<br>要根据 %RDY 判断 CPU 争用，必须同时考虑 %RDY、%MLMTD 和 vCPU 数量。如果每个 vCPU 的 %RDY - %MLMTD 高于 10%，很可能正在发生 CPU 争用。通常希望 %RDY 接近 0。<br>100% = %RUN + %RDY + %CSTP + %WAIT<br><br>按 **R** 可按 %RDY 列排序。 |
| F | %IDLE | 空闲 | vCPU world 处于空闲循环的时间百分比。%IDLE 仅适用于 vCPU world，其他 world 没有空闲循环，因此 %IDLE 为 0。 |
| F | %OVRLP | 重叠 | 系统服务代表其他 world 执行工作所花费的时间百分比。例如，VM A 正在被调度时，ESXi VMkernel 处理了 VM B 的网络数据包，这部分时间会计入 VM A 的 %OVRLP 和 VM B 的 %SYS。 |
| F | %CSTP | 协同停止 | 虚拟机已准备好运行，但正在等待其他 vCPU 可用所花费的时间百分比。协同取消调度状态仅适用于 SMP 虚拟机。当虚拟机工作负载没有均衡使用 vCPU 时，CPU 调度器可能让 vCPU 进入该状态。例如，一台 2 vCPU 的虚拟机运行不支持 SMP 的应用，一个 vCPU 使用率 100%，另一个为 0%。此时调度器会惩罚该 VM，以减少其他虚拟机的资源短缺。这部分时间体现为 %CSTP。 |
| F | %MLMTD | 最大限制 | world 已准备好运行，但若调度就会违反资源池或虚拟机 CPU 限制，因此被故意不调度的时间百分比。%MLMTD 时间包含在 %RDY 中。如果该值不为 0，说明虚拟机被管理员限制了。 |
| F | %SWPWT | 交换等待 | world 等待 VMkernel 交换内存所花费的时间百分比。%SWPWT 时间包含在 %WAIT 中。如果 %SWPWT 大于 0，说明 VMkernel 正在把虚拟机内存交换到磁盘，这会对整体性能产生很大的负面影响。交换可能由内存过度超额分配，或资源池/虚拟机上配置了内存限制引起。 |
| G | SWTCH/s | 切换/秒 | 每秒 world 切换次数。当 CPU 从一个 world 切换到另一个 world 执行时，就会发生上下文切换。 |
| G | MIG/s | 迁移/秒 | 每秒迁移次数。为了负载均衡，world 可以从忙碌的 pCPU 迁移到负载较低的 pCPU。 |
| G | QEXP/s | 时间片到期/秒 | 每秒时间片到期次数。当前运行的 world 分配的时间片用完后就会发生。通常 world 会在当前时间片（50ms）用完之前就进入 WAIT 状态。 |
| G | WAKE/s | 唤醒/秒 | 每秒 world 唤醒次数。当 world 状态从 WAIT 变为 READY 时即为唤醒。 |
| H | AMIN | 分配下限 | 资源池、虚拟机或 world 的预留属性。值为 0 表示没有预留。 |
| H | AMAX | 分配上限 | 资源池、虚拟机或 world 的限制属性。值为 -1 表示不限制。 |
| H | ASHRS | 分配份额 | 资源池、虚拟机或 world 的份额属性。默认份额为 -4（高）、-3（普通）、-2（低）。配置自定义份额时会显示具体数值。 |
| H | AMLMT | 下限受限 | 未公开的参数。 |
| H | AUNITS | 分配单位 | 分配单位（虚拟机为 MHz）。 |
| I | %LAT_C | CPU 延迟 | 资源池/world 已准备好运行，但因 CPU 资源争用而未被调度的时间百分比。 |
| I | %LAT_M | 内存延迟 | 资源池/world 已准备好运行，但因内存资源争用而未被调度的时间百分比。 |
| I | %DMD | 需求 | CPU 需求百分比，表示过去 1 分钟内的平均活动 CPU 负载。 |
| I | EMIN | 有效下限 | 资源争用时的有效最低 CPU 分配。即虚拟机竞争资源时，该 world 将获得的 MHz 数。 |
| I | TIMER/s | 定时器/秒 | 该 world 的定时器频率。 |
| I | AFFINITY_BIT_MASK | 亲和性掩码 | 显示该 world 当前调度亲和性的位掩码。 |
| I | CPU | CPU | resxtop（或 esxtop）获取该信息时，world 正在运行的物理或逻辑处理器。 |
| I | HTSHARING | 超线程共享 | 当前超线程配置。 |
| I | HTQ | 超线程隔离 | 指示该 world 当前是否被隔离。N 表示否，Y 表示是。 |
| J | POWER | 功耗（瓦） | 虚拟机当前的 CPU 功耗（瓦）。使用量根据电源提供的数值计算。 |

### 内存面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | ID | ID | 实际 world ID 会被隐藏，显示的是组 ID。由于内存面板中无法展开组，因此看不到真实的 world ID。 |
| B | GID | 组 ID | 正在运行的 world 的组 ID。组有时也被称为资源池，与 DRS 集群中配置的资源池没有关系。<br><br>按 **N** 可按 GID 列排序。 |
| C | LWID | Leader World ID | Leader World ID，对于虚拟机来说也称为 VMX Cartel ID。LWID 通常是组中第一个启动的 world。 |
| D | NAME | 名称 | world 所属组的名称。名称后面追加的数字是 LWID。虚拟机名称后面不追加数字。 |
| E | NWLD | World 数量 | 组内正在运行的 world 数量。组作为单个进程运行时，NWLD 为 1。 |
| F | AMIN | 分配下限 | 资源池、虚拟机或 world 的预留属性。值为 0 表示没有预留。 |
| F | AMAX | 分配上限 | 资源池、虚拟机或 world 的限制属性。值为 -1 表示不限制。 |
| F | ASHRS | 分配份额 | 资源池、虚拟机或 world 的份额属性。默认份额为 -4（高）、-3（普通）、-2（低）。配置自定义份额时会显示具体数值。 |
| F | AMLMT | 下限受限 | 未公开的参数。 |
| F | AUNITS | 分配单位 | 分配单位（虚拟机为 KB）。 |
| G | NHN | NUMA 主节点 | 资源池或虚拟机当前的主节点。该统计仅适用于 NUMA 系统。如果虚拟机没有主节点，则显示短横线（-）。虚拟机只在其主节点内的处理器上运行，新分配的内存也来自主节点。当虚拟机的 vCPU 数量超过每个物理插槽的核心数时，可以有多个主节点。 |
| G | NMIG | NUMA 重平衡计数增量 |  |
| G | NRMEM | NUMA 远程内存（MB） | 分配给虚拟机的远程内存量。 |
| G | NLMEM | NUMA 本地内存（MB） | 分配给虚拟机的本地内存量。 |
| G | N%L | NUMA 本地占比 | 分配给虚拟机的本地内存百分比，通常应接近 100%。NUMA 本地性差的一个原因可能是虚拟机配置的内存超过每个处理器可用的内存量。访问远程内存会增加延迟。 |
| H | MEMSZ | 内存大小（MB） | 分配给虚拟机的物理内存量，也就是虚拟机配置的内存大小。<br>MEMSZ = GRANT + MCTLSZ + SWCUR + 未使用部分<br><br>按 **M** 可按 MEMSZ 列排序。 |
| H | GRANT | 已授予内存（MB） | 映射到虚拟机的物理内存量。如果 GRANT 小于 MEMSZ，可能是客户机从未使用全部配置内存，或者部分内存已被 balloon 驱动回收。 |
| H | CNSM | 已消耗内存（MB） | 虚拟机已消耗的内存量。当前消耗的内存等于虚拟机客户机操作系统正在使用的内存量，不包括透明页共享和内存压缩节省的内存量。 |
| H | SZTGT | 目标大小（MB） | 计划分配的物理内存量。SZTGT 可能高于 MEMSZ，因为它包含虚拟机开销内存。 |
| H | TCHD | 已触及内存（MB） | 虚拟机最近使用（读或写）的物理内存量。已触及内存是工作集的估算值，表示虚拟机使用内存的活跃程度，类似于客户机操作系统报告的活动内存。 |
| H | TCHD_W | 已触及写入内存（MB） | 虚拟机最近写入的物理内存量。 |
| I | %ACTV | 活动估算 | 活动客户机物理内存百分比，当前值。 |
| I | %ACTVS | 慢速活动估算 | 活动客户机物理内存百分比，慢速移动平均。 |
| I | %ACTVF | 快速活动估算 | 活动客户机物理内存百分比，快速移动平均。 |
| I | %ACTVN | 下次活动估算 | 活动客户机物理内存百分比，预测下一次采样时的 %ACTVF。 |
| J | MCTL? | 是否启用 balloon | 是否安装了内存 balloon 驱动。N 表示否，Y 表示是。balloon 驱动是 VMware Tools 的一部分。 |
| J | MCTLSZ | balloon 回收内存（MB） | 通过 balloon 从虚拟机回收的物理内存量。为了降低主机内存压力，balloon 驱动会在虚拟机内部膨胀，把物理内存释放给其他虚拟机。balloon 对性能的影响较小，因此比交换更优先使用。配置了内存限制（AMAX）也可能触发 balloon。 |
| J | MCTLTGT | balloon 目标内存（MB） | ESXi 系统尝试通过 balloon 从虚拟机回收的物理内存量。 |
| J | MCTLMAX | balloon 最大内存（MB） | balloon 驱动最多可回收的客户机物理内存量。 |
| K | SWCUR | 已交换内存（MB） | 该虚拟机当前使用的交换空间量。 |
| K | SWTGT | 交换目标（MB） | ESXi 主机期望该虚拟机交换使用量达到的目标值。 |
| K | SWR/s | 交换读取（MB/s） | ESXi 主机从磁盘换入虚拟机内存的速率。 |
| K | SWW/s | 交换写入（MB/s） | ESXi 主机把虚拟机内存换出到磁盘的速率。 |
| L | LLSWR/s | 主机缓存读取（MB/s） | 从主机缓存读取内存的速率。启用主机缓存后，ESXi 主机可以交换到本地 SSD，而不是虚拟机数据存储，从而显著降低交换带来的影响。 |
| L | LLSWW/s | 主机缓存写入（MB/s） | 向主机缓存写入内存的速率。启用主机缓存后，ESXi 主机可以交换到本地 SSD，而不是虚拟机数据存储，从而显著降低交换带来的影响。 |
| M | CPTRD | 检查点读取（MB） | 从检查点文件读取的数据量。虚拟机从挂起状态恢复时会读取检查点文件。 |
| M | CPTTGT | 检查点目标（MB） | 检查点文件的大小。虚拟机挂起时使用检查点文件。 |
| N | ZERO | 零页（MB） | 被清零的虚拟机物理页面大小。零页就是内容全为零的内存页，便于进行页共享。 |
| N | SHRD | 共享内存（MB） | 共享的客户机物理内存量。 |
| N | SHRDSVD | 共享节省（MB） | 因页共享而节省的物理内存量。 |
| N | COWH | 写时复制提示（MB） | 用于页共享的客户机物理提示页数量。 |
| O | OVHDUW | 用户态开销（MB） | 为 vmx 用户 world 预留的开销内存量。 |
| O | OVHD | 开销内存（MB） | 虚拟机当前消耗的开销内存量。 |
| O | OVHDMAX | 最大开销内存（MB） | 为整个虚拟机预留的开销内存量。 |
| P | MCMTTGT | 最小提交目标（MB） |  |
| P | CMTTGT | 提交目标（MB） |  |
| P | CMTCHRG | 已计费提交（MB） |  |
| P | CMTPPS | 每份共享的提交页数 |  |
| Q | CACHESZ | 压缩内存（MB） | 该虚拟机当前压缩内存的大小。 |
| Q | CACHEUSD | 已用压缩内存（MB） | 已使用的压缩内存缓存。 |
| Q | ZIP/s | 压缩速率（MB/s） | 每秒压缩的内存量。 |
| Q | UNZIP/s | 解压速率（MB/s） | 每秒解压的内存量。 |

### 磁盘（虚拟机）面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | ID | ID | 虚拟 SCSI 磁盘 ID。通常会被隐藏并显示组 ID，除非使用 `e` 命令展开组。它与 vscsiStats 使用的 ID 相同。 |
| B | GID | 组 ID | 虚拟机的组 ID。 |
| C | VMNAME | 虚拟机名称 | 虚拟机的显示名称。<br><br>按 **N** 可按 VMNAME 列排序。 |
| D | VDEVNAME | 虚拟设备名称 | VSCSI 设备名称。仅在使用 `e` 命令展开组后显示。 |
| E | NVDISK | 虚拟磁盘数量 | VSCSI 设备数量。 |
| F | CMDS/s | 命令/秒 | 每秒发出的命令数。 |
| F | READS/s | 读取/秒 | 每秒发出的读取命令数。<br><br>按 **r** 可按 READS/s 列排序。 |
| F | WRITES/s | 写入/秒 | 每秒发出的写入命令数。<br><br>按 **w** 可按 WRITES/s 列排序。 |
| F | MBREAD/s | 读取（MB/s） | 每秒读取的 MB 数。<br><br>按 **R** 可按 MBREAD/s 列排序。 |
| F | MBWRTN/s | 写入（MB/s） | 每秒写入的 MB 数。<br><br>按 **T** 可按 MBWRTN/s 列排序。 |
| G | LAT/rd | 读取延迟 | 每次读取的平均延迟（毫秒）。 |
| H | LAT/wr | 写入延迟 | 每次写入的平均延迟（毫秒）。 |

### 磁盘（设备）面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | DEVICE | 设备 | 存储设备的名称。 |
| B | PATH/WORLD/PARTITION | 路径/World/分区 ID | 仅在使用 `e`（磁盘 World 统计）、`P`（磁盘路径统计）或 `t`（磁盘分区统计）展开时可见。 |
| C | NPH | 路径数量 | 到达存储设备的路径数量。 |
| C | NWD | World 数量 | 正在使用该存储设备的 world 数量。使用 `e` 命令展开设备可显示各 world 的统计信息。 |
| C | NPN | 分区数量 | 存储设备上的分区数量。 |
| D | SHARES | 份额 | 份额数量。仅在使用 `e`（磁盘 World 统计）命令展开设备时显示。 |
| E | BLKSZ | 块大小（字节） | 物理设备的块大小，单位字节。 |
| E | NUMBLKS | 块数量 | 设备的块数量。 |
| F | DQLEN | 设备队列深度 | 存储设备当前的队列深度。 |
| F | WQLEN | World 队列深度 | world 队列深度，即该 world 允许拥有的 ESXi VMkernel 活动命令最大数量。这是该 world 针对每个设备的最大值，仅当对应设备展开到 world 时有效。 |
| F | ACTV | 活动命令 | ESXi VMkernel 中当前处于活动状态的命令数。该统计仅适用于 world 和设备。 |
| F | QUED | 排队命令 | ESXi VMkernel 中当前排队的命令数。该统计仅适用于 world 和设备。 |
| F | %USD | 已用百分比 | ESXi VMkernel 活动命令占队列深度的百分比。该统计仅适用于 world 和设备。 |
| F | LOAD | 负载 | ESXi VMkernel 活动命令数与排队命令数之和与队列深度的比值。该统计仅适用于 world 和设备。 |
| G | CMDS/s | 命令/秒 | 每秒发出的命令数。 |
| G | READS/s | 读取/秒 | 每秒发出的读取命令数。 |
| G | WRITES/s | 写入/秒 | 每秒发出的写入命令数。 |
| G | MBREAD/s | 读取（MB/s） | 每秒读取的 MB 数。 |
| G | MBWRTN/s | 写入（MB/s） | 每秒写入的 MB 数。 |
| H | RESV/s | 保留/秒 |  |
| H | CONS/s | 冲突/秒 |  |
| I | DAVG/cmd | 平均驱动耗时（毫秒/命令） | 发送到设备的每条命令的平均响应时间（毫秒）。DAVG 是 GAVG 的一部分。 |
| I | KAVG/cmd | 平均内核耗时（毫秒/命令） | 命令在 VMkernel 中花费的时间。KAVG 是 GAVG 的一部分。 |
| I | GAVG/cmd | 平均客户机耗时（毫秒/命令） | 客户机操作系统感知到的响应时间，计算公式为：DAVG + KAVG = GAVG。 |
| I | QAVG/cmd | 平均队列耗时（毫秒/命令） | 每条命令的平均队列延迟（毫秒）。 |
| J | DAVG/rd | 平均驱动读取耗时（毫秒/次） | 每次读取操作的设备驱动平均延迟（毫秒）。 |
| J | KAVG/rd | 平均内核读取耗时（毫秒/次） | 每次读取操作的 ESXi VMkernel 平均延迟（毫秒）。 |
| J | GAVG/rd | 平均客户机读取耗时（毫秒/次） | 每次读取操作的客户机操作系统平均延迟（毫秒）。 |
| J | QAVG/rd | 平均队列读取耗时（毫秒/次） | 每次读取操作的平均队列延迟（毫秒）。 |
| K | DAVG/wr | 平均驱动写入耗时（毫秒/次） | 每次写入操作的设备平均延迟（毫秒）。 |
| K | KAVG/wr | 平均内核写入耗时（毫秒/次） | 每次写入操作的 ESXi VMkernel 平均延迟（毫秒）。 |
| K | GAVG/wr | 平均客户机写入耗时（毫秒/次） | 每次写入操作的客户机操作系统平均延迟（毫秒）。 |
| K | QAVG/wr | 平均队列写入耗时（毫秒/次） | 每次写入操作的平均队列延迟（毫秒）。 |
| L | FCMDS/s | 失败命令/秒 |  |
| L | FREAD/s | 失败读取/秒 |  |
| L | FWRITE/s | 失败写入/秒 |  |
| L | FMBRD/s | 失败读取字节/秒 |  |
| L | FMBWR/s | 失败写入字节/秒 |  |
| L | FRESV/s | 失败保留/秒 |  |
| L | ABRTS/s | 中止/秒 | 每秒中止的命令数。 |
| L | RESETS/s | 重置/秒 | 每秒重置的命令数。 |
| M | PAECMD/s | PAE 命令/秒 | 每秒 PAE 命令数。该统计仅适用于路径。 |
| M | PAECP/s | PAE 复制/秒 | 每秒 PAE 复制次数。该统计仅适用于路径。 |
| N | SPLTCMD/s | 拆分命令/秒 | 每秒拆分命令数。该统计仅适用于路径。 |
| N | SPLTCP/s | 拆分复制/秒 | 每秒拆分复制次数。该统计仅适用于路径。 |
| O | CLONE_RD | VAAI Clone 读取 |  |
| O | CLONE_WR | VAAI Clone 写入 |  |
| O | CLONE_F | VAAI Clone 失败 |  |
| O | MBC_RD/s | Clone 读取（MB/s） |  |
| O | MBC_WR/s | Clone 写入（MB/s） |  |
| O | ATS | Atomic Test and Set |  |
| O | ATSF | Atomic Test and Set 失败 |  |
| O | ZERO | 清零 |  |
| O | ZERO_F | 清零失败 |  |
| O | MBZERO/s | 清零（MB/s） |  |
| O | DELETE | 删除 |  |
| O | DELETE_F | 删除失败 |  |
| O | MBDEL/s | 删除（MB/s） |  |
| P | CAVG/suc | Clone 平均成功延迟（ms/次） |  |
| P | CAVG/f | Clone 平均失败延迟（ms/次） |  |
| P | AAVG/suc | ATS 平均成功延迟（ms/次） |  |
| P | AAVG/f | ATS 平均失败延迟（ms/次） |  |
| P | ZAVG/suc | Zero 平均成功延迟（ms/次） |  |
| P | ZAVG/f | Zero 平均失败延迟（ms/次） |  |

### 磁盘（适配器）面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | ADAPTR | 适配器 |  |
| B | PATH | 路径 |  |
| C | NPTH | 路径数量 |  |
| D | AQLEN | 适配器队列深度 |  |
| E | CMDS/s | 命令/秒 |  |
| E | READS/s | 读取/秒 |  |
| E | WRITES/s | 写入/秒 |  |
| E | MBREAD/s | 读取（MB/s） |  |
| E | MBWRTN/s | 写入（MB/s） |  |
| F | RESV/s | 保留/秒 |  |
| F | CONS/s | 冲突/秒 |  |
| G | DAVG/cmd | 平均驱动耗时（毫秒/命令） |  |
| G | KAVG/cmd | 平均内核耗时（毫秒/命令） |  |
| G | GAVG/cmd | 平均客户机耗时（毫秒/命令） |  |
| G | QAVG/cmd | 平均队列耗时（毫秒/命令） |  |
| H | DAVG/rd | 平均驱动读取耗时（毫秒/次） |  |
| H | KAVG/rd | 平均内核读取耗时（毫秒/次） |  |
| H | GAVG/rd | 平均客户机读取耗时（毫秒/次） |  |
| H | QAVG/rd | 平均队列读取耗时（毫秒/次） |  |
| I | DAVG/wr | 平均驱动写入耗时（毫秒/次） |  |
| I | KAVG/wr | 平均内核写入耗时（毫秒/次） |  |
| I | GAVG/wr | 平均客户机写入耗时（毫秒/次） |  |
| I | QAVG/wr | 平均队列写入耗时（毫秒/次） |  |
| J | FCMDS/s | 失败命令/秒 |  |
| J | FREAD/s | 失败读取/秒 |  |
| J | FWRITE/s | 失败写入/秒 |  |
| J | FMBRD/s | 失败读取字节/秒 |  |
| J | FMBWR/s | 失败写入字节/秒 |  |
| J | FRESV/s | 失败保留/秒 |  |
| J | ABRTS/s | 中止/秒 |  |
| J | RESETS/s | 重置/秒 |  |
| K | PAECMD/s | PAE 命令/秒 |  |
| K | PAECP/s | PAE 复制/秒 |  |
| L | SPLTCMD/s | 拆分命令/秒 |  |
| L | SPLTCP/s | 拆分复制/秒 |  |

### 网络面板

| 按键 | 指标 | 名称 | 说明 |
| --- | --- | --- | --- |
| A | PORT-ID | 端口 ID | 虚拟交换机上使用的端口 ID。例如使用 pktcap-uw 进行网络抓包时会用到该 ID。<br><br>按 **N** 可按 PORT-ID 列排序。 |
| B | UPLINK | 是否上联 | 该虚拟交换机端口是否为物理上联端口。N 表示否，Y 表示是。 |
| C | UP | 链路是否 Up | Y 表示对应链路已启用，N 表示未启用。仅上联端口可见。 |
| C | SPEED | 链路速率（Mb/s） | 链路速率，单位 Mbps。仅上联端口可见。 |
| C | FDUPLX | 是否全双工 | Y 表示对应链路工作在全双工模式，N 表示否。仅上联端口可见。 |
| D | USED-BY | 使用者 | 指示虚拟交换机端口连接了什么设备。可以是虚拟机网卡、VMkernel 端口（vmk#）、物理网卡（vmnic#）或用于健康检查的端口（Shadow of vmnic#）。 |
| E | TEAM-PNIC | 上联物理网卡名称 | 对应设备正在使用的物理网卡。该信息对网络排错很有帮助。 |
| F | DNAME | 设备名称 | 虚拟交换机名称。标准交换机显示显示名称，分布式交换机显示 DvsPortset-#。 |
| G | PKTTX/s | 发送包/秒 | 每秒发送的数据包数。<br><br>按 **t** 可按 PKTTX/s 列排序。 |
| H | MbTX/s | 发送速率（Mb/s） | 每秒发送的兆比特数。<br><br>按 **T** 可按 MbTX/s 列排序。 |
| I | PSZTX | 平均发送包大小（字节） | 发送数据包的平均字节数。 |
| J | PKTRX/s | 接收包/秒 | 每秒接收的数据包数。<br><br>按 **r** 可按 PKTRX/s 列排序。 |
| K | MbRX/s | 接收速率（Mb/s） | 每秒接收的兆比特数。<br><br>按 **R** 可按 MbRX/s 列排序。 |
| L | PSZRX | 平均接收包大小（字节） | 接收数据包的平均字节数。 |
| M | %DRPTX | 发送丢包率 | 发送数据包被丢弃的百分比。 |
| N | %DRPRX | 接收丢包率 | 接收数据包被丢弃的百分比。 |
| O | ACTN/s | 投递动作/秒 | 每秒投递的 VMkernel 动作数。这是 VMware 内部计数器，没有进一步文档说明。 |
| P | PKTTXMUL/s | 发送组播包/秒 | 每秒发送的组播数据包数。 |
| P | PKTRXMUL/s | 接收组播包/秒 | 每秒接收的组播数据包数。 |
| Q | PKTTXBRD/s | 发送广播包/秒 | 每秒发送的广播数据包数。 |
| Q | PKTRXBRD/s | 接收广播包/秒 | 每秒接收的广播数据包数。 |
