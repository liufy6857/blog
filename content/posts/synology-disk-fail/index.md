---
title: "Synology 硬盘故障：如何在线更换 RAID 硬盘"
date: 2021-04-12T11:43:21Z
lastmod: 2021-04-12T11:43:21Z
categories:
  - "storage"
tags: ["存储", "Synology", "NAS"]
---

当 RAID 中的一块磁盘发生故障时会发生什么？首先难免有些沮丧，紧接着就会想到：数据怎么样了？幸运的是，在 Synology 上恢复 RAID 故障磁盘再简单不过了，整个过程完全由向导引导。一旦其中一块磁盘损毁导致 RAID 性能降级，系统便会触发默认的蜂鸣报警声。总的来说，这批硬盘是在大约 5 年前购买的，这是第一块发生故障的硬盘。不过在撰写本文时，另外两块硬盘也坏掉了并且已经更换。因此，最初的 4 块硬盘中目前只有一块还在坚守岗位！

不同的 RAID 系统提供不同的性能和容错能力。在本例中，[Synology DS416Play](https://www.synology.com/en-uk/company/news/article/Synology_Introduces_DS416play) 配置了 RAID 10，可支持 2 块磁盘故障，性能表现十分出色。它主要用作备份目标设备，并用于支持 [辅助 DNS](https://domalab.com/synology-dns-server/) 以及针对 VMware VCSA 设备及其他应用程序的 [Syslog 服务器](https://domalab.com/synology-syslog-vmware-vcsa/) 等应用的备份。

整个过程非常简单，只需按照向导中的步骤操作即可完成。下面的屏幕截图展示了主要步骤。

## 修复 Synology 磁盘故障

如果尚未发出蜂鸣声，Synology 桌面上的操作中心也会显示关于存储空间已降级的警告。这可能是 RAID 中 Synology 磁盘发生故障的症状，也可能只是数据清理常规任务发现了一些坏扇区。在这两种情况下，都强烈建议更换一块容量和速度相同或更高/更快的硬盘。

![domalab.com Synology disk fail](img_001.webp)

通知中还会显示一条额外消息，表明 Synology 上的存储空间容量不足。

![domalab.com Synology disk fail](img_002.webp)

打开 Storage Manager（存储空间管理员）实用程序后，主仪表板会显示受损的存储空间以及受影响的物理硬盘。

![domalab.com Synology disk fail](img_003.webp)

在 Volume（存储空间）部分有更多信息，并附有知识库文章链接，详细介绍了如何更换故障硬盘。

![domalab.com Synology disk fail](img_004.webp)

同样，Storage Pool（存储池）部分也会报告损毁的硬盘。

![图片](img_005.webp)

Storage Pool（存储池）部分提供了诸如 Data Scrubbing（数据清理，默认也会按计划执行）之类的工具，有助于发现坏扇区或确认磁盘是否已彻底损坏。

![domalab.com Synology disk fail](img_006.webp)

在配置部分还提供了协助重建 RAID 的选项，前提是该磁盘仍能正常工作，可用于在等待更换时维持状态。

![domalab.com Synology disk fail](img_007.webp)

遗憾的是，在经历了近 5 年 24/7 不间断运行后，该磁盘彻底损坏了。对于“死磕到底”的用户，也可以从 HDD/SSD 部分运行 S.M.A.R.T. 测试。

![domalab.com Synology disk fail](img_008.webp)

如果之前的各项检查都无法恢复该硬盘，现在就需要停用 RAID 中发生故障的 Synology 磁盘并换上新磁盘了。

![domalab.com Synology disk fail](img_009.webp)

接下来是确认有关从关联的 Storage Pool（存储池）中移除该硬盘的警告。

![domalab.com Synology disk fail](img_010.webp)

此时即可在硬盘插槽中插入新硬盘。此时会有不同的 LED 指示灯闪烁来提示状态。

![图片](img_011.webp)

新磁盘已被识别，这是一个良好的开端。这对于“初始化”磁盘并将其关联到现有 RAID 是必需的步骤。

![domalab.com Synology disk fail](img_012.webp)

在 Storage Pool（存储池）部分中，点击 Action（动作）> Repair（修复），向导将开始关联新磁盘。

![domalab.com Synology disk fail](img_013.webp)

只需确认要添加的单块硬盘或同时添加的多块硬盘即可。

![图片](img_014.webp)

此时确认新硬盘上的所有数据都将被擦除，然后点击确定以继续。

![图片](img_015.webp)

最后一个界面用于检查并确认更改，同时也会报告最终的新容量——该容量与发生磁盘故障之前的容量完全相同。

![图片](img_016.webp)

此过程可能需要相当长的时间，当然这取决于 Synology DiskStation 上的可用 CPU/内存资源，自然也取决于新硬盘的容量。

![domalab.com Synology disk fail](img_017.webp)

完成后，通知中心会出现一组更令人安心的新消息，表明 RAID 重建已成功完成。

![domalab.com Synology disk fail](img_018.webp)

最后查看 HDD/SSD 区域，可以看到新硬盘的健康状态以及其他详细信息。

![domalab.com Synology disk fail](img_019.webp)
