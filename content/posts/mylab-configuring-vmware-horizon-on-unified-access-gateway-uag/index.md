---
title: "MyLab：在 Unified Access Gateway (UAG) 上配置 VMware Horizon"
date: 2023-11-09T10:27:29Z
lastmod: 2023-11-09T10:27:29Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "UAG"]
---

## 概述

本文将介绍如何在 Unified Access Gateway (UAG) 上配置 VMware Horizon。为了能一次性配置成功，请确保已配置好以下设备。[Unified Access Gateway](https://www.aaronrombaut.com/mylab-vmware-unified-access-gateway-uag/) 应已部署并完成配置。有关以下操作的详细信息，请参阅该链接：
* 登录设备设置 (Appliance Settings)
* 配置 NTP 服务器
* 配置 TLS 设置（管理接口和 Internet 接口）
* 配置 SAML 身份提供程序 (IdP)
* 配置高可用性设置（如果需要）
* 配置网络设置。

另一项应已预先配置好的技术是 [VMware Horizon Connection](https://www.aaronrombaut.com/mylab-vmware-horizon-connection-server/) 服务器。最理想的做法是为内部和外部端点分别部署独立的 Horizon Connection 服务器。在处理隧道和安全网关时，这些服务器的配置有所不同。请确保 Horizon Connection 服务器已配置好 TLS 证书。

## 验证 Unified Access Gateway (UAG) 设置

登录 Unified Access Gateway 并选择 <strong>Configure Manually</strong>。

![图片](img_001.webp)

<strong>Verify Network Settings</strong>

在 <strong>Advanced</strong> > <strong>System Configuration</strong> 下，验证：

<strong>UAG Name</strong> – <em>应</em>为完全限定域名 (FQDN)。

![图片](img_002.webp)

<strong>DNS</strong>

![图片](img_003.webp)

<strong>DNS Search</strong>

![图片](img_004.webp)

<strong>NTP Servers</strong>

![图片](img_005.webp)

---

在 <strong>Advanced</strong> > <strong>Network Settings</strong> 下，验证：

<strong>IPv4 Default Gateway</strong>

![图片](img_006.webp)

<strong>NIC 1 : Internet facing interface</strong>（IPv4 地址；IPv4 子网掩码；IPv4 静态路由）

![图片](img_007.webp)

<strong>NIC 2 : Management network interface</strong>（IPv4 地址；IPv4 子网掩码；IPv4 静态路由）

![图片](img_008.webp)

---

您将无法在 UI 中<em>直观地</em>验证 <strong>TLS</strong> <strong>Server Certificate Settings</strong> 和 <strong>SAML Settings</strong>。<em>如果</em>设备具有有效的管理接口 TLS 证书，浏览器将显示挂锁图标。

---

## 在 Unified Access Gateway (UAG) 的“身份验证设置”中配置智能卡或 PIV

在 <strong>General Settings</strong> > <strong>Authentication Settings</strong> 下，配置 <strong>X.509 Certificate</strong>。

![图片](img_009.webp)

滑动切换开关以 <strong>Enable X.509</strong> <strong>Certificate</strong>。在 <strong>Root and Intermediate CA Certificates</strong> 部分添加对用户智能卡或 PIV 令牌进行签名的<em>所有</em>中间证书和根证书。

![图片](img_010.webp)

<strong>注意：</strong>您将无法在 UI 中<em>直观地</em>验证已添加的证书。

---

## 配置 Horizon 与 UAG 之间的 SAML 信任（高阶概要）

1. 在 UAG 上，配置 <strong>SAML Identity Provider Settings</strong>。

![图片](img_011.webp)

1. 在 Horizon Connection Server（Windows 控制台）上，<strong>Change the Expiration Period for Service Provider Metadata on Connection Server</strong>。（https://docs.vmware.com/en/VMware-Horizon/2309/horizon-console-administration/GUID-3E170C23-097F-46D0-82BD-7CACFF04FC9A.html）

![图片](img_012.webp)

![图片](img_013.webp)

```
cs-samlencryptionkeyvaliditydays=number-of-days
cs-samlsigningkeyvaliditydays=number-of-days
```

![图片](img_014.webp)

1. 在 Horizon Connection Server（Horizon Console）上，<strong>启用</strong>、<strong>Configure a SAML Authenticator</strong>，并<strong>关联</strong> SAML 身份验证器与 Connection Server。

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

1. 在浏览器中，<strong>Generate SAML Metadata So That Connection Server Can Be Used as a Service Provider</strong>（https://docs.vmware.com/en/VMware-Horizon/2309/horizon-console-administration/GUID-C5D01C30-C84E-4199-92E8-9B1E324C40A5.html）

```
https://<fully-qualified-domain-name>/SAML/metadata/sp.xml
```

```
https://hzn-92-30.aaronrombaut.com/SAML/metadata/sp.xml
```

![图片](img_018.webp)

右键单击并选择 <strong>View Page Source</strong>（查看网页源代码）。

![图片](img_019.webp)

1. 在 UAG 上，使用上述步骤 4 中的元数据配置 <strong>SAML Service Provider Settings</strong>。

![图片](img_020.webp)

<strong>注意：</strong> 此处使用的 <strong>Service Provider Name</strong>（本示例中为 HorizonCS）将是在配置 Horizon Settings 时使用的名称（区分大小写），详见本文下一部分。

---

## 在 Unified Access Gateway (UAG) 上配置 VMware Horizon 设置

在 <strong>General Settings</strong> 下，展开 <strong>Edge Service Settings</strong>。

![图片](img_021.webp)

选择 <strong>Horizon Settings</strong> 右侧的齿轮图标。

![图片](img_022.webp)

展开 <strong>Enable Horizon</strong> 开关。填写必要的详细信息：

<strong>Connection Server URL</strong>

![图片](img_023.webp)

<strong>Connection Server URL Thumbprint</strong>（如果使用企业颁发的证书，则为必填项）

<strong>Connection Server IP mode</strong>

![图片](img_024.webp)

<strong>Client Encryption Mode</strong>

![图片](img_025.webp)

<strong>Auth Methods</strong> – 根据您的要求进行设置。如果仅使用智能卡或 PIV，请设置为<em>仅</em> X.509 Certificate。Passthrough 将允许使用用户名和密码。

![图片](img_026.webp)

<strong>Enable Blast</strong>

![图片](img_027.webp)

<strong>Blast External URL</strong>

![图片](img_028.webp)

<strong>SAML SP</strong> – 使用在设置 SAML Service Provider 时所用名称及其完全一致的大小写。

![图片](img_029.webp)

<strong>网关位置</strong>

![图片](img_030.webp)

<strong>禁用 HTML Access</strong> – HTML Access 无法与智能卡或 PIV 身份验证配合使用，因为浏览器不会传递令牌。<em>必须</em>使用胖客户端或瘦客户端上的 Horizon Client。

![图片](img_031.webp)

---

## 在 Horizon Console 上禁用网关

当 Unified Access Gateway (UAG) 与 Horizon Connection Server 关联时，UAG 将处理安全网关和 BLAST 安全网关功能。关联的 Horizon Connection Server 上<strong>必须</strong>关闭这些功能。

在 Horizon Console 中，导航至 <strong>设置</strong> > <strong>服务器</strong> > <strong>Connection Server</strong>。从列表中选择一个 <strong>Connection Server</strong>，然后选择 <strong>编辑</strong>。

![图片](img_032.webp)

在 <strong>常规</strong> 选项卡上的 <strong>HTTP(s) 安全隧道</strong> 下，取消选择 <strong>使用安全隧道连接到计算机</strong>。

![图片](img_033.webp)

在 <strong>常规</strong> 选项卡上的 <strong>Blast 安全网关</strong> 下，选择 <strong>不使用 Blast 安全网关</strong>。

![图片](img_034.webp)

---
