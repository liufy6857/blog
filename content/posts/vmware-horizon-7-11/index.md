---
title: "VMware Horizon 7.11"
date: 2019-12-14T15:34:52
lastmod: 2019-12-14T15:34:52
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 7", "版本"]
---

VMware 已于 2019 年 12 月 12 日发布 Horizon 7.11。新版本包含对 Horizon Connection Server 和 Horizon Agent 的许多新功能与增强。请阅读[发行说明](https://docs.vmware.com/en/VMware-Horizon-7/7.11/rn/horizon-711-view-release-notes.html)以了解新版本的详细信息。

[发行说明](https://docs.vmware.com/en/VMware-Horizon-7/7.11/rn/horizon-711-view-release-notes.html#whatsnew)

[新功能](https://blogs.vmware.com/euc/2019/12/whats-new-vmware-horizon-html.html)

## Horizon 7.11 安装与升级

<strong><em>开始之前：</em></strong>

- <strong>关于安装 VMware View Composer 的重要说明</strong>
  如果您计划安装或升级到 View Composer 7.2 或更高版本，必须将 Microsoft .NET framework 升级到 4.6.1 版本。否则安装将失败。
- <strong>关于安装 VMware Tools 的重要说明</strong>
  如果您计划安装从 VMware Product Downloads 下载的 VMware Tools 版本，而不是 vSphere 提供的默认版本，请确保该 VMware Tools 版本受支持。要确定支持哪些 VMware Tools 版本，请转到 [VMware Product Interoperability Matrix](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php)，选择解决方案 <strong>VMware Horizon View</strong> 及版本，然后选择 <strong>VMware Tools (downloadable only)</strong>。

1. 从 myvmware.com 下载 Horizon 7.11 安装程序。

- ![图片](img_001.webp)

2. 以管理员权限执行 Horizon 7.11 安装程序，并按照屏幕上的说明操作。

![图片](img_002.webp)

- ![图片](img_003.webp)

![图片](img_004.webp)

![图片](img_005.webp)

3. 确认安装已成功完成，并等待几分钟让 Horizon Connection Server 相关服务启动。

<strong><em>注意：</em></strong>此版本中，Connection Server 实例和安全服务器接收的 HTTP 请求转发规则已发生变化。如果您在 `locked.properties` 中定义了自定义 `frontMapping` 条目，请在升级前将其移除。如果您希望禁止管理员连接到某些 Connection Server 实例，则不要定义自定义 `frontMapping` 条目，而是在 `locked.properties` 中添加以下条目：

`frontServiceWhitelist = tunnel|ajp:broker|ajp:portal|ajp:misc|moved:*|file:docroot`

在安全服务器上，此条目会自动应用，无需在 `locked.properties` 中设置。

4. 从 7.11 版本开始，访问 Horizon 管理门户时，您将看到 Horizon Console（HTML5）和 Horizon Administration（Flex）选项。使用 https://ConnectionServer-Fqdn-Or-Ip/admin 访问管理门户。

Horizon Console（HTML5）

![图片](img_006.webp)

![图片](img_007.webp)

Horizon Administration（Flex）

![图片](img_008.webp)

![图片](img_009.webp)
