---
title: "mlxlink、ethtool、mlnx_qos、rdma、lspci、devlink：一份带使用场景的工具说明书"
date: 2026-11-05T07:59:00
categories:
  - "network"
  - "linux"
  - "tools"
tags: ["RoCE", "RDMA", "mlxlink", "ethtool", "mlnx_qos", "lspci", "devlink", "算力网络"]
params:
aliases:
  - "/posts/mlxlink-ethtool-mlnx_qos-rdma-lspci-devlink-工具说明书/"
---
## 00 凭什么它们“出镜率”最高

一台 AI 服务器上，网卡突然变慢。

有人先敲 ethtool -S。

有人先跑 mlxlink。

有人盯着 rdma link 里的 ACTIVE，认为 RDMA 没问题。

还有人看到 devlink health 没报警，就直接宣布硬件健康。

这些命令都没有错。

错的是：让一个工具回答了它根本回答不了的问题。

同一张 ConnectX 网卡，在 Linux 里同时拥有多种身份：它是一个 PCIe 设备，是一个固件管理对象，是一个 Ethernet netdev，是一个 RDMA device，还可能带着 PF、VF、SF、representor 和 eSwitch。

工具不同，看到的“网卡”就不同。

当 NCCL AllReduce 变慢时，真正的问题可能在光模块、PCIe、QoS 分类、QP、固件健康，也可能只是 NCCL 根本没走你正在看的那张卡。

所以，这篇文章不打算逐项翻译 --help。

我们只回答两个问题：

什么现场先用什么工具？它能证明到哪一步？

先纠正一个常见拼写：实际命令是 mlnx_qos，不是 mnlx_qos。正文统一使用正确命令。

> 工具不是越多越好。真正重要的是：每条命令都要对应一个待证伪的假设。

![](img_001.webp)

## 01 六个工具分别在哪一层

| 工具 | 它主要看什么 | 最适合回答的问题 | 不能单独证明什么 |
| --- | --- | --- | --- |
| mlxlink | 端口、SerDes、模块、线缆、FEC 等物理信息 | 链路为什么降速、误码、flap | RDMA QP、NCCL 路径、交换机拥塞 |
| ethtool | netdev、驱动、队列、模块与网卡统计 | 哪个网口在收发、哪些 counter 增长 | GPU 数据一定走该口、counter 一定是根因 |
| mlnx_qos | 本机优先级、TC、PFC、ETS、trust | RoCE 流量是否进入预期优先级和 TC | 交换机 ECN 阈值、端到端无损是否正确 |
| rdma | RDMA device、port、QP、资源、统计 | RDMA 设备是否存在、QP 是否异常堆积 | 光模块健康、PCIe 带宽、端到端性能 |
| lspci | PCIe 枚举、驱动、拓扑、链路能力与状态 | 网卡是否降成较低速率或较窄宽度 | RoCE QoS、RDMA 可达、NCCL 算法选择 |
| devlink | 设备级信息、固件、eSwitch、health reporter | 固件/驱动健康、PF/VF/eSwitch 状态 | 光路质量、交换机队列、业务性能 |

如果 mlxlink 看到模块温度过高，它可以支持“物理链路存在风险”，但不能直接证明 AllReduce 变慢就是它造成的。

还要把异常发生时间、错误增量、异常 rail 流量和 NCCL P99 对齐。

反过来，rdma link show 显示端口 ACTIVE，只能说明本机 RDMA 端口处于可用状态。它不代表远端 GID 正确，不代表 QP 建连成功，更不代表 400G 链路能跑到预期平台带宽。

因此，工具之间不是替代关系，而是证据拼图。

在真正排障前，建议先做一件经常被忽略的事：

把六套名字对齐。

同一块物理网卡，在不同命令里可能分别叫：

```text
PCI BDF：0000:3b:00.0
netdev：enp59s0f0np0
RDMA device：mlx5_2
RDMA link：mlx5_2/1
MST device：/dev/mst/mt4129_pciconf0
devlink device：pci/0000:3b:00.0
```

如果这张映射表没做，后面的 counter 很可能看对了数字，却看错了设备。

可以从 netdev 反查 BDF：

```bash
ethtool -i <netdev>
readlink -f /sys/class/net/<netdev>/device
```

再从 RDMA 侧确认关联：

```bash
rdma link show
ls -l /sys/class/infiniband/<rdma_dev>/device/net/
```

最后用 mst status -v、lspci -Dnnk 和 devlink dev show 交叉核对。

这一步在 SR-IOV 环境尤其重要。

PF、VF、representor 和物理端口不是简单的一对一命名关系。Pod 里看到的 VF netdev，对应的是 VF 的 PCI function；宿主机上的 representor 则是 eSwitch 里那个 vport 的控制面入口。

若把 representor 的统计当成物理口线速，或者拿 PF 的 BDF 去解释 VF 的驱动状态，结论很容易错位。

多 rail 服务器还应该把这张映射继续扩展到 GPU、NUMA、交换机端口和 rail 编号：

```text
GPU → HCA → RDMA port → netdev → PCI BDF → NUMA → Leaf port → rail
```

后续无论看到 FEC、PFC、QP 还是 firmware syndrome，都能落回同一条物理路径。

> 先确定问题属于哪一层，再选工具；不要先打开工具，再从输出里寻找一个像根因的数字。

![](img_002.webp)

## 02 mlxlink：链路亮绿灯，但你怀疑“物理上并不健康”

mlxlink 属于 NVIDIA Firmware Tools（MFT）。它更靠近网卡固件、端口和 SerDes，适合看链路模式、速率、FEC、模块信息以及设备支持的物理诊断数据。

典型使用场景是：

- 端口反复 down/up；
- 400G 端口只协商到 200G；
- ib_write_bw 只有某个方向慢；
- FEC corrected 持续增长；
- 怀疑模块温度、光功率或线缆质量；
- 同批次八条 rail 中，只有一条长期偏低。

先识别设备。

不同版本既可能使用 MST 设备，也可能接受 PCI BDF，现场应以 mlxlink --help 和 MFT 版本为准。

```bash
mst status
mlxlink -d /dev/mst/<device>
mlxlink -d /dev/mst/<device> --show_module
mlxlink -d /dev/mst/<device> --show_counters
```

有的版本还支持 FEC 直方图、SerDes 参数、眼图或 margin scan。

但这些能力与网卡代际、端口类型、固件和 MFT 版本有关，不能把某一代设备的参数机械复制到所有现场。

看 mlxlink，最容易犯的错是只看 State: Active。

链路 Up 只说明当前完成了链路训练。

它不说明误码斜率为零，也不说明光功率有足够裕量，更不说明高负载下不会发生 FEC 压力和链路恢复。

比如，rail3 的 Link 一直是 Up，但在30秒大流量测试期间，corrected codeword 快速增长，模块温度明显高于另外七条 rail，同时该方向带宽下跌。

这比一张“Link Up 截图”有价值得多。

这里要区分 corrected 和 uncorrectable。

corrected 表示 FEC 仍把错误纠正回来了，不等于业务已经丢包；但如果它在相同负载和相同时间窗口内远高于同类端口，说明链路裕量可能正在恶化。

uncorrectable、symbol error 或 link recovery 增长，则风险更直接。

正确姿势不是死背一个绝对阈值，而是比较：

```text
测试前后增量
+ 相同时间窗口
+ 相同速率和负载
+ 同批次好口对照
+ 正反方向对照
```

为什么一定要做正反方向对照？

因为链路问题可能只影响一个方向。

例如，A 侧模块的 Tx 光功率偏低，可能表现为 A→B 慢；B→A 却正常。如果只跑一次单向测试，很容易把方向性物理问题误判成“偶发抖动”。

mlxlink 也不是只读玩具。

某些参数能够改端口状态、FEC、速率或执行更主动的诊断，可能造成链路中断。生产排障应先采集，修改命令必须经过变更评估。

> mlxlink 最擅长证明“物理链路有没有异常迹象”，但它不能越过 PCIe、QoS 和 RDMA，直接替 NCCL 宣布根因。

![](img_003.webp)

## 03 ethtool：你要知道“这个 Linux 网口到底发生了什么”

如果说 mlxlink 更像物理层显微镜，那么 ethtool 更像 Ethernet netdev 的综合仪表盘。

它面向的是 eth0、enp65s0f0np0 这样的网络接口，而不是 mlx5_0 这样的 RDMA device。

最常用的一组命令是：

```bash
ethtool <netdev>          # 速率、双工、Link 等基础状态
ethtool -i <netdev>       # 驱动、固件、bus-info
ethtool -S <netdev>       # 标准及驱动自定义统计
ethtool -m <netdev>       # 模块 EEPROM 与诊断信息
ethtool -a <netdev>       # pause 参数
ethtool --show-fec <netdev>      # FEC 配置/状态
ethtool -l <netdev>       # channel 数
ethtool -g <netdev>       # ring 参数
```

它最适合三个现场：

### 场景一：确认 NCCL 测试期间到底哪张网卡在跑

测试前后采集每个 netdev 的 Tx/Rx bytes 增量。

如果总 busbw 很高，但 rail6 的字节增量只有其他 rail 的一半，就说明“总带宽正常”正在掩盖 rail 不均衡。

注意，这仍不能单独证明 NCCL channel 如何映射。

它只能证明测试窗口内这个接口有多少流量，需要再和 NCCL 日志、HCA 选择与 GPU-NIC 亲和对应。

### 场景二：寻找错误和拥塞反馈线索

驱动统计中可能出现：

- 丢包
- discard
- FEC
- pause
- ECN/CNP
- PCIe
- 队列相关 counter

但字段名会随驱动、固件与网卡代际变化。

因此不要写一个脚本，只要匹配到 drop 就自动判故障。

某些 counter 是累计历史，某些是事件次数，某些按包计数，某些按持续时间计数。

先查驱动文档，再看增量和业务后果。

例如，看到 CNP 增长，最多只能说明收到过拥塞反馈。

它不能单独证明：

- 当前性能下降由拥塞导致；
- 反馈发生在当前测试窗口；
- 反馈来自正在分析的 rail；
- PFC 已经扩散；
- DCQCN 参数一定错误。

必须把它与交换机出口队列、CE 标记、PFC 增量、NCCL 带宽和 P99 放到同一时间线上。

### 场景三：确认驱动、固件与 PCI 地址映射

ethtool -i 中的 bus-info 可以把 netdev 映射回 PCI BDF。

后面运行 lspci、devlink 时，这个 BDF 就是贯穿不同工具的“身份证号”。

还要避免把 ethtool -a 的全局 PAUSE 与 PFC 混为一谈。

普通 PAUSE 作用于整条链路。

PFC 按优先级暂停。

RoCE 设计通常关心的是目标无损优先级是否启用 PFC，以及该流量是否真的被分类到该优先级。

这个问题要继续交给 mlnx_qos 和交换机队列验证。

> ethtool 的强项是把 netdev 的状态、流量和 counter 摊开；它提供线索，但累计 counter 本身从来不是根因。

![](img_004.webp)

## 04 mlnx_qos：DSCP 写对了，为什么 RoCE 仍可能进错队列

mlnx_qos 是本机 QoS 配置和检查工具。

它直接与驱动交互，可以集中展示或配置：

- priority
- TC
- PFC
- ETS
- rate limit
- DCBX control mode
- trust state

它讨论的是 Ethernet/RoCE 主机 QoS。

若端口运行在 Native InfiniBand 模式，底层依靠 SL、VL、credit 和 Fabric 路由，不应套用 Ethernet 的 PFC/ECN 模型，也不应拿 mlnx_qos 作为 IB Fabric 的验收工具。

先做只读检查：

```bash
mlnx_qos -i <netdev>
```

重点看六件事：

- DCBX 是 firmware controlled 还是 OS controlled；
- trust 使用 PCP 还是 DSCP；
- DSCP 到 priority 的映射；
- priority 到 TC 的映射；
- 哪些 priority 启用了 PFC；
- TC 使用 strict、ETS 还是其他设备默认策略。

为什么要看完整链条？

因为“包里写了 DSCP 26”与“它进入无损队列”之间，并没有天然等号。

实际逻辑更接近：

```text
应用/NCCL设置流量字段
→ 网卡按 PCP 或 DSCP 信任
→ 映射到 priority
→ priority 映射到 TC
→ 该 priority 是否启用 PFC
→ 交换机是否使用一致分类
```

中间任何一环错了，包都可能进入 best-effort 队列。

还有一个常见混淆：

IPv4 ToS 或 IPv6 Traffic Class 字段一共 8 bit，高 6 bit 是 DSCP，低 2 bit 是 ECN。

某些应用参数填写的是整个 8 bit 字段，不是单纯的 DSCP 十进制值。

如果工程师把 DSCP 值直接当成完整 ToS/Traffic Class 值，最终映射就可能与预期不同；是否带 ECT，也会影响交换机能不能把包标成 CE。

例如：

```text
完整 Traffic Class = DSCP × 4 + ECN bits
```

但要特别注意：

mlnx_qos 不是交换机 ECN 查看器。

它能告诉你本机怎样分类、哪些优先级启用 PFC，却不能告诉你某个 Leaf 出口的 ECN threshold 是多少，也不能证明交换机确实在目标队列上标记 CE。

同样，开启 PFC 不等于无损网络设计正确。

如果 trust、priority、TC 或两端配置不一致，PFC 可能保护了错误队列；如果 ECN 反馈过晚，队列仍可能涨到 PFC 阈值并向上游扩散。

修改示例虽然看起来简单，例如 --trust、--dscp2prio、--pfc、--prio_tc，但生产上不能边跑业务边试。

OS controlled 模式下还要避免与其他 DCBX 工具并行争夺配置；SR-IOV 场景还需确认 PF 设定如何传播到 VF。

> mlnx_qos 证明的是“主机准备怎样对待这个包”；端到端 RoCE 是否按预期工作，还必须把交换机分类、ECN/CNP 和 PFC 增量接上。

![](img_005.webp)

## 05 rdma：网卡还在不在、端口什么状态、QP 到底有多少

这里的 rdma，指 iproute2/rdma-core 体系中的 RDMA 管理工具，不是某个性能测试程序。

它把对象分为：

- dev
- link
- resource
- statistic
- monitor

现场常用命令可以从这几条开始：

```bash
rdma dev show
rdma link show
rdma resource show
rdma resource show qp
rdma statistic show
rdma monitor
```

需要脚本采集时，可结合 -j 输出 JSON；需要更多驱动细节时，可以尝试 -d 或 -dd，但实际字段取决于内核、rdma-core 和驱动支持。

它最有价值的使用场景，不是“测带宽”，而是看 RDMA 对象是否符合预期。

### 场景一：netdev 明明存在，NCCL 却报找不到 HCA

先用 rdma dev show 看 mlx5_X 是否注册，再用 rdma link show 看 RDMA device/port 与 netdev 的关联。

如果 Ethernet 接口 Up，但 RDMA device 没有出现，问题可能在：

- mlx5_ib
- 驱动加载
- 设备绑定
- network namespace
- SR-IOV 资源分配

这时先不要去调交换机 ECN。

因为问题还没有走到交换机。

### 场景二：Pod 重建后，宿主机正常，容器里却没有 RDMA

RDMA device 与 network namespace、字符设备授权和 device plugin 资源分配有关。

rdma dev 可以帮助确认设备究竟在哪个 namespace，但它不能替代容器内的 /dev/infiniband 权限检查。

也就是说，容器里既要有合适的网络接口，还要能访问正确的 Verbs 字符设备。

只看到 secondary netdev，不代表用户态 Verbs 路径已经可用。

### 场景三：任务 hang，怀疑 QP 资源异常

rdma resource show 能查看 QP、CQ、MR、PD 等资源概况，并可按设备、端口、进程等条件过滤。

若失败任务退出后仍残留大量资源，或者某进程的 QP 数远超同类节点，这就是很有价值的方向。

但 QP 多不一定是故障。

多 rank、多 channel、多 peer 的集合通信，本来就会创建大量对象。

正确比较方法是同规模、同版本、同参数的好坏节点对照，而不是看到几千个 QP 就喊“QP 爆炸”。

rdma statistic 同样受设备支持影响。

它可以提供 RDMA 和驱动特定统计，但依然要看语义和增量。

最后再强调一次：

rdma link 的 ACTIVE 是本地状态，不是端到端 Verbs 认证。

要证明固定 HCA、GID 和方向能够通信，还需要 ibv_devinfo、show_gids、rdma_cm 路径检查或 perftest。

要证明 NCCL 使用这条路径，则必须看 NCCL 日志与实际流量。

> rdma 工具回答“本机有哪些 RDMA 对象、它们处于什么状态”；它不负责证明远端可达，更不负责证明 AllReduce 性能。

![](img_006.webp)

## 06 lspci：400G 网卡为什么可能被 PCIe 卡住

网线跑 400G，不代表主机一定能把 400G 数据送到网卡。

如果网卡所在 PCIe 链路降速、降宽，瓶颈会出现在数据到达网口之前。

这时该用 lspci。

先建立三张图：

- 设备清单；
- 驱动归属；
- PCIe 树。

```bash
lspci -Dnnk
lspci -D -t
lspci -s <BDF> -vv
```

-D 保留 domain，避免多 PCI domain 服务器里地址歧义。

-nn 同时显示名称和数值 ID。

-k 显示正在使用的内核驱动。

-t 展示 bus、bridge 和 device 的树状关系。

对具体 BDF 执行 -vv 时，重点比较 LnkCap 和 LnkSta。

LnkCap 是能力上限。

LnkSta 是当前协商状态。

如果网卡支持更高的 PCIe 速率与宽度，但当前只运行在较低速率或更窄宽度，可能存在：

- 插槽问题；
- BIOS 配置问题；
- retimer 异常；
- 主板链路问题；
- 链路训练异常；
- 网卡或转接板问题。

这类问题的因果链非常直接：

```text
PCIe 降速/降宽
→ NIC 与主机内存或 GPU 的 DMA 吞吐受限
→ perftest/NCCL 平台带宽下降
→ rank 完成时间拉长
→ 其他 GPU 等待
```

例如，一张高带宽网卡理论上应运行在 PCIe x16，却因为链路训练异常变成 x8。

此时，光模块、线缆和交换机端口可能全部正常。

你甚至能看到网口协商在 400G。

但主机侧根本来不及把足够多的数据喂给网卡。

lspci -t 还能帮助判断两张设备是否经过同一组 bridge。

但不要把它直接翻译成 NCCL 的 PIX/PXB/PHB/NODE/SYS 结论。

PCIe 树只展示枚举拓扑；GPU-NIC 距离还要结合：

- NUMA；
- CPU root complex；
- nvidia-smi topo -m
- /sys/bus/pci/devices/<BDF>/numa_node
- GPU 与 NIC 的实际亲和关系。

另外，lspci 主要读取 PCI 配置空间。

它可以显示能力和部分状态，却不是完整的 AER 时间线工具。

如果怀疑 PCIe AER、completion timeout、surprise down 或链路重训，还要查内核日志、RAS 记录和设备健康信息。

所以，lspci 很适合回答：

“设备在哪里、由谁驱动、挂在哪棵 PCIe 树上、当前链路有没有降级？”

它回答不了：

“RoCE 包进了哪个 TC、QP 为什么超时、NCCL 为什么选了跨 NUMA 网卡？”

> lspci 解决的是“数据离开主机前会不会先堵在 PCIe”；它是 GPU-NIC 路径排障的底图，不是完整答案。

![](img_007.webp)

## 07 devlink：netdev 看起来正常，设备和固件内部呢

devlink 容易被误解成另一个 ethtool。

其实它面向的是 device、port、parameter、resource、health reporter、eSwitch 等“设备级”对象，尤其适合处理网卡固件、SR-IOV、representor 和驱动健康问题。

常用只读命令包括：

```bash
devlink dev show
devlink dev info pci/<BDF>
devlink port show
devlink dev param show pci/<BDF>
devlink dev eswitch show pci/<BDF>
devlink health show pci/<BDF>
devlink dev info
```

对于 mlx5 设备，它通常能展示：

- 驱动；
- PSID；
- 运行中固件版本；
- 已存储固件版本。

同一批服务器里，如果只有慢节点的 running firmware、stored firmware 或 PSID 与基线不同，就值得继续核查。

但版本不同只是差异，不自动等于根因。

还需要相同负载下的性能复现，或者已知问题与版本对应关系。

devlink health 则适合看驱动注册的 health reporter。

mlx5 驱动可能提供 tx、rx、fw 等 reporter，用于报告：

- Tx timeout
- 错误 completion
- Rx 队列初始化异常
- firmware syndrome
- 固件内部健康事件

具体 reporter 取决于内核与驱动实现。

```bash
devlink health diagnose pci/<BDF> reporter tx
devlink health diagnose pci/<BDF> reporter fw
devlink health dump show pci/<BDF> reporter fw
```

这里最重要的是顺序：

先 show、diagnose、dump，后 recover。

部分 reporter 支持自动恢复或手动 recover。

恢复动作可能重建队列、重置功能或改变现场状态。生产故障中若先 recover，业务也许恢复了，但最关键的 firmware dump 和第一现场可能没了。

devlink port 与 devlink dev eswitch 对 SR-IOV 场景尤其有用。

当 PF、VF 和 representor 的关系不清，或者 eSwitch 是 legacy 还是 switchdev 模式不符合预期时，传统 ip link 只能看到部分表象。

devlink 能从设备侧补齐：

- port flavour；
- controller；
- PF/VF/SF 关系；
- eSwitch mode；
- representor 归属。

当然，devlink 能力高度依赖驱动。

命令存在，不代表设备实现了全部参数和 reporter。

空输出也不能被简单解释成“绝对健康”。

> devlink 是设备、固件和 eSwitch 的健康入口；没有 reporter 报警，只能说明已实现的 reporter 没看到相应事件，不能替整条数据路径担保。

![](img_008.webp)

## 08 六个工具怎么串：一次“单 rail 慢”的完整判断

假设一套 8 rail RoCE 集群出现如下现象：

双机 NCCL AllReduce 总带宽下降约 12%，GPU utilization 周期性回落，但任务没有报错。

不要同时把六个工具全跑一遍。

先问：

到底是哪一段先异常？

### 第一步：用 ethtool 找出流量不均衡

在一次固定测试窗口前后，采集八个 netdev 的 Tx/Rx bytes、错误、PFC、ECN/CNP 相关 counter。

结果发现 rail5 的发送字节和接收字节都明显偏低，其他七条接近。

这一步证明的是：

问题具有 rail 局部性。

它还没有证明 rail5 为什么低。

如果 NCCL 日志显示 rail5 本来就没有被分配 channel，那么低流量可能是算法和拓扑选择结果，不一定是故障。

如果其他同构节点在相同测试下八条 rail 均衡，rail5 才更值得继续下钻。

### 第二步：用 rdma 检查 RDMA 身份和资源

确认 rail5 对应的 mlx5_X/port 存在，状态与其他 rail 一致；再比较该设备的 QP 和资源数量。

如果 rail5 根本没有 QP，就应该回到：

- NCCL HCA 选择；
- GID；
- channel 映射；
- 容器资源分配；
- RDMA namespace。

如果 QP 数量相近但完成慢，则继续下沉。

### 第三步：用 mlnx_qos 核对分类链

比较八张口的 trust、DSCP→priority、priority→TC 和 PFC 配置。

如果只有 rail5 把目标 DSCP 映射到错误 TC，因果链已经很清楚：

```text
流量进入错误队列
→ 得不到预期 PFC/ETS 保护
→ 在拥塞窗口经历不同调度或丢包
→ 该 rail 完成时间拉长
→ NCCL 同步等待
```

但即使主机配置不一致，也应继续核对交换机端口。

因为主机配置差异可能是真正根因，也可能只是历史遗留而没有影响当前流量。

如果 QoS 完全一致，不要为了“试一试”随手改阈值。

### 第四步：用 mlxlink 看物理错误是否随负载增长

检查 rail5 正反方向的模块、温度、光功率、FEC 和 link recovery 增量。

如果只有 B 侧接收方向 FEC corrected 快速上升，而且故障随模块移动，物理证据就闭环了。

注意，“故障随模块移动”比“换模块后好了”更有说服力。

前者满足单变量对照。

后者可能同时混入重新插拔、端口重训、驱动恢复等多个变量。

### 第五步：用 lspci 排除主机入口瓶颈

如果光路干净，但 rail5 的 PCIe LnkSta 比其他网卡更窄或更慢，应该沿插槽、retimer、BIOS 和硬件链路排查。

这时继续调整 ECN/PFC 没有意义。

因为数据在到达 Ethernet 队列之前，就已经被 PCIe 卡住了。

### 第六步：用 devlink 检查设备内部健康

若 PCIe 与物理层均无异常，检查 firmware 版本、health reporter、Tx/Rx 队列和 firmware dump。

如果出现 Tx error completion 或 firmware syndrome，就应先保存 dump，再按变更流程恢复。

注意，这六步不是永远固定顺序。

如果现场已经明确出现链路 flap，第一工具当然可以是 mlxlink。

如果内核先报 PCIe AER，第一工具应该是 lspci 加内核日志。

如果容器里 HCA 消失，先用 rdma。

如果流量明确落在错误优先级，先查 mlnx_qos 与交换机分类。

顺序由症状决定，不由工具知名度决定。

> 一条 rail 变慢时，六个工具不是六次“全面体检”，而是六把不同深度的手术刀：上一层证据决定下一刀切在哪里。

![](img_009.webp)

## 09 现场速查表：看到什么症状，先敲哪个

| 现场症状 | 第一工具 | 紧接着看什么 | 最容易误判什么 |
| --- | --- | --- | --- |
| Link flap、FEC 增长、模块过热 | mlxlink | ethtool -S/-m 与交换机对端 | Link Up 就等于健康 |
| 某个 netdev 没流量或错误增长 | ethtool | NCCL HCA 日志、 rdma link | 有流量就等于 NCCL 一定走它 |
| DSCP/PFC/TC 怀疑错配 | mlnx_qos | 交换机入口分类、出口队列、CE/CNP | 主机配置正确就等于端到端正确 |
| HCA 消失、QP 堆积、容器无 RDMA | rdma | 驱动、namespace、字符设备、日志 | ACTIVE 就等于远端可达 |
| 网卡带宽像被主机侧卡住 | lspci | NUMA、AER、GPU-NIC 拓扑 | PCIe 树能直接等同 NCCL topo |
| firmware syndrome、队列异常、VF/eSwitch 问题 | devlink | health dump、驱动日志、版本基线 | 没 reporter 就等于没问题 |

在生产环境里，还应把命令分成两类：

第一类是采集型

- show
- info
- statistic
- dump
- 读取模块信息
- 读取 PCI 配置空间
- 查看资源与映射

第二类是改变现场型

- 改速率
- 改 FEC
- 改 QoS
- 切 eSwitch mode
- reload
- recover
- reset
- 清空 counter

前者通常适合先做快照。

后者必须记录变更前状态、执行时间、影响范围和回滚方式。

快照还必须带版本和时间戳。

同一条命令在不同内核、rdma-core、ethtool、MFT、驱动和固件组合下，字段可能增加、消失或改变展示方式。

如果报告里只有输出，没有版本，另一名工程师很难判断“字段为空”究竟是设备健康、驱动不支持，还是采集工具太旧。

建议在证据包开头统一记录：

```bash
date -Ins
uname -a
ethtool --version
rdma -V
lspci --version
devlink -V
mlxlink --version
mlnx_qos --version
```

个别版本的版本参数可能不同，先以本机 --help 为准。

多节点采集还要检查系统时钟是否对齐。

否则 NIC、交换机、NCCL 和 GPU 日志看似在同一分钟，实际可能相差几十秒，因果顺序会被彻底颠倒。

尤其不要一边清 counter，一边又想证明错误从何时开始。

不要一边 recover，一边又想保留固件第一现场。

也不要同时更换模块、线缆、端口和网卡，然后只留下“换完好了”四个字。

一份合格的证据包，至少应包含：

- 故障时间窗口；
- netdev、RDMA device 与 PCI BDF 映射；
- 测试命令和环境变量；
- 六类工具的关键原始输出；
- 测试前后 counter 增量；
- 好坏 rail、正反方向和好坏节点对照；
- 所有变更与复测结果。

这样，工具输出才不是一堆截图，而是一条可被复核的因果链。

> 先采集，后修改；先做增量，后谈根因；先保留第一现场，后恢复业务。

![](img_010.webp)

## 10 结尾：真正的说明书，不是参数大全，而是证明边界

这六个工具，看似都在查“网卡”。

实际上，它们站在六个不同观察点。

mlxlink 看端口、模块和 SerDes。

ethtool 看 Linux netdev、驱动和统计。

mlnx_qos 看主机怎样分类与调度 RoCE 流量。

rdma 看 device、port、QP 和其他 RDMA 资源。

lspci 看网卡如何挂进主机 PCIe 体系。

devlink 看设备、固件、eSwitch 和 health reporter。

如果把它们用对，排障会越来越窄：

```text
整集群慢
→ 某个节点慢
→ 某条 rail 慢
→ 某个方向慢
→ 某层状态异常
→ 某个部件或配置被对照验证
```

如果把它们用错，终端只会越来越热闹：

- Link Up 被当成业务健康
- 累计 PFC 被当成拥塞根因
- QP 多被当成 QP 泄漏
- 固件版本不同被当成必然故障
- PCIe 树相邻被当成 GDR 一定最优
- 工具输出永远不会自动变成结论
- 它需要时间、位置、方向、负载和对照

> 我现在怀疑的是物理链路、netdev、QoS、RDMA、PCIe，还是设备固件？
> 哪条命令能最快证伪其中一个假设？
> 这条命令的结论边界在哪里？

问题一旦问对，工具自然就排出了顺序。

> 高手不是能背出六套参数，而是知道故障发生在此刻，哪一个工具应该第一个打开，哪一个结论绝对不能越界。

![](img_011.webp)

## 参考资料

- NVIDIA Firmware Tools：mlxlink Utility
- NVIDIA MLNX_OFED：Quality of Service 与 mlnx_qos
- ethtool Linux manual page
- rdma Linux manual page
- rdma-resource Linux manual page
- lspci Linux manual page
- Linux Kernel：Devlink Documentation
- Linux Kernel：mlx5 devlink support
