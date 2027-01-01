---
title: "NSX-T Edge VM 设计：决策流程"
date: 2019-11-20T14:45:00.001-05:00
lastmod: 2020-01-16T14:54:16.149-05:00
categories:
  - "network"
tags: ["NSX-T", "Edge", "N-VDS", "网络", "架构设计"]
series: ["NSX-T Edge VM 设计"]
series_order: 1
---

NSX-T Edge VM 设计并不是一个简单的话题。原因很简单：每个客户都有自己的技术需求，其环境也因物理服务器数量、虚拟机数量以及现有存储方案的不同而有所差异。

注意：本文不涉及基于裸金属服务器的 Edge 设计。

## 需要询问的问题有哪些？

在开始 NSX-T Edge VM 设计之前，有一些问题需要回答：

1. 我的环境中有多少台物理服务器或主机？
2. 每台主机上有多少块物理网卡（pNIC）可用？
3. 我是否使用 IP 存储或 vSAN？
4. 我目前运行的是哪个 NSX-T 版本？

为什么在部署 NSX-T Edge VM 之前这些问题很重要？因为正如我之前提到的，我们有不同的选项来配置将要部署 Edge VM 的主机。这些选项取决于以下条件：

- <strong>数据中心</strong> <strong>规模</strong> - VMware 建议为 Edge VM 专设一个集群。但这会带来成本（CAPEX 和 OPEX），有些客户没有这项预算。替代方案是使用现有集群来部署 Edge VM。这样的集群就变成了一个"共享"集群。
- <strong>pNIC 数量</strong> - N-VDS 是一种需要 pNIC 的虚拟交换机。同样，你可以为服务器添加新的 pNIC，也可以利用现有 pNIC 进行 Edge VM 通信。
- <strong>存储方案</strong> - VMware 建议在可行的情况下利用现有 VDS 承载 vSAN 流量。在这种场景下，如果你有两（2）块以上 pNIC，你将在 N-VDS 上部署 Edge VM 以避免带宽受限。
- <strong>NSX-T 版本</strong> - 自 NSX-T 2.5 版本起，你现在可以为 Overlay 和 VLAN 流量定义单个 N-VDS Edge VM。在 NSX-T 2.5 之前，Edge VM 需要多个 N-VDS。请参阅下方 NSX-T 2.5 版本说明 [1] 了解更多详情。

在 VMworld 2019 期间，我们 NSBU 的明星 Amit Aneja [2] 和 Nimish Desai [3] 及 [4] 出色地阐述了所有这些方面。

 现在让我们来看看设计选项。

## Edge VM 设计选项

目前，我们有五（5）种部署 Edge VM 的选项：

- 选项 1：[基于带两块（2）pNIC 的 N-VDS 的多 N-VDS Edge VM](https://www.ovnetworks.com/2019/11/nsx-t-edge-vm-design-multiple-n-vds.html)
- 选项 2：[基于带两块（2）pNIC 的 N-VDS 的单 N-VDS Edge VM](https://www.ovnetworks.com/2019/11/nsx-t-edge-vm-design-single-n-vds-edge.html)
- 选项 3：[基于带四块（4）或更多 pNIC 的 VDS 的多 N-VDS Edge VM](https://www.ovnetworks.com/2019/12/nsx-t-edge-vm-design-multiple-n-vds.html)
- 选项 4：[基于带四块（4）或更多 pNIC 的 VDS 的单 N-VDS Edge VM](https://www.ovnetworks.com/2019/12/nsx-t-edge-vm-design-single-n-vds-edge.html)
- 选项 5：[基于带四块（4）或更多 pNIC 的 N-VDS 的单 N-VDS Edge VM](https://www.ovnetworks.com/2020/01/nsx-t-edge-vm-design-single-n-vds-edge.html)

你可以选择任意选项，以获取有关 Edge VM 部署和配置的更多详情。

 好的，这很不错，我们有多个选项，但是你应该选择哪一个呢？

## 决策流程

下图将根据你的环境引导你选择正确的 Edge VM 设计。

![图片](img_001.webp)

敬请期待更多详情。

## 参考资料

1. NSX-T 2.5 版本说明：https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/rn/VMware-NSX-T-Data-Center-250-Release-Notes.html
2. 面向中小型数据中心的 NSX-T 设计（CNET1072BU）：https://videos.vmworld.com/global/2019?q=CNET1072BU
3. 下一代参考设计指南与 NSX-T 第 1 部分（CNET2061BU）：https://videos.vmworld.com/global/2019?q=CNET2061BU
4. 下一代参考设计指南与 NSX-T 第 2 部分（CNET2068BU）：https://videos.vmworld.com/global/2019?q=CNET2068BU
