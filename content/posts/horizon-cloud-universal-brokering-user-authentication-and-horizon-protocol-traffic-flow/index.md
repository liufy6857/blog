---
title: "Horizon Cloud Universal Brokering：用户身份验证与 Horizon 协议流量"
date: 2021-01-01T03:22:25
lastmod: 2021-01-01T03:23:42
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Horizon", "单点登录", "流量", "架构"]
---

## 简介

Microsoft Azure 上的 Horizon Cloud Service（HCS Azure）提供两种不同的代理方法，用于将远程资源从您的 HCS Azure POD 交付给最终用户：1）Universal Broker 和 2）单 POD Broker。在本文中，我将解释什么是 Universal Broker，以及当用户访问 Horizon Cloud 虚拟桌面和 RDSH 已发布应用程序时，用户身份验证和协议流量的流动方式。

VMware Universal Brokering（UB）是一种云托管的代理解决方案，也称为“NEXT-GEN BROKERING”，自 Horizon Cloud Service（HCS）2020 年 9 月发行版起公开发布。与单 POD Broker 不同，所有关联 POD 的用户身份验证（主 XML API）都通过 UB 进行，只有协议流量（Blast/PCoIP）通过 Unified Access Gateway（UAG）路由。

## <strong>Universal Brokering 逻辑架构</strong>

![图片](img_001.webp)

## <strong>Universal Broker 的优势</strong>

- Universal Broker 提供单个完全限定的域名（FQDN），用于访问来自多个 HCS Azure POD 的资源。
- 消除了扩展时对第三方 GSLB 解决方案的需求。
- 单个分配可以跨越多个 HCS POD，无论 Azure 位置如何。

注意：由于 UB 是云托管的代理解决方案，客户端设备必须能够访问公共互联网才能使用 Universal Broker 功能。Universal Broker 的系统要求可以在[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-BFD50C8F-99C2-494B-B2DD-024643AEFBED.html)找到。

## <strong>用户身份验证和代理流程</strong>

![图片](img_002.webp)

1. 用户通过互联网访问 UB FQDN（主协议 XML API），使用 AD 用户名和密码登录。

2. UB 以加密格式将身份验证请求转发到随机 POD 管理器（即 Node Manager）。

3. POD 管理器解密密码并将其转发到 ADDS 进行身份验证。

4. 如果用户通过身份验证，POD 管理器将身份验证状态返回给 UB（此处将创建一个包含用户信息的会话对象）。

5. UB 向用户发送已授权池/桌面的列表。如果用户未通过身份验证，UB 将关闭与客户端的连接。

6. 用户在浏览器或 Horizon 客户端中选择池/桌面图标。UB 验证用户是否存在正在进行的会话（浮动池）。如果用户没有现有会话，UB 将根据 POD 健康状况、可用性、站点设置和地理检测（如适用）选择一个 POD。

7. UB 要求 POD 管理器为用户分配桌面。

8. POD 共享桌面连接详细信息 + JWT（JSON Web Token）令牌。UAG 也从 POD 管理器获取相同的 JWT 令牌。JWT 令牌对每个新用户会话都是唯一的，有效期为 5 分钟。

9. UB 将 POD 的 FQDN 添加到步骤 8 中 POD 共享的详细信息之上，并将信息发送给客户端。

10. 客户端将在步骤 9 中从 UB 收到的桌面连接信息提供给 UAG，并建立到桌面的连接。

---

注意：一旦客户端与桌面建立了协议会话，UB 就会将桌面信息添加到步骤 4 中创建的会话对象中。会话对象的最长生命周期为 24 小时。

## <strong>已知限制</strong>

截至 2020 年 10 月 31 日发行版，Universal Broker 支持 Horizon 功能的特定子集。请访问 docs.vmware [页面](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-26FA255F-D0A3-48B4-8B4B-C8B9F9852A05.html)了解详细信息。

## <strong>结论</strong>

Universal Broker 提供单个 FQDN 来访问来自多个 HCS Azure POD 的资源。单个分配可以跨越多个 HCS Azure POD。桌面将根据 POD 可用性、站点配置和地理检测，从与 Universal Broker 关联的任何 POD 分配给用户。此功能对在单个 HCS 控制平面帐户下拥有多个 POD 的客户，以及寻求 Azure 上 Horizon Cloud 灾难恢复能力的客户有很大帮助。

希望本文能帮助您更好地了解 Universal Broker 功能、用户身份验证和 Horizon 协议流量。
