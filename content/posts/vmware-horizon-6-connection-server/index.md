---
title: "VMware Horizon 6 Connection Server"
date: 2015-09-09T10:13:34
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "Connection Server", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 1
aliases:
---
<a id="features"></a>

## Windows Features

1. 在 Horizon 6 Connection Servers 上安装一些管理工具可能会很有帮助。在 Server Manager 中打开 **Manage** 窗口并点击 **Add Roles and Features**。

   ![](img_001.webp)

2. 点击 **Next**，直到进入 *Features* 页面。
3. 勾选 **Group Policy Management** 旁边的复选框，然后向下滚动。

   ![](img_002.webp)

4. 勾选 **Telnet Client** 旁边的复选框。

   ![](img_003.webp)

5. 如果你需要 Flash Player（例如连接到 vSphere Web Client 或 View Administrator），则展开 **User Interfaces and Infrastructure** 并勾选 **Desktop Experience** 旁边的复选框。
   ![](img_004.webp)**
6. 出现提示时点击 **Add Features**。
7. 展开 **Remote Server Administration Tools** > **Role Administration Tools > AD DS and AD LDS Tools > AD DS Tools**。勾选 **Active Directory Administrative Center** 旁边的复选框。出现提示时点击 **Add Features**。然后点击 **Next**。

   ![](img_005.webp)

8. 然后点击 **Install**。
9. 你将看到一条提示重启的消息。右键点击 Start 按钮重启服务器。服务器会重启两次。

<a id="standardsvr"></a>

## 安装 Standard Server 6.2.2

第一台 Horizon 6 Connection Server 必须是 Standard Server。后续的 Horizon 6 Connection Servers 则是 Replicas。Horizon 6 Connection Server 一旦安装完成，两者之间就没有区别了。

生产环境的 Horizon 6 Connection Server 应具有 10 GB 内存和 4 vCPU。每台 Horizon 6 Connection Server 可处理 2,000 个虚拟桌面。

1. 确保 Horizon 6 Connection Server 具有 10 GB 内存和 4 vCPU。
2. View Composer 不能安装在 Horizon 6 Connection Server 上。
3. 前往已下载的 [Horizon 6 Connection Server 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD) 并运行 **VMware-viewconnectionserver-x86_64-6.2.2.exe**。

   ![](img_006.webp)

4. 在 *Welcome to the Installation Wizard for VMware Horizon 6 Connection Server* 页面中，点击 **Next**。

   ![](img_007.webp)

5. 在 *License Agreement* 页面中，选择 **I accept the terms** 并点击 **Next**。

   ![](img_008.webp)

6. 在 *Destination Folder* 页面中，点击 **Next**。

   ![](img_009.webp)

7. 在 *Installation Options* 页面中，选择 **Horizon 6 Standard Server** 并点击 **Next**。

   ![](img_010.webp)

8. 在 *Data Recovery* 页面中，输入密码并点击 **Next**。

   ![](img_011.webp)

9. 在 *Firewall Configuration* 页面中，点击 **Next**。

   ![](img_012.webp)

10. 在 *Initial Horizon 6 View Administrators* 页面中，输入包含你的 Horizon 管理员的 AD 组并点击 **Next**。

    ![](img_013.webp)

11. 在 *User Experience Improvement Program* 页面中，取消勾选该复选框并点击 **Next**。

    ![](img_014.webp)

12. 在 *Ready to Install the Program* 页面中，点击 **Install**。

    ![](img_015.webp)

13. 在 *Installer Completed* 页面中，取消勾选 **Show the readme file** 旁边的复选框并点击 **Finish**。

    ![](img_016.webp)

<a id="replicaserver"></a>

### 安装 Replica Server 6.2.2

其他的内部 Horizon 6 Connection Servers 以 Replicas 方式安装。安装完成后，Replica 服务器与 Standard 服务器之间没有区别。

生产环境的 Horizon 6 Connection Server 应具有 10 GB 内存和 4 vCPU。每台 Horizon 6 Connection Server 可处理 2000 个虚拟桌面。

1. 确保 Horizon 6 Connection Server 具有 10 GB 内存和 4 vCPU。
2. 前往已下载的 [Horizon 6 Connection Server 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD) 并运行 **VMware-viewconnectionserver-x86_64-6.2.2.exe**。

   ![](img_006.webp)

3. 在 *Welcome to the Installation Wizard for VMware Horizon 6 Connection Server* 页面中，点击 **Next**。
4. 在 *License Agreement* 页面中，选择 **I accept the terms** 并点击 **Next**。
5. 在 *Destination Folder* 页面中，点击 **Next**。
6. 在 *Installation Options* 页面中，选择 **Horizon 6 Replica Server** 并点击 **Next**。

   ![](img_017.webp)

7. 在 *Source Server* 页面中，输入该组中另一台 Horizon 6 Connection Server 的名称。然后点击 **Next**。

   ![](img_018.webp)

8. 在 *Firewall Configuration* 页面中，点击 **Next**。
9. 在 *Ready to Install the Program* 页面中，点击 **Install**。
10. 在 *Installer Completed* 页面中，点击 **Finish**。
11. 如果你要将此 Replica 服务器添加到已启用 Global Entitlements 的 Pod，请参阅 [Setting up the Cloud Pod Architecture feature on a replicated View Connection Server instance](https://kb.vmware.com/s/article/2080521)。

<a id="cert"></a>

## Horizon 6 Connection Server 证书

1. 运行 **mmc**，添加 Certificates 管理单元，并将其指向 **Computer > Local Machine**。
2. 申请一张通用名称（common name）与 Connection Server 的 FQDN 匹配的新证书，或导入一张通配符证书。

   ![](img_019.webp)

3. 注意：私钥必须是可导出的。如果使用 **Computer** 模板，请点击 **Details**，然后点击 **Properties**。

   ![](img_020.webp)

4. 在 **Private Key** 选项卡上，点击 **Key options** 将其展开，并勾选 **Mark private key as exportable** 旁边的复选框。

   ![](img_021.webp)

5. 在证书列表中，找到自签名的那一张。它的 Issuer 将是本地计算机名，而不是证书颁发机构。右键点击它并点击 **Properties**。

   ![](img_022.webp)

6. 在 **General** 选项卡上，清空 *Friendly name* 字段并点击 **OK**。

   ![](img_023.webp)

7. 右键点击由证书颁发机构签发的证书并点击 **Properties**。

   ![](img_024.webp)

8. 注意：用于 Horizon 6 Connection Server 的证书的私钥必须是可导出的。要验证这一点，请尝试导出该证书。如果导出私钥的选项是灰色的，则此证书将无法使用。

   ![](img_025.webp)

9. 在 **General** 选项卡上，在 *Friendly name* 字段中输入文本 **vdm**，并点击 **OK**。注意：只能有一张证书的 Friendly name 为 **vdm**。

   ![](img_026.webp)

10. 然后重启 **VMware Horizon View Connection Server** 服务。需要等待几秒钟才能连接到 View Administrator。

    ![](img_027.webp)

11. 如果 **VMware Horizon View Security Gateway Component** 无法启动，则说明你的证书没有可导出的私钥。私钥必须是可导出的。

    ![](img_028.webp)

<a id="cipers"></a>

### SSL Ciphers

Sven Huisman：[Secure your Horizon View security server: from rating F to A-](https://svenhuisman.com/2015/05/secure-your-horizon-view-security-server-from-rating-f-to-a/)：详细说明请参阅该博客文章。

1. 更新 JCE Policy Files 以支持高强度密码套件。

   ![](img_029.webp)

2. 使用 ADSIEdit 修改 pae-ServerSSLCipherSuites、pae-ServerSSLSecureProtocols、pae-ClientSSLCipherSuites 和 pae-ClientSSLSecureProtocols
3. 或者你也可以编辑 **C:\Program Files\VMware\VMware View\Server\sslgateway\conf\locked.properties
   ![](img_030.webp)**
4. 如果此 Horizon 6 Connection Server 或 Horizon 6 Security Server 可公开访问，请在 ssllabs.com 上检查它。

   ![](img_031.webp)

<a id="portal"></a>

## Horizon Portal – 客户端安装链接

如果你将浏览器指向 Horizon 6 Connection Server，**Install VMware Horizon Client** 链接会重定向到 VMware.com 站点以下载 Horizon Clients。你可以更改它，使 Horizon Clients 可以直接从 Horizon 6 Connection Server 下载。

![](img_032.webp)

**ws_TomcatService** 进程需要几秒钟才能启动，因此请耐心等待。如果收到 503 错误，则说明该服务尚未启动完成。

![](img_033.webp)

现在，当你点击下载客户端的链接时，它将直接从 Horizon 6 Connection Server 获取文件。

![](img_034.webp)

## LDAP Edits

<a id="savepwd"></a>

### 移动客户端 – 保存密码

如有需要，你可以配置 Horizon 6 Connection Server，允许移动客户端（iOS、Android）保存用户密码。

1. 在 Horizon 6 Connection Server 上运行 **ADSI Edit**。

   ![](img_035.webp)

2. 右键点击 **ADSI Edit** 并点击 **Connect to…
   ![](img_036.webp)**
3. 将第一项选择更改为 **Select or type a Distinguished Name** 并输入 **dc=vdi,dc=vmware,dc=int**。
4. 将第二项选择更改为 **Select or type a domain or server** 并输入 **localhost**。点击 **OK**。

   ![](img_037.webp)

5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_038.webp)

6. 向下滚动，点击选中 **pae-ClientCredentialCacheTimeout** 并点击 **Edit**。

   ![](img_039.webp)

7. 输入一个以分钟为单位的值。0 = 不保存凭据。-1 = 无超时。点击 **OK**。
   **![](img_040.webp)**

<a id="touchid"></a>

### iOS TouchID

vDelboy – [How to Enable Touch ID in VMware Horizon 6.2](https://vdelboysview.com/2015/09/08/how-to-enable-touch-id-in-vmware-horizon-6-2/)

1. 在 Horizon 6 Connection Server 上运行 **ADSI Edit**。
2. 右键点击 **ADSI Edit** 并点击 **Connect to…**
3. 将第一项选择更改为 **Select or type a Distinguished Name** 并输入 **dc=vdi,dc=vmware,dc=int**。
4. 将第二项选择更改为 **Select or type a domain or server** 并输入 **localhost**。点击 **OK**。
5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_038.webp)

6. 找到属性 **pae-ClientConfig** 并双击它。

   ![](img_041.webp)

7. 输入行 **`BioMetricsTimeout=-1`** 并点击 **Add**。点击 **OK**。更改立即生效。

   ![](img_042.webp)

<a id="ldapciphers"></a>

### Ciphers

VMware 2130289 [Using client drive redirection or file association with the secure tunnel enabled might have performance issues](https://kb.vmware.com/s/article/2130289#sf40808542)

在启用安全隧道的情况下使用客户端驱动器重定向（CDR）或文件关联时，在 Horizon Clients 和远程桌面计算机之间传输 CDR 数据时可能会遇到性能问题。（文件关联是指使用远程应用程序打开本地文件的能力。）

修改你的接受策略，移除以下基于 GCM 的密码套件：

TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256  
 TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384

要更改全局接受策略，你可以在任意 View Connection Server 实例的 View LDAP 中编辑单值属性 **pae-ServerSSLCipherSuites**。该属性列出了 View Connection Server 或安全服务器所使用的密码套件。请执行以下步骤：

1. 在你的 View Connection Server 计算机上启动 ADSI Edit 实用程序。
2. 在 Console tree 中，选择 **Connect to**。
3. 在 Select or type a Distinguished Name or Naming Context 文本框中，输入可分辨名称（distinguished name）**DC=vdi, DC=vmware, DC=int**。
4. 在 Select or type a domain or server 文本框中，选择或输入 **localhost:389**，或输入 View Connection Server 计算机的完全限定域名（FQDN）后跟 389。例如：localhost:389 或 mycomputer.mydomain.com:389
5. 展开 ADSI Edit Tree，展开 **OU=properties**，选择 **OU=global**，然后在右侧窗格中选择 **CN=common**。
6. 在对象 CN=common, OU=global, OU=properties 上，选择 **pae-ServerSSLCipherSuites**
7. 设置以下密码套件列表：\LIST:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256, TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA, TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384, TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA, TLS_RSA_WITH_AES_128_CBC_SHA, TLS_RSA_WITH_AES_256_CBC_SHA
   删除前面对列表中为清晰起见而插入的换行符。密码套件的顺序无关紧要。
8. 重启 **VMware Horizon View Connection Server** 服务。

有关设置密码套件接受策略的更多信息，请参阅 View Security 指南中的“Configuring Security Protocols and Cipher Suites on a View Connection Server Instance or on a Security Server”，位于 [http://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.security.doc/GUID-7F6963F5-D5FC-47B2-9AE7-1FE5B8600723.html](http://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.security.doc/GUID-7F6963F5-D5FC-47B2-9AE7-1FE5B8600723.html)。

<a id="loadbalancing"></a>

## 负载均衡

请参阅 Carl Stalhood 的使用 NetScaler 11 进行 [Horizon View Load Balancing](https://www.carlstalhood.com/horizon-view-load-balancing-netscaler-11/) 的文章。

<a id="rdlicensing"></a>

## Remote Desktop Licensing

如果你计划构建 RDS Hosts，那么请在某处安装 Remote Desktop Licensing。你可以按照 [https://www.carlstalhood.com/controller/#rdlicensinginstall](https://www.carlstalhood.com/controller/#rdlicensinginstall) 中的步骤将其安装在 Horizon 6 Connection Servers 上。

<a id="toolbox"></a>

## Horizon Toolbox 2

在你的 View Connection Servers 上安装 [Horizon Toolbox Fling](https://labs.vmware.com/flings/horizon-toolbox-2)。这是一个基于 Web 的工具，可添加以下功能：

- 用户会话审计
- 虚拟机快照审计
- Horizon Client 版本审计
- Remote Assistance – 用户向管理员请求协助
- 虚拟机远程控制台
- 池的电源策略

要使用 Toolbox，请确保在你的 View Connection Server pod 中启用了以下项：

- Events database
- Customer Experience Improvement Program

<a id="toolboxdotnet"></a>

#### .NET Framework 3.5 与 Remote Assistance

1. 在 View Connection Server 上，在 Server Manager 中打开 **Manage** 菜单并点击 **Add Roles and Features**。

   ![](img_043.webp)

2. 在 *Features* 页面中，选择 **.NET Framework 3.5**。

   ![](img_044.webp)

3. 向下滚动，选择 **Remote Assistance** 并点击 **Next**。仅当你将直接从 View Connection Server 响应 Remote Assistance 请求时，才需要此功能。

   ![](img_045.webp)

4. 在 *Confirmation* 页面中，点击 **Specify an alternate source path**。

   ![](img_046.webp)

5. 挂载或解压 Windows Server 2012 R2 ISO。

   ![](img_047.webp)

6. 输入 Windows Server 2012 R2 ISO 上 **sources** 文件夹的路径并点击 **OK**。然后点击 **Install**。

   ![](img_048.webp)

<a id="toolboxinstall"></a>

#### Toolbox 安装程序

1. 下载 [Fling](https://labs.vmware.com/flings/horizon-toolbox-2)。勾选 **I have read and agree** 旁边的复选框并点击 **Download**。

   ![](img_049.webp)

2. 运行已下载的 **VMWARE-Horizon-Toolbox-x64-2.0.1.msi**。

   ![](img_050.webp)

3. 在 *Welcome to the HorizonToolbox Setup Wizard* 页面中，点击 **Next**。

   ![](img_051.webp)

4. 在 *Select Installation Folder* 页面中，选择 **Everyone** 并点击 **Next**。

   ![](img_052.webp)

5. 在 *Confirm Installation* 页面中，点击 **Next**。

   ![](img_053.webp)

6. 在 *Installation Complete* 页面中，点击 **Close**。

   ![](img_054.webp)

<a id="toolboxfirewall"></a>

#### 防火墙

1. 运行 **Windows Firewall with Advanced Security**。

   ![](img_055.webp)

2. 为端口 18443 创建一条新的 **Inbound Rule**。

   ![](img_056.webp)

3. 选择 **Port** 并点击 **Next**。

   ![](img_057.webp)

4. 输入 **TCP 18443** 作为本地端口并点击 **Next**。

   ![](img_058.webp)

5. 选择 **Allow the connection** 并点击 **Next**。

   ![](img_059.webp)

6. 将规则命名为 **Horizon Toolbox** 或类似名称。点击 **Finish**。

   ![](img_060.webp)

<a id="toolboxcertificate"></a>

#### Toolbox 证书

Horizon Toolbox 自带一张自签名证书。可以通过以下方式替换它：

1. 将证书 .pfx 文件复制到 **C:\Program Files\VMware\HorizonToolbox\HorizonToolbox2.0.1\conf**。

   ![](img_061.webp)

2. 编辑同一 **conf** 文件夹中的 **server.** **xml** 文件。

   ![](img_062.webp)

3. 向下滚动到 **<Connector port=”18443″** 部分（大约第 85 行）。
4. 将 **keystoreFile** 属性更改为你的 .pfx 文件的名称。
5. 将 **keystorePass** 属性更改为你的 .pfx 文件的密码。
6. 添加一个新属性 **keystoreType=”PKCS12″**
7. 关闭并保存该文件。

   ![](img_063.webp)

8. 重启 **Apache Tomcat 8.0 Tomcat8** 服务。

   ![](img_064.webp)

9. 将浏览器指向 [https://view.corp.local:18443/toolbox](https://view.corp.local:18443/toolbox)。

   ![](img_065.webp)

10. 使用 View Administrator 凭据登录。

    ![](img_066.webp)

<a id="ra"></a>

#### Toolbox Remote Assistance

1. 在 Horizon 6 Agent 计算机上，导航到 View Connection Server 的 Horizon Toolbox 文件夹 **\\vcs01\c$\Program Files\VMware\HorizonToolbox\HorizonToolbox2.0.1\webapps\toolbox\static\ra**，并运行 **Horizon_Remote_Assistance_Installer_v1035.** **exe**。

   ![](img_067.webp)

2. 系统可能会提示你安装 .NET Framework 3.5。

   ![](img_068.webp)

3. 点击 **Install for End User**。

   ![](img_069.webp)

4. 点击 **OK** 启动 Remote Assistance。

   ![](img_070.webp)

5. 关闭 Remote Assistance。

   ![](img_071.webp)

6. 完成后，点击 **Finish**。

   ![](img_072.webp)

7. 用户可以点击桌面上的 **Horizon Remote Assistance** 图标来发起请求。

   ![](img_073.webp)

8. 点击 **OK** 提交请求。

   ![](img_074.webp)

   ![](img_075.webp)

9. 支持人员可以在 Toolbox 界面的 **Remote Assistance** 选项卡中看到支持请求。

   ![](img_076.webp)
