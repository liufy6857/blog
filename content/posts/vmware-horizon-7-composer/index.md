---
title: "VMware Horizon 7.13.3 Composer"
date: 2016-03-26T08:02:15
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "Composer", "VDI", "虚拟桌面"]
series: ["VMware Horizon 7"]
series_order: 3
aliases:
---
本文适用于所有 VMware Horizon 7 版本，包括 7.13.3（ESB）。

- 更新日志
- 规划
- SQL Server 准备
- SQL Native Client
- ODBC
- 安装/升级 Horizon Composer
  - 升级后，接受证书
- 管理员权限
- Composer 证书
- SQL 数据库维护

<a id="changelog"></a>

### 更新日志

- 2023 年 3 月 22 日 – 针对 [Horizon Composer 7.13.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新“安装”章节
- 2022 年 3 月 11 日 – 针对 [Horizon Composer 7.13.2](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新“安装”章节
- 2021 年 5 月 27 日 – 针对 [Horizon Composer 7.13.1](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新“安装”章节
- 2020 年 10 月 24 日 – 针对 [Horizon Composer 7.10.3](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_10) 更新“安装”章节
- 2020 年 10 月 16 日 – 针对 [Horizon Composer 7.13](https://my.vmware.com/group/vmware/downloads/info/slug/desktop_end_user_computing/vmware_horizon/7_13) 更新“安装”章节
- 2020 年 6 月 5 日 – 针对 [Horizon Composer 7.10.2](https://my.vmware.com/group/vmware/details?productId=924&rPId=36980&downloadGroup=VIEW-7102-STD) 更新“安装”章节
- 2020 年 3 月 18 日 – 针对 [Horizon Composer 7.12](https://my.vmware.com/web/vmware/details?downloadGroup=VIEW-7120-STD&productId=967&rPId=43132) 更新“安装”章节

<a id="planning"></a>

## 规划

如果您使用即时克隆（Instant Clones），则不需要 Horizon Composer。Composer 仅用于创建链接克隆（Linked Clones）这一较早的方法。不过，即时克隆需要 Horizon Enterprise Edition，因此 Composer 可能是您唯一的选择。

- **Standard Edition 中的即时克隆** – 在 Horizon 7.13 中，Horizon 的所有版本（包括 Standard Edition）都包含即时克隆的许可。Horizon 8 移除了 Composer，因此请立即开始[迁移](https://techzone.vmware.com/resource/modernizing-vdi-new-horizon)到即时克隆。

**vCenter Server** 规划：

- 单个 vCenter Server 可处理 10,000 台虚拟机。然而，这是一个单点故障。VMware 建议每 2,000 或 4,000 台虚拟机使用单独的 vCenter 服务器。更多的 vCenter Server 意味着更多并发的 vCenter 操作，尤其是当您的池配置为 **注销时刷新（Refresh on Logoff）** 时。
  - Horizon 7.2 及更新版本每个 vCenter Server 支持 4,000 台虚拟机。
  - Horizon 7.1 及更早版本每个 vCenter Server 支持 2,000 台虚拟机。
- 每个 ESXi 集群由一个 vCenter Server 管理。
- 不要使用现有的 vCenter 服务器。请为托管 Agent 虚拟机的 vSphere 集群构建单独的 vCenter 服务器。Horizon 许可包含 vCenter 许可，因此没有理由不使用单独的 vCenter 服务器。

**Horizon View Composer** 服务器规划：

- 每个 vCenter Server 都需要自己的 View Composer。它们是一对一的映射关系。
- View Composer 不能安装在 Horizon 7 Connection Server 上。
- 对于 50 个或更多桌面，[VMware 建议 View Composer 配置 4 vCPU 和 8 GB 内存](https://docs.vmware.com/en/VMware-Horizon-7/7.9/horizon-installation/GUID-AF050FEA-5382-4D4A-BB83-24A087FD644B.html)。
- 强烈建议使用受信任的有效证书。

数据库需要一台远程 **SQL Server**：

- vCenter 数据库
- Horizon Composer 数据库
- Horizon Events 数据库
- [支持的 SQL 版本](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#db&260=2483)列在 **VMware Product Interoperability Matrices** 的 **Solution/Database Interoperability** 选项卡中。

<a id="sqlserverprep"></a>

## SQL Server 准备

仅支持 SQL 身份验证。

1. 打开 SQL Server 的属性。

   ![](img_001.webp)

2. 在 **Security** 页面上，确保已启用 SQL Server 身份验证。

   ![](img_002.webp)

3. 为 View Composer 创建一个新的 SQL 数据库。

   ![](img_003.webp)

4. 将其命名为 **VMwareHorizonComposer** 或类似名称。然后切换到 **Options** 页面。

   ![](img_004.webp)

5. 选择所需的 *Recovery model*（恢复模式），再点击 **OK**。

   ![](img_005.webp)

6. View Composer 在远程 SQL 服务器上仅支持 **SQL 身份验证**。展开 **Security**，右键单击 **Logins**，再点击 **New Login** 创建新的 SQL 登录名。

   ![](img_006.webp)

7. 为新账户命名。
8. 选择 **SQL Server authentication**。
9. 为新账户输入密码。
10. 取消勾选 **Enforce password policy** 旁的复选框。
11. 然后切换到 **User Mapping** 页面。

    ![](img_007.webp)

12. 在 **User Mapping** 页面上，为上半部分的 **VMwareHorizonComposer** 勾选 **Map** 复选框。
13. 在下方，勾选 **db_owner** 角色的复选框，然后点击 **OK**。

    ![](img_008.webp)

<a id="sqlnative"></a>

## SQL Native Client

1. 下载 [SQL Native Client (sqlncli.msi)](https://www.microsoft.com/en-us/download/details.aspx?id=50402)。

   ![](img_009.webp)

2. 在 Horizon View Composer 服务器上运行 **sqlncli.msi**。

   ![](img_010.webp)

3. 在 *Welcome to the Installation Wizard for SQL Server 2012 Native Client* 页面，点击 **Next**。

   ![](img_011.webp)

4. 在 *License Agreement* 页面，选择 **I accept**，然后点击 **Next**。

   ![](img_012.webp)

5. 在 *Feature Selection* 页面，点击 **Next**。

   ![](img_013.webp)

6. 在 *Ready to Install the Program* 页面，点击 **Install**。

   ![](img_014.webp)

7. 在 *Completing the SQL Server 2012 Native Client installation* 页面，点击 **Finish**。

   ![](img_015.webp)

<a id="odbc"></a>

## ODBC

1. 在 Horizon View Composer 服务器上，从开始菜单运行 **ODBC** **Data Sources (64-bit)**。

   ![](img_016.webp)

2. 在 **System DSN** 选项卡上，点击 **Add**。

   ![](img_017.webp)

3. 选择 **SQL Server Native Client**，然后点击 **Finish**。

   ![](img_018.webp)

4. 为该 DSN 输入名称 **HorizonComposer**，并输入 SQL 服务器名称。点击 **Next**。

   ![](img_019.webp)

5. 将选项更改为 **With SQL Server authentication**，并输入新的 **ViewComposer** SQL 账户的凭据。然后点击 **Next**。

   ![](img_020.webp)

6. 勾选 **Change the default database** 旁的复选框，并选择 VMwareHorizonComposer 数据库。然后点击 **Next**。

   ![](img_021.webp)

7. 点击 **Finish**。

   ![](img_022.webp)

8. 点击 **OK** 两次。

   ![](img_023.webp)

<a id="install"></a>

## 安装/升级 Composer

1. **升级**可以就地执行。
2. Horizon Composer 7.8 及更新版本支持 **Windows Server 2019**。
3. **不要安装在 Horizon Connection Server 上**：Horizon Composer 不能安装在 Horizon Connection Server 上。Composer 和 Connection Server 必须位于不同的机器上。

   ![](img_024.webp)

4. **为 vCenter 增加内存**：如果您在 Windows vCenter 服务器上安装 Horizon Composer，VMware 建议为该服务器增加 8 GB 内存。参见 VMware 2105261 [Intermittent provisioning issues and generic errors when Composer and vCenter Server are co-installed](https://kb.vmware.com/s/article/2105261)
   1. **vCenter 服务账户**：如果您在 Windows vCenter 服务器上安装 Horizon Composer，请使用安装 vCenter 时所用的同一账户登录。参见 VMware 2017773 [Installing or upgrading View Composer fails with error: The wizard was interrupted before VMware View Composer could be completely installed](https://kb.vmware.com/s/article/2017773)
5. **用于 CRL 检查的 Internet 访问**：如果 Horizon Composer 服务器没有 Internet 访问权限，请参见 VMware 2081888 [Installing Horizon View Composer fails with the error: Error 1920 Service VMware Horizon View Composer (svid) failed to start](https://kb.vmware.com/s/article/2081888)
6. **证书**：如果您现在安装证书，Composer 安装程序将在安装期间提示您选择它。或者，您也可以在之后再替换证书。
7. **下载**：[Horizon 7.13.3 (ESB) Composer](https://customerconnect.vmware.com/downloads/details?downloadGroup=VIEW-7133-STD&productId=1065&rPId=67367)。

   ![](img_025.webp)

8. **安装**：运行下载的 **VMware-viewcomposer-7.13.3.exe**。

   ![](img_026.webp)

9. 在 *Welcome to the Installation Wizard for VMware Horizon 7 Composer* 页面，点击 **Next**。

   ![](img_027.webp)

10. 在 *License Agreement* 页面，选择 **I accept the terms**，然后点击 **Next**。

    ![](img_028.webp)

11. 在 *Destination Folder* 页面，点击 **Next**。

    ![](img_029.webp)

12. 在 *Database Information* 页面，输入 ODBC DSN 的名称。
13. 输入 SQL 账户凭据（不要使用 Windows 账户），然后点击 **Next**。对于远程 SQL 数据库，只有 SQL 账户才能正常工作。该 SQL 账户必须是数据库的 **db_owner**。

    ![](img_030.webp)

14. 出现 *VMware Horizon 7 Composer Port Settings* 页面。如果您已在 Composer 服务器上安装了有效证书，请选择 **Use an existing SSL certificate**，并选择该证书。点击 **Next**。

    ![](img_031.webp)

15. 在 *Ready to Install the Program* 页面，点击 **Install**。

    ![](img_032.webp)

16. 在 *Installer Completed* 页面，点击 **Finish**。

    ![](img_033.webp)

17. 当询问是否重新启动计算机时，点击 **Yes**。

    ![](img_034.webp)

18. 如果遇到安装问题，请参见 VMware 2087379 [VMware Horizon View Composer help center](https://kb.vmware.com/s/article/2087379)

<a id="acceptcertificate"></a>

### 升级后，接受不受信任的证书

如果您升级了 Composer，请转到 Horizon Console 或 Horizon Administrator 并验证证书。理想情况下，Composer 应使用受信任的证书。否则，您可能需要接受不受信任的证书。

在 Horizon Console 7.10 或更新版本中：（向下滚动查看 Horizon Administrator 的说明）

1. 在左侧，展开 **Monitor** 并点击 **Dashboard**。

   ![](img_035.webp)

2. 在右侧标有 **System Health** 的左上角框中，点击 **View**。

   ![](img_036.webp)

3. 在左侧选中 **Components** 的情况下，在右侧切换到名为 **View Composer Servers** 的选项卡。

   ![](img_037.webp)

4. 点击 **Untrusted Certificate** 的链接。

   ![](img_038.webp)

5. 向下滚动并 **Accept** 该证书。

   ![](img_039.webp)

或者在 Horizon Administrator 中：

1. 在左上角，点击 **Dashboard**。
2. 在右侧，展开 **View Composer Servers** 并点击红色的 Composer 服务器。

   ![](img_040.webp)

3. 在 **Untrusted certificate** 旁边，点击 **Verify**。

   ![](img_041.webp)

4. 点击标有 **View Certificate** 的按钮。

   ![](img_042.webp)

5. 在底部，点击标有 **Accept** 的按钮。

   ![](img_043.webp)

<a id="admin"></a>

## 管理员权限

如果 Horizon View Composer 安装在独立服务器上（而非 vCenter 上），Horizon Connection Server 将需要一个在 Horizon View Composer 服务器上具有管理员权限的服务账户。请将您的 Horizon View Composer 服务账户添加到本地 Administrators 组。

![](img_044.webp)

![](img_045.webp)

<a id="cert"></a>

## Composer 证书

1. 打开 MMC 证书管理单元（**certlm.msc**）。
2. 确保您的 Composer 证书私钥可导出。尝试导出证书，并确认 **Yes, export the private key** 是可选择的选项。

   ![](img_046.webp)

   ![](img_047.webp)

3. 停止 **VMware Horizon 7 Composer** 服务。

   ![](img_048.webp)

4. 在证书控制台中，双击您的 Composer 证书。在 **Details** 选项卡上，记下 **Thumbprint**（指纹）。

   ![](img_049.webp)

5. 以管理员身份运行命令提示符

   ![](img_050.webp)

6. 将目录更改为 **C:\Program Files (x86)\VMware\VMware View Composer**。
7. 运行 `sviconfig -operation=replacecertificate -delete=false`。
8. 选择与您之前记下的指纹相匹配的证书。

   ![](img_051.webp)

9. 然后重新启动 **VMware Horizon 7 Composer** 服务。

   ![](img_052.webp)

<a id="sqlmaint"></a>

## SQL 数据库维护

**SQL 密码**：SQL 账户的密码存储在 **C:\Program Files (x86)\VMware\VMware View Composer\SviWebService.exe.config** 中。要更改密码，请运行 **SviConfig ‑operation=SaveConfiguration**，具体说明见 VMware 1022526 [The View Composer service fails to start after the Composer DSN password is changed](https://kb.vmware.com/s/article/1022526)。

**数据库移动**：要将数据库移动到新的 SQL 服务器，您必须卸载 Composer 并重新安装。参见 VMware 2081899 [VMware Horizon View Composer fails to work properly after migrating the Composer database to a new SQL server](https://kb.vmware.com/s/article/2081899)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
