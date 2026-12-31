---
title: "VMware Horizon 6 Security Server"
date: 2015-09-12T07:32:26
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "Security Server", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 2
aliases:
---
<a id="prep"></a>

## 准备工作

Security Server（安全服务器）旨在部署在 DMZ 中。

Horizon View Security Server 安装在 Windows 上。如果你更希望使用 Linux 虚拟设备，请参阅 [VMware Access Point](https://www.carlstalhood.com/vmware-unified-access-gateway/)。

Horizon View 5.2 的安全注意事项 – [http://www.vmware.com/resources/techresources/10371](https://www.vmware.com/techpapers/2013/security-considerations-for-horizon-view-52-10371.html)

<a id="firewall"></a>

### 防火墙端口

如果 DMZ 中只有一个 Security Server，请创建一个 NAT 到该 Security Server 的公网 IP。创建一个解析到该 IP 地址的公网 DNS 记录。

如果有两个 Security Server 且你打算对它们进行负载均衡，请创建三个公网 IP：

- NAT 到负载均衡器 IP 的公网 IP。创建一个解析到该 IP 地址的公网 DNS 记录。这是用户将在 Horizon Client 中输入的 DNS 名称。
- 分别 NAT 到每个 Security Server 的公网 IP。每个 Security Server 都必须直接暴露在 Internet 上。创建解析到这些公网 IP 的公网 DNS 名称。安装 Security Server 时，请指定这些公网 DNS 名称，而不是负载均衡的 DNS 名称。

注意：你的负载均衡器也许能够跨多个端口号提供持久性，因此可能不需要服务器专用的公网 IP。例如，在 [NetScaler](https://www.carlstalhood.com/horizon-view-load-balancing-netscaler-11/) 中，这被称为 Persistency Groups（持久性组）。

pubs.vmware.com 上的 [Firewall Rules for View Connection Server](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.planning.doc/GUID-F8C18B13-FCB9-4A9B-BA91-1B0BE4BA9F31.html)。

从 Internet 上的任意设备向所有 Security Server 和负载均衡器的公网 IP 开放以下端口：

- TCP 80
- TCP 443
- TCP 和 UDP 4172。UDP 4172 必须在两个方向上开放。
- TCP 8443（用于 HTML Blast）

从 Security Server 向内部开放以下端口：

- 如果在 View Administrator 中启用了 IPSec（Global Settings > Security > Edit），请开放 ISAKMP 协议（UDP 500）和 ESP。或者，如果 Security Server 与 Connection Server 之间存在 NAT，请开放 NAT-T ISAKMP（UDP 4500）。详见 pubs.vmware.com 上的 [Configuring a Back-End Firewall to Support IPsec](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.installation.doc/GUID-9EA99DA3-A41A-4D8B-9148-3632C326B816.html)。

  ![](img_001.webp)

- TCP 8009（AJP13），连接到配对的内部 Horizon 6 Connection Server。
- TCP 4001（JMS），连接到配对的内部 Horizon 6 Connection Server。
- TCP 和 UDP 4172（PCoIP），连接到所有内部 Horizon View Agent。UDP 4172 必须在两个方向上开放。
- TCP 32111（USB Redirection），连接到所有内部 Horizon View Agent。
- TCP 22443（HTML Blast），连接到所有内部 Horizon View Agent。
- TCP 9427（MMR），连接到所有内部 Horizon View Agent。
- TCP 4002，用于 Enhanced Messaged Security – 详见 pubs.vmware.com 上的 [Change the JMS Message Security Mode to Enhanced](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.upgrade.doc/GUID-38A092C7-F5ED-40BF-85FE-467FA8811847.html)

<a id="pair"></a>

### 配对密码

1. 在 View Administrator 中，展开左侧的 **View Configuration**，然后点击 **Servers**。

   ![](img_002.webp)

2. 在右侧切换到 **Connection Servers** 选项卡。
3. 选择要与此 Security Server 配对的 Horizon 6 Connection Server。然后点击 **More Commands**，再点击 **Specify Security Server Pairing Password**。

   ![](img_003.webp)

4. 输入密码并点击 **OK**。

   ![](img_004.webp)

<a id="install"></a>

## 安装 – Security Server

1. 确保 Horizon 6 Security Server 具有 10 GB 内存和 4 个 vCPU。
2. 登录 Horizon 6 Security Server。
3. 转到已下载的 [Horizon 6 Connection Server 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD)，运行 **VMware-viewconnectionserver-x86_64-6.2.2.exe**。

   ![](img_005.webp)

4. 在 *Welcome to the Installation Wizard for VMware Horizon 6 Connection Server* 页面中，点击 **Next**。

   ![](img_006.webp)

5. 在 *License Agreement* 页面中，选择 **I accept the terms**，然后点击 **Next**。

   ![](img_007.webp)

6. 在 *Destination Folder* 页面中，点击 **Next**。

   ![](img_008.webp)

7. 在 *Installation Options* 页面中，选择 **Horizon 6 Security Server**，然后点击 **Next**。

   ![](img_009.webp)

8. 在 *Paired Horizon 6 Connection Server* 页面中，输入此 Security Server 将与之配对的内部 Horizon 6 Connection Server 的名称。如果使用主机名，则它必须能够解析（编辑本地 HOSTS 文件）到正确的 IP。此外，还需要开放正确的防火墙端口。点击 **Next**。

   ![](img_010.webp)

9. 在 *Paired Horizon 6 Connection Server Password* 页面中，输入之前指定的配对密码，然后点击 **Next**。

   ![](img_011.webp)

10. 在 *Horizon 6 Security Server Configuration* 页面中，根据需要编辑 URL。这些 URL 必须能够从外部访问。第一个 URL 是 FQDN，而第二个 URL 是 IP 地址。这些设置之后可以更改。点击 **Next**。

    ![](img_012.webp)

11. 在 *Firewall Configuration* 页面中，点击 **Next**。

    ![](img_013.webp)

12. 在 *Ready to Install the Program* 页面中，点击 **Install**。

    ![](img_014.webp)

13. 在 *Installer Completed* 页面中，点击 **Finish**。

    ![](img_015.webp)

## SSL

<a id="certificate"></a>

### Horizon 6 Security Server 证书

1. 运行 **mmc**，添加 Certificates 管理单元，并将其指向 **Computer > Local Machine**。
2. 申请一个通用名称与 HTTPS Secure Tunnel URL 的 FQDN 匹配的新证书，或者导入通配符证书。如果使用负载均衡器，则 FQDN 必须与负载均衡器的 FQDN 匹配，而不是 Security Server 的 FQDN。此外，私钥必须可导出。

   ![](img_016.webp)

3. 注意：私钥必须可导出。你可以点击 **Details** 将密钥标记为可导出，或者使用 IIS 创建证书。

   ![](img_017.webp)

4. 创建证书后，尝试将其导出。如果导出私钥的选项呈灰色，则该证书将无法使用。

   ![](img_018.webp)

5. 在证书列表中，查找自签名证书。其 **Issuer** 将是本地计算机名，而不是证书颁发机构。右键点击它并点击 **Properties**。

   ![](img_019.webp)

6. 在 **General** 选项卡上，清除 *Friendly name* 字段并点击 **OK**。

   ![](img_020.webp)

7. 右键点击由证书颁发机构签名的证书并点击 **Properties**。

   ![](img_021.webp)

8. 在 **General** 选项卡上的 *Friendly name* 字段中，输入文本 **vdm**，然后点击 **OK**。注意：只有一个证书可以将 **vdm** 作为 Friendly name。

   ![](img_022.webp)

9. 然后重新启动 **VMware Horizon 6 Security Server** 服务。

   ![](img_023.webp)

10. 如果 **VMware Horizon View Security Gateway Component** 无法启动，则说明你的证书没有可导出的私钥。私钥必须可导出。

    ![](img_024.webp)

<a id="ciphers"></a>

### 全局接受的密码套件

VMware 2121183 [Response to CVE-2015-4000 (a.k.a., Logjam) for Horizon View and Horizon 6 products](https://kb.vmware.com/s/article/2121183#sf39205122)：默认的全局接受和提议策略定义在 View LDAP 属性中。这些策略适用于复制组中的所有 Horizon 6 Connection Server 实例以及与其配对的所有 Security Server。若要更改全局策略，你可以在任意 Horizon 6 Connection Server 实例上编辑 View LDAP。

有关如何导航到正确的 View LDAP 属性的详细信息，请参阅 *View Security* 指南中的 [Global Acceptance and Proposal Policies Defined](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.security.doc/GUID-68AAEAE2-02C5-48FB-B026-50A73D86FC35.html) 和 [Change the Global Acceptance and Proposal Policies](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.security.doc/GUID-0A94BFD0-8099-4938-9177-B84F279DEA9E.html) 主题。请注意，尽管这些链接指向 6.2 版指南，但这些主题与 5.2/5.3 和 6.0 版指南中的主题相同。

- 按如下方式更改 **pae-ClientSSLSecureProtocols** 属性和 **pae-ServerSSLSecureProtocols** 属性：pae-ClientSSLSecureProtocols = "\LIST:TLSv1.2,TLSv1.1,TLSv1" pae-ServerSSLSecureProtocols = "\LIST:TLSv1.2,TLSv1.1,TLSv1"
  此设置默认启用 TLSv1.2，以便使用你在设置下一组属性时将添加的新密码套件。
- 按如下方式更改 **pae-ClientSSLCipherSuites** 属性和 **pae-ServerSSLCipherSuites** 属性：pae-ClientSSLCipherSuites = "\LIST:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256, TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA, TLS_RSA_WITH_AES_128_CBC_SHA256, TLS_RSA_WITH_AES_128_CBC_SHA, SSL_RSA_WITH_RC4_128_SHA" pae-ServerSSLCipherSuites = "\LIST:TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256, TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA, TLS_RSA_WITH_AES_128_CBC_SHA256, TLS_RSA_WITH_AES_128_CBC_SHA, SSL_RSA_WITH_RC4_128_SHA"

请注意，尽管这些密码套件分多行显示以提高可读性，但在编辑此属性时，请将所有密码套件输入在一行中，并且逗号后面不加空格。

另请注意，如果所有连接的客户端都支持 AES 密码套件，则列表中的最后一个密码套件 SSL_RSA_WITH_RC4_128_SHA 应予以省略。

要添加密码套件的 256 位版本，请按照 *View Security* 指南中的 [JCE Policy Files to Support High-Strength Cipher Suites](https://pubs.vmware.com/horizon-61-view/topic/com.vmware.horizon-view.security.doc/GUID-25A20FAF-45E9-4B52-B7A8-3D6605F1F22F.html) 主题中的说明操作。

<a id="ssllabs"></a>

### SSL 密码套件 – Horizon 6 Security Server

Sven Huisman：[Secure your Horizon View security server: from rating F to A-](https://svenhuisman.com/2015/05/secure-your-horizon-view-security-server-from-rating-f-to-a/)：详细说明请参阅该博客文章。

1. 更新 JCE Policy Files 以支持高强度密码套件

   ![](img_025.webp)

2. 使用 ADSIEdit 更改 pae-ServerSSLCipherSuites、pae-ServerSSLSecureProtocols、pae-ClientSSLCipherSuites 和 pae-ClientSSLSecureProtocols
3. 或者你可以在 **C:\Program Files\VMware\VMware View\Server\sslgateway\conf\locked.properties
   ![](img_026.webp)** 中编辑
4. 如果此 Horizon 6 Connection Server 或 View Security Server 可公开访问，请在 ssllabs.com 上对其进行检查。

   ![](img_027.webp)

<a id="rc4"></a>

### 禁用 RC4 – Blast Secure Gateway

VMware 2122359 [Disable RC4 on Blast Secure Gateway](https://kb.vmware.com/s/article/2122359#sf39316476)：RC4 在 Horizon 6.2 中已经默认禁用。对于旧版 Horizon View，请遵循以下步骤。

1. 以管理员身份运行文本编辑器，打开文件 **C:\Program Files\VMware\VMware View\Server\appblastgateway\lib\absg-config.js**。

   ![](img_028.webp)

2. 向下滚动到第 111 行，将 **:RC4:** 更改为 **:!RC4:**。

   ![](img_029.webp)

<a id="loadbalancing"></a>

## 负载均衡

参见 Carl Stalhood – [Horizon View Load Balancing](https://www.carlstalhood.com/horizon-view-load-balancing-netscaler-11/)

<a id="enable"></a>

## 启用 PCoIP Secure Gateway

1. 在 View Administrator 中，展开左侧的 **View Configuration**，然后点击 **Servers**。
2. 在右侧切换到 **Connection Servers** 选项卡。
3. 点击与 Security Server 配对的 Connection Server，然后点击 **Edit**。注意：你无法直接在 Horizon 6 Security Server 上配置此项，而必须在配对的 Horizon 6 Connection Server 上进行配置。

   ![](img_030.webp)

4. 在 *General* 选项卡上，勾选 **Use PCoIP Secure Gateway for PCoIP connections to desktop** 旁边的复选框。此外，请确保 Secure Tunnel 和 Blast Secure Gateway 已启用。点击 **OK**。

   ![](img_031.webp)

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
