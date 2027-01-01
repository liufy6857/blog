---
title: "NSX-T 安装系列 Step 1：部署 NSX-T Manager"
date: 2019-12-19T21:09:25+00:00
lastmod: 2020-03-02T17:56:03+00:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "安装部署", "NSX Manager", "部署"]
series: ["NSX-T 安装系列"]
series_order: 4
---

在 [第 0 步](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/) 中，我们通过几张 Visio 图和几个要点，讨论了整体设计以及在这个 [NSX-T 安装系列](https://shuttletitan.com/nsx-t/nsx-t-installation-series/journey-to-nsx-t-vcp-nv-and-beyond-nsx-t-installation-series/) 结束时我们将实现的目标。这是实现该最终目标的第一步，展示了第一个 NSX-T Manager 节点部署的“逐步”说明和截图。

—————————————————————————————————————————————————————
但在我们继续之前，我建议你快速浏览我下面的博客，它们可能对本步骤有用：

1. 适用于 v2.4 及更高版本的 [NSX-T 架构（改版）](https://shuttletitan.com/nsx-t/nsx-t-architecture-revamped-part-1/)
2. 系列概述：[第 0 步 – 高层设计](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-0-high-level-design/)
3. [NSX-T 管理集群部署选项](https://shuttletitan.com/nsx-t/nsx-t-management-cluster-deployment-part-1/)

<em>如果你是在家庭实验室中部署，或在嵌套 vSphere 环境中进行 PoC，我也建议你快速浏览我的另一篇博客 [家庭实验室搭建 – 用于 NSX-T 的嵌套 ESXi 主机网络](https://shuttletitan.com/nsx-t/nsx-t-installation-series/home-lab-setup-nested-esxi-hosts-networking-for-nsx-t/)。
—————————————————————————————————————————————————————</em>

我还建议参考 VMware 产品互操作性矩阵（自定义链接见 [此处](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&175=3394,3777,3645,3451,2852&1=&2=&505=&509=&88=&285=)），以确保你现有的产品版本与你正在部署的 NSX-T 版本受支持。

<strong>那么，让我们开始吧……</strong>

首先，在你的 DNS 服务器中为我们将要部署的三个 NSX-T Manager 节点以及一个虚拟 IP 创建四条“主机 A”记录。我根据我的环境创建了以下记录：

| FQDN | IP |
| --- | --- |
| NSXt-A-11.vsquare.lab | 192.168.1.54 |
| NSXt-A-12.vsquare.lab | 192.168.1.55 |
| NSXt-A-13.vsquare.lab | 192.168.1.56 |
| NSXt-A-VIP.vsquare.lab | 192.168.1.53 |

1. 登录 vCenter -> 单击“虚拟机和模板” -> 右键单击相应文件夹（你希望部署 NSX-T Manager 的位置） -> 单击“部署 OVF 模板”

![图片](img_001.webp)

2. 指定 URL 或选择 NSX-T Manager 的 ova 文件，然后单击“下一步”：

![图片](img_002.webp)

3. 指定虚拟机的“名称”，单击“下一步”

![图片](img_003.webp)

4. 选择计算资源，即集群、资源池或主机，确认兼容性检查已成功，然后单击“下一步”：

![图片](img_004.webp)

5. 查看详细信息，然后单击“下一步”：

![图片](img_005.webp)

6. 根据需要选择部署配置大小，然后单击“下一步”：
<em><strong>注意：</strong>对于生产环境，仅支持中和大两种规格，更多详情请查看 [此处](https://shuttletitan.com/nsx-t/nsx-t-management-cluster-deployment-part-1/) 的第 11 点。</em>

![图片](img_006.webp)

7. 选择数据存储以及适当的磁盘格式和存储策略。兼容性检查成功后，单击“下一步”：

![图片](img_007.webp)

8. 选择适当的目标网络，即端口组和 IP 协议，单击“下一步”：

![图片](img_008.webp)

9. 指定 root、admin 和 audit 账户的密码，然后向下滚动：

![图片](img_009.webp)

10. 指定主机名、角色名称和网络详细信息，然后向下滚动：

![图片](img_010.webp)

11. 指定 DNS 详细信息、NTP，以及是否需要启用 NSX-T Manager 上的 SSH，单击“下一步”：

![图片](img_011.webp)

12. 查看详细信息并单击“完成”：

![图片](img_012.webp)

<strong>部署后健康检查：</strong>

部署 NSX-T Manager 设备后，NSX-T Manager 可能需要几分钟才能启动。这是正常现象，在首次登录时提示更改 admin 密码后也会出现。

1. 打开 NSX-T Manager 虚拟机的控制台，使用 admin 凭据登录；成功登录后，会显示其<em>版本号</em>和正在执行的<em>角色</em>：

![图片](img_013.webp)

2. 使用以下命令验证网络配置：

<em>get interface eth0</em>

![图片](img_014.webp)

3. 运行以下命令检查服务状态：

<em>get services</em>

![图片](img_015.webp)

<strong>注意：</strong>liagent、migration-coordinator 和 snmp 服务默认不会启动

在所有其他服务成功启动后，输入“exit”命令注销。
现在，你应该能够通过 URL “https://<FQDN 或 IP>”访问 NSX-T Manager UI 登录页面

![图片](img_016.webp)

至此，成功部署 NSX-T Manager 第一个节点的步骤就结束了。

让我们继续本系列中的下一篇博客 [第 2 步 – 添加计算管理器](https://shuttletitan.com/nsx-t/nsx-t-installation-series/nsx-t-installation-series-step-2-add-a-compute-manager/)。
