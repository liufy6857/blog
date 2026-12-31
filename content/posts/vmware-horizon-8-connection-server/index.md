---
title: "Omnissa Horizon Connection Server 2503 (8.15)"
date: 2020-08-12T15:29:44
categories:
  - "virtual-desktop"
tags: ["Horizon", "Omnissa", "Horizon 8", "Connection Server", "VDI", "虚拟桌面"]
series: ["Omnissa Horizon 8"]
series_order: 1
aliases:
---
<a id="changelog"></a>

### 更新日志

- 2025 年 4 月 16 日 – 针对 [Horizon 2503](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_horizon/2503) 更新。
- 2023 年 1 月 20 日 – 增加 Horizon 2212 中的 Horizon Console 证书管理内容。

<a id="upgrade"></a>

## 升级

如果你进行的是全新安装，请直接跳到安装 Horizon Connection Server 一节。

关于升级的说明：

- Horizon 2503 是一个 [ESB 版本](https://kb.omnissa.com/s/article/86477)。
- 有关受支持的升级路径（哪些版本可以升级到哪些其他版本），请参阅 [Omnissa 互操作性矩阵](https://interopmatrix.omnissa.com/Upgrade)。
- Horizon 2412 (8.14) 及更高版本需要更新的 **Omnissa 许可证密钥**。
- Horizon 2503 允许你按照 Omnissa KB 文章 [AD LDS 应用程序分区迁移](https://kb.omnissa.com/s/article/6000797) 中所述重命名 AD LDS 分区。
- Horizon 7 的**许可证密钥**无法在 Horizon 2006 (8.0) 及更高版本中使用。你需要将许可证密钥升级到 Horizon 8。
- Horizon 8.x 不再支持 Horizon Clients 5.x 及更旧版本。
- 根据 Omnissa 78445 [Horizon 7、Horizon 8 及兼容 Omnissa 产品的更新顺序](https://kb.omnissa.com/s/article/78445)，App Volumes Manager 要在升级 Connection Server 之前升级。
- 在同一个维护窗口内**升级所有 Connection Server**。
  - 在 Connection Server 升级完成之前，无法升级 Horizon Agent。
  - Horizon 2006 (8.0) 及更高版本不再支持 **Security Server**。其替代产品是 [Unified Access Gateway](https://www.carlstalhood.com/vmware-unified-access-gateway/)。
  - Horizon 2012 (8.1) 及更高版本中已移除 **Composer**。Horizon 2006 (8.0) 及更高版本的所有版本都支持 **Instant Clones**。有关迁移说明，请参阅 Omnissa Tech Zone 上的 [面向新 Horizon 的 VDI 现代化](https://techzone.omnissa.com/resource/modernizing-vdi-new-horizon)。
  - 不允许降级。
    - 你可以在开始升级之前为 Connection Server 创建快照。如需回滚，请关闭所有 Connection Server，然后恢复到快照。
  - 对于 **Cloud Pod Architecture**，你不必一次性升级所有 pod。但请尽快升级所有 pod。
  - 开始升级之前，pod 中的所有 Connection Server 必须处于**在线**状态。
  - 这是就地升级。只需运行 Connection Server 安装程序并点击几次 **Next** 即可。
  - 第一个 Connection Server 升级完成后，Horizon 2006 (8.0) 及更高版本允许你**并发**升级其余 Connection Server。
  - 将所有 Connection Server 升级到 Horizon 2012 (8.1) 或更高版本后，请参阅 Omnissa 80781 [用于填充 view Events 数据库新列的 Knowledge DML 脚本](https://kb.omnissa.com/s/article/80781)，为 Events 数据库回填列数据，以改善 Events 查询性能。
- 升级 sysvol 中的 **[Horizon 组策略模板 (.admx) 文件](https://www.carlstalhood.com/horizon-group-policy-and-profiles/#viewtemplates)**。
- 升级 **Horizon Agent**。
  - 不再支持 **Persona**。替代产品是 Omnissa **Dynamic Environment Manager** 或 Microsoft **FSLogix**。有关迁移说明，请参阅 Omnissa Tech Zone 上的 [面向新 Horizon 的 VDI 现代化](https://techzone.omnissa.com/resource/modernizing-vdi-new-horizon#__Copy_Non-Standard_Profile)。
  - 如果安装了 App Volumes Agent，请在升级 Horizon Agent 之前将其卸载。参阅 Omnissa 2118048 [Horizon、Dynamic Environment Manager 和 App Volumes 的 Agent 安装顺序](https://kb.omnissa.com/s/article/2118048)。
    - 否则，Horizon Agent 为就地升级。只需在黄金镜像和完整克隆上运行安装程序即可。
  - 不必着急。在时间允许时升级 Horizon Agent 即可。
- 在所有 DEM Agent 升级完成之前，不应升级 **DEM Console**。
- 升级 **Horizon Client**。
  - Horizon Client 可以在其余基础架构升级之前的任何时间进行升级。

<a id="standardsvr"></a>

## 安装/升级 Horizon Connection Server

第一个 Horizon Connection Server 必须是一个 **Standard Server**。后续的 Horizon Connection Server 都是 **Replica**。一旦 Horizon Connection Server 安装完成，Standard 和 Replica 之间就没有区别。

生产环境的 Horizon Connection Server 应具备 10 GB 内存和 4 vCPU。每个 Horizon Connection Server 可以处理 4,000 个用户连接。

[Horizon 2503 (8.15)](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/omnissa_horizon/2503) 是最新版本。

- Horizon 2503 同时也是一个[扩展服务分支 (ESB)](https://kb.omnissa.com/s/article/86477) 版本，自 2025 年 4 月发布之日起支持 3 年。

要安装第一个 Horizon Connection Server：

1. 确保 Horizon Connection Server 拥有 10 GB 内存和 4 vCPU。来源 = Omnissa Docs 上的 [Horizon Connection Server 硬件要求](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/HardwareRequirementsforHorizonConnectionServer.html)。
2. Horizon 2111 (8.4) 及更高版本支持 Windows Server 2022。Horizon 2503 及更高版本支持 Windows Server 2025。参阅 78652 [Omnissa Horizon 8 支持的客户端操作系统和 Microsoft Active Directory 域功能级别](https://kb.omnissa.com/s/article/78652)。
3. Horizon 2312 及更高版本不再支持 Windows Server 2012 R2。
4. Horizon 2303 及更高版本中的 Instant Clones 需要 vSphere 7 或更高版本。vSphere 6.7 及更旧版本将无法使用。
5. 下载 [Horizon 2503 (8.15) Horizon Connection Server](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)。

   ![](img_001.webp)

6. 运行下载的 **Omnissa-Horizon-Connection-Server-x86_64-2503-8.15.0.exe**。

   ![](img_002.webp)

7. 在 *Welcome to the Installation Wizard for Omnissa Horizon Connection Server* 页面中，点击 **Next**。

   ![](img_003.webp)

8. 在 *Destination Folder* 页面中，点击 **Next**。

   ![](img_004.webp)

9. 在 *Installation Options* 页面中，选择 **Horizon Standard Server**，然后点击 **Next**。

   ![](img_005.webp)

10. 如果这是新的 pod（不是升级），则选择你是否使用 Cloud Pod Architecture。如果使用，则选择其他 pod 上的 AD LDS 分区是否已重命名。点击 **Next**。

    ![](img_006.webp)

11. 在 *Data Recovery* 页面中，输入密码，然后点击 **Next**。

    ![](img_007.webp)

12. 在 *Firewall Configuration* 页面中，点击 **Next**。

    ![](img_008.webp)

13. 在 *Initial Horizon Administrators* 页面中，输入包含你的 Horizon 管理员的 AD 组，然后点击 **Next**。

    ![](img_009.webp)

14. 在 *User Experience Improvement Program* 页面中，取消勾选该复选框，然后点击 **Next**。

    ![](img_010.webp)

15. 在 **Operational Data Collection** 页面中，点击 **Next**。

    ![](img_011.webp)

16. 在 *Ready to Install the Program* 页面中，点击 **Install**。

    ![](img_012.webp)

17. 在 *Installer Completed* 页面中，取消勾选 **Show the readme file** 旁边的复选框，然后点击 **Finish**。

    ![](img_013.webp)

<a id="replicaserver"></a>

### 安装 Horizon Connection Server Replica

其他 Horizon Connection Server 作为 Replica 安装。安装完成后，Replica 服务器与 Standard 服务器之间没有区别。

生产环境的 Horizon Connection Server 应至少具备 10 GB 内存和 4 vCPU。

要安装 Horizon Connection Server Replica：

1. 确保 Horizon Connection Server 至少拥有 10 GB 内存和 4 vCPU。来源 = Omnissa Docs 上的 [Horizon Connection Server 硬件要求](https://docs.omnissa.com/bundle/Horizon8InstallUpgrade/page/HardwareRequirementsforHorizonConnectionServer.html)。
2. Horizon 2111 (8.4) 及更高版本支持 Windows Server 2022。Horizon 2503 及更高版本支持 Windows Server 2025。参阅 78652 [Horizon 8 支持的客户端操作系统和 Microsoft Active Directory 域功能级别](https://kb.omnissa.com/s/article/78652)。
3. Horizon 2312 及更高版本不再支持 Windows Server 2012 R2。
4. 下载 [Horizon 2503 (8.15) Horizon Connection Server](https://customerconnect.omnissa.com/downloads/details?downloadGroup=HZN-2503-ENT&productId=1598&rPId=118967)。

   ![](img_014.webp)

5. 运行下载的 **Omnissa-Horizon-Connection-Server-x86_64-2503-8.15.0.exe**。

   ![](img_015.webp)

6. 在 *Welcome to the Installation Wizard for Omnissa Horizon Connection Server* 页面中，点击 **Next**。

   ![](img_003.webp)

7. 在 *Destination Folder* 页面中，点击 **Next**。

   ![](img_004.webp)

8. 在 *Installation Options* 页面中，选择 **Horizon Replica Server**，然后点击 **Next**。

   ![](img_016.webp)

9. 在 *Source Server* 页面中，输入 pod 中另一个 Horizon Connection Server 的名称。然后点击 **Next**。

   ![](img_017.webp)

10. 在 *Firewall Configuration* 页面中，点击 **Next**。
11. 在 *Ready to Install the Program* 页面中，点击 **Install**。
12. 在 *Installer Completed* 页面中，点击 **Finish**。
13. 对多个 Horizon Connection Server 进行[负载均衡](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)。
14. Horizon Console > **Settings** > **Servers** > **Connection Servers** 选项卡会显示 pod 中的多个服务器。

    ![](img_018.webp)

<a id="cert"></a>

## Horizon Connection Server 证书

<a id="consolecertmgmt"></a>

### Horizon Console 证书管理

Horizon 2212 及更高版本在 Horizon Console 的 **Settings** 下有一个 **Certificate Management** 部分。Horizon 2312 及更高版本除了管理计算机证书外，还可以管理群集证书。

![](img_019.webp)

- Horizon 中的 **Administrators** 角色不包含 **Certificate Management** 权限。
  1. 转到 **Settings** > **Administrators**。在右侧切换到名为 **Role Privileges** 的选项卡。点击 **Add**。

     ![](img_020.webp)

  2. 将角色命名为 CertificateManagement 或类似名称。选择 **Manage Certificates** 权限，该权限可能位于第 2 页。点击 **OK**。

     ![](img_021.webp)

  3. 切换到名为 **Administrators and Groups** 的选项卡。选择你的 Horizon Admins 组并点击 **Add Permissions**。

     ![](img_022.webp)

  4. 选择你新建的 CertificateManagement 角色并点击 **Finish**。

     ![](img_023.webp)

  5. 如果你注销后重新登录，然后转到 **Settings** > **Certificate Management**，按钮应该不再呈灰色。你可以导入现有证书，或者点击 **Generate CSR** 创建新证书。如果点击 **Generate CSR**，则无法使用此界面将已签名的证书与密钥合并，因此最好使用其他方法创建证书并将其导出为 .pfx 文件。

     ![](img_024.webp)

  6. 点击 **Import** 将 PFX 文件上传到你当前连接的 Connection Server。对于 **Machine Identity**，你必须在每个 Connection Server 上重复此过程。

     ![](img_025.webp)

  7. 在 Connection Server 上的 **certlm.msc** 中，请注意它会为导入的证书设置 **vdm** 友好名称，但不会从旧证书中移除 **vdm** 友好名称。你需要手动从旧证书中移除 **vdm** 友好名称。

     ![](img_026.webp)

  8. 然后打开 **services.msc**，重启 **Omnissa Horizon Secure Gateway** 服务或 **VMware Horizon View Security Gateway Component** 服务。

     ![](img_027.webp)

  9. 在其他 Connection Server 上重复此过程。

<a id="manualcert"></a>

### 手动安装证书

或者，不使用 Horizon Console 手动安装证书：

1. 运行 **certlm.msc**。或运行 **mmc**，添加 **Certificates** 管理单元，并将其指向 **Computer > Local Machine**。
2. 申请一个公用名称与 Connection Server 的 FQDN 匹配的新证书，或导入通配符证书。

   ![](img_028.webp)

3. 注意：私钥必须可导出。如果使用 **Computer** 模板，请点击 **Details**，然后点击 **Properties**。

   ![](img_029.webp)

4. 在 **Private Key** 选项卡上，点击 **Key options** 将其展开，然后勾选 **Mark private key as exportable** 旁边的复选框。

   ![](img_030.webp)

5. 在证书列表中，查找自签名的那一个。其颁发者（Issuer）将是本地计算机名，而不是证书颁发机构。右键单击它，然后点击 **Properties**。

   ![](img_031.webp)

6. 在 **General** 选项卡上，清空 *Friendly name* 字段，然后点击 **OK**。

   ![](img_032.webp)

7. 右键单击由证书颁发机构签名的证书，并尝试将其导出。

   ![](img_033.webp)

8. 在 *Export Private Key* 页面中，确保 **Yes, export the private key** 可选择。如果导出私钥的选项呈灰色，则该证书将无法使用。点击 **Cancel**。

   ![](img_034.webp)

9. 右键单击由证书颁发机构签名的证书，然后点击 **Properties**。

   ![](img_035.webp)

10. 在 **General** 选项卡的 *Friendly name* 字段中，输入文本 **vdm**，然后点击 **OK**。注意：只能有一个证书的友好名称为 **vdm**。

    ![](img_036.webp)

11. 然后打开 **services.msc**，重启 **Omnissa Horizon Secure Gateway** 服务或 **VMware Horizon View Security Gateway Component** 服务。需要几分钟时间才能连接到 Horizon Administrator Console。

    ![](img_027.webp)

12. Horizon Console > **Monitor** > **Dashboard** > **System Health** > **View** > **Components** > **Connection Servers** 应显示 **Machine Identity Certificate** 为 **Valid**。

    ![](img_037.webp)

    ![](img_038.webp)

<a id="portal"></a>

## Horizon Portal – 客户端安装链接

如果你在浏览器中访问 Horizon Connection Server（路径中不含 /admin），**Install Omnissa Horizon Client** 链接会重定向到 Omnissa.com 网站以下载 Horizon Client。你可以更改它，使 Horizon Client 可以直接从 Horizon Connection Server 下载。

![](img_039.webp)

1. 这些说明在 Connection Server 2406 中有所变化。
2. 在 Horizon Connection Server 上，转到 **C:\Program Files\Omnissa\Horizon\Server\broker\webapps\portal** 或 **C:\Program Files\VMware\VMware View\Server\broker\webapps\portal**。
3. 创建一个名为 **downloads** 的新文件夹。

   ![](img_040.webp)

4. 将[下载的适用于 Windows 的 Horizon Client 2503](https://customerconnect.omnissa.com/downloads/info/slug/desktop_end_user_computing/vmware_horizon_clients/horizon_8) 复制到新建的 **C:\Program Files\Omnissa\Horizon\Server\broker\webapps\portal\downloads** 文件夹中。

   ![](img_041.webp)

5. 以管理员身份运行记事本（Notepad）。

   ![](img_042.webp)

6. 使用文本编辑器（以管理员身份）打开文件 **C:\ProgramData\Omnissa\Horizon\portal\portal-links-web-client.properties** 或 **C:\ProgramData\VMware\VDM\portal\portal-links-html-access.properties**。

   ![](img_043.webp)

7. 返回 **downloads** 文件夹并复制 Horizon Client 的文件名。

   ![](img_044.webp)

8. 在记事本中，修改 **link**.**win32** 和 **link.****win64**，指定 **/downloads** 下指向 Horizon Client 可执行文件的相对路径。32 位和 64 位客户端只有一个 Horizon Client。以下示例显示了 Horizon win64 客户端的链接。link.win64=/portal/downloads/Omnissa-Horizon-Client-2503-8.15.0-14236595709.exe
9. 然后**保存**文件。

   ![](img_045.webp)

10. 重启 **Omnissa Horizon Servlet Host** 服务或 **VMware Horizon View Web Component** 服务，或者重启整个 Connection Server。

    ![](img_046.webp)

11. **ws_TomcatService** 进程需要几秒钟才能启动，请耐心等待。如果遇到 503 错误，说明该服务尚未启动完成。

    ![](img_047.webp)

12. 现在，当你点击下载客户端的链接时，它将直接从 Horizon Connection Server 获取文件。

    ![](img_048.webp)

13. 在每个 Connection Server 上重复这些步骤。

<a id="portalbranding"></a>

### Portal 品牌定制

Paolo Valsecchi 在 [VMware Horizon 8: 自定义登录页面](https://nolabnoparty.com/en/vmware-horizon-8-customize-the-login-page/) 中详细介绍了如何定制 Horizon Portal 页面的品牌。

![](img_049.webp)

## LDAP 编辑

<a id="savepwd"></a>

### 移动客户端 – 保存密码

如有需要，你可以配置 Horizon Connection Server 以允许移动客户端（iOS、Android）保存用户密码。

1. 在 Horizon Connection Server 上，运行 **ADSI Edit** (adsiedit.msc)。

   ![](img_050.webp)

2. 右键单击 **ADSI Edit**，然后点击 **Connect to**。

   ![](img_051.webp)

3. 将第一个选择项改为 **Select or type a Distinguished Name**，然后输入 **dc=vdi,dc=vmware,dc=int**。
4. 将第二个选择项改为 **Select or type a domain or server**，然后输入 **localhost**。点击 **OK**。

   ![](img_052.webp)

5. 导航到 **Properties > Global**。在右侧双击 **CN=Common**。

   ![](img_053.webp)

6. 向下滚动，点击以高亮选中 **pae-ClientCredentialCacheTimeout**，然后点击 **Edit**。

   ![](img_054.webp)

7. 输入一个以分钟为单位的值。0 = 不保存凭据。-1 = 无超时。点击 **OK**。

   ![](img_055.webp)

<a id="touchid"></a>

### 生物识别身份验证 – iOS Touch ID、iOS Face ID、指纹、Windows Hello

生物识别身份验证，包括 [Touch ID](https://docs.omnissa.com/bundle/HorizonClient-iOSGuideV2312/page/TouchIDAuthenticationRequirements.html)、[Face ID](https://docs.omnissa.com/bundle/HorizonClient-iOSGuideV2312/page/FaceIDAuthenticationRequirements.html) 和[指纹](https://docs.omnissa.com/bundle/HorizonClientAndroidGuideV2312/page/FingerprintAuthenticationRequirements.html)，默认处于禁用状态。要启用：（来源 = Omnissa Docs 上的 [配置生物识别身份验证](https://docs.omnissa.com/bundle/Horizon-AdministrationV2312/page/ConfigureBiometricAuthentication.html)）

1. 在 Horizon Connection Server 上，运行 **ADSI Edit** (adsiedit.msc)。
2. 右键单击 **ADSI Edit**，然后点击 **Connect to…**
3. 将第一个选择项改为 **Select or type a Distinguished Name**，然后输入 **dc=vdi,dc=vmware,dc=int**。
4. 将第二个选择项改为 **Select or type a domain or server**，然后输入 **localhost**。点击 **OK**。
5. 导航到 **Properties > Global**。在右侧双击 **CN=Common**。

   ![](img_053.webp)

6. 找到属性 **pae-ClientConfig** 并双击它。

   ![](img_056.webp)

7. 输入行 **`BioMetricsTimeout=-1`**，然后点击 **Add**。点击 **OK**。更改会立即生效。

   ![](img_057.webp)

<a id="loadbalancing"></a>

## 负载均衡

请参阅 Carl Stalhood 的[使用 Citrix NetScaler 的 Horizon 负载均衡](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)。

<a id="rdlicensing"></a>

## 远程桌面授权

如果你计划构建 RDS Host，请在某个位置安装 Remote Desktop Licensing。你可以按照 [https://www.carlstalhood.com/delivery-controller-2402-ltsr-and-licensing/#rdlicensing](https://www.carlstalhood.com/delivery-controller-2402-ltsr-and-licensing/#rdlicensing) 中的过程将其安装在你的 Horizon Connection Server 上。

<a id="antivirus"></a>

## 杀毒软件

Omnissa Tech Zone [Horizon 环境中的杀毒软件注意事项](https://techzone.omnissa.com/resource/antivirus-considerations-horizon-environment)：Horizon View、App Volumes、User Environment Manager、ThinApp 的排除项。

<a id="timingprofiler"></a>

## Help Desk 工具计时分析器

运行以下命令以在每个 Connection Server 实例上启用**计时分析器**，从而在 Help Desk 工具中查看登录各阶段。有关更多信息，请参阅 [Omnissa Docs](https://docs.omnissa.com/bundle/Horizon-AdministrationV2312/page/UsingHorizonHelpDeskToolinHorizonConsole.html)。

```
vdmadmin -I -timingProfiler -enable
```

![](img_058.webp)

### 相关页面

- 返回 [Omnissa Horizon 8](https://www.carlstalhood.com/vmware-horizon-8/)
