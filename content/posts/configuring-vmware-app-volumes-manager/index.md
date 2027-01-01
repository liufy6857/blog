---
title: "配置 VMware App Volumes Manager"
date: 2021-03-17T19:56:12Z
lastmod: 2021-03-17T19:56:12Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "App Volumes"]
---

## 先决条件

在按照本页操作之前，应至少安装一个 App Volumes Manager。请参阅[安装 VMware App Volumes Manager](https://www.aaronrombaut.com/vmware-end-user-computing-euc-technologies/vmware-app-volumes/installing-vmware-app-volumes-manager/)页面。

确保基础架构中的所有服务器都存在正向和反向查找的域名系统 (DNS) 记录。

## 证书要求

App Volumes Manager 的证书采用 <strong>Privacy Enhanced Mail (PEM)</strong> 格式。下表是所需文件的快速参考，后文将提供更深入的详细信息。

| 使用场景 | 文件名 | 文件系统位置 |
| --- | --- | --- |
| Web 界面证书 | <user-defined>.crt | C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf |
| Web 界面密钥 | <user-defined>.key | C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf |
| Active Directory (LDAPS) | adCA.pem | C:\Program Files (x86)\Cloud Volumes\Manager\config |
| vCenter 证书 | cacert.pem | C:\Program Files (x86)\Cloud Volumes\Manager\config |

### 使用 CA 签名的证书替换自签名证书

Web 界面使用在最初安装 App Volumes Manager 时安装的自签名证书。应将其替换为 PEM 格式的证书和密钥。如果计划使用负载均衡器，请确保将负载均衡的完全限定域名设置为通用名称 (CN) 属性，并将每个 App Volumes Manager 的完全限定域名添加到证书的使用者备用名称 (SAN) 属性中。

将证书和密钥文件添加到 <strong>C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf</strong> 目录。

![图片](img_001.webp)

以管理员身份打开 <strong>nginx.conf</strong> 文件。

编辑第 57 行 (ssl_certificate) 和第 58 行 (ssl_certificate_key)，使其反映上传的证书和密钥的文件名。

![图片](img_002.webp)

重启 <strong>App Volumes Manager</strong> 服务。

### Active Directory (LDAPS) 证书

若要使用安全 LDAP (LDAPS)，需要为 Active Directory 域控制器证书签名的中间证书和根证书。经验证可行的证书链顺序为：根证书 + 中间证书。该证书链命名为 <strong>adCA.pem</strong>，位于 <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong>。

从根证书开始逐一打开每个文件，全选 (ctrl + a) 内容并复制 (ctrl + c)，包括 <strong>—–BEGIN CERTIFICATE—–</strong> 和 <strong>—–END CERTIFICATE—–</strong>，然后粘贴 (ctrl + v) 到一个新文件中。如果存在多个中间证书，请继续在根证书之后粘贴中间证书，不要添加额外的空格。证书链示例如下所示。

```
-----BEGIN CERTIFICATE-----
root certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
intermediate certificate details removed for brevity
-----END CERTIFICATE-----
```

将此文件另存为 <strong>adCA.pem</strong>，保存到 <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> 目录中。

### vCenter 证书

设置 Machine Manager 时，需要 vCenter 证书以信任 vCenter Server。经验证可行的证书链顺序为：根证书 + 中间证书 + 计算机证书。该文件保存为 <strong>cacert.pem</strong>，放置在 <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> 目录中。

从根证书开始逐一打开每个文件，全选 (ctrl + a) 内容并复制 (ctrl + c)，包括 <strong>—–BEGIN CERTIFICATE—–</strong> 和 <strong>—–END CERTIFICATE—–</strong>，然后粘贴 (ctrl + v) 到一个新文件中。如果存在多个中间证书，请继续在根证书之后粘贴中间证书，不要添加额外的空格。在中间证书之后继续粘贴计算机证书，同样不要添加额外的空格。证书链示例如下所示。

```
-----BEGIN CERTIFICATE-----
root certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
intermediate certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
machine certificate details removed for brevity
-----END CERTIFICATE-----
```

将此文件另存为 <strong>cacert.pem</strong>，保存到 <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> 目录中。

### 将 PKCS#12 格式证书转换为 PEM

提取证书。

```
openssl pkcs12 -in mycaservercert.pfx -nokeys -out mycaservercert.pem
```

提取密钥。

```
openssl pkcs12 -in mycaservercert.pfx -nodes -nocerts -out mycaservercertkey.pem 
```

将密钥转换为 RSA。

```
openssl rsa -in mycaservercertkey.pem -check -out mycaservercertkeyrsa.pem
```

## 服务帐户

您可能需要创建一个服务帐户，供 App Volumes Manager 连接到 Active Directory 时使用。

还需要另一个帐户来将 App Volumes Manager 连接到 vCenter Server。此帐户可以与上述帐户相同、也可以是另一个 Active Directory 帐户，或者是本地 vCenter 用户帐户。可以为该用户分配 vCenter 中的 Administrator 角色，也可以创建具有部分权限的自定义 vCenter Server 角色。(https://docs.vmware.com/en/VMware-App-Volumes/2009/app-volumes-admin-guide/GUID-505624F3-F3EB-428C-BEA0-5BD7F6095A1F.html)

## 安全组

您可能需要创建各种安全组；至少需要一个用于 <strong>App Volumes Manager Administrators</strong> 的安全组。不过，我建议还创建其他组用于放置最终用户。这将使分配应用程序变得容易得多，并有助于许可证跟踪。

## 配置 App Volumes Manager

打开 Web 浏览器并输入您正在配置的 App Volumes Manager 的完全限定域名 (FQDN)。

![图片](img_003.webp)

将显示 <strong>Welcome to App Volumes Manager</strong> 窗口。

点击 <strong>Get Started</strong> 按钮。

### 许可证 (License)

将许可证更新为购买时获取的许可证。这将允许您向虚拟机附加三个以上的 App Volumes。

[无屏幕截图]

### AD 域 (AD Domains)

在 <strong>AD Domains</strong> 选项卡上填写详细信息以注册 Active Directory 域。

![图片](img_004.webp)

点击 <strong>Register</strong> 按钮。

![图片](img_005.webp)

点击 <strong>Next</strong> 按钮。

### 管理员角色

在 <strong>Choose Group:</strong>（选择组：）文本框中添加 <strong>users</strong>（用户）或 <strong>security groups</strong>（安全组）以授予管理活动权限。

单击 <strong>Search</strong>（搜索）按钮。

确保 <strong>Choose Group:</strong>（选择组：）下拉选择框中填入了正确的组。

![图片](img_006.webp)

单击 <strong>Assign</strong>（分配）按钮。

确认添加的组已分配 <strong>Administrators</strong>（管理员）角色。<strong>注意</strong>：这里需要说明的是，如果您的管理用户仅具有智能卡登录方式，则在 App Volumes 中<strong>将无法使用</strong>。目前，用户名和密码是唯一的登录方式。可以使用服务帐户，也可以创建使用用户名和密码身份验证的备用帐户。

![图片](img_007.webp)

单击 <strong>Next</strong>（下一步）按钮。

### 计算机管理器

在 <strong>Machine Managers</strong>（计算机管理器）选项卡中填写计算机管理器的详细信息。

![图片](img_008.webp)

单击 <strong>Save</strong>（保存）按钮。

![图片](img_009.webp)

单击 <strong>Next</strong>（下一步）按钮。

### 存储

从 <strong>Packages</strong>（程序包）和 <strong>Writable Volumes</strong>（可写卷）窗格中选择 <strong>Default Storage Location</strong>（默认存储位置）。

![图片](img_010.webp)

单击 <strong>Next</strong>（下一步）按钮。

选择 <strong>Import volumes immediately</strong>（立即导入卷）单选按钮。

![图片](img_011.webp)

单击 <strong>Set Defaults</strong>（设置默认值）按钮。

根据需要勾选相应复选框，或单击表头中的复选框以全选。

![图片](img_012.webp)

单击 <strong>Upload</strong>（上传）按钮。

![图片](img_013.webp)

在 <strong>Confirm Upload Templates</strong>（确认上传模板）窗口中单击 <strong>Upload</strong>（上传）按钮。

### 设置

请检查此处的设置。我修改的一个设置在 <strong>Active Directory</strong> 部分。我将 <strong>Non-Domain Entities</strong> 更改为 <strong>Allow</strong>，以便未加入域的计算机可见并可用于置备。

如果您进行了任何更改，请务必点击 <strong>Save</strong> 按钮。

[无屏幕截图]

## 故障排除

<strong>Web Interface Not Trusted</strong>：请参阅将自签名证书替换为 CA 签名证书

![图片](img_014.webp)

<strong>Active Directory Domain Not Trusted</strong>：请参阅 Active Directory (LDAPS) 证书

![图片](img_015.webp)

<strong>vCenter Server Certificate Not Trusted</strong>：请参阅 vCenter 证书

![图片](img_016.webp)

## 参考资料

<strong>将自签名证书替换为 CA 签名证书</strong>：https://docs.vmware.com/en/VMware-App-Volumes/4/com.vmware.appvolumes.admin.doc/GUID-EFCC36A2-1609-4B47-969E-2A0CF9BC9B68.html

<strong>在 App Volumes Manager 中配置 CA 证书</strong>：https://docs.vmware.com/en/VMware-App-Volumes/4/com.vmware.appvolumes.admin.doc/GUID-4EA6EF73-7800-4241-9162-2C407AC4AA7A.html

<strong>App Volumes 2.12.1 – vCenter Certificate becomes unverified. (2150281)</strong>：https://kb.vmware.com/s/article/2150281

---
