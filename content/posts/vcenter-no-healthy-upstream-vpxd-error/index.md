---
title: "vCenter 图形界面报错“no healthy upstream”：vmware-vpxd 服务无法启动"
date: 2020-10-20T15:00:49+00:00
lastmod: 2020-10-20T23:36:08+00:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "vCenter", "证书", "排错", "服务"]
---

我最近遇到了一个问题——在成功升级主板后，无法访问 vCenter（v7 Update 1）设备。观察到的错误如下：
————————————————————————————————

1.<strong>访问 vCenter GUI –</strong> <em>“No healthy upstream”</em>

![图片](img_001.webp)

2.<strong>启动“vCenter server (vmware-vpxd)</strong> <strong>service”</strong> 会立即失败 – <em>“启动服务 'vpxd' 时出错”</em>

![图片](img_002.webp)

3.<strong>使用之前保存的书签（URL）跳转到 vCenter 登录页面 –</strong>“<em>[400] 向 vCenter Single Sign-On 服务器发送身份验证请求时出错 – 在 vCenter Single Sign-On 设置期间处理元数据时出错 – 无法连接到 VMware Lookup Service https://:443/lookupservice/sdk – SSL 证书验证失败。”</em>

![图片](img_003.webp)

好吧，最后一个错误具有误导性，因为我知道我没有更改任何证书，因此我将其排除在外，而且我还能成功从 vCenter 解析 FQDN，这意味着 DNS 工作正常。

在花了几个小时进行故障排查、重启设备、监控日志和 Google 搜索之后——我找不到任何具体的东西可供进一步挖掘，直到我注意到 vCenter 的时间穿越到了未来！即 2026 年，尽管它已设置为与 ESXi 主机同步时间（而主机上的时间是正确的）：

<strong>vCenter 时间</strong>

<strong>ESXi 主机时间</strong>

![图片](img_004.webp)

![图片](img_005.webp)

我的新主板出厂时的 BIOS 时间戳是 2014 年（我立即更新了它），也就是 6 年前，而不是 vCenter 决定跳到的未来。

无论如何，将“Synchronization Settings”中的模式切换到“disabled”，然后再切回“host”——就解决了时间同步问题，随后所有 vCenter 服务都成功启动：

![图片](img_006.webp)

希望这能有所帮助……祝你好运！
