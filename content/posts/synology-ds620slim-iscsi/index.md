---
title: "Synology DS620Slim iSCSI Target 配置"
date: 2020-05-20T10:00:02Z
lastmod: 2020-05-20T10:00:02Z
categories:
  - "storage"
tags: ["存储", "Synology", "NAS", "ISCSI"]
---

用于提供 VMware vSphere 数据存储（Datastore）的最常见配置可能就是利用基于块级别的 iSCSI 协议。当然，另一种备选方案是 NFS 协议。为 VMware 等应用程序配置可用的 iSCSI Target 到底有多难？幸运的是，这一过程非常简单，尤其是在使用 Synology DS620Slim iSCSI Target 时。整个过程完全由向导驱动，仅需输入少量参数。

创建 Synology DS620Slim iSCSI Target 至少需要在 [Synology NAS](https://synology.com) 上创建的[存储池（Storage Pool）](https://domalab.com/synology-ds620slim-storage)中包含一个[存储卷（Volume）](https://domalab.com/synology-ds620slim-volume)。本文是 Synology DS620Slim 专题系列的后续文章。对于运行类似版本 DSM 软件（Synology DiskStation Manager）的其他型号，操作步骤基本相同。整个流程相当简单，只需指定供 iSCSI Initiator 连接并使用存储的 iSCSI LUN Target 名称即可。Initiator 既可以是 VMware vSphere 主机（独立主机或由 vCenter/VCSA 管理），也可以是可访问“共享存储”的独立操作系统。典型的例子就是集群配置，其中参与配置的各节点访问同一块存储。当然，该存储需要使用支持集群感知的文件系统进行格式化，各节点则通过软件来控制对存储的访问。

在本例中，这些 iSCSI Target 将用作 VMware 数据存储。它们将使用 VMFS 文件系统（VMware 原生格式）进行格式化，并在数据中心内的不同 VMware 主机之间共享。

## Synology DS620Slim iSCSI Target 设置

在 Synology NAS 主桌面中，依次进入“开始 > iSCSI Manager”即可打开用于管理 Synology DS620slim iSCSI Target 的实用工具。该工具还提供了主要事件、Target 总数以及 LUN 数量的总览。

![domalab.com Synology DS620slim iSCSI](img_001.webp)

在“Targets”区域中，可以选择启动向导以创建新的 Synology DS620slim iSCSI Target。IQN 会自动生成，代表 iSCSI Initiator 要连接的地址。默认情况下，iSCSI 协议不对数据流量进行加密，只要 Initiator 能够访问 iSCSI Portal，所有 Target 便立即可见。iSCSI Portal 运行在 iSCSI 服务器上，在本例中即为 Synology NAS。此外，也可以配置为仅允许特定的 Initiator 访问。CHAP（质询握手身份验证协议）支持双向强制认证，仅在提供用户名和密码时才允许访问。

![domalab.com Synology DS620slim iSCSI](img_002.webp)

由于这是第一个 iSCSI LUN，下一步就是创建一个 LUN。

![domalab.com Synology DS620slim iSCSI](img_003.webp)

这正是 Synology DS620slim iSCSI 配置提供实用选项的地方。除了可以在后续阶段按需扩充容量外，在选择“精简调配（Thin Allocation）”时，还会出现其他一些在服务于 VMware 数据存储和 Windows Initiator 时非常有用的选项。Synology 存储可以直接在硬件层面执行以下操作，而无需将负载交给主机处理：

- 硬件辅助置零（Hardware Assisted Zeroing）
- 硬件辅助锁定（Hardware Assisted Locking）
- 硬件辅助数据传输（Hardware Assisted Data Transfer，Microsoft ODX）
- 快照（Snapshot）
- 空间回收（Space Reclamation）

![domalab.com Synology DS620slim iSCSI](img_004.webp)

向导的最后一个界面用于检查并确认设置。

![图片](img_005.webp)

稍等片刻，第一个 Synology DS620slim iSCSI Target 便已创建完成，随时可供使用。

![domalab.com Synology DS620slim iSCSI](img_006.webp)

浏览“LUN”区域时，会显示已创建的 iSCSI Target 所关联的 LUN。下一步是让 iSCSI Initiator 连接到 Synology 服务器的 IP 地址和 3260 端口。这是默认的 iSCSI Portal 端口。在成功测试连接后，建议限制仅允许目标 Initiator 或带有 CHAP 凭据的客户端进行访问。

当连接多个 Initiator 时（例如同一共享存储上连接多台 VMware vSphere 主机），必须启用以下选项：

- 多会话（Multiple Sessions）：允许多个发起端（initiator）共享访问同一存储
- 读/写掩码（Masking with Read/Write）：允许直接对块存储进行数据读写

这两个选项均可在 Target > Action > Edit 选项中找到。

![domalab.com Synology DS620slim iSCSI](img_007.webp)
