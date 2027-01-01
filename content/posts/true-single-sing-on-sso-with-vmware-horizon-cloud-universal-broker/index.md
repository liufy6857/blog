---
title: "使用 VMware Horizon Cloud Universal Broker 实现 True SSO"
date: 2020-12-01T01:35:13
lastmod: 2020-12-01T01:35:13
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "True SSO", "单点登录", "Horizon"]
---

Horizon Cloud 环境与 VMware Workspace ONE 的集成是使用 True SSO 功能的先决条件。当 Horizon Cloud 环境配置了 True SSO 后，已通过 Workspace ONE 用户门户身份验证的最终用户将能够启动其有权使用的桌面或应用程序，而无需提示输入 Active Directory 凭据。观看下方视频，了解启用和不启用 True SSO 时用户体验的差异。

截至 2020 年 11 月，Azure 上的 Horizon Cloud 为将远程资源从您的 HCS Azure POD 交付给最终用户提供了两种不同的代理方法：1) Universal Broker 和 2) Single-POD Broker。True SSO 集成方法会因您选择的代理方法而略有不同。

- <strong>Universal Broker 的 True SSO</strong>
  - Workspace ONE Intelligent Hub 与 Horizon Cloud 环境集成。
  - 安装并配置 Workspace ONE Access Connector。
  - 在 Horizon Cloud 管理控制台中配置 True SSO。
  - Workspace ONE HUB 服务中默认启用 TrueSSO 功能。

- <strong>Single-POD Broker 的 True SSO</strong>
  - Workspace ONE Access 与 Horizon Cloud 环境集成。
  - 安装并配置 Workspace ONE Access Connector。
  - 在 Workspace ONE Access 管理控制台中创建虚拟应用集合，并打开 TrueSSO 开关。
  - 在 Horizon Cloud 管理控制台中配置 True SSO。

注意：有关受支持的 Workspace ONE Access connector 版本的信息，请参见[此处](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-DEC9A12A-D3BA-497A-A930-E1174F9E26D2.html)。

在本文中，我将为启用了 Universal Broker 的 Horizon Cloud 租户提供 True SSO 配置的分步指南。

## 使用 Universal Broker 配置 True SSO 的先决条件

– 证书颁发机构

– 注册服务器

– Workspace One Access 云租户和 connector 软件 20.10.0

– 启用了 Universal Broker 的 Horizon Cloud 租户

<strong><em>注意</em></strong>：Single-POD Broker 的证书颁发机构和注册服务器配置步骤相同。

## Workspace ONE Intelligent Hub 与 Universal Broker 集成

关于将 Workspace ONE Intelligent Hub 与启用了 Universal Broker 的 Horizon Cloud POD 集成的步骤，请参阅我之前的博客[文章](https://www.sharingforbetter.net/workspace-one-intelligent-hub-integration-with-universal-brokering-enabled-horizon-cloud-on-azure-pod/)。

## 配置证书颁发机构

1. <strong>证书颁发机构角色可以按您的要求安装在同一台 Active Directory 服务器或其他 Windows Server 计算机上。</strong>

打开服务器管理器 > 导航到 [Manage] > [Add Roles and Features]，并按照屏幕说明操作。

![图片](img_001.webp)

![图片](img_002.webp)

![图片](img_003.webp)

![图片](img_004.webp)

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

![图片](img_014.webp)

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

<strong>2. 在证书颁发机构计算机上执行以下步骤。</strong>

- 将 CA 配置为非持久性证书处理
  - <certutil –setreg DBFlags +DBFLAGS_ENABLEVOLATILEREQUESTS>

![图片](img_023.webp)

- 将 CA 配置为忽略离线 CRL 错误
  - <certutil –setreg ca\CRLFlags +CRLF_REVCHECK_IGNORE_OFFLINE>

![图片](img_024.webp)

- 重新启动 CA 服务
  - <net stop certsvc>
  - <net start certsvc>

![图片](img_025.webp)

## 安装 True SSO 注册服务器

3. 注册服务器软件可从 Myvmware.com 下载。

![图片](img_026.webp)

![图片](img_027.webp)

![图片](img_028.webp)

![图片](img_029.webp)

![图片](img_030.webp)

![图片](img_031.webp)

## 为 True SSO 配置组

<strong>4. 在 Active Directory 中为 True SSO 创建安全组，并将注册服务器计算机注册为该安全组的成员。</strong>

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

![图片](img_037.webp)

## 为 True SSO 配置证书模板

<strong>5. 在证书颁发机构上为 True SSO 配置证书模板。</strong>

需要配置 Smartcard logon 和 Enrollment Agent (computer) 模板。

![图片](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

![图片](img_041.webp)

![图片](img_042.webp)

![图片](img_043.webp)

![图片](img_044.webp)

![图片](img_045.webp)

![图片](img_046.webp)

![图片](img_047.webp)

![图片](img_048.webp)

![图片](img_049.webp)

![图片](img_050.webp)

![图片](img_051.webp)

![图片](img_052.webp)

![图片](img_053.webp)

![图片](img_054.webp)

![图片](img_055.webp)

![图片](img_056.webp)

![图片](img_057.webp)

![图片](img_058.webp)

![图片](img_059.webp)

![图片](img_060.webp)

![图片](img_061.webp)

![图片](img_062.webp)

## Horizon Cloud True SSO 配对令牌

<strong>6. 从 Horizon Cloud 管理控制台下载 True SSO 配对令牌。</strong>

登录 Horizon Cloud 管理控制台 > 导航到 [Settings] > [Active Directory] > 在 True SSO Configuration 部分选择 [Download Pairing Token]。将下载一个 zip 文件。

![图片](img_063.webp)

解压该 zip 文件，并将证书文件复制到注册服务器。

![图片](img_064.webp)

## 在注册服务器上导入证书

<strong>7. 导入必要的证书。</strong>

在注册服务器计算机上，选择 [Start] > [Run] > MMC

![图片](img_065.webp)

导航到 [File] > [Add/Remove Snap-in…]

![图片](img_066.webp)

选择 [Certificates] > [Add]

![图片](img_067.webp)

选择 [Computer account]

![图片](img_068.webp)

选择 [Local computer: ( the computer this console is running on)] > [Finish] > [OK]

![图片](img_069.webp)

![图片](img_070.webp)

展开 [Certificate (Local Computer)] > [Personal] > [All Tasks] > [Request New Certificate] > [Next]

![图片](img_071.webp)

![图片](img_072.webp)

选择 [Active Directory Enrollment Policy] > [Next] > 选择 [Enrollment Agent (Computer)] > [Enroll]

![图片](img_073.webp)

![图片](img_074.webp)

确认 Enrollment Agent (computer) 状态为 [Succeeded] > [Finish]

![图片](img_075.webp)

确认证书已导入到 [Personal] > [Certificates] 下

![图片](img_076.webp)

在同一窗口中，右键单击 [VMware Horizon View Enrollment Server Trusted Roots] > [All Tasks] > [Import] > [Next]，并按照屏幕说明导入第 6 步下载的 Horizon Cloud True SSO 令牌（证书）。

![图片](img_077.webp)

![图片](img_078.webp)

![图片](img_079.webp)

![图片](img_080.webp)

![图片](img_081.webp)

![图片](img_082.webp)

按照相同步骤导入第二个证书，并确认证书存在于 [Certificate] 文件夹下。如果 Horizon Cloud 以 HA 模式部署，则应有 2 个证书。

![图片](img_083.webp)

## 在 Horizon Cloud 上配置 True SSO

8. 在 Horizon Cloud 管理控制台上配置 True SSO。

登录 Horizon Cloud 管理控制台，导航到 [Active Directory] > 在 True SSO Configuration 部分选择 [Add]。

![图片](img_084.webp)

定义注册服务器 FQDN，然后选择 [TEST PAIRING]。

![图片](img_085.webp)

确认 True SSO 模板显示在 [Template] 部分，CA 证书显示在 [Certificate Authorities] 部分 > [Save]。

![图片](img_086.webp)

确认 True SSO 配置已成功保存。

![图片](img_087.webp)

<em>注意：</em>Workspace ONE Intelligent Hub 管理控制台中没有可禁用 TrueSSO 的选项。如果需要禁用 True SSO 配置，您需要从 Horizon Cloud 管理控制台中删除该配置。

## 连接性测试

9. 如果所有内容都配置正确，您应该能够从 Workspace ONE Access 用户门户启动桌面，而不会像下方视频片段所示那样被提示输入 Active Directory 凭据。

[Return to top](https://www.sharingforbetter.net/true-single-sing-on-sso-with-vmware-horizon-cloud-universal-broker/)
