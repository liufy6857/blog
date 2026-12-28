---
title: "在 ESXi 主机上通过实时抓包排查 NSX DFW 问题"
date: 2023-06-16T13:57:57
lastmod: 2023-06-16T14:01:51
categories:
  - "security"
tags: ["NSX", "分布式防火墙", "抓包", "排错"]
params:
aliases:
  - "/posts/在ESXi主机上通过实时抓包排查NSXDFW问题/"
---
**<u>背景</u>**：实时抓包在排查 NSX 分布式防火墙问题时起着重要作用。最近，我在一个存量环境（brownfield environment）中完成了一次微分段实施：为应用添加了所有必需的流量规则，并在维护窗口期间将默认规则设置为最后的“拒绝（DENY）”。

其中一位应用负责人反馈 “XYZ” 应用停止工作，**通过实时抓包，我们真正了解了数据包的流向和服务端口**。

我决定记录下常用命令和抓包点，以便日后参考，具体内容如下。

在 ESXi 上，可以通过以下 2 种工具执行实时抓包：

1. **tcpdump-uw**
2. TCP dump 是一种较老但功能强大的抓包方式，大家对此应该都很熟悉。
3. TCP dump 在 VM Kernel 层级捕获虚拟机流量，但无法在 Uplink/pNIC 或虚拟交换机端口层级捕获流量。

- **pktcap-uw**

- pktcap 是一种更高级的工具，与 tcpdump-uw 相比拥有更多的抓包点。
- pktcap 可以在以下位置捕获数据包：

vmnic/pNIC 层级

交换机端口（switchport）层级

vmk/内核（kernel）层级

本文将重点介绍 **pktcap-uw**。

**关键点**

- 使用 pktcap-uw 要求 ESXi 版本为 5.5 或更高版本。我相信 99% 的 CX（客户）都是如此 😉
- 默认情况下，仅捕获入站数据包，但可以通过以下参数显式设置方向：

— dir 0   表示入站

— dir 1   表示出站

— dir 2   表示双向

- 捕获的数据包以**密文（ciphertext）**形式保存，需要先保存到文件/目录，再传输到本地系统，并使用 **Wireshark** 等工具进行分析。

**<u>用例</u>：**

1. 在特定虚拟机所使用的 ESXi 物理网卡上抓包。
2. 在与 VM vNIC 相连的 vDS 交换机端口上抓包。
3. 在内核端口上抓包。（用于 TEP/管理流量）

1. **<u>在特定虚拟机所使用的 ESXi 物理网卡上抓包。</u>**

要继续操作，我们首先需要确认目标虚拟机正在使用哪块物理网卡；在示例中，虚拟机名称为 web-01a。

在实际环境中，通常会有 2 到 4 块物理网卡，共同承载其上运行的 N 台虚拟机的流量。

- **esxtop** 是用于检查这一信息的首选命令。

![](img_001.webp)

- 按 “N” 获取所需的输出。

![](img_002.webp)

- 通过上述输出可以看到，web-01a 虚拟机被分配到 vmnic1 pNIC，因此我们可以开始在它上面抓包。

![](img_003.webp)

![](img_004.webp)

- pktcap-uw  –uplink vmnic1 –dir 1 -o/tmp/test1.pcap
- pktcap-uw  –uplink vmnic1 –dir 1 -o/tmp/test1.pcap
- Pktcap-uw -h    ———– **参考此命令获取帮助并探索其他可用选项。**

![](img_005.webp)

![](img_006.webp)

![](img_007.webp)

2. **<u>在与 VM vNIC 相连的 vDS 交换机端口上抓包。</u>**

- 要捕获 VM vNIC 流量，我们需要在 ESX 上通过 esxtop 命令查找 switchport ID。
    - esxtop
        - 输入 “N”

![](img_008.webp)

- 根据上述输出，我们获得了 web-01a 虚拟机的端口 ID：“67108881”。

![](img_009.webp)

- Pktcap-uw –switchport 67108881 -o/tmp/test2.pcap
- Pktcap-uw –switchport 67108881 — dir 0 -o/tmp/test2.pcap
- Pktcap-uw -h    ———– **参考此命令获取帮助并探索其他可用选项。**

![](img_010.webp)

**test2.pcap** 文件可以像上面的示例一样在 Wireshark 中查看。（请参考本文用例 1。）

3. **<u>在内核端口上抓包。（用于 TEP/管理流量）</u>**

![](img_011.webp)

- pktcap-uw  –vmk vmk10 -o/tmp/test3.pcap
- pktcap-uw  –vmk vmk10 –dir 2 -o/tmp/test3.pcap
- Pktcap-uw -h    ———– **参考此命令获取帮助并探索其他可用选项。**

![](img_012.webp)

- **test3.pcap** 文件可以像上面的示例一样在 Wireshark 中查看。（请参考本文用例 1。）

以上就是今天博客的全部内容，后续博客中我们还会讨论一些新话题，敬请关注……！！

PS：欢迎提出任何改进点或建议。
