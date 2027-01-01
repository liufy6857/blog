---
title: "将 ESXi 从 vSS 迁移到 vDS 7.0 失败：ThrowableProxy.cause"
date: 2020-04-11T10:45:57+00:00
lastmod: 2020-05-13T15:51:26+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "ESXi", "vDS", "vSS", "迁移", "排错"]
---

我在实验室中遇到了一个问题，无法将 ESXi 主机从 vSphere Standard Switch（vSS）迁移到 vSphere Distributed Switch（vDS），我花了一段时间回溯以理解错误所在以及可能的原因。这篇博客希望能帮助处于相同情况的读者并帮助解决问题。

<strong>环境：</strong>ESXi v7.0、vCenter v7.0、vDS v7.0。

<strong>描述：</strong>尝试从 vSS 迁移到 vDS 时，ESXi 主机会失去连接，或者网络更改会被回滚。vSS 有两个活动的 <em>vmnics</em>（pNICs），即使只迁移单个 <em>vmnic</em>，迁移到 vDS 也会失败。

<strong>错误：</strong><em>与远程主机通信时出错。</em>

- <em>网络配置更改断开了主机与 vCenter server 的连接，并且已被回滚。</em>
- <em>ThrowableProxy.cause</em> 
  <em>网络配置的更改断开了主机与 vCenter Server 的连接。该更改已被回滚。</em>

![图片](img_001.webp)

我的实验室运行在嵌套环境中，因此同时运行着多个版本的 VMware 产品。我通常会备份配置并从一个环境恢复到另一个环境，以便快速搭建环境。在这种情况下，我从 vCenter v6.7 备份了 vDS v6.6 的配置，将其恢复到 vCenter v7.0 上，并将 vDS 升级到 v7.0——这应该没有问题，因为备份/恢复和升级过程是有支持且记录在文档中的。

<strong>原因：</strong>在升级到 vDS 7.0 之前和之后，我修改了 DVuplink 和 Portgroups 的名称。

<strong>解决方案：</strong>从头创建一个新的 vDS 7.0——这样工作正常，ESXi 主机的迁移也顺利进行。

希望这个快速的解决方案能帮助到处于类似情况的人。
