---
title: "Omnissa Horizon True SSO 与 UAG SAML"
date: 2021-03-20T06:44:52
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "True SSO", "SAML", "UAG", "单点登录"]
series: ["Omnissa Horizon 8"]
series_order: 9
aliases:
---
### 变更记录

- 2024-02-29 – 添加了指向 Omnissa Tech Zone [在多林环境中部署 Horizon 8 和 True SSO](https://techzone.omnissa.com/blog/deploying-horizon-8-and-true-sso-multi-forest-environments) 的链接

<a id="overview"></a>

## 概述

要在 Unified Access Gateway (UAG) 上配置 SAML，必须使用以下版本：

- UAG 3.8 或更高版本
- Connection Server 7.11 或更高版本
- 对于 Windows 10 版本 2004，请部署 [Horizon 2103 (8.2)](https://techzone.vmware.com/blog/whats-new-vmware-horizon-version-8-2103) 或更高版本。

True SSO 是可选的。

- SAML 不会将用户密码提供给 Horizon，这意味着 Horizon 无法对 Horizon Agent 计算机执行单点登录，因此 Horizon Agent 计算机将提示用户再次登录。这通常意味着用户必须登录两次。
- 为了消除 Horizon Agent 计算机上的第二次登录，请实施 True SSO，它为每个用户生成证书，然后使用这些证书自动登录到 Horizon Agent 计算机。

Horizon Enrollment Server 请求 Microsoft Certificate Authority 服务器为每个用户生成 SSO 证书。这是一项身份操作，因此应将 Horizon Enrollment Server 视为域控制器。

- Horizon Enrollment Server 软件必须安装在独立的服务器上（不安装其他 Horizon 组件）。
- 为了实现高可用性，可以构建两个 Horizon Enrollment Server。
- 对于多林环境，请参阅 Omnissa Tech Zone 的 [在多林环境中部署 Horizon 8 和 True SSO](https://techzone.omnissa.com/blog/deploying-horizon-8-and-true-sso-multi-forest-environments)

  ![](img_001.webp)

使用 Horizon Client 连接到启用了 SAML 的 UAG 时：

1. 它会打开默认浏览器并提示用户登录到 SAML 身份提供程序。如果用户已经登录，则不会看到任何登录提示。

   ![](img_002.webp)

2. 登录后，浏览器将提示用户打开 Horizon Client。

   ![](img_003.webp)

3. 如果用户锁定桌面，则需要知道本地 Active Directory 密码才能解锁。

   ![](img_004.webp)

<a id="certificateauthority"></a>

## 证书颁发机构

Horizon Enrollment Server 可以使用已存在的 Microsoft Certificate Authority。也可以在 Horizon Enrollment Server 上安装 Microsoft Certificate Authority。如果有两个 Enrollment Server，请在两台服务器上都安装 Microsoft Certificate Authority。

1. 从 **Server Manager** > **Manage** > **Add Roles and Features** 安装 Microsoft Certificate Authority。

   ![](img_005.webp)

2. 选择 **Active Directory Certificate Services**。

   ![](img_006.webp)

3. True SSO 唯一需要的 **Role Service** 是 **Certification Authority**。

   ![](img_007.webp)

Microsoft Certificate Authority 必须是 Enterprise CA。

1. 角色安装完成后，单击旗帜图标，然后单击 **Configure Active Directory Certificate Services** 链接。

   ![](img_008.webp)

2. 在 **Setup Type** 页面中，选择 **Enterprise CA**。

   ![](img_009.webp)

3. 在 **CA Type** 页面中，如果已有根 CA，则可以选择 **Subordinate CA**。否则，环境中至少需要一个 **Root CA**。

   ![](img_010.webp)

安装 Microsoft CA 后，运行以下命令：

```
certutil -setreg DBFlags +DBFLAGS_ENABLEVOLATILEREQUESTS
certutil -setreg ca\CRLFlags +CRLF_REVCHECK_IGNORE_OFFLINE
sc stop certsvc
sc start certsvc
```

![](img_011.webp)

如果刚刚构建了新的 Certificate Authority 服务器，则在所有域控制器和 Horizon Agent 计算机上运行 **gpupdate /force** 之前，True SSO 将无法工作。或者等待几个小时让组策略更新。

![](img_012.webp)

<a id="certificatetemplate"></a>

### 证书模板

1. 在 Certificate Authority 计算机上，从开始菜单运行 **Certification Authority**。

   ![](img_013.webp)

2. 右键单击 **Certificate Templates** 节点，然后单击 **Manage**。

   ![](img_014.webp)

3. 右键单击 **Smartcard Logon** 模板，然后单击 **Duplicate Template**。

   ![](img_015.webp)

4. 在 **Compatibility** 选项卡上，将 **Certification Authority** 的下拉菜单更改为 **Windows Server 2008 R2**。
5. 将 **Certificate recipient** 的下拉菜单更改为 **Windows 7 / Server 2008 R2**。

   ![](img_016.webp)

6. 在 **General** 选项卡上，将其命名为 True SSO 或类似名称。
7. 将 **Validity Period** 更改为 1 天或类似值。

   ![](img_017.webp)

8. 在 **Request Handling** 选项卡上，将 **Purpose** 的下拉菜单更改为 **Signature and smartcard logon**。
9. 选中 **For automatic renewal of smart card certificates, use the existing key if a new key cannot be created** 旁边的复选框。

   ![](img_018.webp)

10. 在 **Cryptography** 选项卡上，将 **Provider Category** 的下拉菜单更改为 **Key Storage Provider**。

    ![](img_019.webp)

11. 在 **Server** 选项卡上，选中顶部的 **Do not store certificates and requests in the CA database** 复选框。
12. 取消选中底部的 **Do not include revocation information in issued certificates** 复选框。

    ![](img_020.webp)

13. 在 **Issuance Requirements** 选项卡上，选中 **This number of authorized signatures** 旁边的复选框，并输入 **1** 作为值。
14. 将 **Policy type required in signature** 的下拉菜单更改为 **Application policy**。
15. 将 **Application policy** 的下拉菜单更改为 **Certificate Request Agent**。
16. 在底部，将选择更改为 **Valid existing certificate**。

    ![](img_021.webp)

17. 在 **Security** 选项卡上，添加 Horizon Enrollment Server 计算机对象。可以使用 AD 组代替单个服务器。
18. 对于每个 Enrollment Server 计算机对象，在底部选中 **Enroll** 权限的 **Allow** 复选框。完成后单击 **OK**。

    ![](img_022.webp)

19. 返回 **Certificate Templates Console**，右键单击 **Enrollment Agent (Computer)** 模板，然后单击 **Properties**。

    ![](img_023.webp)

20. 在 **Security** 选项卡上，添加 Horizon Enrollment Server 计算机对象。可以使用 AD 组代替单个服务器。
21. 对于每个 Enrollment Server 计算机对象，在底部选中 **Enroll** 权限的 **Allow** 复选框。完成后单击 **OK**。

    ![](img_024.webp)

22. 关闭 **Certificate Templates Console**。
23. 返回 **Certification Authority Console**，在左侧选中 **Certificate Templates**，如果环境中有多个 CA 但此 CA 专用于 True SSO，则从右侧删除所有模板。注意：域控制器必须安装证书，因此请确保至少有一个其他 CA 正在颁发域控制器证书。

    ![](img_025.webp)

24. 右键单击 **Certificate Templates**，然后单击 **New** > **Certificate Template to Issue**。

    ![](img_026.webp)

25. 选择 **Enrollment Agent (Computer)**，然后单击 **OK**。

    ![](img_027.webp)

26. 再次颁发另一个证书模板，但这次选择 **True SSO** 模板。

    ![](img_028.webp)

27. 现在 CA 应显示这两个模板。

    ![](img_029.webp)

28. 如果有第二个 CA，并且它专用于 True SSO，则从该 CA 删除所有模板。然后配置它颁发相同的两个模板。

<a id="enrollmentserver"></a>

## Enrollment Server

Horizon Enrollment Server 必须安装在未安装任何其他 Horizon 组件的专用计算机上。

1. 登录到至少具有 4 GB RAM 的新 Horizon Enrollment Server。
2. 运行 **certlm.msc**。

   ![](img_030.webp)

3. 展开 **Personal**，然后右键单击 **Certificates**，展开 **All Tasks**，然后单击 **Request New Certificate**。

   ![](img_031.webp)

  1. 在 **Before You Begin** 页面中，单击 **Next**。

     ![](img_032.webp)

  2. 在 **Select Certificate Enrollment Policy** 页面中，单击 **Next**。

     ![](img_033.webp)

  3. 在 **Request Certificates** 页面中，选中 **Enrollment Agent (Computer)** 旁边的复选框，然后单击 **Enroll**。

     ![](img_034.webp)

  4. 在 **Certificate Installation Results** 页面中，单击 **Finish**。

     ![](img_035.webp)

  5. 注意 Enrollment Agent 证书上的过期日期。确保在过期前续订。

     ![](img_036.webp)

4. 转到下载的 Horizon 软件，运行 **VMware-Horizon-Connection-Server-x86_x64.exe**。

   ![](img_037.webp)

5. 在 **Welcome to the Installation Wizard for VMware Horizon Connection Server** 页面中，单击 **Next**。

   ![](img_038.webp)

6. 在 **Destination Folder** 页面中，单击 **Next**。

   ![](img_039.webp)

7. 在 **Installation Options** 页面中，将选择更改为 **Horizon Enrollment Server**，然后单击 **Next**。

   ![](img_040.webp)

8. 在 **Firewall Configuration** 页面中，单击 **Next**。

   ![](img_041.webp)

9. 在 **Ready to Install the Program** 页面中，单击 **Install**。

   ![](img_042.webp)

10. 在 **Installer Completed** 页面中，单击 **Finish**。

    ![](img_043.webp)

11. 如果 Microsoft CA 安装在 Enrollment Server 上，则运行 **regedit**。
  1. 转到 **HKLM\Software\VMware, Inc.\VMware VDM**。
  2. 创建名为 **Enrollment Service** 的新 **Key**。

     ![](img_044.webp)

  3. 在 **Enrollment Service** 下，创建名为 **PreferLocalCa** 的新 **String** (REG_SZ) 值，并将其设置为 **1**。

     ![](img_045.webp)

  4. 同时为 **UseKerberosAuthenticationToCa** = **false** 和 **UseNTLMAuthenticationToCa** = **true** 添加字符串值

     ![](img_046.webp)

12. 如果有两个 Enrollment Server，请在另一台服务器上重复本节的整个过程。这包括请求 Enrollment Agent 证书、安装 Enrollment Server 软件以及设置 **PreferLocalCa** 注册表值。

<a id="trust"></a>

## 信任

1. 登录到 Connection Server 并运行 **certlm.msc**。

   ![](img_047.webp)

2. 在左侧展开 **VMware Horizon View Certificates**，然后单击 **Certificates**。
3. 在右侧找到 Friendly Name 为 **vdm.ec** 的证书，右键单击它，展开 **All Tasks**，然后单击 **Export**。所有 Connection Server 都具有相同的证书，因此只需从其中一台 Connection Server 导出。

   ![](img_048.webp)

4. 在 **Export Private Key** 页面中，选择 **No, do not export the private key**，然后单击 **Next**。

   ![](img_049.webp)

5. 在 **Export File Format** 页面中，保持设置为 **DER**，然后单击 **Next**。

   ![](img_050.webp)

6. 将证书保存到可从 Enrollment Server 访问的文件中。

   ![](img_051.webp)

7. 登录到 Enrollment Server 并运行 **certlm.msc**。
8. 在左侧右键单击 **VMware Horizon View Enrollment Server Trusted Roots**，展开 **All Tasks**，然后单击 **Import**。

   ![](img_052.webp)

9. 在 **Welcome to the Certificate Import Wizard** 页面中，单击 **Next**。

   ![](img_053.webp)

10. 在 **File to Import** 页面中，浏览到从 Connection Server 导出的证书，然后单击 **Next**。

    ![](img_054.webp)

11. 在 **Certificate Store** 页面中，**VMware Horizon View Enrollment Server Trusted Roots** 应该已被选中，因此只需单击 **Next**。

    ![](img_055.webp)

12. 在 **Completing the Certificate Import Wizard** 页面中，单击 **Finish**。

    ![](img_056.webp)

13. 在另一个 Horizon Enrollment Server 上重复证书导入过程。

<a id="samltouag"></a>

## SAML 到 UAG

1. 登录到 SAML 身份提供程序 (IdP)，并为 Unified Access Gateway 创建应用程序。
2. 对于 Okta，请参阅 [Omnissa Tech Zone](https://techzone.omnissa.com/resource/enabling-saml-20-authentication-horizon-unified-access-gateway-and-okta)。
3. Azure AD 有一个库应用程序可以简化配置。或者使用以下值：
  - Identifier = **https://*.HORIZON_UAG_FQDN.com/portal**
  - Reply URL (Assertion Consume Service URL = **https://<HORIZON_UAG_FQDN>/portal/samlsso**
4. 完成后，它应该看起来像这样：

   ![](img_057.webp)

5. 从身份提供程序下载 **Federation Metadata XML**。Metadata Url 似乎不起作用。

   ![](img_058.webp)

6. 登录到 UAG 管理页面 (https://<HORIZON_UAG_FQDN>:9443/admin)。

   ![](img_059.webp)

7. 选择 Configure Manually。

   ![](img_060.webp)

8. 向下滚动到名为 **Identity Bridging Settings** 的部分，然后单击 **Upload Identity Provider Metadata**。

   ![](img_061.webp)

9. 在 Unified Access Gateway 2312 及更高版本中，单击 **Upload IDP Metadata**。

   ![](img_062.webp)

10. 在 **IDP Metadata** 行中单击 **Select**。

    ![](img_063.webp)

11. 浏览到 metadata .xml 文件，然后单击 **Save**。

    ![](img_064.webp)

12. 在页面顶部，单击 **Edge Service Settings** 旁边的 **SHOW**。

    ![](img_065.webp)

13. 在 **Horizon Settings** 旁边单击齿轮图标。

    ![](img_066.webp)

14. 在页面底部，单击 **More**。

    ![](img_067.webp)

15. 在页面顶部，将 **Auth Methods** 的下拉菜单更改为 **SAML**。

    ![](img_068.webp)

16. 将 **Identity Provider** 的下拉菜单更改为刚刚导入的 Metadata 中的 SAML Identifier。

    ![](img_069.webp)

17. 在页面底部单击 **Save**。

    ![](img_070.webp)

18. 登录到 Horizon Console。
19. 在左侧菜单中，转到 **Settings** > **Servers**。

    ![](img_071.webp)

20. 在右侧，单击名为 **Connection Servers** 的选项卡。

    ![](img_072.webp)

21. 突出显示 UAG 连接的 Connection Server，然后单击 **Edit**。

    ![](img_073.webp)

22. 切换到名为 **Authentication** 的选项卡。

    ![](img_074.webp)

23. 将 **Delegation of Authentication to VMware Horizon (SAML 2.0 Authenticator)** 的下拉菜单更改为 **Allowed**。

    ![](img_075.webp)

24. 单击名为 **Manage SAML Authenticators** 的按钮。

    ![](img_076.webp)

25. 单击 **Add**。

    ![](img_077.webp)

26. 将 **Type** 的选择更改为 **Static**。Dynamic 似乎仅对 Omnissa Access 有效。

    ![](img_078.webp)

27. 转到 Metadata .xml 文件并用文本编辑器编辑它。然后将其内容复制到剪贴板。

    ![](img_079.webp)

28. 返回 Horizon Console，在 SAML Metadata 字段中粘贴内容。
29. 为 SAML 2.0 Authenticator 命名并单击 **OK**。

    ![](img_080.webp)

30. 单击 **OK** 关闭 **Manage SAML Authenticators** 窗口。

    ![](img_081.webp)

31. 编辑 UAG 连接的其他 Connection Server 并转到 **Authentication** 选项卡。

    ![](img_082.webp)

32. 将 **SAML 2.0 Authenticator** 设置为 **Allowed**，然后单击 **Manage SAML Authenticators** 按钮。

    ![](img_083.webp)

33. 之前创建的 SAML Authenticator 应该已经存在，因此只需单击 **Edit**。

    ![](img_084.webp)

34. 在底部，选中 **Enabled for Connection Server** 旁边的复选框，然后单击 **OK**。对 UAG 连接的任何其他 Connection Server 重复此操作。

    ![](img_085.webp)

35. 在 Horizon Console 中，如果转到 **Monitor** > **Dashboard**，然后在 **System Health** 部分单击 **VIEW**。

    ![](img_086.webp)

36. 在左侧转到 **Other Components**。在右侧转到名为 **SAML 2.0** 的选项卡。应该看到 SAML Authenticator。

    ![](img_087.webp)

<a id="enabletruesso"></a>

## 启用 True SSO

登录到其中一台 Connection Server，并以管理员身份打开命令提示符。本节中的命令的参数名区分大小写。这些命令是 **vdmutil**，而不是 **vdmadmin**。

运行以下命令以添加每个 Enrollment Server。注意：

- 对于 `--authPassword` 字段，输入 `"*"`（带引号）以提示输入密码，而不是在命令行中指定密码。
- `--authAs` 字段不包含域名，因为域是单独的字段。

```
vdmUtil --authAs admin-username --authDomain domain-name --authPassword admin-user-password --truesso --environment --add --enrollmentServer enroll-server1-fqdn,enroll-server2-fqdn
```

![](img_088.webp)

运行以下命令以查看特定域的可用证书颁发机构和证书模板。

```
vdmUtil --authAs admin-username --authDomain domain-name --authPassword admin-user-password --truesso --environment --list --enrollmentServer enroll-server-fqdn --domain domain-fqdn
```

![](img_089.webp)

运行以下命令以为特定域启用 Enrollment Server。此语法将 Enrollment Server 配置为主/备（故障转移）。注意：**certificateServer** 是上一条命令中的 CA 名称，而不是服务器的 FQDN。

```
vdmUtil --authAs admin-username --authDomain domain-name --authPassword admin-user-password --truesso --create --connector --domain domain-fqdn --template TrueSSO-template-name --primaryEnrollmentServer enroll-server-fqdn --secondaryEnrollmentServer enroll-server-fqdn --certificateServer ca1-common-name1,ca2-common-name --mode enabled
```

![](img_090.webp)

运行以下命令以查看 Horizon Console 中配置的 SAML Authenticator。

```
vdmUtil --authAs admin-username --authDomain domain-name --authPassword admin-user-password --truesso --list --authenticator
```

![](img_091.webp)

运行以下命令以为特定 SAML Authenticator 启用 True SSO。输入 `ENALBED` 或 `ALWAYS`。

```
vdmUtil --authAs admin-username --authDomain domain-name --authPassword admin-user-password --truesso --authenticator --edit --name authenticator-name --truessoMode {ENABLED|ALWAYS}
```

![](img_092.webp)

有关更多信息，请参阅 Omnissa Docs 上的 [配置 True SSO 的命令行参考](https://docs.omnissa.com/bundle/Horizon-AdministrationV2406/page/Command-lineReferenceforConfiguringTrueSSO.html)。

如果希望负载均衡 Enrollment Server 而不是主/备，请执行以下操作：

1. 在 Connection Server 上运行 **adsiedit.msc**。

   ![](img_093.webp)

2. 将 **Connection Point** 更改为 **dc=vdi,dc=vmware,dc=int.**
3. 将 **Computer** 更改为 **localhost**，然后单击 **OK**。

   ![](img_094.webp)

4. 在左侧展开 **Properties**，然后单击 **Global**。
5. 在右侧双击 **Common**。

   ![](img_095.webp)

6. 在列表中找到 **pae-NameValuePair** 并 **Edit** 它。

   ![](img_096.webp)

7. 输入 **cs-view-certsso-enable-es-loadbalance=true**，然后单击 **Add**。

   ![](img_097.webp)

8. 单击 **OK** 几次以关闭所有内容。

   ![](img_098.webp)

可以在 Horizon Console 中查看 True SSO 的状态。

1. 在 Horizon Console 中，转到 **Monitor** > **Dashboard**，在右侧的 **System Health** 部分单击 **VIEW**。

   ![](img_099.webp)

2. 在左侧选中 **Components** 的情况下，右侧有一个名为 **TrueSSO** 的选项卡。

   ![](img_100.webp)
