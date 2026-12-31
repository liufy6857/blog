---
title: "VMware vRealize Operations for Horizon 6.4"
date: 2015-12-12T16:47:29
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "vRealize Operations", "监控", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 6
aliases:
---
本文适用于 6.4 及更早版本。请参阅 [vRealize Operations for Horizon 6.5](https://www.carlstalhood.com/vmware-vrealize-operations-for-horizon-6-5/) 及更高版本。

- 规划
- 下载文件
- 部署 vROps 设备
  - 创建集群
  - 启动集群
  - 为设备打补丁/升级
- 配置 vSphere 适配器
  - vSphere SSON
  - 会话超时
  - 告警
- 安装 Horizon Adapter 6.4 PAK 文件
  - Operations for Horizon 许可
  - 配置 Horizon 适配器
  - 启用 SSH
  - Horizon Adapter 的设备防火墙
- 安装 Horizon Broker Agent 6.4
  - 配置 Horizon Broker Agent
- Desktop Agent 6.4

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="planning"></a>

## 规划

[新功能：VMware vRealize Operations 6.5](https://www.vmware.com/products/vrealize-operations/whats-new.html)：

- Log Insight 集成
- vRealize Business for Cloud 集成
- 自动升级客户机内的 End Point Operations 代理
- 更高的可扩展性
- 与其他平台连接（例如 Slack）的 Webhook

VMware 博客文章 [VMware vRealize Operations for Horizon and Published Applications 6.4, Part 1: What's New](https://blogs.vmware.com/euc/2016/12/vmware-vrealize-operations-horizon-published-applications-6-4-part-1-whats-new.html)：在此版本中，你将看到以下功能：

- [**App Volumes**](https://blogs.vmware.com/euc/2017/01/vmware-vrealize-operations-horizon-7-published-applications-6-4-part-2-monitor-app-volumes-view-access-point.html) – 监控用户登录过程中 AppStack 的挂载时间。![](img_001.webp)
- **应用程序使用情况** – 报告谁在何时使用了哪些应用程序，适用于 RDSH 应用程序和桌面，也适用于虚拟桌面。
- [**应用程序 CPU 与内存使用情况报告**](https://blogs.vmware.com/euc/2017/03/vmware-vrealize-operations-horizon-published-applications-6-4-part-4-memory-usage-support-enhancements.html) – 在 vROps 中配置 Horizon 适配器以监视特定的进程。

  ![](img_002.webp)

  ![](img_003.webp)

- [**应用程序崩溃告警**](https://blogs.vmware.com/euc/2017/02/vmware-vrealize-operations-horizon-published-applications-6-4-part-3-application-crash-alerts-dashboard-root-cause-analysis.html) – 在应用程序崩溃时通知管理员。![](img_004.webp)
- [**根因分析仪表板**](https://blogs.vmware.com/euc/2017/02/vmware-vrealize-operations-horizon-published-applications-6-4-part-3-application-crash-alerts-dashboard-root-cause-analysis.html) – 快速定位导致用户问题的原因。

  ![](img_005.webp)

- [**Cloud Pod Architecture**](https://blogs.vmware.com/euc/2017/01/vmware-vrealize-operations-horizon-7-published-applications-6-4-part-2-monitor-app-volumes-view-access-point.html) – 快速识别托管某个用户或会话的 Pod 以及 Pod 主机。![](img_006.webp)
- [**Access Point**](https://blogs.vmware.com/euc/2017/01/vmware-vrealize-operations-horizon-7-published-applications-6-4-part-2-monitor-app-volumes-view-access-point.html) – 就 Access Point 容量向管理员发出告警。![](img_007.webp)

[vROps Webinar Series 2016 – Part 12 – What's New with vROps 6.4](https://www.youtube.com/watch?v=nwx2AWTFtlU) – 时长 1 小时 13 分钟的 YouTube 视频。

![](img_008.webp)

VMware Blogs 上的 [vRealize Operations 6.3: What's New, Hint it just got even better](https://blogs.vmware.com/management/2016/08/vrealize-operations-6-3-whats-new.html) 包含 vROps 6.3 新功能的截图。

![](img_009.webp)

VMware 2146615 [vRealize Operations Manager 6.3 Sizing Guidelines](https://kb.vmware.com/s/article/2146615)：

![](img_010.webp)

<a id="download"></a>

## 下载文件

1. 下载 [vRealize Operations Manager 6.4](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-640-GA&productId=654&rPId=17082) 设备，该设备列在 vROps for Horizon 下载页面上。或者下载 [vRealize Operations Manager 6.5](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-650&productId=568) 设备。[VMware 的产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&123=&116=) 表明这两个版本均兼容。

   ![](img_011.webp)

   ![](img_012.webp)

2. 转到 [vRealize Operations for Horizon 6.4](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-640-GA&productId=654&rPId=17082) 的下载页面。
3. 下载 **vRealize Operations for Horizon Adapter**。

   ![](img_013.webp)

4. 下载 **vRealize Operations for Horizon Broker Agent 64-Bit**。

   ![](img_014.webp)

5. 下载 **vRealize Operations for Horizon Desktop Agent**。

   ![](img_015.webp)

<a id="deployappliance"></a>

## 部署设备

1. 在 vSphere Web Client 中，导航到 vCenter 对象，右键单击它，然后单击 **Deploy OVF Template**。

   ![](img_016.webp)

2. 在 *Select Source* 页面中，选择 **Local file**，浏览到 [vRealize Operations 6.4](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-640-GA&productId=654&rPId=17082) .ova 文件或 [vRealize Operations 6.5](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-650&productId=568) .ova 文件，然后单击 **Next**。

   ![](img_017.webp)

3. 在 *Review details* 页面中，单击 **Next**。

   ![](img_018.webp)

   ![](img_019.webp)

4. 如果看到 *Accept EULAs* 页面，单击 **Accept**，然后单击 **Next**。

   ![](img_020.webp)

5. 在 *Select name and folder* 页面中，输入设备的名称，选择一个文件夹，然后单击 **Next**。

   ![](img_021.webp)

6. 如果看到 *Deployment Configuration* 页面，选择一种大小，然后单击 **Next**。

   ![](img_022.webp)

7. 在 *Select a resource* 页面中，选择一个集群，然后单击 **Next**。

   ![](img_023.webp)

8. 在 *Storage* 页面中，选择 Thin Provision，选择一个数据存储，然后单击 **Next**。

   ![](img_024.webp)

9. 在 *Setup networks* 页面中，选择一个端口组，然后单击 **Next**。

   ![](img_025.webp)

10. 在 *Customize template* 页面中，选择一个时区。

    ![](img_026.webp)

11. 展开 **Networking Properties**。
12. 输入设备的 IP 地址信息。你也可以指定时区。然后单击 **Next**。

    ![](img_027.webp)

13. 在 *Ready to Complete* 页面中，勾选 **Power on after deployment** 旁边的复选框，然后单击 **Finish**。

    ![](img_028.webp)

    ![](img_029.webp)

<a id="createcluster"></a>

## 创建集群

1. 打开新虚拟设备的电源。

   ![](img_030.webp)

2. 等待设备启动。

   ![](img_031.webp)

3. 使用浏览器访问 **https://IPAddress/admin**。如果看到 Service unavailable 消息，等待几分钟后重试。

   ![](img_032.webp)

4. 你可能还会看到此消息。请重试。

   ![](img_033.webp)

5. 在页面底部，单击 **New Installation**。

   ![](img_034.webp)

6. 在 *Getting Started* 页面中，单击 **Next**。

   ![](img_035.webp)

7. 在 *Set Administrator Password* 页面中，根据列出的要求输入密码。单击 **Next**。

   ![](img_036.webp)

8. 在 *Choose Certificate* 页面中，你可以上传 PEM 证书。

   ![](img_037.webp)

   证书文件必须使用 .pem 扩展名。它不接受任何其他扩展名。此外，请确保证书文件同时包含证书和密钥文件。如果有中间证书颁发机构，请将它们添加到 PEM 文件中。完成后单击 **Next**。

   ![](img_038.webp)

9. 在 *Deployment Settings* 页面中，输入主节点的名称。
10. 输入 NTP 服务器地址并单击 **Add**。然后单击 **Next**。

    ![](img_039.webp)

11. 在 *Ready to Complete* 页面中，单击 **Finish**。

    ![](img_040.webp)

<a id="startcluster"></a>

## 启动集群

1. 在 **https://IPAddress/admin** 页面中，单击 **Start vRealize Operations Manager**。

   ![](img_041.webp)

2. 单击 **Yes**。这将需要几分钟时间。

   ![](img_042.webp)

3. 登录到设备。

   ![](img_043.webp)

4. 在 *Welcome* 页面中，单击 **Next**。

   ![](img_044.webp)

5. 在 *Accept EULA* 页面中，勾选 **I accept the terms** 旁边的复选框，然后单击 **Next**。

   ![](img_045.webp)

6. 在 *Enter Product License Key* 页面中，输入 vRealize Operations 许可证密钥，单击 **Validate License Key**，然后单击 **Next**。注意：vROps for Horizon 有单独的许可证，将在稍后输入。

   ![](img_046.webp)

7. 在 *Customer Experience Improvement Program* 页面中，做出选择，然后单击 **Next**。

   ![](img_047.webp)

8. 在 *Ready to Complete* 页面中，单击 **Finish**。

   ![](img_048.webp)

<a id="patch"></a>

## 为设备打补丁/升级

1. 从 [vRealize Operations 6.4 下载页面](https://my.vmware.com/web/vmware/info/slug/infrastructure_operations_management/vmware_vrealize_operations/6_4) 或 [vRealize Operations 6.5 下载页面](https://my.vmware.com:443/oam/server/obrareq.cgi?encquery%3D9UU6dAcVXriW2qQzyOTViOTA2AZl%2B5R47kvM3%2BGpj1SdpYL8ABWw%2FPow32118zp25vwZXj52ewvldoq0bI4O%2FDyJ2sAgNqrRNtkKDO6ffyEtTqPv5bWlbq9wKi3zS9S8zaqbJhZryWXovxDpdkocLnrjkrM3diIeECsRmO9izZSZRfOA5brZK4zncF3Ng7MnWVl4etysC4w4zY7RqW2xrhe5FmXFHtP7I0i8sUPlrZADWexhtp7YtHpOSeOl%2Fu8bi2aD6f393RD3oEFIqx5UsSKIrQk5gXb6GsWX1MeCSmchdMIAEjKIBtejw%2F08tdym%20agentid%3Dweb-prod-wg-sso-vip%20ver%3D1%20crmethod%3D2) 下载 Upgrade Pack 或 Hot Patch。
2. 使用浏览器访问 **https://vROpsIP/admin**，并以 **admin** 登录。

   ![](img_049.webp)

3. 在左侧，切换到 **Software Update** 页面。
4. 在右侧，单击 **Install a Software Update**。

   ![](img_050.webp)

5. 单击 **Browse**，浏览到从 [vmware.com](https://my.vmware.com/web/vmware/info/slug/infrastructure_operations_management/vmware_vrealize_operations/6_4) 下载的升级包或 Hot Patch 的 .pak 文件。你必须先升级操作系统（.pak 文件名中包含 VA-OS），然后再升级 vRealize Operations Manager（文件名中不包含 OS）。

   ![](img_051.webp)

6. 单击 **Upload**。

   ![](img_052.webp)

   ![](img_053.webp)

7. 单击 **Next**。

   ![](img_054.webp)

   ![](img_055.webp)

8. 在 *End User License Agreement* 页面中，勾选 **I accept the terms** 旁边的复选框，然后单击 **Next**。

   ![](img_056.webp)

9. 安装开始。

   ![](img_057.webp)

10. 重启并再次登录后，**Software Update** 页面显示更新已完成。

    ![](img_058.webp)

    ![](img_059.webp)

11. 升级操作系统和 vROps 后，**System Status** 页面应显示版本 6.4.0.4276418。

    ![](img_060.webp)

<a id="vsphereadapter"></a>

## 配置 vSphere 适配器

1. 登录到设备。
2. 转到 **Administration > Solutions**。

   ![](img_061.webp)

3. 突出显示 VMware vSphere Solution，然后单击工具栏中的 **Configure** 按钮。

   ![](img_062.webp)

4. 在 *Configure adapters* 页面中，突出显示 **vCenter Adapter**。
5. 在底部，输入 vCenter 适配器的名称。
6. 输入 vCenter 服务器的地址。
7. 单击加号图标添加 Credential。

   ![](img_063.webp)

8. 输入 vCenter 服务器的凭据，然后单击 **OK**。

   ![](img_064.webp)

9. 单击 **Test Connection**。

   ![](img_065.webp)

10. 单击 **OK** 接受证书。

    ![](img_066.webp)

11. 单击 **OK** 确认测试成功。

    ![](img_067.webp)

12. 完成后单击 **Save Settings**。

    ![](img_068.webp)

13. 单击 **OK** 确认适配器实例已成功保存。

    ![](img_069.webp)

14. 单击 **Close**。

    ![](img_070.webp)

15. 注意：vRealize Operations 需要 **四周** 时间来确定动态阈值。
16. 可以从 VMware Solution Exchange 下载其他适配器 – https://solutionexchange.vmware.com/store![](img_071.webp)![](img_072.webp)

<a id="sson"></a>

## vSphere SSON

1. 在 vRealize Operations 控制台中，转到 **Administration > Authentication Sources**。
2. 在右侧，单击绿色加号图标。

   ![](img_073.webp)

3. 输入显示名称。
4. 从 *Source Type* 下拉列表中选择 **SSO SAML**。
5. 输入 Platform Services Controller 的 FQDN。
6. 输入一个位于 Single Sign-on Admins 组中的账户的凭据。
7. 选择 **Grant administrator role to vRealize Operations Manager for future configuration**。
8. 单击 **Test**。

   ![](img_074.webp)

9. 勾选 **Accept this** **Certificate** 复选框，然后单击 **OK**。

   ![](img_075.webp)

10. 单击 **OK** 确认测试成功。

    ![](img_076.webp)

11. 单击 **OK**。
12. *Import User Groups* 向导会自动启动。在 *Import User Groups* 页面中，输入组名称，单击 **Search**，然后选择该组。单击 **Next**。

    ![](img_077.webp)

13. 在 *Roles and Objects* 页面中，从 **Select Role** 下拉列表中选择 **Administrator**。
14. 勾选 **Assign this role to the group** 旁边的复选框。
15. 勾选 **Allow access to all objects in the system** 旁边的复选框。单击 **Finish**。

    ![](img_078.webp)

16. 现在你可以使用 vCenter Single Sign-on 账户登录。

    ![](img_079.webp)

<a id="timeout"></a>

## 会话超时

1. vRealize Operations 网页默认超时时间为 30 分钟。要更改它，转到 **Administration > Global Settings** 并单击铅笔图标。

   ![](img_080.webp)

2. **Session Timeout** 的最大值为 34560。单击 **OK**。

   ![](img_081.webp)

<a id="alerting"></a>

## 告警

1. 在 vRealize Operations 控制台中，转到 **Administration > Outbound Settings**。
2. 在右侧，单击绿色加号图标。

   ![](img_082.webp)

3. 从 **Plugin Type** 下拉列表中选择 **Standard Email Plugin**。
4. 为 **Instance** 指定一个名称。
5. 输入 SMTP 信息并单击 **Test**。

   ![](img_083.webp)

6. 单击 **OK** 确认测试成功。

   ![](img_084.webp)

7. 然后单击 **Save**。

   ![](img_085.webp)

8. 之后你可以转到 **Content > Notifications** 并创建通知。

   ![](img_086.webp)

9. 为规则指定名称。
10. 对于 *Method*，选择 **Standard Email Plugin** 以及你之前创建的实例。
11. 输入收件人。
12. 选择 Triggers 和 Criticality。单击 **Save**。

    ![](img_087.webp)

<a id="installadapter"></a>

## 安装 Horizon Adapter 6.4 PAK 文件

1. 登录到 vRealize Operations 设备的网页。
2. 转到 **Administration > Solutions**。
3. 在右侧，单击绿色加号图标。

   ![](img_088.webp)

4. 在 *Select Solution* 页面中，单击 **Browse**。

   ![](img_089.webp)

5. 浏览到 [VMware-vrops-viewadapter-6.4…pak](https://my.vmware.com:443/oam/server/obrareq.cgi?encquery%3Do4doYrOTE3hTUjuI9OfjpUEvCMGwwWbswr1ET2mYdyCStmHbrq9APDczNSotFEB%2FhufRV0mvD7uEP4IttN7KANR9Iv%2BzGp%2F2PoSxuAlTxtj2Y3%2FEennGc7Nv26qjf144dAcGCJYHDgdmb5zQw%2BBs3OIxxkh7t0cf5xwy8oDKFsWWuVprHyIWuqLzmFHFxvGyfCdANFxjFDhcFwfBAllYFL8klDINdJPFJWL9hhvLSJ6PUgDOfCJXx1LVuiDKHL3oHMRwr3ECBFtwjp9G0z5RnoausUh0l68Op7XJym25oMjlRP93EJ0cz222N4uZMiIW%20agentid%3Dweb-prod-wg-sso-vip%20ver%3D1%20crmethod%3D2) 并选择它。

   ![](img_090.webp)

6. 单击 **Upload**。

   ![](img_091.webp)

7. 单击 **Next**。

   ![](img_092.webp)

8. 在 *End User License Agreement* 页面中，勾选 **I accept the terms** 旁边的复选框，然后单击 **Next**。

   ![](img_093.webp)

9. 安装完成后，在 *Install* 页面中单击 **Finish**。

   ![](img_094.webp)

<a id="adapterlicensing"></a>

## Horizon Adapter 许可

1. 在 vRealize Operations 网页中，转到 **Administration > Licensing**。
2. 在右侧，单击绿色加号图标。

   ![](img_095.webp)

3. 选择 **VMware Horizon**。
4. 输入 vROps for Horizon 许可证密钥并单击 **Validate**。注意：此密钥与 vRealize Operations 密钥不同。

   ![](img_096.webp)

5. 单击 **Save**。

   ![](img_097.webp)

<a id="configureadapter"></a>

## 配置 Horizon 适配器

以下是有关 Horizon 适配器的一些准则：

- 每台 vRealize Operations 设备只能有一个 Horizon 适配器。
- 每个适配器最多可处理 10,000 个虚拟桌面。
- 多个 Horizon Pod 可以指向单个适配器。

按以下步骤创建并配置 Horizon 适配器：

1. 在 vRealize Operations Manager 中，返回 **Administration > Solutions**。
2. 在右侧，突出显示 **VMware Horizon** 适配器，然后单击 **Configure** 图标。

   ![](img_098.webp)

3. 在上半部分，突出显示 **Horizon Adapter**。
4. 在底部，为适配器指定 Display Name 和 Adapter ID。
5. 单击绿色加号图标添加凭据。

   ![](img_099.webp)

6. 为凭据指定名称。输入新密码（共享密钥），然后单击 **OK**。稍后将使用此密码。

   ![](img_100.webp)

7. 单击 **Test Connection**。

   ![](img_101.webp)

8. 单击 **OK** 确认测试成功。

   ![](img_102.webp)

9. 在右下角，单击 **Save** **Settings**。

   ![](img_103.webp)

10. 单击 **OK**。

    ![](img_104.webp)

11. 然后单击 **Close**。

    ![](img_105.webp)

<a id="ssh"></a>

## 启用 SSH

VMware 知识库文章 – [Enabling SSH access in vRealize Operations Manager 6.0.x (2100515)](https://kb.vmware.com/s/article/2100515)：

1. 连接到 vRealize Operations Manager 虚拟机的控制台。
2. 按 Alt+F1，并以 root 身份登录。
   **注意**：默认情况下没有配置 root 密码。
3. 通过运行以下命令启动 SSH 服务：
   `service sshd start`
4. 要将 SSH 配置为自动启动，请运行以下命令：
   `chkconfig sshd on`

<a id="firewall"></a>

## Horizon Adapter 的设备防火墙

1. 使用 SSH 或虚拟机控制台，以 **root** 身份登录到设备的 CLI。
2. 使用 **vi** 编辑文件 **/opt/vmware/etc/vmware-vcops-firewall.conf**。

   ![](img_106.webp)

3. 查找添加了 3091:3094 的 TCPPORTS 行。在该行正下方，添加新行 **TCPPORTS="$TCPPORTS 3099:3101"**。在 **vi** 中，按 **i** 进入插入模式，然后按 **<Esc>** 退出插入模式。

   ![](img_107.webp)

4. 输入 **:wq** 保存文件并退出。

   ![](img_108.webp)

5. 运行 **/etc/init.d/vmware-vcops-firewall restart**。

   ![](img_109.webp)

6. 如果你有早于 6.2 的 vRealize Operations for Horizon Desktop Agent，则需要通过编辑 **properties** 文件启用 TLS 1.0。有关更多信息，请参阅 pubs.vmware.com 上的 [Create an Instance of the Horizon Adapter](http://pubs.vmware.com/v4h62/index.jsp?topic=%2Fcom.vmware.vrealize.horizon.install.doc%2FGUID-3D072998-4D89-4C41-A2CB-0E6089ADF335.html)。
7. 如果你的 Desktop Agent 超过 1,000 个，请参阅 VMware 2096607 [Adjusting the ARP cache on a vRealize Operations Manager remote collector node](https://kb.vmware.com/s/article/2096607)

<a id="installbrokeragent"></a>

## 安装 Horizon Broker Agent

1. 登录到 Pod 中的一台 View Connection Server。每个 Pod 中只在一台 View Connection Server 上安装 Broker Agent。
2. 运行下载的 [VMware-v4vbrokeragent-x86_64-6.4.0.exe](https://my.vmware.com:443/oam/server/obrareq.cgi?encquery%3Do4doYrOTE3hTUjuI9OfjpUEvCMGwwWbswr1ET2mYdyCStmHbrq9APDczNSotFEB%2FhufRV0mvD7uEP4IttN7KANR9Iv%2BzGp%2F2PoSxuAlTxtj2Y3%2FEennGc7Nv26qjf144dAcGCJYHDgdmb5zQw%2BBs3OIxxkh7t0cf5xwy8oDKFsWWuVprHyIWuqLzmFHFxvGyfCdANFxjFDhcFwfBAllYFL8klDINdJPFJWL9hhvLSJ6PUgDOfCJXx1LVuiDKHL3oHMRwr3ECBFtwjp9G0z5RnoausUh0l68Op7XJym25oMjlRP93EJ0cz222N4uZMiIW%20agentid%3Dweb-prod-wg-sso-vip%20ver%3D1%20crmethod%3D2)。

   ![](img_110.webp)

3. 在 *Welcome to the VMware vRealize Operations for Horizon Broker Agent Setup Wizard* 页面中，单击 **Next**。

   ![](img_111.webp)

4. 在 *End-User License Agreement* 页面中，勾选 **I accept the terms** 旁边的复选框，然后单击 **Next**。

   ![](img_112.webp)

5. 在 *Ready to install the Broker Agent* 页面中，单击 **Install**。

   ![](img_113.webp)

6. 在 *Completed the VMware vRealize Operations for Horizon Broker Agent Setup Wizard* 页面中，单击 **Finish**。

   ![](img_114.webp)

<a id="configurebrokeragent"></a>

## 配置 Horizon Broker Agent

1. 安装完成后会立即出现配置工具。或者从开始菜单启动 **vRealize Operations View Broker Agent Settings**。

   ![](img_115.webp)

2. 在 *Pair Adapter* 页面中，输入 vRealize Operations 设备的 IP 地址，将端口输入为 **3091**，输入适配器密码，然后单击 **Pair**。

   ![](img_116.webp)

3. Broker 配对成功后，单击 **Next**。如果此操作不成功，请确保在 vRealize Operations 设备上打开了防火墙端口。

   ![](img_117.webp)

4. 在 *View Connection Server* 页面中，输入 Horizon View 的凭据，然后单击 **Test**。

   ![](img_118.webp)

5. 然后单击 **Next**。
6. 在 *Event DB and Desktop* 页面中，输入访问 Events 数据库的 SQL 凭据，然后单击 **Test**。

   ![](img_119.webp)

7. 然后单击 **Next**。
8. 在 *Configure App Volumes Managers to Monitoring* 页面中，输入 App Volumes 信息并单击 **Test**。单击加号图标将其移至底部。然后单击 **Next**。

   ![](img_120.webp)

9. 在 *Monitor Access Point with Broker Agent* 页面中，输入名称，输入 Access Point IP，将端口输入为 **9443**，输入 **admin** 凭据，然后单击 **Test**。

   ![](img_121.webp)

10. 单击加号图标将 Access Point 设备移至底部。然后单击 **Next**。

    ![](img_122.webp)

11. 在 *Intervals and Timeouts* 页面中，单击 **Next**。

    ![](img_123.webp)

12. 在 *Configure the Logging parameters* 页面中，单击 **Next**。

    ![](img_124.webp)

13. 在 *Broker Agent Service* 页面中，单击 **Start**。然后单击 **Next**。

    ![](img_125.webp)

14. 在 *Review changes* 页面中，单击 **Finish**。

    ![](img_126.webp)

15. 在 vRealize Operations Web 控制台中，从 **Home** 页面可以查看 **Horizon Adapter Self Health** 仪表板，以验证适配器和 Broker Agent 是否正常工作。

    ![](img_127.webp)

    ![](img_128.webp)

<a id="desktopagent"></a>

## Desktop Agent

Desktop Agent 应安装在每台 Horizon Agent 机器上。Horizon 7 Agent 自带 vROps Desktop Agent。如果你运行的不是最新版本的 Horizon 7 Agent，请升级这些机器上的 vROps Desktop Agent。

1. 运行下载的 [vRealize Operations for Horizon Desktop Agent 6.4.0](https://my.vmware.com:443/oam/server/obrareq.cgi?encquery%3Do4doYrOTE3hTUjuI9OfjpUEvCMGwwWbswr1ET2mYdyCStmHbrq9APDczNSotFEB%2FhufRV0mvD7uEP4IttN7KANR9Iv%2BzGp%2F2PoSxuAlTxtj2Y3%2FEennGc7Nv26qjf144dAcGCJYHDgdmb5zQw%2BBs3OIxxkh7t0cf5xwy8oDKFsWWuVprHyIWuqLzmFHFxvGyfCdANFxjFDhcFwfBAllYFL8klDINdJPFJWL9hhvLSJ6PUgDOfCJXx1LVuiDKHL3oHMRwr3ECBFtwjp9G0z5RnoausUh0l68Op7XJym25oMjlRP93EJ0cz222N4uZMiIW%20agentid%3Dweb-prod-wg-sso-vip%20ver%3D1%20crmethod%3D2)（**VMware-v4vdeskopagent-x86_64-6.4.0.exe**）。

   ![](img_129.webp)

2. 在 *Welcome to the VMware vRealize Operations for Horizon Desktop Agent Setup Wizard* 页面中，单击 **Next**。

   ![](img_130.webp)

3. 在 *End-User License Agreement* 页面中，勾选 **I accept the terms in the License Agreement** 旁边的复选框，然后单击 **Next**。

   ![](img_131.webp)

4. 在 *Ready to install the Desktop Agent* 页面中，单击 **Install**。

   ![](img_132.webp)

5. 在 *Completed the VMware vRealize Operations for Horizon Desktop Agent Setup Wizard* 页面中，单击 **Finish**。

   ![](img_133.webp)

6. 如果你转到 **C:\Program Files\VMware\VMware View\Agent\bin** 并查看 **v4pa_agent.exe** 文件的属性，就会看到已安装的 Desktop Agent 版本。**![](img_134.webp)**

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
