---
title: "vCLS 撤回模式"
date: 2023-05-24T13:36:59
categories:
  - "virtualization"
tags: ["未分类", "DRS", "HA", "vCenter", "vCLS", "服务", "集群"]
params:
  original_url: "https://omom.cc:4433/?p=2788"
aliases:
  - "/posts/vcls-撤回模式/"
---
## 撤回模式步骤
1. 使用 vSphere Client
2. 登录到 vSphere Client。
导航到必须禁用 vCLS 的集群。从浏览器的 URL 复制集群域 ID。该 ID 应类似 domain-c<number>。

> 注意： 
您只需要复制 URL 的 `domain-c<number> `部分。
例如：在 vSphere Client 中导航到集群时，您的 URL 类似于以下格式：`https://<fqdn-of-vCenter-server>/ui/app/cluster;nav=h/urn:vmomi:ClusterComputeResource:domain-c8:eef257af-fa50-455a-af7a-6899324fabe6/summary。`您只需要复制` domain-c8` 以在下面的步骤中使用。
 
3. 导航到 vCenter Server，再导航到配置选项卡。
4. 单击高级设置部分，然后单击编辑设置按钮。
5. 添加一个名称为 `config.vcls.clusters.domain-c<number>.enabled` 且值为 `False `的新条目。 

注意：`True` 和` False `不区分大小写，因此这两个值采用大小写均可接受。
 
6. 单击保存。
7. vCLS 监控服务将启动 vCLS 虚拟机的清理，用户将开始看到删除虚拟机的任务。 
8. 如果此集群启用了 DRS，则它将不起作用，并会在集群摘要中显示额外的警告。在此集群上重新启用 vCLS 之前，DRS 将一直处于禁用状态。 
要从集群中移除撤回模式，请在上面的步骤 5 中将值更改为 `True`。

> 注意：True 和 False 不区分大小写，因此这两个值采用大小写均可接受。
 
10. 在集群上配置撤回模式后，该集群的条目将保留在“vCenter 高级设置”中。无法从 vSphere Client 中删除此条目，且保留此条目也不会出现任何问题。
