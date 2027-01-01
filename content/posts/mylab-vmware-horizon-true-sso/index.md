---
title: "MyLab：VMware Horizon True SSO"
date: 2023-10-27T15:29:30Z
lastmod: 2023-10-27T15:29:30Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "True SSO"]
---

需要能够访问企业证书颁发机构（Enterprise Certificate Authority）。证书是 True SSO 的重要组成部分。系统将会颁发短期证书。True SSO 将需要以下服务器和服务：

- 已部署并配置好的 [Workspace ONE Access](https://www.aaronrombaut.com/mylab-vmware-workspace-one-access/) 虚拟设备
- 已配置的 Workspace ONE Access 连接器（Connector），且已配置 VMware Virtual App Sync 服务
- Workspace ONE Access 中已同步的虚拟应用集（Virtual Apps Collection）
- 企业证书颁发机构（Enterprise Certificate Authority）
- Active Directory 中配置好的智能卡（Smart Cards）身份验证
- VMware Horizon Connection Server
- VMware Horizon Enrollment Server
- VMware Workspace ONE Access 虚拟设备
- VMware Workspace ONE Access Connector

熟悉命令行会有所帮助，但也不是必需的。

## 配置企业证书颁发机构

我不执行此步骤也能让 True SSO 正常工作，但为了完整起见，我还是将其包含在此处。

将 CA 配置为非持久性证书处理。

```
certutil -setreg DBFlags +DBFLAGS_ENABLEVOLATILEREQUESTS 
```

<strong>（可选）</strong> 忽略脱机证书吊销列表（CRL）错误。

```
certutil -setreg ca\CRLFlags +CRLF_REVCHECK_IGNORE_OFFLINE
```

重启证书颁发机构（Certificate Authority）服务。

```
sc stop certsvc
sc start certsvc
```

---

## 为 True SSO 创建证书模板

参考：https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-0341205C-07E2-4285-9538-F7992EDF5341.html

创建一个安全组（VMware Horizon Enrollment Servers）并添加注册服务器（Enrollment Server）对象。该安全组将被添加到此处配置的两个证书模板的权限中。

在颁发证书的证书颁发机构计算机上，打开证书颁发机构（certsrv.msc）Microsoft 管理控制台（MMC）。

展开“证书颁发机构(本地)”树以找到 <strong>证书模板</strong>。右键单击并选择 <strong>管理</strong>。

![图片](img_001.webp)

### 智能卡登录模板

复制 <strong>智能卡登录 (Smartcard Logon)</strong> 模板。

<strong>重要提示：</strong> 如果是由其他人复制该模板，请确保他们在保存模板之前配置好 <strong>兼容性 (Compatibility)</strong> 和 <strong>常规 (General)</strong> 设置。

![图片](img_002.webp)

<strong>“兼容性”选项卡</strong>

配置 <strong>证书颁发机构 (Certification Authority)</strong> 和 <strong>证书接收者 (Certificate recipient)</strong> 设置。

![图片](img_003.webp)

<strong>“常规”选项卡</strong>

相应地更改 <strong>模板显示名称 (Template display name)</strong>。设置 <strong>有效期 (Validity period)</strong> 和 <strong>续订期 (Renewal period)</strong>。

VMware 建议：“将有效期更改为一个与典型工作日相同的时间段；即与用户可能保持登录系统的时间相同。”以及“将续订期更改为有效期的 50%-75%。”

![图片](img_004.webp)

<strong>“请求处理”(Request Handling) 选项卡</strong>

将目的更改为<strong>签名和智能卡登录 (Signature and smartcard logon)</strong>，并勾选复选框<strong>用于自动续订智能卡… (For automatic renewal of smart card…)</strong>

![图片](img_005.webp)

<strong>“加密”(Cryptography) 选项卡</strong>

<strong>注意：</strong>如果“提供程序类别”(Provider Category) 呈灰显状态，请复制一个新的<strong>智能卡登录 (Smartcard Logon)</strong>模板，并确保设置了<strong>兼容性 (Compatibility)</strong>。

将<strong>提供程序类别 (Provider Category)</strong>更改为<strong>密钥存储提供程序 (Key Storage Provider)</strong>，并将<strong>算法名称 (Algorithm name</strong>) 设置为<strong>RSA</strong>。

![图片](img_006.webp)

<strong>“服务器”(Server) 选项卡</strong>

选择<strong>不要在 CA 数据库中存储证书和请求 (Do not store certificates and requests in the CA database)</strong>并<em>取消选择</em><strong>不要在颁发的证书中包含吊销信息 (Do not include revocation information in issued certificates)</strong>（此复选框会自动被选中）。

![图片](img_007.webp)

<strong>“颁发要求”(Issuance Requirements) 选项卡</strong>

选择<strong>授权签名数 (This number of authorized signatures)</strong>并在框中键入 <strong>1</strong>。对于<strong>策略类型 (Policy type)</strong>，选择<strong>应用程序策略 (Application policy)</strong>并将策略设置为<strong>证书申请代理 (Certificate Request Agent)</strong>。最后，为<strong>重新注册需要满足以下要求 (Require the following for reenrollment)</strong>选择<strong>有效的现有证书 (Valid existing certificate)</strong>。

![图片](img_008.webp)

<strong>“安全”(Security) 选项卡</strong>

添加包含 Horizon 注册服务器 (Enrollment Server) 对象的安全组，并选择<strong>读取 (Read)</strong>和<strong>注册 (Enroll)</strong>权限。

![图片](img_009.webp)

选择<strong>应用 (Apply)</strong>和<strong>确定 (OK)</strong>以保存并关闭证书模板。

---

### 注册代理(计算机)模板

添加包含 Horizon 注册服务器 (Enrollment Server) 对象的安全组，并选择<strong>读取 (Read)</strong>和<strong>注册 (Enroll)</strong>权限。

![图片](img_010.webp)

---

## 选择要颁发的证书

返回到<strong>证书颁发机构 (Certification Authority)</strong>窗口，右键单击<strong>证书模板 (Certificate Templates)</strong>，选择<strong>新建 (New)</strong>，然后选择<strong>要颁发的证书模板 (Certificate Template to Issue)</strong>。

![图片](img_011.webp)

选择要颁发的<strong>注册代理(计算机) (Enrollment Agent (Computer))</strong>模板。

![图片](img_012.webp)

重复上述步骤以颁发 <strong>True SSO</strong> 证书模板。

![图片](img_013.webp)

包含这两个附加模板的证书颁发机构视图。

![图片](img_014.webp)

---

## 安装并设置注册服务器（Enrollment Server）

参考：https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-63B1EA25-FBED-465B-B695-7C1982CE860A.html

登录到 Windows Server 并打开<strong>证书 – 本地计算机 (Certificates – Local Computer)</strong> MMC (certlm.msc)。

右键单击空白区域或“个人 (Personal) > 证书 (Certificates)”文件夹，选择<strong>所有任务 (All Tasks)</strong>，然后选择<strong>申请新证书… (Request New Certificate…)</strong>

![图片](img_015.webp)

选择<strong>注册代理(计算机) (Enrollment Agent (Computer))</strong>证书，然后选择<strong>注册 (Enroll)</strong>。

![图片](img_016.webp)

验证该证书是否已在列表中。

![图片](img_017.webp)

---

<strong>安装 VMware Horizon Enrollment Server</strong>

运行安装程序并选择 <strong>Horizon Enrollment Server</strong>。

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

我选择取消勾选<strong>显示文档 (Show the documentation)</strong>。

![图片](img_024.webp)

您可以在<strong>应用和功能 (Apps & features)</strong>中验证 VMware Horizon Connection Server 是否存在。

![图片](img_025.webp)

---

## 导出注册服务器客户端证书

从 <strong>Horizon Connection Server</strong> 中打开“证书 – 本地计算机 (certlm.msc)”MMC。在控制台树中导航至 <strong>VMware Horizon View Certificates</strong> > <strong>Certificates</strong>。

![图片](img_026.webp)

找到友好名称 (Friendly Name) 为 <strong>vdm.ec</strong> 的证书。右键单击该证书并将其导出。

![图片](img_027.webp)

在证书导出向导中，接受默认设置，包括保持选中<strong>否，不导出私钥 (No, do not export the private key)</strong>单选按钮。

![图片](img_028.webp)

<strong>DER 编码的二进制 X.509 (.CER)</strong> 或 <strong>Base-64 编码的 X.509 (.CER)</strong> 格式均可使用。我<em>更倾向于</em>使用 <strong>Base-64 编码的 X.509 (.CER)</strong> 格式。

![图片](img_029.webp)

将证书保存在便于访问的位置。

![图片](img_030.webp)

检查证书导出向导设置，然后单击<strong>完成 (Finish)</strong>。

![图片](img_031.webp)

---

## 在注册服务器上导入注册服务客户端证书

在 <strong>Horizon Enrollment Server</strong> 上，打开“证书 – 本地计算机 (certlm.msc)”MMC。在控制台树中导航至 <strong>VMware Horizon View Enrollment Server Trusted Roots</strong> > <strong>Certificates</strong>。右键单击 <strong>Certificates</strong>，选择 <strong>所有任务 (All Tasks)</strong>，然后选择 <strong>导入… (Import…)</strong>

![图片](img_032.webp)

按照提示导入上一任务中刚刚导出的证书。

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

点击 <strong>Finish</strong> 后，应会弹出一个窗口显示导入成功。

![图片](img_037.webp)

证书已导入。请注意，该证书尚未分配友好名称（Friendly Name）。

![图片](img_038.webp)

右键单击该证书并选择 <strong>Properties</strong>。在“友好名称”（Friendly name）中添加 <strong>vdm.ec</strong>。

![图片](img_039.webp)

现在该证书已分配了友好名称。

![图片](img_040.webp)

---

## 在 Horizon Console 上配置 SAML 身份验证以与 True SSO 配合使用

参考：https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-9522ACDA-91A1-4666-BCA5-FC48777746C5.html

<strong>注意：</strong>建议使用来自企业证书颁发机构（Enterprise CA）的受信任证书。在配置以下内容之前，请确保 Workspace ONE Access 设备已配置受信任的证书。

登录到 <strong>Horizon Console</strong>，并验证全局设置（Global Settings）中的 <strong>单点登录 (SSO)</strong> 是否已 <strong>启用（Enabled）</strong>。

![图片](img_041.webp)

在 <strong>Horizon Console</strong> 中，依次导航至 <strong>设置（Settings）</strong> > <strong>服务器（Servers）</strong>，然后选择 <strong>连接服务器（Connection Servers）</strong> 选项卡。

![图片](img_042.webp)

选择一个 <strong>Connection Server</strong> 实例，然后选择 <strong>编辑（Edit）</strong>。当打开 <strong>编辑连接服务器设置（Edit Connection Server Settings）</strong> 窗口时，选择 <strong>身份验证（Authentication）</strong> 选项卡。

在 <strong>身份验证（Authentication）</strong> 选项卡上，从 <strong>将身份验证委派给 VMware Horizon (SAML 2.0 身份验证器)</strong> 下拉菜单中，选择 <strong>允许（Allowed）</strong> 或 <strong>必需（Required）</strong>。我在初始配置时选择 <strong>允许（Allowed）</strong>。

![图片](img_043.webp)

点击 <strong>管理 SAML 身份验证器（Manage SAML Authenticators）</strong>。当窗口打开时，点击 <strong>添加（Add）</strong>。使用您的 Workspace ONE Access 实例设置来配置 SAML 身份验证器设置。

<strong><YOUR HORIZON SERVER NAME></strong> 实际上是 Workspace ONE Access 设备的完全限定域名（FQDN）。

<strong>管理 URL（Administration URL）</strong> 是 Workspace ONE Access 设备的 FQDN，末尾附加了端口号 (:8443)。

![图片](img_044.webp)

<strong>注意</strong>：我在实验环境中使用了企业 CA（Enterprise CA），由于我已经配置了信任链，因此不会收到任何关于信任证书的提示。此时，如果您使用的是自签名证书，您 <em>很可能</em> 会收到一个要求信任该自签名证书的安全提示。

点击 <strong>确定（OK）</strong> 后，SAML 身份验证器 <em>应该</em> 会列在列表中。

![图片](img_045.webp)

可以通过导航至 <strong>系统</strong> <strong>运行状况（Health）</strong> > <strong>查看（View）</strong>（位于 <strong>系统运行状况</strong> 视图底部）> <strong>其他组件 (0)（Other Components (0)）</strong> > <strong>SAML 2.0</strong> 来查看配置运行状况。

![图片](img_046.webp)

<strong>注意</strong>：接下来的这些步骤需要已配置好的 Workspace ONE Access 设备、连接器（connector）、目录（directory）以及虚拟应用集（Virtual Apps Collections）。

登录到 <strong>VMware Workspace ONE Access</strong> 控制台，导航至 <strong>资源（Resources）</strong> > <strong>虚拟应用（Virtual Apps）</strong> <strong>集合（Collections）</strong>，然后选择要编辑的集合。

![图片](img_047.webp)

选择 <strong>Pod and Federation</strong>，然后通过点击链接选择要配置的 <strong>Horizon Connection Server</strong> 实例。

![图片](img_048.webp)

<strong>启用 (Enable)</strong> <strong>True SSO</strong> 设置并单击 <strong>保存 (Save)</strong>。

![图片](img_049.webp)

在 <strong>配置 (Configuration)</strong> 页面上，选择 <strong>下一步 (Next)</strong>，并在 <strong>摘要 (Summary)</strong> 页面上选择 <strong>保存 (Save)</strong>。

---

## 为 True SSO 配置 Horizon Connection Server

确认您已获取以下服务器的完全限定域名 (FQDN)：

- Connection Server
- Enrollment Server
- 企业证书颁发机构 (CA)

以下命令将使用 vdmUtil 命令行界面。在默认安装中，此实用工具位于：

`C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd`

大部分命令都需要相同的信息。我发现最好在开始前先创建一个文本文件，提前梳理好所有语句。

<strong>–authAs</strong> ：指定向 broker 进行身份验证所用的用户名

<strong>–authDomain</strong>：指定向 broker 进行身份验证所用的用户域名

<strong>–authPassword</strong> ：指定向 broker 进行身份验证所用的用户密码

<strong>–enrollmentServer</strong> ：Enrollment Server 的 FQDN

<strong>添加 Enrollment Server</strong>

在 <strong>Horizon Connection Server</strong> 上，打开 <strong>命令提示符</strong> (cmd.exe) 并输入以下命令以<em><strong>添加 enrollment server</strong></em>。

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --environment --add --enrollmentServer enroll-server-fqdn
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --environment --add --enrollmentServer hzne-92-31.aaronrombaut.com
```

![图片](img_050.webp)

<strong>列出 Enrollment Server 的信息</strong>

以下命令将<em><strong>列出 enrollment server 的信息</strong>。</em>

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --environment --list --enrollmentServer enroll-server-fqdn --domain domain-fqdn
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --environment --list --enrollmentServer hzne-92-31.aaronrombaut.com --domain aaronrombaut.com
```

![图片](img_051.webp)

<strong>创建 True SSO 连接器</strong>

以下命令将<strong><em>创建一个 True SSO 连接器</em></strong>。对于 –template 参数，请使用上一条命令中的信息。在此示例中为 <strong>TrueSSO</strong>。对于 –certificateServer 参数，请使用上一条命令中的信息。使用签发该模板的证书颁发机构 (CA)。

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --create --connector --domain domain-fqdn --template TrueSSO-template-name --primaryEnrollmentServer enroll-server-fqdn --certificateServer ca-common-name --mode enabled
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --create --connector --domain aaronrombaut.com --template TrueSSO --primaryEnrollmentServer hzne-92-31.aaronrombaut.com --certificateServer aaronrombaut-ICA-92-13-CA --mode enabled
```

![图片](img_052.webp)

<strong>发现可用的 SAML 验证程序</strong>

以下命令显示验证程序的名称以及 True SSO 是否已启用。

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --list --authenticator
```

```
Example:
vdmUtil --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --list --authenticator
```

![图片](img_053.webp)

<strong>启用验证程序以使用 True SSO</strong>

如果上述 True SSO 模式设置为 ENABLED (ENABLE_IF_NO_PASSWORD) 或 ALWAYS (ENABLE_ALWAYS)，则此步骤<em>不是必需的</em>。

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --authenticator --edit --name authenticator-fqdn --truessoMode {ENABLED|ALWAYS}
```

```
Example:
vdmUtil --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --authenticator --edit --name "Workspace ONE Access" --truessoMode ENABLED
```

![图片](img_054.webp)

---
