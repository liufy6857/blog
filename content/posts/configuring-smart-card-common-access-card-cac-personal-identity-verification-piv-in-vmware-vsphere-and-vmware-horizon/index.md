---
title: "在 VMware vSphere 和 VMware Horizon 中配置智能卡 | 通用访问卡 (CAC) | 个人身份验证 (PIV)"
date: 2023-11-22T08:19:51Z
lastmod: 2023-11-22T08:19:51Z
categories:
  - "virtual-desktop"
tags: ["VMware", "vSphere", "Horizon", "虚拟桌面", "智能卡", "CAC/PIV"]
---

## 概述

我在实验室中使用 Yubico 出品的 YubiKey 5Ci。这使我能够通过智能卡接口进行登录。如果您正在寻找如何在实验室中配置智能卡访问的相关信息，请参考以下博文：[MyLab: Smart Card Authentication](https://www.aaronrombaut.com/mylab-smart-card-authentication/)

## 证书、智能卡与 YubiKey

首先，智能卡本质上就是存储基于用户的证书的存储设备。它可以是外观类似于带芯片的借记卡或信用卡的实体卡片。另一种选择可以是像 YubiKey 这样的 USB 存储设备，它同样可以充当智能卡。

域中需要存在并配置好证书颁发机构（Certificate Authority，CA）。我还写过一篇关于配置证书颁发机构的博文，[MyLab: The Certificates](https://www.aaronrombaut.com/mylab-the-certificates/)。谈到证书，就涉及到信任链。该信任链可以包含一个或多个签名证书。通常情况下，我常见的是两级结构（一个中级 CA 和一个根 CA），但这<em>并没有统一的标准</em>。这里需要记住的关键点是，构成信任链的<em>所有</em>证书都<em>必须</em>存在，该信任链才能被信任。在我的实验室中，有一个根 CA 和一个中级 CA。我的实验室环境相当简单。某些环境可能由多个根 CA 服务器以及随后的多个中级 CA 服务器组成，信任链可能会变得很长。

## 前提条件

在设置智能卡身份验证之前，请确保已配置好以下前提条件。

1. 确保 vCenter Server 已配置受信任的 TLS 证书。(https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-BD70615E-BCAA-4906-8E13-67D0DBF715E4.html)
2. 确保 vCenter Server 已配置使用 <strong>Active Directory over LDAP</strong> 的<strong>标识源（Identity Source）</strong>。(https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-98B36135-CDC1-435C-8F27-5E0D0187FF7E.html)
3. 将管理用户分配给 Administrator 角色，最好使用 Active Directory 安全组。(https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-7877D42E-9EB3-40D3-B92F-E86559966BBC.html)
4. 配置<strong>反向代理（Reverse Proxy）</strong>并<em>重启</em>虚拟机。（详情见下一节）(https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-DE48ED27-E48B-4FDA-B3C8-DD7127BF6879.html)

## VMware vSphere

这里的大致步骤如下：

1. 配置 vCenter Server 以请求证书。
2. 激活智能卡配置。
3. 应用证书吊销策略。

<strong>配置 vCenter Server 以请求证书</strong>

参考：https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-DE48ED27-E48B-4FDA-B3C8-DD7127BF6879.html

<strong>注意</strong>：这需要将证书文件<em>上传</em>到 vCenter Server 设备（vCenter Server Appliance）。在某些组织中，直接使用 WinSCP 或类似工具即可。如果组织没有此类工具或不允许使用这些工具，有时也可以通过 SSH 连接到 vCenter Server 设备，并使用 <strong>vi</strong> 来写入文件。

首先拍摄一个全新的快照！

对于本操作，我将使用完全限定域名（FQDN）通过 SSH 连接到 vCenter Server 设备。如果出现提示，输入 <strong>shell</strong> 以启动 BASH。

![图片](img_001.webp)

我们需要创建<em>并</em>填充一个名为 <strong>clienttrustCA.pem</strong> 的文件，其中包含用于签署存储在智能卡或 PIV 上的用户证书的<em>所有</em>证书（所有根证书和中级证书）。

正如您所看到的，我的设备当前不包含该文件。

```
/usr/lib/vmware-sso/vmware-sts/conf/clienttrustCA.pem
```

![图片](img_002.webp)

我将在桌面上打开这些证书文件，并创建一个<strong>单一的</strong>临时文件。

![图片](img_003.webp)

复制临时文件中的所有内容，使其保存在剪贴板缓冲区中。

在 SSH 窗口中，使用 <strong>vi</strong> 创建一个新文件。

```
vi /usr/lib/vmware-sso/vmware-sts/conf/clienttrustCA.pem
```

按字母 <strong>p</strong> <em>放置（Put）</em>内容，或者在按字母 <strong>i</strong> 进入插入模式后直接粘贴剪贴板中的内容。

![图片](img_004.webp)

保存文件 [在 <strong>vi</strong> 中，输入冒号 (:) 然后输入 w（写入）和 q（退出）]，并通过 <em>cat</em> 输出文件内容，以确保读取文件没有任何问题。

```
:wq
```

![图片](img_005.webp)

<strong>clienttrustCA.pem</strong> 文件的文件权限应为：

```
-rw-r--r-- 1 root root      0 Nov 27 10:09 clienttrustCA.pem
```

KB 指南中提到要<strong>重启安全令牌服务（Security Token Service，STS）</strong>，但我发现这并不管用，所以直接重启整台虚拟机即可。

```
/usr/lib/vmware-vmon/vmon-cli --restart sts
```

---

<strong>激活智能卡配置。</strong>

参考：https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-6C2C8A6E-612D-49B8-B300-81606957D120.html

登录 vSphere Client 并导航至<strong>管理（Administration）</strong> > <strong>Single Sign On</strong>：<strong>配置（Configuration）</strong> > <strong>身份提供程序：智能卡身份验证（Identity Provider: Smart Card Authentication）</strong>。在<strong>身份验证方法（Authentication Method）</strong>表中选择<strong>编辑（Edit）</strong>。

![图片](img_006.webp)

若用于测试，选择<strong>启用这两个选项（Enable both options）</strong>。

若用于生产环境，选择<strong>启用智能卡身份验证（Enable smart card authentication）</strong>。

![图片](img_007.webp)

注销 vSphere Client 并重新登录时，现在应该会出现一个名为<strong>使用智能卡身份验证（Use Smartcard authentication）</strong>的新选项。

![图片](img_008.webp)

请确保已为用于测试登录的智能卡用户配置了登录该设备的权限，并且已在浏览器中配置了智能卡读取器。配置并确认智能卡身份验证后，请务必根据需要调整上述身份验证方法（仅使用智能卡与同时使用两种方法）。

![图片](img_009.webp)

---

## 故障排除

我发现浏览器 Cookie 经常会造成干扰……<em>非常频繁</em>。有时，只需清除浏览器 Cookie 并重启浏览器就<em>足够解决问题了</em>。

---

如果您<strong>无法</strong>登录，<em>可能</em>需要调整<strong>证书吊销（Certificate revocation）</strong>设置。返回 vSphere Client，导航至<strong>管理（Administration）</strong> > <strong>Single Sign On</strong>：<strong>配置（Configuration）</strong> > <strong>身份提供程序：智能卡身份验证（Identity Provider: Smart Card Authentication）</strong>。在<strong>智能卡身份验证设置（Smart card authentication settings）</strong>下，选择<strong>证书吊销（Certificate revocation）</strong>，然后进行编辑。

![图片](img_010.webp)

根据需要更改<strong>吊销检查（Revocation check）</strong>设置。

![图片](img_011.webp)

---

### 无法验证提交的凭据（Unable to validate the submitted credential）。

尝试登录设备时，您收到消息：<strong>无法验证提交的凭据。（Unable to validate the submitted credential.）</strong>

![图片](img_012.webp)

解决此问题的方法是在<strong>管理（Administration）</strong> > <strong>Single Sign On：配置（Configuration）</strong> > <strong>身份提供程序：智能卡身份验证（Identity Provider: Smart Card Authentication）</strong>下添加证书。可能是自初始配置以来启用了较新的签名 CA。

点击<strong>智能卡身份验证设置（Smart card authentication settings）</strong>：<strong>受信任的 CA 证书（Trusted CA certificates）</strong>下的<strong>添加（Add）</strong>。

![图片](img_013.webp)

---

### 使用 Firefox 时提示需要用户名和密码

尝试使用 Firefox 登录设备时，收到消息 <strong>User Name and password are required.</strong>（需要用户名和密码）。

参考：https://kb.vmware.com/s/article/90207

![图片](img_014.webp)

<strong>启用在 CORS 预检请求中使用客户端证书的标记：</strong>

```
about:config
```

![图片](img_015.webp)

将以下配置项切换为 <strong>true</strong>。

```
network.cors_preflight.allow_client_cert
```

![图片](img_016.webp)

清除所有 Cookie，关闭浏览器，打开一个新的 Firefox 窗口，然后再次尝试使用智能卡（Smart Card）进行身份验证。

---

### 无论使用何种浏览器均提示需要用户名和密码

尝试登录设备时（无论使用何种浏览器），都会收到消息 <strong>User Name and password are required.</strong>（需要用户名和密码）。

首先应检查 vCenter 上的日志

```
tail -f /var/log/vmware/sso/websso.log
```

![图片](img_017.webp)

可能找到的消息示例：

```
Responded with ERROR 401 message Unable to validate the submitted credential.
```

```
Ignoring exception while iterating providers: Failed in account linking using certificate SAN: <username>@domain.com
```

检查用户证书的主题备用名称（SAN）中是否包含与该用户的 Active Directory 用户主体名称（UPN）相匹配的条目。

![图片](img_018.webp)

请注意，vCenter 在搜索用户时会查询 Windows 2000 之前的条目。

![图片](img_019.webp)

![图片](img_020.webp)

---
