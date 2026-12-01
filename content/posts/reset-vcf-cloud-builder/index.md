---
title: "重置VCF的 Cloud Builder以便再次使用"
date: 2024-07-30T15:03:14
lastmod: 2024-07-30T15:03:37
categories:
  - "virtualization"
tags: ["未分类", "虚拟化", "SDDC", "VCF", "VMware"]
params:
  original_url: "https://omom.cc:4433/?p=3858"
aliases:
  - "/posts/重置vcf的-cloud-builder以便再次使用/"
---
当使用 Cloud Builder 部署完成 VCF 管理域以后，最终会显示如下图所示界面。如果你想继续使用 Cloud Builder 重新部署 VCF 管理域或者部署另外一个 VCF 实例，再去访问 Cloud Builder 时始终会停留在下图所示的界面。
![](img_001.png)
要想再次使用 Cloud Builder，可以重置 Postgres 数据库。SSH 以 admin 用户登录到 Cloud Builder 并切换到 root 用户，执行以下命令。
```shell
/usr/pgsql/13/bin/psql -U postgres -d bringup -h localhost

delete from execution;
delete from &quot;Resource&quot;;
\q
```
