---
title: "VMware Horizon 7.13.3 Connection Server 连接服务器"
date: 2016-03-26T08:05:00
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "Connection Server", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 1
aliases:
---
<a id="changelog"></a>

### 变更日志

- 2023 年 3 月 22 日 – 更新了 [Horizon 7.13.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 的安装章节。
- 2022 年 3 月 11 日 – 更新了 [Horizon 7.13.2](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 的安装章节。
  - 移除了 7.10 和 Horizon Toolbox
- 2021 年 5 月 27 日 – 更新了 [Horizon 7.13.1](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 的安装章节。
- 2020 年 10 月 24 日 – 更新了 [Horizon 7.10.3 (ESB)](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_10) 的下载链接
- 2020 年 10 月 16 日 – 更新了 [Horizon 7.13](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 的安装章节。
- 2020 年 6 月 5 日 – 更新了 [Horizon 7.10.2 (ESB)](https://my.vmware.com/group/vmware/details?productId=924&rPId=36980&downloadGroup=VIEW-7102-STD) 的下载链接
- 2020 年 3 月 18 日 – 更新了 [Horizon 7.12](https://my.vmware.com/web/vmware/details?downloadGroup=VIEW-7120-STD&productId=967&rPId=43132) 的安装章节。

<a id="upgrade"></a>

## 升级

如果是全新安装，请跳到“安装 Horizon 7 Standard Connection Server”。

升级注意事项：

- 在**同一维护窗口内升级所有 Connection Server**。
  - 不允许降级。
    - 可以在开始升级前为 Connection Server 创建快照。若要回退，请关闭所有 Connection Server，然后恢复到快照。
  - 对于 **Cloud Pod Architecture**，不必一次升级所有 pod。但请尽快完成全部升级。
  - 在 Connection Server 升级之前，Horizon Agent 无法升级。
  - 开始升级前，pod 中的所有 Connection Server 必须处于**在线**状态。
  - 在升级 Connection Server 之前先升级 **Horizon Composer**。
  - 这是就地升级。只需运行 Connection Server 安装程序并点击几次 **Next** 即可。
    - 如果从 7.7 或更早版本升级到 7.8 或更新版本，请注意身份验证方面的变化。

      ![](img_001.webp)

  - 对于 **Security Server**，请在 Horizon Administrator 中转到配对的 Connection Server，选择 **More Commands >** **Prepare for Upgrade or Reinstallation**。
- 升级 **Horizon Group Policy 模板 (.admx) 文件**。
- 升级 **Horizon Agent**。
  - 这是就地升级。
  - 不必着急。时间允许时再升级 Horizon Agent。
- 升级 **Horizon Client**。
  - 可以在基础设施其余部分升级之前的任何时候升级 Horizon Client。

<a id="standardsvr"></a>

## 安装 Horizon 7 Standard Connection Server

第一个 Horizon Connection Server 必须是 Standard Server。后续的 Horizon Connection Server 是 Replica。Horizon Connection Server 安装完成后，两者之间没有区别。

生产环境的 Horizon Connection Server 应具备 10 GB RAM 和 4 vCPU。

- 在 Horizon 7.2 及更新版本中，每个 Horizon Connection Server 可以处理 4,000 个连接。
- 在 Horizon 7.1 及更新版本中，每个 Horizon Connection Server 可以处理 2,000 个连接。

[Horizon 7.13.3](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=85538) 是 Horizon 7 的[最后一个版本](https://kb.vmware.com/s/article/81189)，支持至 2023 年 5 月。VMware 建议将所有 Horizon 7 部署升级到 [Horizon 8](https://www.carlstalhood.com/vmware-horizon/vmware-horizon-8/)。

安装第一个 Horizon Connection Server：

1. 确保 Horizon Connection Server 具有 10 GB RAM 和 4 vCPU。来源 = VMware Docs 中的 [Hardware Requirements for View Connection Server](https://docs.vmware.com/en/VMware-Horizon-7/7.13/horizon-installation/GUID-332CFB83-784A-4578-9354-888C0538909A.html)。
2. **Windows Server 2019** 在 Horizon Connection Server 7.8 及更新版本中受支持。
3. **Windows Server 2016** 在 Horizon Connection Server 7.1 及更新版本中受支持。
4. Horizon Composer 不能与 Horizon Connection Server 安装在同一台服务器上，反之亦然。
5. 旧版 Horizon Administrator (**/flexadmin**) 是基于 Flash 的控制台。2020 年 12 月之后，Chrome 将不再支持 Flash。
   - Horizon Console (**/newadmin**) 基于 HTML5，不需要 Flash。
6. 下载 [Horizon 7.13.3 View Connection Server](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=85538)。

   ![](img_002.webp)

7. 如果安装了 Horizon Toolbox，请卸载它。

   ![](img_003.webp)

8. 运行下载的 **VMware-Horizon-Connection-Server-x86_64-7.13.3.exe**。

   ![](img_004.webp)

9. 在 *Welcome to the Installation Wizard for VMware Horizon 7 Connection Server* 页面中，点击 **Next**。

   ![](img_005.webp)

10. 如果从 7.7 或更早版本升级到 7.8 或更新版本，请点击 **OK** 确认身份验证变化警告。

    ![](img_006.webp)

11. 在 *License Agreement* 页面中，选择 **I accept the terms**，然后点击 **Next**。

    ![](img_007.webp)

12. 在 *Destination Folder* 页面中，点击 **Next**。

    ![](img_008.webp)

13. 在 *Installation Options* 页面中，选择 **Horizon 7 Standard Server**，然后点击 **Next**。

    ![](img_009.webp)

14. 在 *Data Recovery* 页面中，输入密码，然后点击 **Next**。

    ![](img_010.webp)

15. 在 *Firewall Configuration* 页面中，点击 **Next**。

    ![](img_011.webp)

16. 在 *Initial Horizon 7 Administrators* 页面中，输入包含 Horizon 管理员的 AD 组，然后点击 **Next**。

    ![](img_012.webp)

17. 在 *User Experience Improvement Program* 页面中，取消勾选复选框，然后点击 **Next**。

    ![](img_013.webp)

18. 在 *Ready to Install the Program* 页面中，点击 **Install**。

    ![](img_014.webp)

19. 在 *Installer Completed* 页面中，取消勾选 **Show the readme file** 旁边的复选框，然后点击 **Finish**。

    ![](img_015.webp)

20. 如果已升级到 Horizon 7.8 或更新版本，并希望重新启用 **Logon as current user**：
  1. 在 Horizon Console 7.10 或更新版本中，在左侧展开 **Settings** 并点击 **Servers**。或者在 Horizon Administrator 中，在左侧转到 **View Configuration** > **Servers**。

     ![](img_016.webp)

     ![](img_017.webp)

  2. 在右侧，切换到名为 **Connection Servers** 的选项卡。
  3. 高亮显示刚升级的服务器，然后点击 **Edit**。

     ![](img_018.webp)

     ![](img_019.webp)

  4. 切换到名为 **Authentication** 的选项卡。

     ![](img_020.webp)

     ![](img_021.webp)

  5. 向下滚动，勾选 **Accept logon as current user** 旁边的复选框，然后点击 **OK**。

     ![](img_022.webp)

     ![](img_023.webp)

21. 如果已升级到 Horizon 7.8 或更新版本，并希望重新启用向 Horizon Client 发送域列表：
  1. 在 Horizon Console 7.10 或更新版本中，在左侧展开 **Settings** 并点击 **Global Settings**。或者在 Horizon Administrator 中，在左侧转到 **View Configuration** > **Global Settings**。
  2. 在右侧的 **General** 部分中，点击 **Edit** 按钮。

     ![](img_024.webp)

     ![](img_025.webp)

  3. 在靠近底部的位置，勾选 **Send domain list** 旁边的复选框。你可能还想取消勾选 **Hide domain list in client user interface**。然后点击 **OK**。

     ![](img_026.webp)

     ![](img_027.webp)

<a id="replicaserver"></a>

### 安装 Horizon 7 Replica Connection Server

其他内部 Horizon Connection Server 以 Replica 方式安装。安装完成后，Replica 服务器与 Standard 服务器之间没有区别。

生产环境的 Horizon Connection Server 应具备 10 GB RAM 和 4 vCPU。

- 在 Horizon 7.2 及更新版本中，每个 Horizon Connection Server 可以处理 4,000 个连接。
- 在 Horizon 7.1 及更新版本中，每个 Horizon Connection Server 可以处理 2,000 个连接。

安装 Horizon Connection Server Replica：

1. 确保 Horizon Connection Server 具有 10 GB RAM 和 4 vCPU。
2. **Windows Server 2019** 在 Horizon Connection Server 7.8 及更新版本中受支持。
3. **Windows Server 2016** 在 Horizon Connection Server 7.1 及更新版本中受支持。
4. 下载 [Horizon 7.13.3 View Connection Server](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=67367)。

   ![](img_028.webp)

5. 运行下载的 **VMware-Horizon-Connection-Server-x86_64-7.13.3.exe**。

   ![](img_029.webp)

6. 在 *Welcome to the Installation Wizard for VMware Horizon 7 Connection Server* 页面中，点击 **Next**。
7. 在 *License Agreement* 页面中，选择 **I accept the terms**，然后点击 **Next**。
8. 在 *Destination Folder* 页面中，点击 **Next**。
9. 在 *Installation Options* 页面中，选择 **Horizon 7 Replica Server**，然后点击 **Next**。

   ![](img_030.webp)

10. 在 *Source Server* 页面中，输入该组中另一个 Horizon Connection Server 的名称。然后点击 **Next**。

    ![](img_031.webp)

11. 在 *Firewall Configuration* 页面中，点击 **Next**。
12. 在 *Ready to Install the Program* 页面中，点击 **Install**。
13. 在 *Installer Completed* 页面中，点击 **Finish**。
14. 为你的多个 Horizon Connection Server [配置负载均衡](https://www.carlstalhood.com/horizon-view-load-balancing-netscaler-11-1/)。

<a id="cert"></a>

## Horizon Connection Server 证书

1. 运行 **certlm.msc**（Windows 2012+）。或者运行 **mmc**，添加 **Certificates** 管理单元，并将其指向 **Computer > Local Machine**。
2. 申请一张通用名称与 Connection Server 的 FQDN 匹配的新证书，或导入通配符证书。

   ![](img_032.webp)

3. 注意：私钥必须可导出。如果使用 **Computer** 模板，请点击 **Details**，然后点击 **Properties**。

   ![](img_033.webp)

4. 在 **Private Key** 选项卡上，点击 **Key options** 将其展开，然后勾选 **Mark private key as exportable** 旁边的复选框。

   ![](img_034.webp)

5. 在证书列表中，找到自签名的那一张。其颁发者将是本地计算机名，而不是证书颁发机构。右键点击它，然后点击 **Properties**。

   ![](img_035.webp)

6. 在 **General** 选项卡上，清空 *Friendly name* 字段，然后点击 **OK**。

   ![](img_036.webp)

7. 右键点击由证书颁发机构签发的证书，尝试将其导出。

   ![](img_037.webp)

8. 在 *Export Private Key* 页面上，确保 **Yes, export the private key** 可以选择。如果导出私钥的选项呈灰色，则该证书无法使用。点击 **Cancel**。

   ![](img_038.webp)

9. 右键点击由证书颁发机构签发的证书，然后点击 **Properties**。

   ![](img_039.webp)

10. 在 **General** 选项卡上的 *Friendly name* 字段中，输入文本 **vdm**，然后点击 **OK**。注意：只能有一张证书的 Friendly name 为 **vdm**。

    ![](img_040.webp)

11. 然后重启 **VMware Horizon View Connection Server** 服务。需要等待几秒钟才能连接到 Horizon View Administrator。

    ![](img_041.webp)

<a id="portal"></a>

## Horizon Portal – 客户端安装链接

如果将浏览器指向 Horizon Connection Server（路径中不带 /admin），**Install VMware Horizon Client** 链接会重定向到 VMware.com 网站以下载 Horizon Client。你可以更改它，让 Horizon Client 直接从 Horizon Connection Server 下载。

![](img_042.webp)

1. 在 Horizon Connection Server 上，转到 **C:\Program Files\VMware\VMware View\Server\broker\webapps**。
2. 创建一个名为 **downloads** 的新文件夹。

   ![](img_043.webp)

3. 将[下载的 Horizon Client 5.2 for Windows](https://my.vmware.com/web/vmware/info/slug/desktop_end_user_computing/vmware_horizon_clients/5_0) 复制到新的 **C:\Program Files\VMware\VMware View\Server\broker\webapps**\**downloads** 文件夹中。

   ![](img_044.webp)

4. 以管理员身份运行记事本。

   ![](img_045.webp)

5. 用文本编辑器（以管理员身份）打开文件 **C:\ProgramData\VMware\VDM\portal\portal-links-html-access.properties**。

   ![](img_046.webp)

6. 回到 **downloads** 文件夹，复制 Horizon Client 的文件名。

   ![](img_047.webp)

7. 在记事本中，修改 **link**.**win32** 和 **link.****win64**，指定 **/downloads** 下 Horizon Client 可执行文件的相对路径。注意：在 Horizon Client 4.3 及更新版本中，32 位和 64 位共用同一个 Horizon 客户端。以下示例显示了 Horizon win64 客户端的链接。 link.win64=/downloads/VMware-Horizon-Client-5.2.0-14570289.exe
8. 然后**保存**文件。

   ![](img_048.webp)

9. 重启 **VMware Horizon View Web Component** 服务，或重启整个 Connection Server。

   ![](img_049.webp)

10. **ws_TomcatService** 进程需要几秒钟才能启动，请耐心等待。如果遇到 503 错误，说明服务尚未完成启动。

    ![](img_050.webp)

11. 现在当你点击下载客户端的链接时，它会直接从 Horizon Connection Server 获取文件。

    ![](img_051.webp)

12. 在每台 Connection Server 上重复这些步骤。

<a id="portalbranding"></a>

### 门户品牌定制

Chris Tucker 在 [Horizon View 7.X – Branding the Logon page](https://www.definetomorrow.co.uk/blog/2019/1/15/horizon-view-7x-branding-the-logon-pge) 中详细介绍了如何为 Horizon 7.1 及更新版本的门户页面进行品牌定制。

![](img_052.webp)

## LDAP 编辑

<a id="horizonconsoletimeout"></a>

### Horizon Console 超时

HTML5 Horizon Console（https://MyConnectionServer**/newadmin**）的默认超时为 10 分钟。更改 Horizon Administrator 的超时不会影响 Horizon Console 的超时。你可以使用 **adsiedit.msc** 来延长 Horizon Console 的超时时间。

1. 在 Horizon Connection Server 上，运行 **ADSI Edit**。

   ![](img_053.webp)

2. 右键点击 **ADSI Edit**，然后点击 **Connect to**。

   ![](img_054.webp)

3. 将第一个选项改为 **Select or type a Distinguished Name**，并输入 **dc=vdi,dc=vmware,dc=int.**
4. 将第二个选项改为 **Select or type a domain or server**，并输入 **localhost**。点击 **OK**。

   ![](img_055.webp)

5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_056.webp)

6. 向下滚动，点击高亮 **pae-APISessionTimeout**，然后点击 **Edit**。

   ![](img_057.webp)

7. 输入以分钟为单位的值。点击 **OK**。

   ![](img_058.webp)

<a id="savepwd"></a>

### 移动客户端 – 保存密码

如果需要，可以配置 Horizon Connection Server，允许移动客户端（iOS、Android）保存用户密码。

1. 在 Horizon Connection Server 上，运行 **ADSI Edit**。

   ![](img_053.webp)

2. 右键点击 **ADSI Edit**，然后点击 **Connect to**。

   ![](img_054.webp)

3. 将第一个选项改为 **Select or type a Distinguished Name**，并输入 **dc=vdi,dc=vmware,dc=int.**
4. 将第二个选项改为 **Select or type a domain or server**，并输入 **localhost**。点击 **OK**。

   ![](img_055.webp)

5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_056.webp)

6. 向下滚动，点击高亮 **pae-ClientCredentialCacheTimeout**，然后点击 **Edit**。

   ![](img_059.webp)

7. 输入以分钟为单位的值。0 = 不保存凭据。-1 = 无超时。点击 **OK**。

   ![](img_060.webp)

<a id="touchid"></a>

### 生物识别身份验证 – iOS Touch ID、iOS Face ID、指纹、Windows Hello

生物识别身份验证，包括 [Touch ID](https://docs.vmware.com/en/VMware-Horizon-Client-for-iOS/2106/horizon-client-ios-installation/GUID-F1848930-0D37-484E-9A86-20FEDA7F62E3.html)、[Face ID](https://docs.vmware.com/en/VMware-Horizon-Client-for-iOS/2106/horizon-client-ios-installation/GUID-30545D82-DA80-47FF-8CB2-AC87B4EBC16A.html)、[指纹](https://docs.vmware.com/en/VMware-Horizon-Client-for-Android/2106/horizon-client-android-installation/GUID-434E1028-A9E7-462D-9FFD-9150A3F7DFFC.html)和 [Windows Hello](https://docs.vmware.com/en/VMware-Horizon-Client-for-Windows-10-UWP/5.1/horizon-client-windows-10uwp-installation/GUID-7731C7B7-E8C8-4DFF-939F-4DA844D2F089.html)，默认处于禁用状态。要启用它：（来源 = vDelboy – [How to Enable Touch ID in VMware Horizon 6.2](https://vdelboysview.com/2015/09/08/how-to-enable-touch-id-in-vmware-horizon-6-2/) 以及 VMware Docs 中的 [Configure Biometric Authentication](https://docs.vmware.com/en/VMware-Horizon-7/7.10/horizon-administration/GUID-02404EBB-0578-4046-93A6-D57CABA1A8F9.html)）

1. 在 Horizon Connection Server 上，运行 **ADSI Edit**。
2. 右键点击 **ADSI Edit**，然后点击 **Connect to…**
3. 将第一个选项改为 **Select or type a Distinguished Name**，并输入 **dc=vdi,dc=vmware,dc=int.**
4. 将第二个选项改为 **Select or type a domain or server**，并输入 **localhost**。点击 **OK**。
5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_056.webp)

6. 找到属性 **pae-ClientConfig** 并双击它。

   ![](img_061.webp)

7. 输入行 **`BioMetricsTimeout=-1`**，然后点击 **Add**。点击 **OK**。更改立即生效。

   ![](img_062.webp)

<a id="pooldelete"></a>

### 禁止删除非空桌面池

参见 VMware Docs 中的 [Configure View to Disallow the Deletion of a Desktop Pool That Contains Desktop Machines](https://docs.vmware.com/en/VMware-Horizon-7/7.10/horizon-virtual-desktops/GUID-2DB0386C-B71F-4E22-B249-6D3507AD6757.html)。

1. 在 Horizon Connection Server 上，运行 **ADSI Edit**。
2. 右键点击 **ADSI Edit**，然后点击 **Connect to…**
3. 将第一个选项改为 **Select or type a Distinguished Name**，并输入 **dc=vdi,dc=vmware,dc=int.**
4. 将第二个选项改为 **Select or type a domain or server**，并输入 **localhost**。点击 **OK**。
5. 导航到 **Properties > Global**。在右侧，双击 **CN=Common**。

   ![](img_056.webp)

6. 找到属性 `pae-NameValuePair`，并双击它。

   ![](img_063.webp)

7. 输入行 **`cs-disableNonEmptyPoolDelete=1`**，然后点击 **Add**。点击 **OK**。更改立即生效。

   ![](img_064.webp)

<a id="loadbalancing"></a>

## 负载均衡

参见 Carl Stalhood 的使用 NetScaler 12.1 的 [Horizon Load Balancing](https://www.carlstalhood.com/vmware-horizon-unified-access-gateway-load-balancing-citrix-adc/)。

<a id="rdlicensing"></a>

## 远程桌面授权

如果计划构建 RDS Host，请在某个位置安装 Remote Desktop Licensing。你可以按照 [https://www.carlstalhood.com/delivery-controller-7-15-ltsr-and-licensing/#rdlicensing](https://www.carlstalhood.com/delivery-controller-7-15-ltsr-and-licensing/#rdlicensing) 中的步骤将其安装在 Horizon Connection Server 上。

<a id="antivirus"></a>

## 杀毒软件

VMware 技术论文 [Antivirus Considerations for VMware Horizon 7](https://www.vmware.com/techpapers/2016/antivirus-considerations-for-vmware-horizon-7-10532.html)：Horizon View、App Volumes、User Environment Manager、ThinApp 的排除项

<a id="timingprofiler"></a>

## 帮助台工具计时分析器

Horizon 7.2 及更新版本包含基于 Web 的 Help Desk Tool。在每台 Connection Server 实例上运行以下命令以启用[**计时分析器**](https://docs.vmware.com/en/VMware-Horizon-7/7.9/horizon-administration/GUID-256CFA52-E742-4A3F-8F3E-6DE9CEDE5272.html)，从而查看登录各阶段耗时。

```
vdmadmin -I -timingProfiler -enable
```

![](img_065.webp)

<a id="logonmonitor"></a>

### 登录监控

[VMware Logon Monitor](https://labs.vmware.com/flings/vmware-logon-monitor#instructions) Fling 已内置于 Horizon 7.1 及更新版本中。

登录日志存储在每台 Horizon Agent 上的 **C:\programdata\VMware\VMware Logon Monitor\Logs** 中。[Fling 网站](https://labs.vmware.com/flings/vmware-logon-monitor#instructions)提供了一份 PDF，说明如何将其同时存储到文件共享中。

![](img_066.webp)

![](img_067.webp)

每个会话日志文件中都包含登录时间统计信息。

![](img_068.webp)
