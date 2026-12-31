---
title: "VMware Horizon 6 Composer 配置指南"
date: 2015-09-09T08:32:41
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 6", "Composer", "VDI", "虚拟桌面"]
series: ["VMware Horizon 6"]
series_order: 3
aliases:
---
<a id="planning"></a>

## 规划

**vCenter Server** 规划：

- 单个 vCenter Server 可管理 10,000 台虚拟机。但这也是单点故障。VMware 建议每 2,000 台虚拟机使用独立的 vCenter Server。更多 vCenter Server 意味着更多并发 vCenter 操作，尤其是当桌面池配置为 **Refresh on Logoff**（注销时刷新）时。
- 每个 ESXi 集群由一个 vCenter Server 管理。
- 不要使用现有的 vCenter Server。为承载 Agent 虚拟机的 vSphere 集群部署独立的 vCenter Server。Horizon 许可证包含 vCenter 许可证，因此没有理由不使用独立的 vCenter Server。

**Horizon Composer** 服务器规划：

- 每个 vCenter Server 都需要自己的 View Composer，二者是一对一映射。
- View Composer 不能安装在同一台 Horizon 6 Connection Server 上。
- 配置 2 vCPU、4 GB RAM 的 View Composer 服务器最多可支持 2,000 台虚拟机，每个桌面池最多 1,000 台。
- 配置 4 vCPU、10 GB RAM 的 View Composer 服务器最多可支持 10,000 台虚拟机，每个桌面池最多 2,000 台。

需要使用远程 **SQL Server** 承载以下数据库：

- vCenter 数据库
- Horizon Composer 数据库
- Horizon Events 数据库
- [支持的 SQL 版本](https://pubs.vmware.com/horizon-62-view/topic/com.vmware.horizon-view.installation.doc/GUID-5B2266B8-EA3C-4F49-BABB-2D0B91DE6C1D.html) 列于 pubs.vmware.com。

<a id="sqlserverprep"></a>

## SQL Server 准备

仅支持 SQL 身份验证。

1. 打开 SQL Server 的属性。

   ![](img_001.webp)

2. 在 **Security** 页面上，确保已启用 SQL Server 身份验证。

   ![](img_002.webp)

3. 为 View Composer 创建新的 SQL 数据库。

   ![](img_003.webp)

4. 将其命名为 **VMwareViewComposer** 或类似名称，然后切换到 **Options** 页面。

   ![](img_004.webp)

5. 选择所需的 *Recovery model*（恢复模式），然后单击 **OK**。

   ![](img_005.webp)

6. View Composer 在远程 SQL Server 上仅支持 SQL 身份验证。展开 **Security**，右键单击 **Logins**，然后单击 **New Login** 创建新的 SQL 登录名。

   ![](img_006.webp)

7. 为新账户命名。
8. 选择 **SQL Server authentication**。
9. 为新账户输入密码。
10. 取消选中 **Enforce password policy** 旁边的复选框。
11. 然后切换到 **User Mapping** 页面。

    ![](img_007.webp)

12. 在 **User Mapping** 页面上，勾选 **VMwareViewComposer** 对应的 **Map** 复选框。
13. 在底部勾选 **db_owner** 角色的复选框，然后单击 **OK**。

    ![](img_008.webp)

<a id="dotnet"></a>

## .NET Framework 3.5.1

1. Composer 需要 .NET Framework 3.5.1，而 Windows Server 2012 R2 默认不安装该组件。在 Server Manager 中，打开 **Manage** 菜单并单击 **Add Roles and Features**。

   ![](img_009.webp)

2. 在 *Before You Begin* 页面上，单击 **Next**。

   ![](img_010.webp)

3. 在 *Select installation type* 页面上，单击 **Next**。

   ![](img_011.webp)

4. 在 *Select destination server* 页面上，单击 **Next**。

   ![](img_012.webp)

5. 在 *Select server roles* 页面上，单击 **Next**。

   ![](img_013.webp)

6. 在 *Select features* 页面上，展开 **.NET Framework 3.5 features** 并选择 **.NET Framework 3.5**。单击 **Next**。

   ![](img_014.webp)

7. 在 *Confirm installation selections* 页面上，单击 **Specify an alternate source path**。注意：你需要 Windows Server 2012 R2 安装介质。

   ![](img_015.webp)

8. 输入 Windows Server 2012 R2 介质上 **\sources\sxs** 文件夹的路径，然后单击 **OK**。

   ![](img_016.webp)

9. 然后单击 **Install**。

   ![](img_017.webp)

10. 在 *Results* 页面上，单击 **Close**。

    ![](img_018.webp)

<a id="sqlnative"></a>

## SQL Native Client

1. 在 View Composer 服务器上，运行 [**sqlncli.msi**](https://www.microsoft.com/en-us/download/confirmation.aspx?id=29065#SNAC)。

   ![](img_019.webp)

2. 在 *Welcome to the Installation Wizard for SQL Server 2012 Native Client* 页面上，单击 **Next**。

   ![](img_020.webp)

3. 在 *License Agreement* 页面中，选择 **I accept** 并单击 **Next**。

   ![](img_021.webp)

4. 在 *Feature Selection* 页面上，单击 **Next**。

   ![](img_022.webp)

5. 在 *Ready to Install the Program* 页面上，单击 **Install**。

   ![](img_023.webp)

6. 在 *Completing the SQL Server 2012 Native Client installation* 页面上，单击 **Finish**。

   ![](img_024.webp)

<a id="odbc"></a>

## ODBC

1. 在 View Composer 服务器上，运行 **ODBC** **Data Sources (64-bit)**。

   ![](img_025.webp)

2. 在 **System DSN** 选项卡上，单击 **Add**。

   ![](img_026.webp)

3. 选择 **SQL Server Native Client** 并单击 **Finish**。

   ![](img_027.webp)

4. 为 DSN 输入名称 **ViewComposer**，并输入 SQL Server 名称。单击 **Next**。

   ![](img_028.webp)

5. 将选项更改为 **With SQL Server authentication**，并输入新的 **ViewComposer** SQL 账户凭据。然后单击 **Next**。

   ![](img_029.webp)

6. 勾选 **Change the default database** 旁边的复选框，选择 VMwareViewComposer 数据库。然后单击 **Next**。

   ![](img_030.webp)

7. 单击 **Finish**。

   ![](img_031.webp)

8. 单击 **OK** 两次。

   ![](img_032.webp)

<a id="install"></a>

## 安装 Composer

1. **不要在 Horizon 6 Connection Server 上安装**：View Composer 不能安装在 Horizon 6 Connection Server 上。它们必须是独立的计算机。对于少于 1000 个链接克隆的环境，View Composer 通常安装在 vCenter Server 上。
2. **为 vCenter 增加内存**：如果将 View Composer 安装在 vCenter Server 上，VMware 建议为服务器增加 8 GB RAM。请参阅 VMware 2105261 *[Intermittent provisioning issues and generic errors when Composer and vCenter Server are co-installed](https://kb.vmware.com/s/article/2105261)*
3. **vCenter 服务账户**：如果将 View Composer 安装在 vCenter Server 上，请使用安装 vCenter 时所用的同一账户登录。请参阅 VMware 2017773 *[Installing or upgrading View Composer fails with error: The wizard was interrupted before VMware View Composer could be completely installed](https://kb.vmware.com/s/article/2017773)*
4. **用于 CRL 检查的 Internet 访问**：如果 View Composer 服务器无法访问 Internet，请参阅 VMware 2081888 *[Installing Horizon View Composer fails with the error: Error 1920 Service VMware Horizon View Composer (svid) failed to start](https://kb.vmware.com/s/article/2081888)*
5. **安装**：转到已下载的 [View Composer 6.2.2](https://my.vmware.com/web/vmware/details?productId=529&rPId=9774&downloadGroup=VIEW-622-STD) 并运行 **VMware-viewcomposer-6.2.2.exe**。

   ![](img_033.webp)

6. 在 *Welcome to the Installation Wizard for VMware Horizon 6 Composer* 页面中，单击 **Next**。

   ![](img_034.webp)

7. 在 *License Agreement* 页面中，选择 **I accept the terms** 并单击 **Next**。

   ![](img_035.webp)

8. 在 *Destination Folder* 页面上，单击 **Next**。

   ![](img_036.webp)

9. 在 *Database Information* 页面中，输入 ODBC DSN 的名称。
10. 输入 SQL 账户凭据（不支持 Windows 账户），然后单击 **Next**。对于远程 SQL 数据库，只有 SQL 账户可用。该 SQL 账户必须是数据库的 db_owner。

    ![](img_037.webp)

11. 在 *VMware Horizon 6 Composer Port Settings* 页面上，单击 **Next**。

    ![](img_038.webp)

12. 在 *Ready to Install the Program* 页面上，单击 **Install**。

    ![](img_039.webp)

13. 在 *Installer Completed* 页面上，单击 **Finish**。

    ![](img_040.webp)

14. 当系统提示重启计算机时，单击 **Yes**。

    ![](img_041.webp)

15. 如果遇到安装问题，请参阅 VMware 2087379 *[VMware Horizon View Composer help center](https://kb.vmware.com/s/article/2087379)*

<a id="admin"></a>

## 管理员权限

如果 View Composer 安装在独立服务器上（而非 vCenter 上），Horizon 6 Connection Server 需要一个在 View Composer 服务器上具有管理员权限的服务账户。将您的 View Composer 服务账户添加到本地 Administrators 组。

![](img_042.webp)

<a id="cert"></a>

## Composer 证书

1. 停止 **VMware Horizon 6 Composer** 服务。

   ![](img_043.webp)

2. 打开 MMC Certificates 管理单元。打开由证书颁发机构签名的证书，并在 **Details** 选项卡中记下 **Thumbprint**。

   ![](img_044.webp)

3. 以管理员身份运行命令提示符。

   ![](img_045.webp)

4. 将目录切换到 **C:\Program Files (x86)\VMware\VMware View Composer**。
5. 运行 `sviconfig -operation=replacecertificate -delete=false`。
6. 选择由证书颁发机构签名的证书。使用指纹进行验证。

   ![](img_046.webp)

7. 然后重新启动 **VMware Horizon 6 Composer** 服务。

   ![](img_047.webp)

<a id="sqlmaint"></a>

## SQL 数据库维护

**SQL 密码**：SQL 账户的密码存储在 **C:\Program Files (x86)\VMware\VMware View Composer\SviWebService.exe.config** 中。要更改密码，请运行 **SviConfig ?operation=SaveConfiguration**，详情请参阅 VMware 1022526 *[The View Composer service fails to start after the Composer DSN password is changed](https://kb.vmware.com/s/article/1022526)*。

**数据库迁移**：要将数据库迁移到新的 SQL Server，必须卸载并重新安装 Composer。请参阅 VMware 2081899 *[VMware Horizon View Composer fails to work properly after migrating the Composer database to a new SQL server](https://kb.vmware.com/s/article/2081899)*

### 相关页面

- 返回 [VMware Horizon 6](https://www.carlstalhood.com/vmware-horizon-6/)
