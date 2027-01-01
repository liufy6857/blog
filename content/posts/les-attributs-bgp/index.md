---
title: "BGP 属性"
date: 2013-01-27T19:24:00.000-05:00
lastmod: 2013-01-29T12:20:31.199-05:00
categories:
  - "network"
tags: ["BGP", "路由协议", "网络"]
---

以下是 BGP 属性的概览。

![图片](img_001.webp)

我还要补充说明某些属性对流量的影响，以及在使用 route-map 时应对其应用的方向。

| 属性 | 应用方向 | 受影响的流量方向 |
| --- | --- | --- |
| <strong>Weigth</strong><br><em>Cisco 专有</em> | Inbound | Outbound |
| <strong>Local Preference</strong><br><em>Well know and Discretionary</em> | Inbound | Outbound |
| <strong>AS_Path</strong><br><em>Well know and Mandatory</em> | Outbound | Inbound |
| <strong>Origin</strong><br><em>Well know and Mandatory</em> | Outbound | Inbound |
| <strong>MED</strong><br><em>Optional and Non-transitive</em> | Outbound | Inbound |
