---
title: "连接到 View ADAM 数据库"
date: 2022-02-15T16:55:53
lastmod: 2023-04-21T22:46:48
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "Horizon View", "View", "数据库", "虚拟桌面"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2192"
aliases:
  - "/posts/连接到-view-adam-数据库/"
---
1. 在您的 View 连接服务器计算机上启动 ADSI 编辑器 实用程序。
2. 在控制台树中，选择连接到。
3. 在“选择或键入标识名或命名上下文”文本框中，键入标识名
`DC=vdi, DC=vmware, DC=int`
4.在“选择或键入域或服务器”文本框中，选择或键入` localhost:389` 或 View 连接服务器计算机的完全限定域名 (FQDN)，后跟端口 389。
> `例如：localhost:389 或 mycomputer.mydomain.com:389`
5. 单击确定。
选择并展开 DC=vdi,dc=vmware,dc=int。
> 注意：如果您无法使用 dc=vdi,dc=vmware,dc=int 进行连接，请尝试使用 dc=vdi;dc=vmware;dc=int。
