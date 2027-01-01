---
title: "故障转移群集"
date: 2021-07-27T13:41:36Z
lastmod: 2021-07-27T13:41:36Z
categories:
  - "virtualization"
tags: ["VMware", "Windows Server", "故障转移", "高可用"]
---

## TLS 证书注意事项

在通用服务器上为 Windows Server 故障转移集群（Failover Clustering）添加证书时，请确保集群名称的完全限定域名（FQDN，即负载均衡名称）使用通用名称（CN）属性包含在证书的主题名称（Subject Name）中。集群名称的 FQDN 以及构成集群的所有独立服务器的 FQDN 也应使用 DNS 属性包含在证书的使用者备用名称（SAN）字段中。

|  | 主题 (Subject) | 使用者备用名称 (Subject Alternative Name) |
| --- | --- | --- |
| 负载均衡 FQDN | X | X |
| 独立服务器 FQDN |  | X |

*通用服务器*

![图片](img_001.webp)

但如果您正在为 Microsoft SQL Server 设置集群以准备 Always On 高可用性组，则属于例外情况。在此情况下，独立 SQL 服务器的 FQDN 必须位于“主题”字段中，而集群名称和所有参与服务器的名称则位于“使用者备用名称”字段中。

|  | 主题 (Subject) | 使用者备用名称 (Subject Alternative Name) |
| --- | --- | --- |
| 负载均衡 FQDN |  | X |
| 独立服务器 FQDN | X | X |

*Microsoft SQL Server*

![图片](img_002.webp)

## Active Directory 注意事项

将您的计算机对象添加到 Active Directory 中的组织单位（OU）。如果您预暂存了故障转移集群计算机对象，请确保该对象处于禁用状态。这将让故障转移集群向导知道该对象尚未在任何位置投入使用。

![图片](img_003.webp)

## 网络要求

建议为每个参与服务器添加一个二层（Layer 2）网络接口用于集群心跳。由于该流量无需路由，因此该接口不需要配置三层（Layer 3）地址。

## 添加故障转移集群功能

从 <strong>服务器管理器 (Server Manager)</strong> 中打开 <strong>添加角色和功能向导 (Add Roles and Features Wizard)</strong>。

![图片](img_004.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

![图片](img_005.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

![图片](img_006.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

![图片](img_007.webp)

单击 <strong>下一步 (Next)</strong> 按钮。勾选 <strong>故障转移集群 (Failover Clustering)</strong> 复选框。

![图片](img_008.webp)

此时应弹出一个窗口，提示为所请求的功能添加 <strong>远程服务器管理工具 (Remote Server Administration Tools)</strong>。单击 <strong>添加功能 (Add Features)</strong> 按钮。

![图片](img_009.webp)

您将返回到 <strong>添加角色和功能向导 (Add Roles and Features Wizard)</strong>。

![图片](img_010.webp)

单击 <strong>下一步 (Next)</strong> 按钮。

![图片](img_011.webp)

点击 <strong>Install</strong> 按钮。将显示安装进度条。

![图片](img_012.webp)

等待进度条指示功能安装完成。

![图片](img_013.webp)

收到提示需要重新启动的消息后，点击 <strong>Close</strong> 按钮。重新启动服务器。

在将要加入故障转移群集（Failover Cluster）的每台服务器上重复此安装过程。

## 配置故障转移群集

在 <strong>Server Manager</strong> 中，依次选择 <strong>Tools</strong>、<strong>Failover Cluster Manager</strong>。

![图片](img_014.webp)

在 <strong>Actions</strong> 窗格中，选择 <strong>Validate Configuration…</strong>

![图片](img_015.webp)

点击 <strong>Next</strong> 按钮。

![图片](img_016.webp)

点击 <strong>Browse…</strong> 按钮。

![图片](img_017.webp)

对象类型 <strong>Computers</strong> 应已被默认选中。输入要查找的服务器组的前几个字符。点击 <strong>Check Names</strong> 按钮。

![图片](img_018.webp)

使用 Shift 键或 Ctrl 键选择所有参与的服务器。确保 <em>未选中</em> 群集计算机对象。

![图片](img_019.webp)

点击 <strong>OK</strong> 按钮。

![图片](img_020.webp)

点击 <strong>OK</strong> 按钮。

![图片](img_021.webp)

点击 <strong>Next ></strong> 按钮。

![图片](img_022.webp)

点击 <strong>Next ></strong> 按钮。

![图片](img_023.webp)

点击 <strong>Next ></strong> 按钮。

![图片](img_024.webp)

验证测试将开始运行。完成后，应会显示摘要界面。

![图片](img_025.webp)

假设验证检查全部通过，勾选 <strong>Create the cluster now using the validated node…</strong> 复选框，然后点击 <strong>Finish</strong> 按钮。

![图片](img_026.webp)

点击 <strong>Next</strong> 按钮。在文本框中输入 <strong>Cluster Name</strong>，并在相应的字段中输入 <strong>IP address</strong>。

![图片](img_027.webp)

点击 <strong>Next</strong> 按钮。

![图片](img_028.webp)

<em>取消选中</em>“<strong>Add all eligible storage to the cluster</strong>”（将所有符合条件的存储添加到集群）复选框。单击 <strong>Next</strong> 按钮。

![图片](img_029.webp)

进度条将显示集群配置进度。

![图片](img_030.webp)

集群配置完成后，单击 <strong>Finish</strong> 按钮。

在 <strong>Failover Cluster Manager</strong>（故障转移集群管理器）中展开集群对象，然后选择 <strong>Nodes</strong>（节点）。

![图片](img_031.webp)

确保所有参与的服务器均已列出，且状态为 <strong>Up</strong>。

在 <strong>Failover Cluster Manager</strong>（故障转移集群管理器）中展开集群对象，然后选择 <strong>Networks</strong>（网络）。

![图片](img_032.webp)

如果在配置集群之前添加并配置了第二个网络接口，列表中应至少显示两个网络。默认配置（如图所示）即可接受。

## 结语

至此，Windows Server 故障转移集群 (WSFC) 功能的安装和配置已完成。
