---
title: "VMware Workspace ONE Access 23.09"
date: 2015-09-17T08:41:42
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Workspace ONE Access", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 1
aliases:
---
💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2022 年 12 月 14 日 – 针对 [VMware Workspace ONE Access 23.09](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_230900&productId=1412&rPId=111557) 更新本文
- 2022 年 12 月 14 日 – 针对 [VMware Workspace ONE Access 22.09.1](https://customerconnect.vmware.com/en/downloads/details?downloadGroup=WS1A_ONPREM_220910&productId=1361) 更新本文
- 2022 年 10 月 13 日 – 针对 [VMware Workspace ONE Access 22.09](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_220900&productId=1340&rPId=94109) 全面更新本文
- 2021 年 9 月 8 日 – 针对 [VMware Workspace ONE Access 21.08](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_210800&productId=1166&rPId=72076&download=true&fileId=9105132915e73dc7c0019f80b266d79d&uuId=d74aa804-dea0-43aa-ae53-9a64c5454288) 全面更新本文

<a id="planning"></a>

## 规划

VMware Workspace ONE Access（原名 Identity Manager）是 [VMware Workspace ONE](https://techzone.vmware.com/resource/vmware-workspace-one-frequently-asked-questions-faqs) 的一个组件。

- 对于 Horizon，VMware Workspace ONE Access 支持集成来自 Citrix 和 Web（例如 SaaS）的额外应用。
- 要获得完整功能，VMware Workspace ONE Access 应与 VMware Workspace ONE UEM（即 AirWatch；本文不详细介绍）配对使用。

VMware Docs 上的 [Workspace ONE Access 系统与网络配置要求](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-E81B6B1B-A3D1-40D0-806A-3D31502C53A5.html)。

![](img_001.webp)

摘自 **VMware Workspace ONE 和 VMware Horizon 参考架构**中的 [Workspace ONE Access 架构](https://techzone.vmware.com/resource/workspace-one-access-architecture)：

单数据中心：

![](img_002.webp)

多数据中心：

![](img_003.webp)

出站防火墙需求详见 [VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-073BBC3D-4E47-43CC-9822-1FF049ADC768.html)。

<a id="upgrade"></a>

## 升级设备

19.03 及更高版本不再包含嵌入的 Connector，因此你必须部署一台或两台 Windows 机器来运行外部 Connector。嵌入的 Connector 19.03 版本可以[迁移](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspaceoneaccess_connector_migration/GUID-C6027093-7C67-4AB2-8082-CD42C2CC17B7.html)到外部 Windows Connector 23.09。

请参阅 [VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_upgade.doc/GUID-9D3BCE4A-6711-4CCD-AF7E-7EA23DB66697.html) 上的受支持升级路径：

![](img_004.webp)

![](img_005.webp)

对于**集群**，请将所有节点（保留一个）从负载均衡器中移除，先升级仍连接在负载均衡器上的那个节点，然后再升级其余节点。

如果你使用的是较旧的 19.03 Identity Manager Connector，请参阅 VMware Docs 上的[迁移到 VMware Workspace ONE Access Connector 22.09](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspaceoneaccess_connector_migration/GUID-4144EAF6-A7AE-4CCB-82E0-1A11D723E898.html)。

升级设备的步骤：

1. 确保 SQL 版本为 2014 或更高。
2. 备份数据库。
3. 确保 VMware Access SQL 服务账号是 VMware Access 数据库的 **db_owner**。

   ![](img_006.webp)

4. 在 Access 管理控制台中，转到 **Dashboard** > **System Diagnostics Dashboard**，确认设备没有任何问题。

   ![](img_007.webp)

5. 以 **sshuser** 身份 SSH（例如 Putty）连接到设备，然后运行 **su** 提升为 root 用户。
6. 运行 **df -h**，确认 **/** 分区至少有 4 GB 可用空间。

   ![](img_008.webp)

7. 对于在线更新，确认虚拟设备能够解析并访问 **vapp-updates.vmware.com** 的 80 和 443 端口。
8. 如果你的设备版本是 21.08.0.1（不是 21.08.0.0），请下载 [update-fix.tgz](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_220900&productId=1361&rPId=95380)，并按照 [VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_upgade.doc/GUID-084552E0-2FDF-4366-836B-943CAAA44B51.html) 中的说明安装。

   ![](img_009.webp)

   ![](img_010.webp)

9. 运行 **/usr/local/horizon/update/updatemgr.hzn check**，确认有可用的更新。

   ![](img_011.webp)

10. 为设备创建快照。

    ![](img_012.webp)

11. 运行 **/usr/local/horizon/update/updatemgr.hzn updateinstaller**

    ![](img_013.webp)

12. 运行 **/usr/local/horizon/update/updatemgr.hzn update**。更新过程需要几分钟。
    ![](img_014.webp)

13. 在第一个节点上输入 **y** 执行重新索引（reindex）。在其他节点上输入 **n**。

    ![](img_015.webp)

14. 完成后重启虚拟机。

    ![](img_016.webp)

15. 升级日志位于 **/opt/vmware/var/log** 目录，或 **https://WS1AccessHostnameFQDN:8443/cfg/logs**。
16. 再次运行 **check** 命令，查看是否还有其他可用更新。

    ![](img_017.webp)

17. 在其余节点上重复升级操作。
18. 参阅 VMware Docs 上的 [Workspace ONE Access 升级后配置](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_upgade.doc/GUID-BA7A1C10-35AC-41E1-B942-6D8CDD0866D9.html)，以重新安装 provisioning 适配器、刷新 People Search 配置、更新 Log4j 配置文件，并修复第二个数据中心中的 Cluster ID。
19. 将 Connector 升级到与设备相同或更旧的版本。你可能需要一个新的 **es-config.json** 文件来添加对 Virtual Apps Collections 的支持。
  1. 升级前，在 **Integrations** > **Connectors** > **Manage** 暂停所有 Connector 服务。
  2. 如果从 Connector 20.10 及更早版本升级，[RSA](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspaceoneaccess_connector_upgrade/GUID-E9305362-6EBE-47B7-8374-9768856D055C.html#prerequisites-1) 需要进行更改。

## 全新部署准备

<a id="dns"></a>

### DNS 配置

如果你打算部署多个设备（3 台或更多）并对其进行负载均衡，请为每台设备指定唯一的 DNS 名称。负载均衡 DNS 名称与设备 DNS 名称不同。例如：

- 设备 1 = **access01.corp.local**
- 设备 2 = **access02.corp.local**
- 设备 3 = **access03.corp.local**
- 负载均衡名称 = **access.corp.com**。此名称在内部和外部都会使用。

VMware Workspace ONE Access 的 DNS 名称与 Horizon 的 DNS 名称是分开的。

你需要与这些名称匹配的 SSL 证书。

每个 DNS 名称都必须有对应的反向 DNS 指针记录。

1. 为虚拟设备创建 DNS 记录。

   ![](img_018.webp)

2. 同时创建反向指针记录。反向指针记录是必需的。

   ![](img_019.webp)

<a id="ldapaccounts"></a>

### LDAP 账号

1. 所有与 VMware Workspace ONE Access 同步的账号都必须配置 First Name、Last Name 和 E-mail Address，包括 Bind 账号。

   ![](img_020.webp)

2. 为你的 VMware Workspace ONE Access 用户创建一个新的 Active Directory 组。将此组分配给资源池，而不是分配 Domain Users。

   ![](img_021.webp)

<a id="sqldb"></a>

### SQL 数据库

如果你想部署多个 Identity Manager 设备并对其进行负载均衡，请使用外部数据库（例如 Microsoft SQL）进行配置。

有关执行所有必需 SQL 配置的脚本，请参阅 VMware Docs 上的[配置 Microsoft SQL 数据库](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-8184612F-1C2D-4945-97DD-46CB963FC7B3.html)。

1. 在 SQL Management Studio 中，新建一个 **New Query**。

   ![](img_022.webp)

2. 从 VMware Docs 复制 SQL 命令并粘贴到 New Query 窗口中。
  1. 对于 Windows 身份验证，复制[使用 Windows 身份验证模式配置 Microsoft SQL 数据库](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-8184612F-1C2D-4945-97DD-46CB963FC7B3.html)中的命令。
  2. 对于 SQL 身份验证，复制[使用本地 SQL Server 身份验证模式配置 Microsoft SQL 数据库](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-FCDC0FBF-5BD5-442E-B6C1-92540389C106.html)中的命令。
  3. 修改方括号中的值并去掉方括号。不要忘记脚本顶部的排序规则（collation）。
3. 然后单击 **Execute**。

   ![](img_023.webp)

4. 按照 [VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-F6D62FB4-1E7D-4147-A3A4-FDF1BB137CA6.html) 中的说明，将 SQL 自动增长（Autogrowth）配置为 128 MB。

   ![](img_024.webp)

<a id="ovfdeploy"></a>

### OVF 部署

1. 下载 [VMware Workspace ONE Access 23.09](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_230900&productId=1412&rPId=111557) 虚拟设备 OVA 文件。

   ![](img_025.webp)

2. 在 vSphere Web Client 中，右键单击某个集群，然后单击 **Deploy OVF Template**。

   ![](img_026.webp)

3. 在 *Select source* 页面中，浏览选择 **identity-manager-23.09.0.0_OVF10.ova** 文件，然后单击 **Next**。

   ![](img_027.webp)

4. 在 *Select name and location* 页面中，输入虚拟机的名称，然后单击 **Next**。
5. 在 *Select a resource* 页面中，选择一个集群，然后单击 **Next**。
6. 在 *Review details* 页面中，单击 **Next**。

   ![](img_028.webp)

7. 在 *Accept License Agreements* 页面中，单击 **Accept**，然后单击 **Next**。

   ![](img_029.webp)

8. 在 **Configuration** 页面中，选择一种规格并单击 **Next**。对于 25,000 个用户，4 vCPU 和 8 GB RAM 已足够。

   ![](img_030.webp)

9. 在 *Select storage* 页面中，选择 **Thin Provision**，选择一个数据存储，然后单击 **Next**。
10. 在 *Select networks* 页面中，选择设备使用的网络。你可以将其部署在内部网络或 DMZ 中。如果部署在 DMZ 中，之后可以在内部网络中以仅出站模式安装 Workspace ONE Access Connector。单击 **Next**。

    ![](img_031.webp)

11. 在 *Customize template* 页面中：
  1. 选择时区。

     ![](img_032.webp)

  2. 展开 **Networking Properties**（如果尚未展开）。
  3. **Host Name** – 为第一台设备输入主机名。
    - 如果你打算部署多个设备并对其进行负载均衡，则每台设备都需要一个与负载均衡名称不匹配的唯一名称。如果你只想部署一台设备，那么设备主机名应与用户访问 Identity Manager 时使用的名称一致。
  4. **DNS and Gateway** – 在 **Networking Properties** 部分中，输入标准的 DNS 和网关信息。

     ![](img_033.webp)

  5. 根据 VMware Docs 上的[安装 Workspace ONE Access OVA 文件](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-47DCE6F4-4620-4D0E-A153-186A3A157F47.html)，**Domain Name** 和 **Domain Search Path** 字段不会被使用。

     ![](img_034.webp)

  6. **IP Address** – 输入该主机名在 DNS 中配置的 IP 地址。该 IP 地址的 DNS 反向查询必须解析到设备主机名。

     ![](img_035.webp)

12. 单击 **Next**。
13. 在 *Ready to complete* 页面中，单击 **Finish**。

    ![](img_036.webp)

<a id="setupwizard"></a>

### 安装向导

1. 打开设备电源。

   ![](img_037.webp)

2. 等待设备通电并完全启动。

   ![](img_038.webp)

3. 访问 **https://myAccessFQDN** 打开 Access 安装向导。
   你必须通过 DNS 名称进行连接。通过 IP 地址连接会在数据库设置过程中导致问题。
4. 在 *Set Passwords* 页面中，输入三个账号的密码并单击 **Continue**。请注意，其中两个密码的长度必须为 14 个字符或以上。

   ![](img_039.webp)

5. 在 *Select Database* 页面中，将其更改为 **External Database**。

   ![](img_040.webp)

   注意：只有当你的地址栏中使用的是 DNS 名称而不是 IP 地址时，此页面才能正常工作。
6. 对于 **Windows 身份验证**，输入类似以下内容的 JDBC URL（[VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-6EF14E22-3B13-4163-9B3E-25E19A2E192B.html#procedure-2)），输入 Horizon Windows 服务账号的凭据，然后单击 **Continue**。连接字符串在 22.09 版本中发生了变化：jdbc:sqlserver://sql03.corp.local:1533;DatabaseName=VMwareAccess;integratedSecurity=true;authenticationScheme=NTLM;domain=corp
7. 对于 **SQL 身份验证**，输入类似以下内容的 JDBC URL，输入 Horizon SQL 账号的凭据，然后单击 **Continue**。Access 21.08 及更高版本提供了加密数据库连接的选项：jdbc:sqlserver://mysqlserver.corp.local;DatabaseName=saas;multiSubnetFailover=true

   ![](img_041.webp)

8. 数据库将开始配置。

   ![](img_042.webp)

9. 在 *Setup Review* 页面中，单击链接登录 Admin Console。

   ![](img_043.webp)

<a id="ssh"></a>

## SSH – 启用 Root 访问

此步骤是可选的。启用 root 访问后，你在使用 WinSCP 连接设备时可以使用 root 凭据。

1. 使用 Putty 连接 VMware Workspace ONE Access 设备。
2. 以 **sshuser** 登录。

   ![](img_044.webp)

3. 运行 **su –** 并输入 **root** 密码。

   ![](img_045.webp)

4. 运行 **`vi /etc/ssh/sshd_config`**。

   ![](img_046.webp)

5. 向下滚动到包含 **PermitRootLogin** 的那一行。
6. 按键盘上的 <**i**> 进入插入模式。
7. 移到该行末尾，将 **no** 改为 **yes**。

   ![](img_047.webp)

8. 按 <**ESC**> 退出插入模式。
9. 输入 **`:x`** 保存文件并退出。

   ![](img_048.webp)

10. 运行 `systemctl restart sshd`。

    ![](img_049.webp)

<a id="identitymanagercertificate"></a>

## VMware Access 证书

Windows Connector 要求信任 VMware Access 证书。请使用受信任的证书颁发机构生成新的设备证书，并将该证书安装到设备上。

1. 以 System Domain 中的 **admin** 用户登录 Identity Manager 网页。

   ![](img_050.webp)

2. 单击 **Monitor**，然后单击 **Resiliency**。

   ![](img_051.webp)

3. 单击设备名称旁的 **VA Configuration** 按钮。

   ![](img_052.webp)

4. 在左侧，单击名为 **Install SSL Certificates** 的页面。
5. 在右侧，单击 **Import Certificate File** 旁的 **Choose File**。

   ![](img_053.webp)

6. 支持 .pfx 文件。
7. 在 **Password** 字段中，输入 .pfx 密码。
8. 单击 **Save**。

   ![](img_054.webp)

9. 证书安装和设备重启需要几分钟时间。

   ![](img_055.webp)

<a id="lb"></a>

## 负载均衡

VMware Access 可以按以下方式克隆、集群、负载均衡和全局负载均衡。来源 = **Workspace ONE Access 架构**中的 [多站点设计](https://techzone.vmware.com/resource/workspace-one-access-architecture)。

![](img_056.webp)

要克隆多个 VMware Access 设备并对其进行负载均衡，请参阅以下内容之一：

- 有关 VMware Access 的 Citrix ADC 负载均衡，请参阅 [https://www.carlstalhood.com/VMware-Identity-Manager-Load-Balancing](https://www.carlstalhood.com/VMware-Identity-Manager-Load-Balancing/)
- 有关 Identity Manager 的 F5 负载均衡，请参阅 VMware Communities 上的 [EUC CST Tech Notes – IDM Steps by steps 3 node cluster – v4.pdf](https://communities.vmware.com/docs/DOC-33552?et=watches.email.document)

<a id="windowsconnector"></a>

## Windows Connector

所有 VMware Access Connector 都是 Windows Server。

VMware Access 支持版本与 VMware Access 设备相同或更旧的 Connector。

一台配置为 4 vCPU 和 8 GB RAM 的 Connector 支持 100,000 个用户。

1. 对 VMware Access 设备进行负载均衡，使 Connector 能够连接到负载均衡 FQDN 而不是单台 VMware Access 设备。
2. 在内部网络中部署一台或多台将托管 Windows Connector 的 Windows 机器。这些 Windows 机器必须加入域。
  - Connector 21.08 及更高版本[支持](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/21.08/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html) Windows Server 2019。
  - [Connector 22.09.1](https://customerconnect.vmware.com/en/downloads/details?downloadGroup=WS1A_ONPREM_220910&productId=1361) 支持 Windows Server 2022，但 Connector 22.09 不支持。
  - 有关规格信息，请参阅 VMware Docs 上的[系统要求](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html)。
  - Connector 防火墙要求见 [VMware Docs](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html#network-requirements-4)。
  - 对于多数据中心，请为每个数据中心分别部署 Connector。Connector 连接到本地数据中心中的 VMware Access 设备。有关详细信息，请参阅 VMware Docs 上的[在辅助数据中心部署 VMware Workspace ONE Access 以实现故障转移和冗余](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-4725FC8A-A501-4AF2-9977-192BB41E3F55.html)。
3. VMware Access 证书必须受到 Connector 服务器的信任。
4. 以 System Domain 中的 **admin** 用户通过负载均衡 FQDN 登录 VMware Access 管理控制台。

   ![](img_050.webp)

5. 在 22.09 及更高版本中，转到 **Integrations** > **Connectors**，然后单击 **New**。

   ![](img_057.webp)

6. 在较旧的 Access 中：
  1. 在顶部选项卡中，切换到 **Identity & Access Management**。
  2. 在子菜单栏的最右侧，单击 **Setup**。
  3. 在子菜单栏的左侧，单击 **Connectors**。
  4. 单击蓝色的 **NEW** 按钮。

     ![](img_058.webp)

7. 在 **Select the Connector** 页面中，选择 **Latest Workspace ONE Access Connector**，然后单击 **OK**。

   ![](img_059.webp)

   ![](img_060.webp)

8. 单击 **Confirm**。

   ![](img_061.webp)

9. 在 **Download Installer** 页面中，如果尚未下载 Connector 安装程序，请单击按钮 **Go to myvmware.com** 进行下载。然后单击 **Next**。

   ![](img_062.webp)

10. 在 **Download Configuration File** 页面中，输入一个 14 个字符的密码，单击 **Download Configuration File**，并将其保存到某处。然后单击 **Next**。

    ![](img_063.webp)

11. 在 **Summary** 页面中，单击 **Close**。

    ![](img_064.webp)

12. 有关规格指南，请参阅 VMware Docs 上的 [Workspace ONE Access Connector 系统要求](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html)。例如，在单台服务器上安装所有组件需要 12 GB RAM。
13. 在 Windows 机器上运行 **Workspace-ONE-Access-Connector-Installer-22.09.1.0.exe**。

    ![](img_065.webp)

14. 单击 Install 安装 .NET Framework 4.8。

    ![](img_066.webp)

15. 单击 **Yes** 进行重启。

    ![](img_067.webp)

16. Connector 安装程序应会自动再次启动。如果没有，你可以手动启动它。
17. 在 **Welcome to the Installation Wizard for Workspace ONE Access Connector** 页面中，单击 **Next**。

    ![](img_068.webp)

18. 在 **License Agreement** 页面中，单击 **I accept the terms**，然后单击 **Next**。

    ![](img_069.webp)

19. 在 **Service Selection** 页面中，单击 **Next**。

    ![](img_070.webp)

20. 在 **Specify configuration file** 页面中，浏览选择之前下载的 **es-config.json** 文件，然后单击 **Next**。

    ![](img_071.webp)

21. 在 **Select Default or Custom Installation** 页面中，选择 **Custom**，然后单击 **Next**。

    ![](img_072.webp)

22. 在 **Specify Proxy Server Information** 页面中，单击 **Next**。

    ![](img_073.webp)

23. 在 **Specify Syslog Server Information** 页面中，单击 **Next**。

    ![](img_074.webp)

24. 在 **Citrix Configuration** 页面中，单击 **Next**。

    ![](img_075.webp)

25. 在 **Install Trusted Root Certificates** 页面中，单击 **Browse**，上传签署 VMware Access 证书的 CA 证书和中间证书。Java 使用的根证书与 Windows 不同，因此你需要在此处上传，以便 Java 可以使用它们。单击 **Next**。

    ![](img_076.webp)

26. 在 **Specify Ports** 页面中，单击 **Next**。

    ![](img_077.webp)

27. 如果你要安装 Kerberos Auth Service，请选择一个客户端会信任的 .pfx 证书，然后单击 **Next**。

    ![](img_078.webp)

28. 在 **Specify Service Account** 页面中，输入服务账号凭据，然后单击 **Next**。

    ![](img_079.webp)

  - 服务账号必须添加到本地 **Administrators** 组中。

    ![](img_080.webp)

29. 在 **Ready to Install the Program** 页面中，单击 **Install**。

    ![](img_081.webp)

30. 在 **Installation Wizard Completed** 页面中，单击 **Finish**。

    ![](img_082.webp)

31. 在 VMware Access 中，转到 **Integrations** > **Connectors** 查看新的 Connector。如果你没有看到它，请检查 Connector 服务器上的 **C:\Program Files\Workspace ONE Access\Virtual App Service\logs\eis-service.log**。

    ![](img_083.webp)

32. 重复这些步骤以添加另一个 Connector。你可以使用同一个 **es-config.json** 文件。

    ![](img_084.webp)

## 配置

<a id="ad"></a>

### Active Directory

1. 以 System Domain 中的 **admin** 用户登录 VMware Access 网页。

   ![](img_050.webp)

2. 在 22.09 及更高版本中，转到 **Settings** > **User Attributes**。

   ![](img_085.webp)

  1. 在较旧的 VMware Access 中，切换到 **Identity & Access Management** 选项卡。

     ![](img_086.webp)

  2. 在右上方，切换到 **Setup** 视图。

     ![](img_087.webp)

  3. 在左侧，切换到 **User Attributes** 子选项卡。

     ![](img_088.webp)

3. 在 **Default Attributes** 部分中，勾选 **distinguishedName** 和 **userPrincipalName** 旁边的复选框。这些是 Horizon 所需要的。

   ![](img_089.webp)

   ![](img_090.webp)

4. 在 **Custom Attributes** 部分中，单击 **Add Row** 并输入 **objectGUID**。
5. 再添加一行并输入 **mS-DS-ConsistencyGuid**。这些是 Office 365 集成所需要的。

   ![](img_091.webp)

  - 在较旧的 VMware Access 中，在 **Add other attributes to use** 部分中，单击加号图标并输入 **objectGUID**。

    ![](img_092.webp)

  - 单击绿色加号并添加 **mS-DS-ConsistencyGuid**。这些是 Office 365 集成所需要的。

    ![](img_093.webp)

6. 在页面顶部，单击 **Save**。

   ![](img_094.webp)

7. 在 22.09 及更高版本中，转到 **Integrations** > **Directories**，并在页面右上方单击 **Add Directory > Active Directory**。

   ![](img_095.webp)

   ![](img_096.webp)

  1. 在较旧的 VMware Access 中，在右上方切换到 **Manage** 视图。

     ![](img_097.webp)

  2. 在 **Directories** 选项卡中，单击 **Add Directory** > **Active Directory**。

     ![](img_098.webp)

8. 输入 **Directory Name**。
9. 将其更改为 **Active Directory over integrated Windows Authentication**。

   ![](img_099.webp)

10. 选择一个或多个 Connector 作为 **Directory Sync Hosts** 和 **User Auth Hosts**。
11. 选择用户作为其 **User Name** 输入的属性。

    ![](img_100.webp)

12. 向下滚动。
13. 输入 LDAP Bind 凭据。单击 **Save & Next**。

    ![](img_101.webp)

14. 选择要同步的域，然后单击 **Next**。

    ![](img_102.webp)

15. 在 *Map User Attributes* 页面中，向下滚动，为任何缺失的属性输入 Active Directory 属性名称，然后单击 **Next**。

    ![](img_103.webp)

16. 在 *Select the Groups* 页面中，单击加号图标添加一个 DN。

    ![](img_104.webp)

17. 以 LDAP 格式输入 Base DN，然后单击 **Select Groups**。

    ![](img_105.webp)

18. 搜索你的 Access Users 组，选择它，然后单击 **Save**。

    ![](img_106.webp)

19. 单击 **Next**。

    ![](img_107.webp)

20. 在 *Select the Users* 页面中，单击 **Next**。

    ![](img_108.webp)

21. 在 **Sync Frequency** 字段中做出选择，然后单击 **Sync Directory**。

    ![](img_109.webp)

22. 你可以单击链接查看同步日志。

    ![](img_110.webp)

23. 或者从主目录列表中，单击目录名称，然后单击名为 **Sync log** 的选项卡查看日志。

    ![](img_111.webp)

    ![](img_112.webp)

24. 可以通过单击右侧的按钮更改 **Sync Settings**。

    ![](img_113.webp)

<a id="syncconnectorredundancy"></a>

### 同步 Connector 冗余

如果你部署另一台 Windows Connector，可以将其作为另一个 Sync Service 添加到目录中。

1. 在 VMware Access 22.09 及更高版本中，在 **Integrations** > **Directories** 中单击该目录。

   ![](img_114.webp)

  1. 或者在较旧的 VMware Access 中，在 VMware Access 控制台的 **Identity & Access Management** 页面左侧，单击 **Directories** 链接。

     ![](img_115.webp)

  2. 单击你的 Active Directory 域对应的链接。

     ![](img_116.webp)

2. 在右侧，单击 **Sync Settings** 按钮。

   ![](img_117.webp)

3. 切换到 **Sync Service** 选项卡。
4. 选择新的 Connector，然后单击加号图标将其移到下方。

   ![](img_118.webp)

5. 你可以按故障转移顺序排列这些 Connector。单击 **Save**。

   ![](img_119.webp)

<a id="syncgroupmembership"></a>

### 同步组成员关系

默认情况下，VMware Access 不会同步组成员。你可以强制同步。

1. 在 VMware Access 22.09 及更高版本中，转到 **Accounts** > **User Groups**。

   ![](img_120.webp)

  1. 在较旧的 VMware Access 中，转到 **Users & Groups > Groups**。

     ![](img_121.webp)

2. 注意这些组显示为 **Not Synced**。单击某个组的链接。

   ![](img_122.webp)

3. 切换到 **Users** 选项卡。然后单击 **Sync Users** 按钮。

   ![](img_123.webp)

<a id="logonexperience"></a>

### 登录体验

1. 在 VMware Access 22.09 及更高版本中，转到 **Settings** > **Login Preferences**，然后单击 **Edit**。

   ![](img_124.webp)

  1. 或者在较旧的 VMware Access 中，转到 **Identity & Access Management > Setup > Preferences**。

     ![](img_125.webp)

2. 在底部，你可以选择隐藏 Domain Drop-Down 菜单。然后选择 Identity Manager 用来查找用户域的唯一标识符（如果有多个域，通常为 UPN）。如果无法识别出唯一域，VMware Access 可以显示 Domain Drop-Down。

   ![](img_126.webp)

3. 系统将提示用户输入该唯一标识符。

   ![](img_127.webp)

   ![](img_128.webp)

<a id="admins"></a>

### 管理员

1. 同步你要为其分配角色的用户。或者同步该用户所属的组。如果同步组，还要同步该组的成员。

   ![](img_129.webp)

2. 你可以在 **Accounts** > **Users** 页面中，通过单击用户然后单击 **Edit Roles** 来分配角色。

   ![](img_130.webp)

   ![](img_131.webp)

3. 要添加角色，在 VMware Access 22.09 及更高版本中，转到 **Accounts** > **Roles**。

   ![](img_132.webp)

  1. 在较旧的 VMware Access 中，转到 **Roles** 选项卡。

     ![](img_133.webp)

4. 你可以添加角色。请参阅 VMware 博客文章 [Introducing Role-Based Access Control (RBAC) in VMware Identity Manager 3.2](https://blogs.vmware.com/euc/2018/01/identity-management-rbac-vmware-identity-manager-3-2.html)。
5. 然后你可以通过选择角色然后单击 **Assign**，将已同步的用户分配到某个角色（例如 **Super Admin**）。

   ![](img_134.webp)

6. 搜索已同步的用户，然后单击 **Save**。

   ![](img_135.webp)

<a id="license"></a>

### 许可证

1. 在 VMware Access 22.09 及更高版本中，转到 **Settings** > **Appliance**，然后切换到名为 **License** 的选项卡。

   ![](img_136.webp)

  1. 或者在较旧的 VMware Access 中，切换到名为 **Appliance Settings** 的选项卡。
  2. 切换到名为 **License** 的子选项卡。

     ![](img_137.webp)

2. 输入许可证密钥并单击 **Save**。Workspace ONE Access 许可证与你的 Horizon 许可证是分开的。

   ![](img_138.webp)

<a id="smtp"></a>

### SMTP

1. 在 VMware Access 22.09 及更高版本中，转到 **Settings** > **Appliance**，然后单击名为 **SMTP** 的选项卡。

   ![](img_139.webp)

  1. 在较旧的 VMware Access 中，在顶部单击 **Appliance Settings** 选项卡，
  2. 单击名为 **SMTP** 的子选项卡。
2. 输入你的邮件服务器信息，单击 **Test Connection**，然后单击 **Save**。

   ![](img_140.webp)

<a id="kerb"></a>

### Kerberos 身份验证

Kerberos 允许用户单点登录（SSO）到 VMware Access 网页。关于 Kerberos 身份验证的一些说明：

- 仅适用于 Windows 客户端。
- 客户端连接到 Connector，因此防火墙必须允许 TCP 443 入站连接到 Connector。
  - 对于高可用性，请对 Connector 进行负载均衡。
- Connector（或负载均衡器）必须具有有效且受信任的证书。
- Connector 的 FQDN（或负载均衡器 FQDN）必须位于 Internet Explorer 的 **Local Intranet** 区域中。

#### Connector 证书

要将证书上传到 Connector：

1. 在 Windows Connector 机器上，运行 Connector 安装程序。

   ![](img_141.webp)

2. 在 **Program Maintenance** 页面中，保持设置为 **Add/Remove Services**，然后单击 **Next**。

   ![](img_142.webp)

3. 一直单击 **Next**，直到到达 **Install SSL Certificate for Kerberos Auth Service** 页面。浏览选择 .pfx，输入密码，然后完成向导。

   ![](img_143.webp)

#### TCP 443 入站

必须向 Connector 开放 TCP 443 入站。你可能需要在 Windows 防火墙规则中添加 TCP 443。

![](img_144.webp)

#### 启用 Kerberos 身份验证

1. 在 VMware Access 22.09 及更高版本中，转到 **Integrations** > **Connector Authentication Methods**。单击 **New**，然后单击 **Kerberos**。

   ![](img_145.webp)

  1. 或者在较旧的 VMware Access 中，在顶部转到 **Identity & Access Management** 选项卡。
  2. 单击名为 **Enterprise Authentication Methods** 的子选项卡。

     ![](img_146.webp)

  3. 单击 **New** 按钮，然后单击 **Kerberos**。

     ![](img_147.webp)

2. 在 **Directory and Hosts** 页面中，选择 Connector。然后单击 **Next**。

   ![](img_148.webp)

3. 在 **Configuration** 页面中，如果你打算对 Connector 进行负载均衡，则将 **Enable Redirect** 更改为 **Yes**。然后完成向导。

   ![](img_149.webp)

4. 在 VMware Access 22.09 及更高版本中，转到 **Integrations** > **Identity Providers**。

   ![](img_150.webp)

  1. 或者在较旧的 VMware Access 中，转到 **Identity & Access Management** > **Identity Providers**。

     ![](img_151.webp)

5. 在右上方，单击 **Add Identity Provider**，然后单击 **Create Workspace IDP**。

   ![](img_152.webp)

6. 为 IDP 指定名称。
7. 在 **Users** 字段中，选择目录。
8. 在 **Authentication Method** 字段中，选择 **Kerberos**。
9. 在 Network 字段中，勾选 **ALL RANGES** 旁边的复选框。
10. 在 **IdP Hostname** 字段中，输入负载均衡到 Connector 的 FQDN。单击 **Add**。

    ![](img_153.webp)

    ![](img_154.webp)

#### 配置使用 Kerberos 的策略

1. 在 VMware Access 22.09 及更高版本中，转到 **Resources** > **Policies**，然后单击 **Network Ranges** 按钮。

   ![](img_155.webp)

   ![](img_156.webp)

  1. 或者在较旧的 VMware Access 中，转到 **Identity & Access Management** > **Manage** > **Policies**，然后单击 **Network Ranges**。

     ![](img_157.webp)

2. 如果尚未添加，请为内部网络添加一个 Network Range。

   ![](img_158.webp)

3. 在 **Resources** > **Policies** 中，单击 **Edit Default Policy**。

   ![](img_159.webp)

  1. 或者在较旧的 VMware Access 中，转到 **Identity & Access Management** > **Manage** > **Policies**。
  2. 单击 **Edit Default Policy**。

     ![](img_160.webp)

4. 单击 **Next** 转到 **Configuration** 页面。

   ![](img_161.webp)

5. 单击 **Add Policy Rule**。或者单击加号图标添加策略规则。

   ![](img_162.webp)

6. 为内部网络选择一个 **Network Range**。
7. 对于 **and the user accessing content from**，将其设置为 **Web Browser**。
8. （可选）配置 **and user belongs to group(s)**。启用后，VMware Access 只要求用户输入用户名，然后查找组成员关系以确定应使用哪些身份验证方法。请参阅 VMware Docs 上的 [Access Policy 设置](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_authentication_cloud/GUID-C2B03912-C7D8-4524-AE6E-8E8B901B9FD6.html)。
9. 选择 **Kerberos** 作为第一种身份验证方法。
10. 选择 **Password (cloud deployment)** 作为第二种身份验证方法。单击 **Save** 或 **OK**。

    ![](img_163.webp)

11. 拖动新策略规则将其移到顶部。然后单击 **Next** 和 **Save**。

    ![](img_164.webp)

12. 如果你的配置出问题导致无法再登录，请参阅 VMware Docs 上的[在 Workspace ONE Access 中启用 Break-Glass URL Endpoint /SAAS/Login/0](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_service_administration_cloud/GUID-37C79290-B83E-4B88-A91B-5B94514738DD.html)。

<a id="customize"></a>

### 自定义外观

1. 你可以在 **Settings** > **Branding** 中更改浏览器的标题和 favicon。

   ![](img_165.webp)

  1. 或者在较旧的 VMware Access 中，转到 **Identity & Access Management** > **Setup** > **Custom Branding**，位于 **Names & Logos** 选项卡。

     ![](img_166.webp)

     ![](img_167.webp)

2. **Sign-In Screen** 部分允许你上传 logo、上传图片以及更改颜色。

   ![](img_168.webp)

3. 如果你转到 **Settings > Password Recovery**，可以配置指向密码恢复工具的链接，或更改 Forgot Password 消息。

   ![](img_169.webp)

  1. 在较旧的 VMware Access 中，可在 **Identity & Access Management** > **Manage** > **Password Recovery Assistant** 中找到。

     ![](img_170.webp)

4. 如果向下滚动，你可以选择 **Show detailed message to End User when authentication fails**。

   ![](img_171.webp)

5. 要设置用户门户的品牌，转到 **Integrations** > **Hub Configuration**，然后单击 **Launch**。

   ![](img_172.webp)

6. 然后在 Hub Services 中转到 **Branding** 页面。

   ![](img_173.webp)

  1. 或者在较旧的 VMware Access 中，单击 **Catalog**，然后单击 **Settings**。

     ![](img_174.webp)

  2. 在左侧，单击 **User Portal Branding**。

     ![](img_175.webp)

7. 更改 Logo、颜色等。

   ![](img_176.webp)

8. 在右上方，单击 **Log out of Hub Services** 返回 VMware Access 管理控制台。

   ![](img_177.webp)

## 资源

<a id="enablesaml"></a>

### Horizon Console – 启用 SAML 身份验证

1. 登录 Horizon Console。
2. 在左侧 **Settings** 下，单击 **Servers**。
3. 在右侧，切换到 **Connection Servers** 选项卡。
4. 选择一个 Connection Server，然后单击 **Edit**。

   ![](img_178.webp)

5. 在 **Authentication** 选项卡中，将 **Delegation of authentication to VMware Horizon** 更改为 **Allowed**。

   ![](img_179.webp)

6. 单击 **Manage SAML Authenticators**。

   ![](img_180.webp)

7. 单击 **Add**。

   ![](img_181.webp)

8. 在 **Label** 字段中，输入一个描述性标签。
9. 在 **Metadata URL** 字段中，输入 VMware Access FQDN。
10. 在 **Administration URL** 字段中，输入 VMware Access FQDN，然后单击 **OK**。

    ![](img_182.webp)

11. 如果看到证书错误，单击 **View Certificate**，然后单击 **Accept**。
12. 单击 **OK** 关闭 *Manage SAML Authenticators* 窗口。

    ![](img_183.webp)

13. 还有 **Workspace ONE mode**，它会强制所有 Horizon Client 通过 VMware Access 而不是直接连接到 Connection Server。在启用 Workspace ONE mode 之前，必须将认证委派设置为 **Required**。

    ![](img_184.webp)

<a id="enableview"></a>

### VMware Access – 用于 Horizon 的 Virtual Apps Collection

1. 在 VMware Access Admin Portal 中，转到 **Resources** > **Virtual Apps Collections**。

   ![](img_185.webp)

  1. 或者在较旧的 VMware Access 中，在 VMware Access Admin Portal 中单击 **Catalog** 选项卡，然后单击 **Virtual Apps Collection**。

     ![](img_186.webp)

2. 如果看到 *Introducing Virtual Apps Collection* 页面，单击 **Get Started**。

   ![](img_187.webp)

3. 单击 **Horizon** 框中的 **SELECT** 链接。注意：Horizon Cloud 仅用于 Single Pod broker。对于 Universal Broker，请在 Horizon Cloud 内部进行配置。

   ![](img_188.webp)

4. 为 Horizon Connection 指定名称。
5. 按优先级顺序排列 Sync Connector 设备。单击 **Next**。

   ![](img_189.webp)

6. 单击 **Add a Pod**。

   ![](img_190.webp)

7. 输入 Pod 中某台 Connection Server 的 FQDN。
8. 以 UPN 格式输入 Horizon View 管理员凭据。该账号至少需要 Horizon 的 Read Only Administrator 权限。
9. 如果你为 VMware Access 启用了无密码身份验证（例如 SAML），则可以选择 **True SSO**。
10. 单击 **Add**。

    ![](img_191.webp)

11. 你还可以选择添加更多 Pod，然后启用 **Cloud Pod Architecture** 选项。完成后单击 **Next**。

    ![](img_192.webp)

12. 根据需要更改 **Sync Frequency** 和 **Safeguards**。
13. 完成后单击 **Next**。

    ![](img_193.webp)

14. 单击 **Save & Configure**。此时将测试连接。

    ![](img_194.webp)

15. 访问 Horizon 的 URL 在每个 Network Range 中定义。请为每个 Horizon URL 创建 Network Range。或者单击 **All Ranges**。

    ![](img_195.webp)

16. 在靠近底部的位置，在 **Client Access FQDN** 字段中，输入此 Network Range 中的用户用于登录 Horizon 的 FQDN。然后单击 **Save**。注意：Horizon FQDN 与 VMware Access FQDN 不同。

    ![](img_196.webp)

17. 添加 Horizon Virtual Apps Collection 后，切换到 Overview 选项卡，选择该集合，然后单击 **Sync without safeguards**。

    ![](img_197.webp)

  - 注意：每当你在 Horizon Administrator 中对资源池进行更改时，你必须等待下一次自动同步时间，或者可以返回此屏幕并单击 **Sync**。
18. 你可以单击警报图标查看问题。

    ![](img_198.webp)

19. 如果你转到 **Resources** > **Virtual Apps**，你将看到已同步的应用程序和桌面池。

    ![](img_199.webp)

<a id="horizonpoolscatalog"></a>

#### Horizon 资源池目录

1. 在 VMware Access Admin 控制台中，在 **Resources > Virtual Apps** 下，你可以看到 Horizon View 图标。只有根 Access Group 中的资源池会被同步。
2. 单击一个图标，然后单击 **View Assignments**。

   ![](img_200.webp)

3. 确保列出了授权（entitlements）。授权是在 Horizon Console 中分配的，而不是在 VMware Access 中分配的。VMware Access 只是从 Horizon 同步授权。
4. 只有已同步到 VMware Access 的 AD 组才会显示。Domain Users 不会被 VMware Access 同步，因此不会在此处显示。
5. 如果你在 Horizon Console 中做了更改，请手动同步 Virtual Apps Collection，以便更改反映在 VMware Access 中。

   ![](img_201.webp)

6. 回到 Virtual Apps 列表，如果你勾选某个图标旁边的复选框，可以通过单击 **Categories** 菜单将该图标放入某个类别。
  - 你可以选择一个或多个现有类别。

    ![](img_202.webp)

  - 或者在列表顶部输入新的类别名称。
    ![](img_203.webp)3然后该类别会显示在目录项旁边。

    ![](img_204.webp)

7. 还有一个 **Recommended** 类别。

   ![](img_205.webp)

  - Recommended 图标可以在用户门户的 **Apps** > **Recommended** 中找到。用户可以单击 **Categories** 下拉菜单查看其他类别。用户需要注销并重新登录才能看到类别更改。

    ![](img_206.webp)

8. 在 VMware Access 22.09 及更高版本中，用户门户设置是在 Hub Services 中配置的。从 **Integrations** > **Hub Configuration** 启动它。

   ![](img_207.webp)

9. **App Catalog** 页面包含一些针对 **Catalog** Layout 的设置。

   ![](img_208.webp)

10. 或者在较旧的 VMware Access 中：
  1. 转到 **Catalog** > **Settings**。

     ![](img_209.webp)

  2. 在左侧，单击 **User Portal Configuration**。
  3. 在此屏幕中，你可以控制选项卡可见性，并将推荐应用放入 Bookmarks 选项卡。完成后单击 **Save**。

     ![](img_210.webp)

<a id="userportal"></a>

### 用户门户

用户门户（即 Intelligent Hub）是非管理员在登录后看到的界面。管理员可以通过单击右上方的用户名并单击 **User Portal** 切换到用户门户。

![](img_211.webp)

用户门户中的管理员可以通过单击右上方的用户名切换回 **Workspace ONE Access Console**。

![](img_212.webp)

用户门户的一些功能：

1. 当用户登录 VMware Access 网页时，将显示资源池图标。
2. 当用户单击图标时，你可以使用 Horizon Client 或浏览器打开资源池。

   ![](img_213.webp)

3. 设置默认启动方式：
  1. 在右上方，单击你的名字，然后单击 **Account**。

     ![](img_214.webp)

  2. 在 **Horizon Remote Apps** 部分中，单击 **Horizon Client** 或 **Browser**。
  3. Horizon Client 选项包含一个下载并 **Install** Horizon Client 的链接。

     ![](img_215.webp)

4. 回到 Apps 列表，要将图标标记为 **Favorite**，单击图标旁边的三个点，然后单击 **Add to Favorites**。

   ![](img_216.webp)

5. 或者打开应用的 **Details** 页面，然后单击星形图标。

   ![](img_217.webp)

6. 然后你可以单击 **Favorites** 选项卡，只显示标记为 Favorites 的图标。

   ![](img_218.webp)

7. 如果你配置了类别，它们会在 **Apps** 选项卡的 **Categories** 下拉菜单中列出。

   ![](img_219.webp)
