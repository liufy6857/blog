---
title: "VMware Horizon 7.13.3 Security Server"
date: 2016-03-26T08:13:29
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "Security Server", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 2
aliases:
---
本文适用于所有 VMware Horizon 7 版本，包括 7.13.3。

- 更新日志
- 准备工作
  - 防火墙端口
  - 配对密码
- 安装 – Horizon Security Server
- Security Server 证书
- 负载均衡
- 启用 PCoIP Secure Gateway

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 更新日志

- 2023 年 3 月 22 日 – 针对 [Horizon Security Server 7.13.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装章节。
- 2022 年 3 月 11 日 – 针对 [Horizon Security Server 7.13.2](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装章节。
- 2020 年 11 月 9 日 – 添加了 VMware Code 的链接：[无需基于 FLEX 的 Administrator Console，即可通过 View-API 管理 Horizon 7.x Security Server 的脚本](https://code.vmware.com/samples/7475/horizon-7.x-security-server-management?h=Sample)
- 2020 年 10 月 24 日 – 针对 [Horizon Security Server 7.10.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_10)（ESB）更新了安装章节。
- 2020 年 10 月 16 日 – 针对 [Horizon Security Server 7.13](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新了安装章节。
- 2020 年 6 月 5 日 – 针对 [Horizon Security Server 7.10.2](https://my.vmware.com/group/vmware/details?productId=924&rPId=36980&downloadGroup=VIEW-7102-STD)（ESB）更新了安装章节。
- 2020 年 3 月 18 日 – 针对 [Horizon Security Server 7.12.0](https://my.vmware.com/group/vmware/details?downloadGroup=VIEW-7110-STD&productId=955&rPId=40113) 更新了安装章节。

<a id="prep"></a>

## 准备工作

较新的 Horizon Console 不支持 Security Server。基于 Flash 的旧版 Horizon Administrator 也支撑不了多久了，因此可以把它当作一个提示：你应该部署 [Unified Access Gateway (UAG)](https://www.carlstalhood.com/vmware-unified-access-gateway/) 来取代 Security Server。Horizon 8 同样不支持 Security Server。

- VMware Code：[无需基于 FLEX 的 Administrator Console，即可通过 View-API 管理 Horizon 7.x Security Server 的脚本](https://code.vmware.com/samples/7475/horizon-7.x-security-server-management?h=Sample)

Security Server 应部署在 DMZ 中。

Horizon Security Server 安装在 Windows 上。如果你更倾向于使用 Linux 虚拟设备，请参阅 [VMware Unified Access Gateway](https://www.carlstalhood.com/vmware-unified-access-gateway/)。注意：某些较新的 Blast Extreme 功能仅在 Unified Access Gateway 中可用。请参阅 VMware Docs 中的 [配置 Blast Secure Gateway](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-administration/GUID-C075A0DB-0F59-4CD9-A329-CAF49E93E8DD.html)。

Horizon View 5.2 的安全注意事项 – [http://www.vmware.com/resources/techresources/10371](https://www.vmware.com/techpapers/2013/security-considerations-for-horizon-view-52-10371.html)

<a id="firewall"></a>

### 防火墙端口

如果 DMZ 中只有一台 Security Server，请创建一个 NAT 到该 Security Server 的公网 IP。并创建一条解析到该 IP 地址的公网 DNS 记录。

如果你的负载均衡器（例如 [NetScaler ADC](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)、F5）能够跨多个端口号提供持久性，那么你只需要一个公网 IP。例如，在 NetScaler 中这被称为 Persistency Groups（持久性组）。

如果你的负载均衡器不支持跨多个端口号的持久性，那么请创建三个公网 IP：

- NAT 到负载均衡器 IP 的公网 IP。创建一条解析到该 IP 地址的公网 DNS 记录。这就是用户将在 Horizon Client 中输入的 DNS 名称。
- 分别 NAT 到每台 Security Server 的公网 IP。每台 Security Server 都必须直接暴露到 Internet。创建分别解析到这些公网 IP 的公网 DNS 名称。安装 Security Server 时，请指定这些公网 DNS 名称，而不是负载均衡后的 DNS 名称。

请参阅 VMware Docs 中的 [View Connection Server 的防火墙规则](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-F8C18B13-FCB9-4A9B-BA91-1B0BE4BA9F31.html)。

从 Internet 上的任意设备向所有 Security Server 和负载均衡器的公网 IP 开放以下端口：

- TCP 80
- TCP 和 UDP 443
- TCP 和 UDP 4172。UDP 4172 必须双向开放。
- TCP 和 UDP 8443（用于 Blast）

从 Security Server 向内部开放以下端口：

- 如果在 View Administrator 中启用了 IPSec（Global Settings > Security > Edit），请开放 ISAKMP 协议（UDP 500）和 ESP。或者，如果 Security Server 与 Connection Server 之间存在 NAT，请开放 NAT-T ISAKMP（UDP 4500）。请参阅 VMware Docs 中的 [配置后端防火墙以支持 IPsec](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-9EA99DA3-A41A-4D8B-9148-3632C326B816.html)。

  ![](img_001.webp)

- TCP 8009 (AJP13) 到配对的内部 Horizon Connection Server。
- TCP 4001 (JMS) 到配对的内部 Horizon Connection Server。
- TCP 和 UDP 4172 (PCoIP) 到所有内部 Horizon Agent。UDP 4172 必须双向开放。
- TCP 32111 (USB 重定向) 到所有内部 Horizon Agent。
- TCP 和 UDP 22443 (HTML Blast) 到所有内部 Horizon Agent。
- TCP 9427 (MMR) 到所有内部 Horizon Agent。
- TCP 4002，用于增强消息安全 (Enhanced Messaged Security) – 请参阅 VMware Docs 中的 [将 JMS 消息安全模式更改为 Enhanced](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-upgrades/GUID-38A092C7-F5ED-40BF-85FE-467FA8811847.html)

<a id="pair"></a>

### 配对密码

较新的 Horizon Console 不支持 Security Server。基于 Flash 的旧版 Horizon Administrator 也支撑不了多久了，因此可以把它当作一个提示：你应该部署 Unified Access Gateway 来取代 Security Server。

1. VMware Code：[无需基于 FLEX 的 Administrator Console，即可通过 View-API 管理 Horizon 7.x Security Server 的脚本](https://code.vmware.com/samples/7475/horizon-7.x-security-server-management?h=Sample)
2. 在 Horizon Administrator 中，展开左侧的 **View Configuration**，然后点击 **Servers**。

   ![](img_002.webp)

3. 在右侧切换到 **Connection Servers** 选项卡。
4. 选择 Security Server 将要配对的 Horizon Connection Server。然后点击 **More Commands**，再点击 **Specify Security Server Pairing Password**。

   ![](img_003.webp)

5. 输入一个临时密码，然后点击 **OK**。

   ![](img_004.webp)

<a id="install"></a>

## 安装 – Security Server

1. 确保 Horizon Security Server 拥有 10 GB 内存和 4 个 vCPU。
2. Horizon Security Server 7.8 及更高版本支持 **Windows Server 2019**。
3. 登录到 Horizon Security Server。
4. 下载 [Horizon 7.13.3 Horizon Connection Server](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=53369)。

   ![](img_005.webp)

5. 如果你要升级现有的 Security Server，则必须先为其升级做好准备：

   ![](img_006.webp)

  1. 在 Horizon Administrator（Flash/Flex 控制台）中，展开左侧的 **View Configuration**，然后点击 **Servers**。
  2. 在右侧切换到名为 **Security Servers** 的选项卡。
  3. 高亮选中该 Security Server，然后点击名为 **More Commands** 的菜单，再点击 **Prepare for Upgrade or Reinstallation**。

     ![](img_007.webp)

  4. 点击 **OK** 以删除 IPSec 规则。

     ![](img_008.webp)

6. 在 Security Server 上运行已下载的 **VMware-Horizon-Connection-Server-x86_64-7.13.3.exe**。

   ![](img_009.webp)

7. 在 *Welcome to the Installation Wizard for VMware Horizon 7 Connection Server* 页面中，点击 **Next**。

   ![](img_010.webp)

8. 在 *License Agreement* 页面中，选择 **I accept the terms**，然后点击 **Next**。

   ![](img_011.webp)

9. 在 *Destination Folder* 页面中，点击 **Next**。

   ![](img_012.webp)

10. 在 *Installation Options* 页面中，选择 **Horizon 7 Security Server**，然后点击 **Next**。

    ![](img_013.webp)

11. 在 *Paired Horizon 7 Connection Server* 页面中，输入此 Security Server 将要配对的内部 Horizon Connection Server 的名称。如果使用主机名，则必须能够将其解析（编辑本地 HOSTS 文件）到正确的 IP。此外，还需要开放正确的防火墙端口。点击 **Next**。

    ![](img_014.webp)

12. 在 *Paired Horizon 7 Connection Server Password* 页面中，输入之前指定的配对密码，然后点击 **Next**。

    ![](img_015.webp)

13. 在 *Horizon 7 Security Server Configuration* 页面中，根据需要编辑 URL。这些 URL 必须能够从外部访问。顶部的 URL 是 FQDN，而中间的 URL 是 IP 地址。这些内容之后可以更改。点击 **Next**。

    ![](img_016.webp)

14. 在 *Firewall Configuration* 页面中，点击 **Next**。

    ![](img_017.webp)

15. 在 *Ready to Install the Program* 页面中，点击 **Install**。

    ![](img_018.webp)

16. 在 *Installer Completed* 页面中，点击 **Finish**。

    ![](img_019.webp)

## SSL

<a id="certificate"></a>

### Security Server 证书

1. 运行 **certlm.msc**（Windows 2012+）。或者运行 **mmc**，添加 Certificates 管理单元并将其指向 **Computer > Local Machine**。
2. 申请一个通用名称与 Security Server 公网 FQDN 匹配的新证书，或者导入通配符证书。

   ![](img_020.webp)

3. 注意：私钥必须可导出。如果使用 **Computer** 模板，请点击 **Details**，然后点击 **Properties**。

   ![](img_021.webp)

4. 在 **Private Key** 选项卡中，点击 **Key options** 将其展开，然后勾选 **Mark private key as exportable** 旁边的复选框。

   ![](img_022.webp)

5. 在证书列表中，找到自签名的那一个。其 Issuer（颁发者）将是本地计算机名，而不是证书颁发机构。右键点击它，然后点击 **Properties**。

   ![](img_023.webp)

6. 在 **General** 选项卡中，清空 *Friendly name* 字段，然后点击 **OK**。

   ![](img_024.webp)

7. 右键点击由证书颁发机构签名的证书，并尝试将其导出。

   ![](img_025.webp)

8. 在 *Export Private Key* 页面中，确保 **Yes, export the private key** 可供选择。如果导出私钥的选项呈灰色，则此证书将无法使用。点击 **Cancel**。

   ![](img_026.webp)

9. 右键点击由证书颁发机构签名的证书，然后点击 **Properties**。

   ![](img_027.webp)

10. 在 **General** 选项卡的 *Friendly name* 字段中，输入文本 **vdm**，然后点击 **OK**。注意：只能有一个证书的 Friendly name 为 **vdm**。

    ![](img_028.webp)

11. 然后重新启动 **VMware Horizon 7 Security Server** 服务。

    ![](img_029.webp)

<a id="loadbalancing"></a>

## 负载均衡

请参阅 Carl Stalhood – [Horizon View 负载均衡](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)

<a id="enable"></a>

## 启用 PCoIP Secure Gateway

1. 在 View Administrator 中，展开左侧的 **View Configuration**，然后点击 **Servers**。
2. 在右侧切换到 **Connection Servers** 选项卡。
3. 右键点击与 Security Server 配对的 Connection Server，然后点击 **Edit**。注意：你不能直接在 Horizon Security Server 上进行此配置，而必须在配对的 Horizon Connection Server 上进行配置。

   ![](img_030.webp)

4. 在 *General* 选项卡中，勾选 **Use PCoIP Secure Gateway for PCoIP connections to machine** 旁边的复选框。同时确保已启用 **HTTP(S) Secure Tunnel** 和 **Blast Secure Gateway**。点击 **OK**。

   ![](img_031.webp)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
