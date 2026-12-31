---
title: "Omnissa Unified Access Gateway 2503"
date: 2015-09-08T16:31:06
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "UAG", "Unified Access Gateway", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 3
aliases:
---
💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 更新日志

- 2025 年 7 月 29 日 – 针对 [UAG 2503](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_unified_access_gateway/25_03) 更新了“导入 OVF”章节
- 2024 年 1 月 31 日 – [不再支持 SHA-1 指纹](https://kb.vmware.com/s/article/96373?lang=en_US)。请改用 SHA-256 指纹（fingerprint）。
- 2021 年 9 月 30 日 – Horizon Edge 配置 – 新增说明：禁用 CORS 以修复 Horizon 2106 及更高版本中的 HTML Access。

<a id="overview"></a>

## 概述

Unified Access Gateway 为内部 Horizon Agent 机器提供远程连接。关于其工作原理（即流量走向）的说明，请参阅 Omnissa Tech Zone 上的 [Understand and Troubleshoot Horizon Connections](https://techzone.omnissa.com/resource/understand-and-troubleshoot-horizon-connections)。

![](img_001.webp)

Unified Access Gateway（原名为 Access Point）是 Horizon Security Server 的替代品。其优势包括：

- 无需为了配对而额外构建 Connection Server。不过，你可能希望部署额外的 Horizon Connection Server，以便根据[标签](https://docs.omnissa.com/bundle/HorizonOverviewDeployment/page/RestrictingRemoteDesktopAccessinHorizon8Environments.html)筛选池。
- Unified Access Gateway 与 Horizon Connection Server 之间只需要 TCP 443。不需要 IPSec、4001 或其他端口。但访问 View Agent 仍然需要 4172、22443 等端口。
- 无需在内部 Horizon Connection Server 上启用 Gateway/Tunnel。
- 借助 DMZ 身份验证提供额外安全性。Unified Access Gateway 支持的部分身份验证方法包括 RSA SecurID、RADIUS、CAC/证书等。

不过：

- 它是 Linux。你无需任何 Linux 技能即可部署和配置该设备。但在排障时可能需要一些 Linux 技能。

Horizon View **Security Server** 已从 Horizon 2006（即 Horizon 8）中移除。

- 一些较新的 Blast Extreme 功能仅在 **Unified Access Gateway** 中可用。请参阅 Omnissa Docs 上的 [Configure the Blast Secure Gateway](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/ConfiguretheBlastSecureGateway.html)。

更多信息请参阅 VMware 博客文章 [Technical Introduction to VMware Unified Access Gateway for Horizon Secure Remote Access](https://blogs.vmware.com/euc/2015/09/what-is-vmware-unified-access-gateway-secure-remote-access.html#sf40959323)。

**Horizon 兼容性** – 请参考[互操作性矩阵](https://interopmatrix.omnissa.com/Interoperability)以确定哪个版本的 Unified Access Gateway 与你的 Horizon 版本兼容。

- UAG 的最新版本是 [2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=UAG2503_DLG&productId=1603&rPId=118978)。
  - 通常应选择 **Non-FIPS** 版本。

    ![](img_002.webp)

  - 然后在同一 UAG 下载页面下载 **PowerShell 部署脚本**。

    ![](img_003.webp)

-  

<a id="firewall"></a>

### 防火墙

Omnissa Tech Zone 的 [Omnissa Horizon Blast Extreme Display Protocol](https://techzone.omnissa.com/resource/omnissa-horizon-blast-extreme-display-protocol)，以及 Omnissa Docs 上的 [Firewall Rules for DMZ-Based Unified Access Gateway Appliances](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2412/page/FirewallrulesforDMZ-basedUnifiedAccessGatewayappliances.html)。

![](img_004.webp)

从 Internet 上的任意设备开放以下端口到 Unified Access Gateway 负载均衡 VIP：

- TCP 和 UDP 443
- TCP 和 UDP 4172。UDP 4172 必须双向开放。（PCoIP）
- TCP 和 UDP 8443（用于 HTML Blast）

从 Unified Access Gateway 开放以下端口到内部网络：

- TCP 443 到内部 Connection Server（通过负载均衡器）
- TCP 和 UDP 4172（PCoIP）到所有内部 Horizon View Agent。UDP 4172 必须双向开放。
- TCP 32111（USB 重定向）到所有内部 Horizon View Agent。
- TCP 和 UDP 22443（Blast Extreme）到所有内部 Horizon View Agent。
- TCP 9427（MMR 和 CDR）到所有内部 Horizon View Agent。

从任意内部管理员工作站开放以下端口到 Unified Access Gateway 设备 IP：

- TCP 9443（REST API）
- TCP 80/443（Edge Gateway）

<a id="powershelldeploy"></a>

### PowerShell 部署脚本

Omnissa Docs 的 [Using PowerShell to Deploy VMware Unified Access Gateway](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2412/page/UsingPowerShelltoDeployUnifiedAccessGateway.html)。该脚本通过运行 OVF Tool 来部署和配置 Unified Access Gateway。随着新版 Unified Access Gateway 的发布，PowerShell 脚本也会更新。这是推荐的 Unified Access Gateway 部署方式。

如果你更愿意使用 vSphere Client 部署 OVF 文件，请跳过此部分，转到“升级或部署”。

PowerShell 部署脚本可从 UAG 下载页面获取。

![](img_005.webp)

PowerShell 部署脚本需要 OVF Tool：

1. 从 Broadcom 下载 [ovftool](https://developer.broadcom.com/tools/open-virtualization-format-ovf-tool/latest)。

   ![](img_006.webp)

2. 在将运行 UAG 部署脚本的机器上安装 **VMware-ovftool-…-win.x86_64.msi**。

   ![](img_007.webp)

3. 在 *Welcome to the VMware OVF Tool Setup Wizard* 页面，点击 **Next**。

   ![](img_008.webp)

4. 在 *End-User License Agreement* 页面，勾选 **I accept the terms** 旁边的复选框，然后点击 **Next**。

   ![](img_009.webp)

5. 在 *Destination Folder* 页面，点击 **Next**。

   ![](img_010.webp)

6. 在 *Ready to install VMware OVF Tool* 页面，点击 **Install**。

   ![](img_011.webp)

7. 在 *Completed the VMware OVF Tool Setup Wizard* 页面，点击 **Finish**。

   ![](img_012.webp)

创建或编辑 UAG .ini 配置文件：

1. 解压下载的、适用于你所使用 Unified Access Gateway 版本的 **uagdeploy** PowerShell 脚本。

   ![](img_013.webp)

2. 如果你已有 UAG 设备，可以从 UAG Administrator 页面下载配置的 INI 文件。

   ![](img_014.webp)

  - 或者复制并编辑下载的某个 .ini 文件，例如 **uag2-advanced.ini**。

    ![](img_015.webp)

3. 所有配置设置的完整说明可参阅 Omnissa Docs 上的 [Using PowerShell to Deploy Unified Access Gateway](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2406/page/UsingPowerShelltoDeployUnifiedAccessGateway.html)。
4. 对于包含空格的值，不要在 .ini 文件中加引号。脚本会自动添加引号。
5. **name** 设置指定 vCenter 中虚拟机的名称。如果该 VM 名称在 vCenter 中已存在，OVF Tool 将删除现有 VM 并替换它。
6. 添加 **uagName** 设置并指定一个友好名称。稍后你会将此名称添加到 Horizon Console，以便在 Horizon Console 中查看 UAG 设备的健康状况。

   ![](img_016.webp)

7. 你可以选择通过添加 **sshEnabled=true** 在设备上启用 SSH。

   ![](img_017.webp)

8. 对于 **source** 设置，输入 UAG .ova 文件的完整路径。

   ![](img_018.webp)

9. 对于 **target** 设置，保留大写的 PASSWORD。不要输入实际密码。OVF Tool 会改为提示你输入密码。
10. 对于 **target** 设置，指定集群名称而不是主机。如果有空格，无需加引号。例如：target=vi://admin@corp.local:PASSWORD@vcenter02.corp.local/Datacenter/host/Cluster 1
11. 为 UAG 设备指定准确的数据存储名称。
12. 可选地取消注解 **diskMode** 设置。

    ![](img_019.webp)

13. 对于 **onenic** 配置（推荐），将 **netInternet**、**netManagementNetwork** 和 **netBackendNetwork** 设置设为同一个端口组名称。

    ![](img_020.webp)

14. 多个 **dns** 服务器以空格分隔。

    ![](img_021.webp)

15. 对于 **pfxCerts**，UNC 路径不起作用。请确保输入本地路径（例如 C:\）。OVA 源文件可以是 UNC 路径，但 .pfx 文件必须是本地路径。
16. 无需在 .ini 文件中输入 .pfx 密码，因为 uagdeploy.ps1 脚本会提示你输入密码。

    ![](img_022.webp)

17. **proxyDestinationUrl** 应指向 Horizon Connection Server 的内部负载均衡器。

    ![](img_023.webp)

18. 对于 **proxyDestinationUrlThumbprints**，按所示格式粘贴 Horizon Connection Server 证书的 sha256 或更高版本的指纹。
  - 如果你的 Horizon Connection Server 各自具有不同的证书，则可以包含多个指纹（以逗号分隔）。
19. 确保 **sha256** 与指纹开头之间没有隐藏字符。或者你也可以直接粘贴指纹而不指定 **sha256**。注意：不再支持 **sha1**。Edge 和 Chrome 可以显示 **sha256** 证书指纹。

    ![](img_024.webp)

20. 将 **ExternalUrl** 条目更改为可外部解析的 DNS 名称和公网 IP 地址。对于多个 UAG，FQDN 和公网 IP 应解析到负载均衡器。注意：你的负载均衡器必须支持跨多个端口号（443、8443、4172）的持久性。

    ![](img_025.webp)

当你运行 PowerShell 脚本时，如果 UAG 设备已存在，PowerShell 脚本将替换现有设备。无需关闭旧设备，因为 OVF 工具会替你关闭它。

1. 打开提升权限的 PowerShell 提示符。
2. 粘贴 **uagdeploy.ps1** 文件的路径。如果路径两侧有引号，请在行首添加 **&**，以便 PowerShell 执行该路径，而不是仅回显字符串。
3. 添加 **-iniFile** 参数，并输入你修改过的 **.ini** 文件路径。按 <Enter> 运行脚本。

   ![](img_026.webp)

4. 系统将提示你输入 UAG 设备的 root 密码。确保密码满足密码复杂性要求。

   ![](img_027.webp)

5. 系统将提示你输入 UAG 设备的 admin 密码。确保密码满足密码复杂性要求。

   ![](img_028.webp)

6. 对于 CEIP，输入 **yes** 或 **no**。

   ![](img_029.webp)

7. 对于 .pfx 文件，系统将提示你输入 .pfx 文件的密码。注意：.pfx 文件必须是本地文件，不能是 UNC 路径。

   ![](img_030.webp)

8. OVF Tool 将提示你输入 vCenter 密码。vCenter 密码中的特殊字符必须进行编码。使用 URL 编码工具（例如 [https://www.urlencoder.org/](https://www.urlencoder.org/)）对密码进行编码。然后在 ovftool 提示时粘贴编码后的密码。UAG 密码无需编码，但 vCenter 密码需要。

   ![](img_031.webp)

9. 部署脚本将显示已开启的 UAG 设备的 IP 地址。

   ![](img_032.webp)

10. 检查 UAG 管理界面中的设置。
11. 将新的 UAG 设备添加到 Horizon Console。

<a id="upgrade"></a>

### 升级

要从旧设备升级，你需要删除旧设备并导入新设备。删除旧设备之前，请导出你的设置：

1. 在 **https://<Your_UAG_IP>:9443/admin/index.html** 登录 UAG。
2. 在 **Configure Manually** 部分，点击 **Select**。

   ![](img_033.webp)

3. 向下滚动到 **Support Settings** 部分，然后点击 **Export Unified Access Gateway Settings** 旁边的 **JSON** 按钮。

   ![](img_034.webp)

4. 注意：导出的 JSON 文件不包含 UAG 证书，因此你还需要 .pfx 文件。如果配置了 RADIUS，则导入期间会提示你输入 RADIUS secret。

   ![](img_035.webp)

<a id="deployovf"></a>

### 全新部署

**Horizon 兼容性** – 请参考[互操作性矩阵](https://interopmatrix.omnissa.com/Interoperability)以确定哪个版本的 Unified Access Gateway 与你的 Horizon 版本兼容。

- UAG 的最新版本是 [2503](https://customerconnect.omnissa.com/downloads/details?downloadGroup=UAG2503_DLG&productId=1603&rPId=118978)。
  - 通常应选择 **Non-FIPS** 版本。

    ![](img_036.webp)

要使用 VMware vSphere Client 部署 Unified Access Gateway：

1. 在 vSphere Client 中，右键单击集群，然后点击 **Deploy OVF Template**。

   ![](img_037.webp)

2. 选择 **Local File** 并点击 **Upload Files**。在 *Open* 窗口中，浏览到下载的 **euc-unified-access-gateway.ova** 文件，然后点击 **Next**。

   ![](img_038.webp)

3. 在 *Select a name and folder* 页面，为机器命名，然后点击 **Next**。

   ![](img_039.webp)

4. 在 *Review Details* 页面，点击 **Next**。

   ![](img_040.webp)

5. 在 *Select configuration* 页面，选择一个部署配置。网络分段说明请参阅 Omnissa Tech Zone 上的 [Unified Access Gateway Architecture](https://techzone.omnissa.com/resource/unified-access-gateway-architecture#network-segments)。点击 **Next**。

   ![](img_041.webp)

6. 在 *Select storage* 页面，选择数据存储，选择磁盘格式，然后点击 **Next**。

   ![](img_042.webp)

7. 在 **Select networks** 页面，即使你选择 **Single NIC**，OVF 部署向导仍会要求你提供多个 NIC。UAG 通常部署在 DMZ 中。

   ![](img_043.webp)

8. 在 *Customize template* 页面，选择 **STATICV4**，然后向下滚动。

   ![](img_044.webp)

9. 在 **NIC1 (eth0) IPv4 address** 字段中，输入 NIC1 (eth0) IPv4 地址。向下滚动。

   ![](img_045.webp)

10. 输入 DNS 地址、网关和子网掩码。向下滚动。

    ![](img_046.webp)

11. 向下滚动并输入更多 IP 信息。

    ![](img_047.webp)

12. 向下滚动。
13. 输入 Unified Gateway Appliance Name。

    ![](img_048.webp)

14. 向下滚动。
15. UAG 2207 及更高版本允许你指定本地 root 用户名。

    ![](img_049.webp)

16. 输入密码。

    ![](img_050.webp)

  - UAG 20.12 (2012) 及更高版本允许你在部署 OVF 时指定 Password Policy 设置。

    ![](img_051.webp)

17. 向下滚动并输入 **admin** 用户的密码。

    ![](img_052.webp)

18. UAG 2207 及更高版本提供 **adminreset** 命令，可在你搞砸管理界面登录时使用。还有 **adminpwd** 命令可重置密码。

    ![](img_053.webp)

19. UAG 2207 及更高版本提供启用 DISA STIG 合规性的选项，通常在 UAG 的 FIPS 版本上使用。

    ![](img_054.webp)

20. 有一个 **Enable SSH** 复选框。
21. 在 UAG 3.9 及更高版本中，可以选择使用 SSH 密钥对而不是密码登录。

    ![](img_055.webp)

22. 较新版本的 UAG 提供更多 SSH 选项。

    ![](img_056.webp)

23. UAG 2207 增加了 **Commands to Run on First Boot** 或 **Every Boot**。

    ![](img_057.webp)

24. 点击 **Next**。
25. 在 *Ready to complete* 页面，点击 **Finish**。

    ![](img_058.webp)

<a id="admininterface"></a>

## UAG 管理界面

1. 开启 Unified Access Gateway 设备。

   ![](img_059.webp)

2. 将浏览器指向 **https://My_UAG_IP:9443/admin/index.html**，并以 **admin** 登录。管理页面可能需要几分钟才能访问。

   ![](img_060.webp)

3. UAG 2207 及更高版本提供 **adminreset** 命令，可在你搞砸管理界面登录时使用。还有 **adminpwd** 命令可重置密码。

   ![](img_053.webp)

#### 导入设置

1. 如果你之前导出过设置，现在可以通过点击 **Import Settings** 部分中的 **Select** 来导入。

   ![](img_061.webp)

2. 浏览到之前导出的 **UAG_Settings.json** 文件，然后点击 **Import**。注意，该 JSON 文件可能包含旧设置，例如旧密码套件。请检查该文件以确保不会导入旧版配置。如果 .json 文件中有 SHA-1 指纹，请编辑该文件并将其替换为 SHA-256 指纹（fingerprint）。

   ![](img_062.webp)

3. 应显示 **UAG settings imported successfully**。如果没有看到该信息，则你的 .json 文件可能包含 SHA-1 指纹。
4. 按键盘上的 <F5> 刷新浏览器。
5. .json 文件不包含证书，因此你需要单独处理证书。在 Admin 控制台中，展开 **Advanced Settings** 部分，点击 **TLS Server Certificate Settings**。

   ![](img_063.webp)

6. 勾选 **Internet Interface** 旁边的复选框。可选地取消勾选 **Admin Interface** 旁边的复选框。
7. 将 **Certificate Type** 下拉框改为 **PFX**。
8. 在 **Upload PFX** 行，点击 **Select** 并浏览到你的 PFX 文件。

   ![](img_064.webp)

9. 在 **Password** 字段中，输入 PFX 密码，然后点击 **Save**。

   ![](img_065.webp)

<a id="horizonedge"></a>

#### 配置 Horizon 设置

1. 要手动配置设备，在 **Configure Manually** 下点击 **Select**。

   ![](img_066.webp)

2. 点击 **Edge Service Settings** 的滑块。

   ![](img_067.webp)

3. 点击 **Horizon Settings** 的齿轮图标。

   ![](img_068.webp)

4. 点击 **Enable Horizon** 的滑块。

   ![](img_069.webp)

5. 填写这些字段时，将鼠标悬停在信息图标上可查看语法。
6. **Connection Server URL** 应指向你内部 Connection Server 的内部负载均衡 DNS 名称（URL）。

   ![](img_070.webp)

  1. 对于 **Connection Server URL Thumbprint**，请从内部 Horizon 证书获取指纹。将浏览器指向内部 Horizon Connection Server FQDN（负载均衡地址），点击锁形图标打开证书。

     ![](img_071.webp)

  2. 在 **Details** 选项卡上，复制 **SHA-256 Fingerprint**。注意，不再支持 SHA-1 指纹。

     ![](img_072.webp)

7. 在 **Proxy Destination URL Thumb Prints** 字段中，输入 `sha256=` 并粘贴证书指纹。
8. 在 **Thumbprint** 字段开头、紧接等号之后，可能存在隐藏字符。使用键盘方向键找到它，然后删除隐藏字符。

   ![](img_073.webp)

9. 启用 PCOIP、Blast 和 Tunnel 三个网关，并进行以下配置：
  1. 对于 **PCOIP External URL**，输入外部 IP 和 `:4172`。该 IP 应指向你的外部负载均衡器，后者将 UDP 4172 和 TCP 4172 负载均衡到多个 Unified Access Gateway。
  2. 对于 **Blast External URL**，输入 https://<FQDN>:8443（例如 https://view.corp.com:8443）。该 FQDN 应解析到你的外部负载均衡器，后者将 UDP 8443 和 TCP 8443 负载均衡到多个 Unified Access Gateway。
    - 你可以将 Blast 端口改为 443，但这会增加 UAG 上的 CPU 使用率。请参阅 Omnissa 78419 [Unified Access Gateway (UAG) high CPU utilization](https://kb.omnissa.com/s/article/78419)。
    - 链接：[Troubleshooting Blast](https://community.omnissa.com/forums/topic/39-troubleshooting-blast/)（位于 Omnissa Discussions）
  3. 对于 **Enable UDP Tunnel Server**，启用该设置。
  4. 对于 **Tunnel External URL**，输入 https://<FQDN>:443（例如 https://view.corp.com:443）。该 FQDN 应解析到你的外部负载均衡器，后者将 TCP 443 负载均衡到多个 Unified Access Gateway。
  5. 外部负载均衡器必须能够在多个端口号上使用相同的持久性。在 NetScaler 上，此功能称为 **Persistency Group**。在 F5 上，此功能称为 **Match Across**。
10. 然后点击 **More**。

    ![](img_074.webp)

11. Unified Access Gateway 有一个默认的路径列表，会将其转发到 Horizon Connection Server。你可以编辑 **Proxy Pattern** 并添加 `|/downloads(.*)` 到列表中，以便用户也可以下载存储在 Horizon Connection Server 上的 Horizon Client，详情另见 [carlstalhood.com](https://www.carlstalhood.com/vmware-horizon-8-connection-server/#portal)。请确保至少点击一次 **Save**，以便保存默认的 **Proxy Pattern**。然后返回并添加 `|/downloads(.*)` 到 **Proxy Pattern** 末尾，但要放在最后一对括号内部。在 UAG 2406 中，默认的 **Proxy Pattern** 大致如下：
    ![](img_075.webp) (/|/view-client(.*)|/portal(.*)|/appblast(.*)|/iwa(.*)|/downloads(.*))
12. 向下滚动并在完成后点击 **Save**。

    ![](img_076.webp)

13. 如果你点击 **Horizon Settings** 旁边的箭头，则会显示 Edge 服务的状态。可能需要一两分钟才能开始工作。

    ![](img_077.webp)

14. 在你的 Horizon Connection Server 中，应禁用 Secure Gateway（例如 PCoIP Gateway）。
  1. 转到 Horizon Console。
  2. 展开 **Settings** 并点击 **Servers**。在右侧，切换到名为 **Connection Servers** 的选项卡。突出显示你的 Connection Server，然后点击 **Edit**。

     ![](img_078.webp)

  3. 然后取消勾选或禁用全部三个 Tunnel/Gateway。
     ![](img_079.webp)![](img_080.webp)
  4. HTML Access 可能无法通过 Unified Access Gateway 工作。你可能会看到消息 **Failed to connect to the Connection Server**。

     ![](img_081.webp)

  5. 要解决此问题，请在每个 Connection Server 上配置文件 **C:\Program Files\Omnissa\Horizon\Server\sslgateway\conf\locked.properties**（或 **C:\Program Files\VMware\VMware View\Server\sslgateway\conf\locked.properties**）以[禁用 Origin 检查](https://kb.omnissa.com/s/article/2144768)（**checkOrigin=false**），或者[使用 UAG 地址配置 Connection Server 的 **locked.properties**](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/AllowHTMLAccessThroughaGateway.html)。另请参阅 2144768 [Accessing the Horizon View Administrator page displays a blank error window in Horizon 7](https://kb.omnissa.com/s/article/2144768)。
  6. Horizon 2106 及更高版本默认启用 CORS，因此你需要通过将 **enableCORS=false** 添加到 **C:\Program Files\Omnissa\Horizon\Server\sslgateway\conf\locked.properties**（或 **C****:\Program Files\VMware\VMware View\Server\sslgateway\conf\locked.properties**）来禁用 CORS，或者如 85801 [Cross-Origin Resource Sharing (CORS) with Horizon 8 and loadbalanced HTML5 access](https://kb.omnissa.com/s/article/85801?lang=en_US) 所述，在 **locked.properties** 中配置 **portalHost** 条目。

     ![](img_082.webp)

  7. 修改 **locked.properties** 文件后，重启 **Omnissa Horizon Secure Gateway**（或 **VMware Horizon View Security Gateway Component**）服务。

     ![](img_083.webp)

<a id="adduagtohorizon"></a>

#### 将 UAG 添加到 Horizon Console

在 Horizon 7.7 及更高版本中，你可以将 UAG 3.4 及更高版本添加到 Horizon Console，以便在 Dashboard 中检查其状态。

1. 在 UAG Admin 控制台中，在 **Advanced Settings** 下，点击 **System Configuration** 旁边的齿轮图标。

   ![](img_084.webp)

2. 在页面顶部，将 **UAG Name** 更改为友好名称。稍后你将使用此区分大小写的名称。

   ![](img_085.webp)

3. 点击页面底部的 **Save**。

   ![](img_086.webp)

4. 在 Horizon Administrator Console 中，在左侧展开 **Settings** 并点击 **Servers**。在右侧，切换到名为 **Gateways** 的选项卡。点击 **Register** 按钮。

   ![](img_087.webp)

5. 在 **Gateway Name** 字段中，输入你之前指定的区分大小写的友好名称，然后点击 **OK**。

   ![](img_088.webp)

查看 UAG 设备状态：

1. 使用 Horizon Client 通过 Unified Access Gateway 连接。Horizon Console 仅检测活动会话的 UAG 状态。
2. 在 Horizon Console 7.10 及更高版本中，要查看 UAG 设备的状态，在左上角展开 **Monitor** 并点击 **Dashboard**。

   ![](img_089.webp)

3. 在名为 **System Health** 的左上角区块中，点击 **VIEW**。

   ![](img_090.webp)

4. 左侧突出显示 **Components** 时，在右侧切换到名为 **Gateway Servers** 的选项卡。
5. 此选项卡显示 UAG 设备的状态，包括其版本。如果未看到此信息，请确保通过 UAG 启动了会话。

   ![](img_091.webp)

查看用户连接到的 Gateway：

1. 在 Horizon Console 7.10 或更高版本中，转到 **Monitor** > **Sessions**。

   ![](img_092.webp)

2. 搜索会话并注意 **Security Gateway** 列。可能需要几分钟才能填充。

   ![](img_093.webp)

<a id="uagauthentication"></a>

### UAG 身份验证

在 UAG 3.8 及更高版本中，**SAML** 在 **Identity Bridging Settings** 部分配置。

1. 上传 Identity Provider Metadata。

   ![](img_094.webp)

2. 然后在 **UAG Admin** > **Edge Service Settings** > **Horizon Settings** > **More**（页面底部），你可以将 **Auth Methods**（页面顶部附近）设置为仅 **SAML**（需要实施 True SSO），或 **SAML and Passthrough**（需要两次登录：一次到 IdP，一次到 Horizon）。

   ![](img_095.webp)

3. 完整的 True SSO 说明请参阅 [https://www.carlstalhood.com/vmware-horizon-true-sso-uag-saml/](https://www.carlstalhood.com/vmware-horizon-true-sso-uag-saml/)。
4. 关于 Okta 和 True SSO，请参阅 Omnissa Tech Zone 上的 [Enabling SAML 2.0 Authentication for Horizon with Unified Access Gateway and Okta: VMware Horizon Operational Tutorial](https://techzone.omnissa.com/resource/enabling-saml-20-authentication-horizon-unified-access-gateway-and-okta)。
5. 关于 Azure MFA，请参阅 Sean Massey 的 [Integrating Microsoft Azure MFA with VMware Unified Access Gateway 3.8](https://thevirtualhorizon.com/2019/12/14/integrating-microsoft-azure-mfa-with-vmware-unified-access-gateway-3-8/amp/)。

关于 **RADIUS** 身份验证：

1. 启用 **Authentication Settings** 部分，并根据你的需求配置相应设置。请参阅 VMware Docs 上的 [Configuring Authentication in DMZ](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2412/page/ConfiguringauthenticationinDMZ.html)。

   ![](img_096.webp)

  - 配置 RADIUS 时，如果点击 **More**，会有一个 **Login page passphrase hint** 字段。

    ![](img_097.webp)

2. 然后在 **Edge Service Settings** > **Horizon Settings** > **More**（页面底部），你可以将 **Auth Methods**（页面顶部附近）设置为 **RADIUS**。

   ![](img_098.webp)

3. 如果你在 **Horizon Settings** 页面向下滚动，会看到 RADIUS 的更多字段。
4. 在 UAG 3.8 及更高版本中，可以为 Duo 等 MFA 提供商自定义 **Passcode label** 字段。
5. 如果你的 RADIUS 正在执行 Active Directory 身份验证（例如使用 Microsoft Network Policy Server 搭配 Azure MFA），则启用 **Enable Windows SSO**，这样用户就不会被提示两次输入密码。

   ![](img_099.webp)

<a id="otheruagconfig"></a>

### 其他 UAG 配置

1. UAG 3.8 及更高版本会在 **Advanced Settings** 部分的 **Account Settings** 中显示 admin 密码何时过期。

   ![](img_100.webp)

   ![](img_101.webp)

2. 密码套件在 **Advanced Settings > System Configuration** 下配置。

   ![](img_102.webp)

  - UAG 2412 中的默认密码套件如下，包含对 TLS 1.3 的支持。TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256,TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384,TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256,TLS_AES_128_GCM_SHA256,TLS_AES_256_GCM_SHA384,TLS_CHACHA20_POLY1305_SHA256

    ![](img_103.webp)

  - 在低于 2103 的 UAG 中，**Syslog** 也在此处配置。在 UAG 2103 及更高版本中，Syslog 位于不同的菜单中，如下所述。

    ![](img_104.webp)

  - 在 **System Configuration** 页面底部有几个用于 SNMP、DNS 和 NTP 的设置。
  - UAG 20.12 (2012) 及更高版本支持 **SNMPv3**。

    ![](img_105.webp)

  - UAG 3.10 及更高版本提供 **Admin Disclaimer Text**。
  - 你可以添加 NTP 服务器。

    ![](img_106.webp)

3. **Session Timeout** 在 **System Configuration** 中配置。默认值为 10 小时。

   ![](img_107.webp)

4. UAG 3.6 及更高版本允许你为每个 NIC 添加静态路由。
  1. 点击 **Network Settings**。

     ![](img_108.webp)

  2. 点击 NIC 旁边的齿轮图标。

     ![](img_109.webp)

  3. 点击 **IPv4 Configuration** 将其展开，然后配置 **IPv4 Static Routes**。

     ![](img_110.webp)

5. UAG 2103 及更高版本有单独的 **Syslog Server Settings** 菜单项。

   ![](img_111.webp)

  - 最多可以指定两台 Syslog 服务器。
  - 你可以包含 System Messages。

    ![](img_112.webp)

  - UAG 2207 在添加 Syslog 服务器时支持 MQTT。

    ![](img_113.webp)

6. UAG 20.09 (2009) 及更高版本可以在设备重启时自动安装补丁/更新。
  1. 在 **Advanced Settings** 部分，点击 **Appliance Updates Settings**。

     ![](img_114.webp)

  2. 对于 **Apply Updates Scheme**，选择一个选项。点击 **Save**。

     ![](img_115.webp)

7. UAG 支持 **High Availability Settings**。

   ![](img_116.webp)

  1. 使用 High Availability Virtual IP 地址，你可能不需要对 UAG 设备进行负载均衡。请参阅 Omnissa Docs 上的 [Unified Access Gateway High Availability](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2406/page/UnifiedAccessGatewayHighAvailability.html)。
    1. High Availability 功能需要三个 IP 地址和三个 DNS 名称：
      1. 一个用于 High Availability Virtual IP 的 IP/FQDN。
      2. 每个设备/节点一个 IP/FQDN。
    2. Horizon Edge Gateway 应设置为节点特定的 IP 地址和节点特定的 DNS 名称。每个设备设置为不同的 IP/FQDN。
    3. Virtual IP（及其 DNS 名称）仅用于 High Availability 配置。
    4. YouTube 视频 [High Availability on VMware Unified Access Gateway Feature Walk-through](https://www.youtube.com/watch?v=zofY6OU7YLI&feature=em-uploademail) 介绍了 High Availability 架构。
  2. 将 Mode 设置为 **ENABLED**。
  3. 输入一个新的 **Virtual IP Address**，该地址在双方设备上均处于活动状态。
  4. 为子网输入一个 1 到 255 之间的唯一 Group ID。
  5. 点击 **Save**。
  6. 在第二台设备上，配置完全相同的高可用性设置。

     ![](img_117.webp)

8. 要上传有效证书，向下滚动到 **Advanced Settings** 部分，在 **TLS Server Certificate Settings** 旁边点击齿轮图标。

   ![](img_118.webp)

  1. 在 Unified Access Gateway 2312 及更高版本中，在 **Internet** 部分点击 **Edit**。

     ![](img_119.webp)

  2. 在 Unified Access Gateway 3.2 及更高版本中，你可以将上传的证书应用于 **Internet Interface**、**Admin Interface** 或两者。

     ![](img_120.webp)

  3. 在 Unified Access Gateway 3.0 及更高版本中，将 **Certificate Type** 改为 **PFX**，浏览到 PFX 文件，然后输入密码。此 PFX 文件证书必须与 Unified Access Gateway 的公共 FQDN（负载均衡地址）匹配。如果你的负载均衡器正在终止 SSL，则 UAG 上的证书必须与负载均衡器上的证书完全相同。
  4. 将 **Alias** 字段留空。
  5. 点击 **Save**。

     ![](img_121.webp)

     ![](img_122.webp)

  6. 如果你更改了 Admin Interface 证书，系统将提示你关闭浏览器窗口并重新打开。

     ![](img_123.webp)

9. 或者，你可以上传 PEM 证书/密钥（这是旧版 UAG 中的唯一选项）。在 **Private Key** 旁边，点击 **Select** 链接。

   ![](img_124.webp)

  1. 浏览到 PEM 密钥文件。如果运行的不是 Unified Access Gateway 3.0 或更高版本，则在 Windows 上创建的证书（PFX 文件）必须转换为 PEM 才能与 Unified Access Gateway 一起使用。你可以使用 **openssl** 命令执行此转换。私钥应未加密。

     ![](img_125.webp)

  2. 浏览到包含服务器证书和所有中间证书的 PEM 证书文件（Base-64）。服务器证书位于顶部，中间证书位于其下方。服务器证书必须与 Unified Access Gateway 的公共 FQDN（负载均衡地址）匹配。

     ![](img_126.webp)

  3. 完成后点击 **Save**。

     ![](img_127.webp)

10. UAG 3.1 及更高版本具有 **Endpoint Compliance Check** 功能。该功能需要 OPSWAT 订阅。较新版本的 UAG 可以部署 OPSWAT 代理。它是通过/不通过式的。请参阅 VMware Docs 上的 [Configure OPSWAT as the Endpoint Compliance Check Provider for Horizon](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2406/page/ConfigureOPSWATastheEndpointComplianceCheckProviderforHorizon.html)。

    ![](img_128.webp)

    ![](img_129.webp)

  - UAG 3.9 及更高版本允许你上传 Opswat Endpoint Compliance 按需代理可执行文件。Horizon Client 从 UAG 下载这些可执行文件并运行它们。请参阅 VMware Docs 上的 [Upload OPSWAT MetaAccess on-demand agent Software on Unified Access Gateway](https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2312/page/UploadOPSWATMetaAccesson-demandagentSoftwareonUnifiedAccessGateway.html)。

    ![](img_130.webp)

  - 在 UAG 20.09 及更高版本中，可以配置 **Outbound Proxy Settings**，以允许 UAG 在检查设备合规性时联系 Opswat 服务器。

    ![](img_131.webp)

    ![](img_132.webp)

11. 向下滚动到 **Support Settings**，点击 **Export Unified Access Gateway Settings** 旁边的图标，将设置保存到 JSON 文件。如果你需要重建 Unified Access Gateway，只需导入该 JSON 文件即可。

    ![](img_133.webp)

  - 导出的 JSON 文件不包含 UAG 证书，因此你还需要 .pfx 文件。

    ![](img_134.webp)

12. 如果你将浏览器指向 Unified Access Gateway 外部 URL，应该会看到 Horizon Connection Server 门户页面。Horizon Client 也应能通过 Unified Access Gateway URL 工作。

    ![](img_135.webp)

<a id="sessions"></a>

## 监控会话

在 UAG 3.4 及更高版本中，在 UAG Admin 界面中，

- 在页面顶部、**Edge Service Settings** 旁边，你可以看到此设备上的活动会话数。

  ![](img_136.webp)

- 在页面底部、**Support Settings** 下，点击 **Edge Service Session****Statistics** 查看更多详细信息。

  ![](img_137.webp)

  ![](img_138.webp)

在旧版 UAG 中，要查看通过 UAG 的现有 Horizon 连接，请将浏览器指向 **https://uag-hostname-or-ip-addr:9443/rest/v1/monitor/stats**。

![](img_139.webp)

<a id="logs"></a>

## 日志与排障

你可以通过点击 **Log Archive** 旁边的图标，从 Admin 界面下载日志。

![](img_140.webp)

你还可以在 `/opt/vmware/gateway/logs` 查看日志。你可以在设备控制台中使用 `less` 查看这些日志。

或者，你可以将浏览器指向 [https://MyApplianceIP:9443/rest/v1/monitor/support-archive](https://MyApplianceIP:9443/rest/v1/monitor/support-archive)。这将下载一个包含所有日志文件的 .zip 文件。在 GUI 文本编辑器中阅读要方便得多。

对于初始配置问题，请查看 **admin.log**。

对于 Horizon View 代理问题，请查看 **esmanager.log**。

默认情况下，UAG 上未安装 **tcpdump**。要安装它，请登录控制台并运行 `/etc/vmware/gss-support/install.sh`

- 更多信息请参阅 Justin Johnson 的 [Troubleshooting Port Connectivity For Horizon’s Unified Access Gateway 3.2 Using Curl And Tcpdump](http://www.evengooder.com/2018/01/troubleshooting-port-connectivity-for.html)

<a id="loadbalancing"></a>

## 负载均衡

如果你使用 NetScaler，请参阅 [https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/) 对 Unified Access Gateway 进行负载均衡。

为了帮助实现负载均衡亲和性，UAG 3.8 及更高版本可以将负载均衡 DNS 名称重定向到节点特定的 DNS 名称。此配置位于 **Edge Service Settings** > **Horizon Settings** > **More**（页面底部）。

![](img_141.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
