---
title: "ESXTOP 性能指标、阈值与排错指南"
date: 2010-01-09T22:28:27+00:00
lastmod: 2026-07-21T12:51:34+00:00
categories:
  - "virtualization"
tags: ["ESXTOP", "ESXi", "性能", "排错", "VMware"]
aliases:
---
本文将介绍 ESXi 中最实用的工具之一：**esxtop**。内容包括常用性能指标的参考阈值、运行与抓取数据的方法、结果分析，以及如何把视图限制到指定虚拟机。

### 前言

我非常喜欢 esxtop！以前每天睡前都会读几页 [esxtop 圣经](https://communities.vmware.com/t5/Storage-Performance/Interpreting-esxtop-4-1-Statistics/ta-p/2786881)，不过现在不再这样做了，因为这份文档已经过时（我确实多次请求更新过它）。我一直比较困扰的是某些指标的“阈值”。我完全理解性能并没有绝对的黑白分界，性能最终取决于用户的感受。

但指标总得有一个参考阈值。例如，当 %RDY 持续高于 20 时，基本可以认为虚拟机响应迟缓的可能性很高。我希望通过本文来“定义”这些阈值，但也需要大家的帮助。阅读这些文章的人很多，我们至少应该整理出十几个关键指标，记录下来，并尽可能说明可能的原因。

请记住，这些阈值只能作为性能排错时的参考！另外，部分指标并不在默认视图中。你可以在 esxtop 视图中按 `f`，然后按对应字段的字母来添加字段。

本文参考了 VMworld 演讲、VMware 白皮书、VMware 官方文档、VMTN 主题以及我自己的经验，下面是我目前整理出的指标和阈值。欢迎留言补充，一起把 esxtop 的阈值资料完善起来。

**vSphere 6.5**

vSphere 6.5 增加了多种不同的指标。例如在“power mgmt”视图（`p`）中新增了 %A/MPERF 字段（“实际/测量性能”）。它表示 CPU 实际频率相对于标称/基础频率的比例：高于 100 说明正在使用 Turbo Boost，低于 100 则说明发生了某种降频（P-State、T-State 等）。在 6.5 的 CPU 视图中，虚拟机的调度组（包括 vmx、vcpu、mks 等所有 world）现在也包含设备 world（网络/SCSI 适配器）；在更早的版本中，这些设备 world 属于系统资源池，其 CPU 使用量通过 %SYS 计入虚拟机，现在则成为虚拟机的一部分（相应计入 %RUN）。其他并非虚拟机专属的全局 IO world 仍然通过 %SYS 计费。

### 指标与阈值

| **视图** | **指标** | **阈值** | **说明** |
| --- | --- | --- | --- |
| CPU | %RDY | 10 | vCPU 超分、vSMP 使用过多，或设置了 CPU 限制（检查 %MLMTD）。需要展开 VM Group 才能看到各 vCPU 之间的分布。如果 vCPU 数量很多，单个 vCPU 的值可能较低，此时不一定有问题。注意 10% 是每个 world 的阈值！ |
| CPU | %CSTP | 3 | vSMP 使用过多。减少该虚拟机的 vCPU 数量，以获得更多调度机会。 |
| CPU | %MLMTD | 0 | vCPU 已准备好运行，但因为违反“CPU 限制”设置而被故意不调度的百分比。如果大于 0，说明该 world 正因 CPU 限制而被节流。 |
| CPU | %SWPWT | 5 | 虚拟机等待从磁盘换入页面。可能原因：内存超分。 |
| MEM | MCTLSZ | 1 | 如果大于 0，说明主机内存超分，正强迫虚拟机膨胀 balloon 驱动来回收内存。 |
| MEM | SWCUR | 1 | 如果大于 0，说明主机过去曾经发生过内存换页。可能原因：内存超分。 |
| MEM | SWR/s | 1 | 如果大于 0，说明主机正在从 swap（vswp）读取数据。可能原因：内存超分严重。 |
| MEM | SWW/s | 1 | 如果大于 0，说明主机正在向 swap（vswp）写入数据。可能原因：内存超分严重。 |
| MEM | CACHEUSD | 0 | 如果大于 0，说明主机使用了压缩内存。可能原因：内存超分。 |
| MEM | ZIP/s | 0 | 如果大于 0，说明主机正在压缩内存。可能原因：内存超分。 |
| MEM | UNZIP/s | 0 | 如果大于 0，说明主机正在访问压缩内存。可能原因：主机之前曾发生内存超分。 |
| MEM | N%L | 80 | 如果低于 80，虚拟机将遇到较差的 NUMA 本地性。如果虚拟机的内存大于每个处理器本地内存容量，ESX 调度器不会尝试为该虚拟机使用 NUMA 优化，而是通过互连“远程”访问内存。可检查 `GST_ND(X)` 查看使用了哪些 NUMA 节点。 |
| NETWORK | %DRPTX | 1 | 发送的数据包被丢弃，硬件负载过高。可能原因：网络利用率非常高。 |
| NETWORK | %DRPRX | 1 | 接收的数据包被丢弃，硬件负载过高。可能原因：网络利用率非常高。 |
| DISK | GAVG | 25 | 同时查看 DAVG 和 KAVG，两者之和等于 GAVG。 |
| DISK | DAVG | 25 | 磁盘延迟，通常由存储阵列引起。 |
| DISK | KAVG | 2 | 由 VMkernel 引起的磁盘延迟。较高的 KAVG 通常意味着排队。它涉及 ESXi 存储栈、vSCSI 层和 VMM。可检查 QUED。 |
| DISK | QUED | 1 | 队列已满。可能是队列深度设置过低，或控制器过载。请咨询阵列厂商获取最佳队列深度值（通过选项 `F`，即 QSTATS 启用）。 |
| DISK | ABRTS/s | 1 | 客户机（虚拟机）因存储无响应而发出的中止请求。Windows 虚拟机默认在 60 秒后发生。可能由路径故障或阵列因某种原因不接受 IO 引起。 |
| DISK | RESETS/s | 1 | 每秒命令重置次数。 |
| DISK | ATSF | 1 | 失败的 ATS 命令数量，该值应为 0。 |
| DISK | ATS | 1 | 成功的 ATS 命令数量，如果阵列支持 ATS，该值应随时间增长。 |
| DISK | DELETE | 1 | 成功的 UNMAP 命令数量，如果阵列支持 UNMAP，该值应随时间增长！ |
| DISK | DELETE_F | 1 | 失败的 UNMAP 命令数量，该值应为 0。 |
| DISK | CONS/s | 20 | 每秒 SCSI 保留冲突次数。如果冲突很多，VMFS 上的锁可能导致性能下降。 |
| VSAN | SDLAT | 5 | 延迟的标准差。超过 10ms 时请联系支持人员，分析 vSAN Observer 详情以确定延迟原因。 |

### 运行 esxtop

虽然要理解 esxtop 提供的所有指标看起来几乎不可能，但使用 esxtop 本身却相当简单。熟悉之后，你会发现自己比以前更频繁地盯着这些指标和阈值。下面是我最常使用的按键。

打开控制台会话或通过 SSH 登录 ESXi，然后输入：

```
esxtop
```

默认屏幕每 5 秒刷新一次，可以输入以下内容修改刷新间隔：

```
s 2
```

切换视图非常容易，输入对应按键即可：

```
c = CPU
m = 内存
n = 网络
i = 中断
d = 磁盘适配器
u = 磁盘设备
v = 磁盘虚拟机
p = 电源管理
r = RDMA
x = vSAN

V = 只显示虚拟机 world
e = 展开/折叠 CPU 统计信息，显示与组（GID）关联的所有 world 详情
k = 终止 world，仅供技术支持使用！
l = 将显示限制为单个组（GID），便于聚焦某台虚拟机
# = 限制显示实体数量，例如显示前 5 项

2 = 高亮某一行并向下移动
8 = 高亮某一行并向上移动
4 = 从视图中移除选中的行
e = 按 world 拆分统计信息
6 = 按 world 拆分统计信息
```

添加/移除字段：

```
f
<输入对应字符>
```

调整字段顺序：

```
o
<输入对应字符移动字段，大写向左，小写向右>
```

保存所有修改过的设置：

```
W
```

注意，如果不修改文件名，设置会保存为默认配置并自动使用。

帮助：

```
?
```

在规模非常大的环境中，由于需要收集和计算大量数据，esxtop 可能会占用较高的 CPU。如果因为实体（虚拟机、LUN 等）数量过多导致 CPU 使用率很高，可以使用命令行选项锁定特定实体，避免 esxtop 收集不需要的信息，从而限制 CPU 消耗：

```
esxtop -l
```

关于该命令行选项的更多信息可以在[这里](http://www.yellow-bricks.com/2010/06/02/esxtop-l/)找到。另一个可能有用的选项是 `-u`，它会禁止收集服务器物理 CPU 统计信息，从而显著减少需要存储的数据量。

对于使用 Mac（OSX）并通过终端 SSH 连接到主机运行 esxtop 的用户，需要将终端设置为兼容 “xterm”（Preferences → Profiles → Advanced，将终端声明为 “xterm”）。如果不设置，屏幕内容会显示错乱。

### 抓取 esxtop 结果

首先要确保只抓取相关信息，去掉不需要的指标。也就是说，运行 esxtop，通过 `f` 移除/添加实际不需要或需要的字段！完成后记得按 `W` 把配置写入磁盘。可以写入默认配置文件 `esxtop4rc`，也可以写入一个新的配置文件。

配置好 esxtop 后，以批处理模式运行并保存为 `.csv` 文件：

```
esxtop -b -d 2 -n 100 > esxtopcapture.csv
```

其中 `-b` 表示批处理模式，`-d 2` 表示延迟 2 秒，`-n 100` 表示采样 100 次。在这个例子中，esxtop 会记录 200 秒内所有指标。如果要记录全部指标，务必加上 `-a`。

还可以在输出时直接压缩。这些 CSV 文件增长很快，压缩后可以节省大量磁盘空间！

```
esxtop -b -a -d 2 -n 100 | gzip -9c > esxtopoutput.csv.gz
```

请注意，使用 `-b` 时，如果新开机虚拟机、虚拟机 vMotion 到主机或创建了新的 world，它们不会出现在 esxtop 中，因为实体已经被锁定！该行为与用 `-l` 启动 esxtop 类似。

### 分析结果

可以使用多种工具分析抓取到的数据：

1. perfmon
2. Excel
3. esxplot（已停止维护）
4. Visual esxtop（已停止维护）

我最喜欢的 esxtop 数据分析工具是 **perfmon**。我多次使用 perfmon（Windows 自带的“性能监视器”），它可能是最容易上手的，因为很多人都熟悉它。可以按如下方式导入 CSV：

1. 运行：`perfmon`
2. 右键单击图表，选择“属性”。
3. 选择“源”选项卡。
4. 在“数据源”区域选择“日志文件”单选按钮。
5. 点击“添加”按钮。
6. 选择 esxtop 生成的 CSV 文件，点击“确定”。
7. 点击“应用”按钮。
8. 可选：使用“时间范围”按钮下的滑块缩小数据显示的时间范围。
9. 选择“数据”选项卡。
10. 移除所有计数器。
11. 点击“添加”，选择需要的计数器。
12. 点击“确定”。
13. 点击“确定”。

结果如下图所示：

![ESXTOP](img_001.webp)

使用 **MS Excel** 也可以把数据作为 CSV 导入。不过要注意抓取的数据量非常庞大，建议先导入 perfmon，选择正确的时间范围和计数器并导出为 CSV，然后再导入 Excel。具体步骤如下：

1. 运行：`excel`
2. 点击“数据”。
3. 点击“导入外部数据”，再点击“导入数据”。
4. 在“文件类型”中选择“文本文件”。
5. 选择文件并点击“打开”。
6. 确认选中“分隔符号”，点击“下一步”。
7. 取消勾选“Tab”，勾选“逗号”。
8. 点击“下一步”，再点击“完成”。

所有数据导入后，就可以按需要进行整理、建模和绘图。

### 将视图限制到指定虚拟机

在整合比非常高（每台主机运行大量虚拟机）的环境中，需要查看性能计数器的虚拟机可能不会显示在屏幕上，这纯粹是因为屏幕高度有限。遗憾的是，esxtop 目前没有命令行选项可以指定要显示的虚拟机。不过，可以导出当前 world 列表，编辑后再重新导入，从而限制显示的虚拟机数量：

```
esxtop -export-entity filename
```

现在可以编辑该文件，把不需要显示的 world 注释掉：

```
esxtop -import-entity filename
```

我还发现可以通过命令行获取这些信息，于是写下了下面的方法。请注意，需要把 `<virtualmachinename>` 替换为要获取 GID 的虚拟机名称：

```
VMWID=`vm-support -x | grep <virtualmachinename> |awk '{gsub("wid=", "");print $1}'`
VMXCARTEL=`vsish -e cat /vm/$VMWID/vmxCartelID`
vsish -e cat /sched/memClients/$VMXCARTEL/SchedGroupID
```

拿到结果后，就可以在 esxtop 中按 `l`，把视图限制到这个 GID。William Lam 在我添加 GID 相关内容几天后写了一篇[文章](http://www.virtuallyghetto.com/2010/11/how-to-obtain-gid-and-lwid-from-esxtop.html)。他的方法比我的简单得多，感谢 William！

```
VM_NAME=STA202G ;grep "${VM_NAME}" /proc/vmware/sched/drm-stats  | awk '{print $1}'
```

### 参考资料

以下文档/文章在编写时作为参考：

- [Interpreting esxtop Statistics](https://communities.vmware.com/t5/Storage-Performance/Interpreting-esxtop-4-1-Statistics/ta-p/2786881)
- [esxtop deepdive VMworld 2018](https://videos.vmworld.com/searchsite/2018/videoplayer/22450)
- [Performance Troubleshooting for VMware vSphere 4 and ESX 4.0](http://communities.vmware.com/docs/DOC-10352)
- [Hypervisor.fr – Easter Eggs esxtop](http://www.hypervisor.fr/?p=1947)
- [Performance Training](http://www.yellow-bricks.com/2010/03/12/best-training-course-in-ages/)
- [Using Perfmon for esxtop](https://communities.vmware.com/t5/Storage-Performance/Using-Perfmon-for-esxtop-based-Performance-Analysis/ta-p/2772544)
- [remove vertical lines from perfmon](http://support.microsoft.com/?kbid=283110)
- [VMworld 2010: TA6720 – Troubleshooting using ESXTOP for Advanced Users](https://www.youtube.com/watch?v=8tHZC4rcVzs)
- [VMworld 2011: VSP1999 – esxtop for Advanced Users](https://www.youtube.com/watch?v=L37jgLeSoTo)
- [VMworld 2012: VSP1423 – ESXtop for Advanced Users](https://www.youtube.com/watch?v=bgbGf780EKY)
