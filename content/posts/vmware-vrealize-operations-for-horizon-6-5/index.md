---
title: "VMware vRealize Operations for Horizon 6.7.0"
date: 2017-09-29T19:15:40
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Horizon 7", "vRealize Operations", "监控", "VDI"]
series: ["VMware Horizon 7"]
series_order: 10
aliases:
---
💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2020 Feb 28 – 针对 [vRealize Operations for Horizon 6.7.1](https://my.vmware.com/web/vmware/details?productId=924&rPId=38605&downloadGroup=V4H-671-GA) 更新
- 2019 Oct 19 – 针对 [VMware vRealize Operations for Horizon 6.7.0](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-670-GA&productId=924&rPId=38605) 更新整篇文章
- 2019 Aug 11 – 使用 vROps for Horizon – 添加了 Cameron Fore 的 [使用 vROPs for Horizon 进行位置分析](http://cameronfore.com/2019/07/09/location-analysis-using-vrops-for-horizon/) 链接
- 2019 Aug 11 – 使用 vROps for Horizon – 添加了 Cameron Fore 的 [如何利用 vROPs for Horizon 6.5 中的历史用户报告](http://cameronfore.com/2018/02/13/how-to-leverage-historic-user-reporting-in-vrops-for-horizon-6-5/) 链接
- 2019 Apr 14 – 修补/升级 vROps 设备 – 针对 [VMware vRealize Operations Manager 7.5](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497) 更新
- 2019 Apr 7 – 修补/升级 vROps 设备 – 针对 [VMware vRealize Operations Manager 7.0](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497) 更新
- 2018 Dec 28 – 修补/升级 vROps 设备 – 添加了 [VMware vRealize Operations Manager 6.7.0 安全补丁](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153#product_downloads)
- 2018 Sep 23 – 针对 [vROps for Horizon 6.6.0](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-660-GA&productId=475) 更新安装 Horizon Adapter 章节
  - vROPs 设备现在为 [6.7.0](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153)
- 2018 Jan 7 – 针对 [vROps for Horizon 6.5.1](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-651-GA&productId=706&rPId=20396) 更新安装 Horizon Adapter 章节 – vROPs 设备仍为 6.6.1
- 2017 Dec 16 – 在 Horizon Adapter 许可章节添加了关于 License Groups 的说明。

<a id="planning"></a>

## 规划

vRealize Operations for Horizon 由多个组件组成：

- **vRealize Operations Manager 设备** – 这就是用于监控 vSphere 基础架构的同一个 vROps 设备，因此它可以监控承载 Horizon Agent 的 vSphere 集群。
- **Horizon Adapter for vRealize Operations** – 这是安装在 vROps 设备上的 .pak 文件。Horizon Adapter 从一个或多个 Broker Agent 接收数据。
  - **Broker Agent** 安装在每个 Horizon 机群的 Horizon Connection Server 之上。Broker Agent 从 Horizon Connection Server 收集信息（例如事件数据库），并将数据提供给运行在 vRealize Operations Manager 设备上的 Horizon Adapter。Broker Agent 还可以从 Unified Access Gateway 和 App Volumes 收集数据。
- **vROps Dashboards、Reports 和 Alerts for Horizon** – 这些用于显示 Horizon Adapter 收集的信息。安装 Horizon Adapter .pak 文件会自动导入 Dashboards、Reports 和 Alerts。

Horizon Adapter 和 Broker Agent 应为同一版本。

vROps Horizon 监控解决方案组件有不同版本：

- **vRealize Operations for Horizon Adapter 6.7.0** – Horizon Adapter 6.7.0 支持监控所有 Horizon 7.7.0 及更高版本。其他受支持的组请参见 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&58=&260=)。
  - VMware vRealize Operations for Horizon 6.7.0 支持 vRealize Operations Manager 8.0。
- **vRealize Operations for Horizon Adapter 6.6.0** – Horizon Adapter 6.6.0 支持监控所有 Horizon 7.3.2 及更高版本。其他受支持的组合请参见 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&58=&260=)。
  - VMware vRealize Operations for Horizon 6.6.0 支持 vRealize Operations Manager 7.5、7.0 和 6.7。
- **vRealize Operations Manager 8.0、7.5、7.0 或 6.7.0** – 其他同样受 Horizon Adapter 支持的 vROPs 版本请参见 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&123=&116=)。
  - 2018 年 12 月，VMware 发布了 [vRealize Operations Manager 6.7.0 安全补丁](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153#product_downloads) 以及 [vRealize Operations Manager 7.0 安全补丁](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497)。
  - 仅在安装了 vROps 7.0 安全补丁的情况下，Horizon Adapter 6.6 才支持 vROps 7.0。

vRealize Operations Manager 6.6 及更高版本拥有全新的 HTML5 用户界面，外观与 vRealize Operations Manager 6.5 及更早版本有很大不同，因此需要一篇新文章。旧版 vROps 用户界面和旧版 Horizon Adapter 请参见文章 [vRealize Operations for Horizon 6.4](https://www.carlstalhood.com/vmware-vrealize-operations-for-horizon/)。

vRealize Operations for Horizon 附带两种许可：

- **vRealize Operations Manager Enterprise** 许可 – 支持对 Horizon 工作负载进行 vSphere 监控。该许可不授权对非 Horizon 工作负载进行 vSphere 监控。
- **vRealize Operations for Horizon Adapter** 许可 – 允许 Horizon Adapter 从 Horizon Broker Agent 收集特定数量 Horizon Agent 机器的数据。Horizon 7 Enterprise 许可也可用于为 Adapter 授权。

VMware 博客文章 [Introducing the vRealize Operations Sizing Tool](https://blogs.vmware.com/management/2019/03/introducing-the-vrealize-operations-sizing-tool.html) 和 [https://vropssizer.vmware.com/sizing-wizard/choose-installation](https://vropssizer.vmware.com/sizing-wizard/choose-installation)。

![](img_001.webp)

VMware 2093783 [vRealize Operations Manager Sizing Guidelines](https://kb.vmware.com/s/article/2093783?lang=en_US)：

![](img_002.webp)

vRealize Operations Manager 6.6 及更高版本新功能描述链接：

- Kyle Jenner [vRealize Operation Manager 6.6 Announcement](http://www.vjenner.com/2017/06/vrealize-operation-manager-6-6-announcement/)：
  - 全新的 HTML5 用户界面
  - 新的“Getting Started”仪表板可帮助您按角色（如“Operations”、“Performance Troubleshooting”和“Configuration and Compliance”）导航到正确的仪表板。
  - 开箱即用的 vSAN 集成
  - 开箱即用的 vRealize Log Insight 集成
  - 开箱即用的 vRealize Automation (vRA) 和 vRealize Business Cloud (vRBC) 集成
  - 自动化工作负载均衡
- Sunny Dua [Part 2 – Introduction to vRealize Operations Manager 6.6 User Interface](http://vxpresss.blogspot.com/2017/06/part-2-introduction-to-vrealize.html)
- VMware 博客文章 [vRealize Operations 6.6 Dashboard Palooza](https://blogs.vmware.com/management/2017/07/vrealize-operations-6-6-dashboard-palooza.html)：26 个视频介绍新的“Getting Started”仪表板以及 vROps 6.6 中包含的其他开箱即用内容
- VMware 博客文章 [vRealize Operations 6.6: “I’m too sexy for my skin!”](https://blogs.vmware.com/management/2017/06/vrealize-operations-6-6-im-sexy-skin.html)
- Simon Eady [#vROps Webinar Series 2017 – Part 3 – What’s New with vROps 6.6](https://www.definit.co.uk/2017/07/vrops-webinar-series-2017-part-3-whats-new-with-vrops-6-6/) – 1.5 小时视频

如果您有 Log Insight，还有一个适用于 Horizon View 的 Content Pack。请参见 VMware 博客文章 [Horizon View Content pack for vRealize Log Insight](https://blogs.vmware.com/management/2017/10/horizon-view-content-pack-vrealize-log-insight.html)

![](img_003.webp)

<a id="deployappliance"></a>

## 部署新的 vROps 设备

如果您要升级现有 vROps 设备，请跳到“修补/升级设备”章节。

对于新安装的 vROps，请下载以下内容：

1. 参见 [VMware 产品互操作性矩阵](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&123=&116=)，以确定哪些 vROPs 和 Horizon Adapter 组合与您的 Horizon 版本兼容。另请参见 [6.7.1 Adapter 发行说明](https://docs.vmware.com/en/VMware-vRealize-Operations-for-Horizon/6.7/rn/VMware-vRealize-Operations-for-Horizon-671-Release-Notes.html)。
   - 6.7.1 Adapter 支持 VMware Horizon 7.7 或更高版本
   - 6.7.1 Adapter 需要 vRealize Operations Manager 8.0 或更高版本
   - 6.7.1 Adapter 支持 VMware App Volumes 2.14.8 至 2.18
   - 6.7.1 Adapter 支持 VMware Unified Access Gateway 3.6 及更高版本
2. 如果使用 vRealize Operations Manager for Horizon 6.7.1，则从 [vRealize Operations Manager for Horizon 6.7.0](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-670-GA&productId=924&rPId=38605) 下载页面下载 vRealize Operations Manager 8.0。

   ![](img_004.webp)

3. 如果使用 vRealize Operations Manager for Horizon 6.6.0，请下载 [vRealize Operations Manager 7.5 – Appliance installation](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-750&productId=875&rPId=32117)。

   ![](img_005.webp)

4. 如果使用 vROps 7.0，请转到 [VMware vRealize Operations Manager 7.0.0 下载页面](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497) 并下载安全补丁。它是顶部名为 **vRealize Operations Manager – Virtual Appliance Security Patch**、日期为 2018-12-18 的条目。

   ![](img_006.webp)

  - 或者，如果使用 vROps 6.7，请转到 [VMware vRealize Operations Manager 6.7.0 下载页面](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153#product_downloads) 并下载安全补丁。它是顶部名为 **vRealize Operations Manager – Virtual Appliance upgrade**、日期为 2018-12-18 的条目。

    ![](img_007.webp)

要部署新的 vROps 设备：

1. 在 vSphere Web Client 中，导航到某个 Cluster，右键单击它，然后单击 **Deploy OVF Template**。

   ![](img_008.webp)

2. 在 *Select an OVF template* 页面，选择 **Local file**，浏览到 vRealize Operations Manager .ova 文件，然后单击 **Next**。

   ![](img_009.webp)

   ![](img_010.webp)

   ![](img_011.webp)

   ![](img_012.webp)

3. 在 *Select a name and folder* 页面，为 VM 命名，然后单击 **Next**。
4. 在 *Select a compute resource* 页面，选择一个集群，然后单击 **Next**。
5. 在 *Review details* 页面，单击 **Next**。

   ![](img_013.webp)

   ![](img_014.webp)

   ![](img_015.webp)

6. 在 *License Agreements* 页面，勾选 **I accept all license agreements** 旁的复选框，然后单击 **Next**。

   ![](img_016.webp)

7. 在 *Configuration* 页面，选择一种规格，然后单击 **Next**。

   ![](img_017.webp)

8. 在 *Select Storage* 页面，选择 **Thin Provision**，选择数据存储，然后单击 **Next**。
9. 在 *Select networks* 页面，选择端口组，然后单击 **Next**。
10. 在 *Customize template* 页面：
  1. 选择时区。

     ![](img_018.webp)

  2. 输入设备的 IP 地址信息。

     ![](img_019.webp)

     ![](img_020.webp)

11. 然后单击 **Next**。
12. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_021.webp)

    ![](img_022.webp)

    ![](img_023.webp)

<a id="createcluster"></a>

## 创建 vROps 集群

如果您要升级现有 vROps 设备，请跳到“修补/升级设备”章节。

1. 打开新的 vROps 虚拟设备电源。

   ![](img_024.webp)

2. 等待设备启动。

   ![](img_025.webp)

   ![](img_026.webp)

3. 使用浏览器访问 **https://IPAddress/admin**。如果看到 **Service unavailable** 消息，请等待几分钟然后重试。

   ![](img_027.webp)

4. 在页面底部，单击 **New Installation**。

   ![](img_028.webp)

5. 在 *Getting Started* 页面，单击 **Next**。

   ![](img_029.webp)

   ![](img_030.webp)

6. 在 *Set Administrator Password* 页面，根据列出的要求输入密码。单击 **Next**。

   ![](img_031.webp)

   ![](img_032.webp)

7. 在 *Choose Certificate* 页面，您可以上传 PEM 证书。

   ![](img_033.webp)

   ![](img_034.webp)

  1. 证书文件必须具有 .pem 扩展名。不接受任何其他扩展名。
  2. 确保证书文件同时包含证书和密钥文件，并合并为单个文件。
  3. 如果存在中间证书颁发机构，请将其添加到 PEM 文件中。CA 证书放在服务器证书下方。

     ![](img_035.webp)

8. 完成后单击 **Next**。
9. 在 *Deployment Settings* 页面：
  1. 输入主节点的名称。
  2. 输入 NTP Server Address，然后单击 **Add**。
10. 然后单击 **Next**。

    ![](img_036.webp)

    ![](img_037.webp)

11. 在 vRealize Operations Manager 8.0 及更高版本中，您可以选择 **Availability Mode**。单击 **Next**。

    ![](img_038.webp)

12. 在 **Add Nodes** 页面，您可以选择添加 Remote Collector 节点。完成后单击 **Next**。

    ![](img_039.webp)

    ![](img_040.webp)

13. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_041.webp)

    ![](img_042.webp)

<a id="startcluster"></a>

## 启动集群

1. 在 **https://IPAddress/admin** 页面，单击标有 **Start vRealize Operations Manager** 的按钮。

   ![](img_043.webp)

   ![](img_044.webp)

2. 单击 **Yes**。这需要几分钟时间。

   ![](img_045.webp)

   ![](img_046.webp)

3. 使用 **admin** 账户登录设备。

   ![](img_047.webp)

4. 在 *Welcome* 页面，单击 **Next**。

   ![](img_048.webp)

5. 在 *Accept EULA* 页面，勾选 **I accept the terms** 旁的复选框，然后单击 **Next**。

   ![](img_049.webp)

6. 在 *Enter Product License Key* 页面，输入 vRealize Operations Manager for Horizon 许可密钥，单击 **Validate License Key**，然后单击 **Next**。注意：Horizon Adapter 有单独的许可，稍后会输入。

   ![](img_050.webp)

7. 在 *Customer Experience Improvement Program* 页面，做出选择，然后单击 **Next**。

   ![](img_051.webp)

8. 在 *Ready to Complete* 页面，单击 **Finish**。

   ![](img_052.webp)

<a id="patch"></a>

## 修补/升级 vROps 设备

#### 下载补丁

要修补 vROps 设备，请从 vROps 下载页面下载最新补丁。

vROps Manager 6.7 或 vROps Manager 7.0 的 vROps 安全补丁是 Horizon Adapter 6.6.0 所必需的。vROps 7.5 没有安全补丁。

1. 转到 [VMware vRealize Operations Manager 7.0.0 下载页面](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497) 或 [VMware vRealize Operations Manager 6.7.0 下载页面](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153#product_downloads)。
2. 下载安全补丁。它是顶部名为 **vRealize Operations Manager – Virtual Appliance Security Patch**、日期为 2018-12-18 的条目。您将在升级 vROps 之后安装此补丁。

   ![](img_006.webp)

#### 下载版本升级

如果您要从较旧版本升级 vROps，请下载以下内容：

1. 转到 [VMware vRealize Operations 8.0](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-800&productId=940&rPId=38341) 下载页面、[VMware vRealize Operations Manager 7.5](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-750&productId=875&rPId=32117) 下载页面、[VMware vRealize Operations Manager 7.0.0](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-700&productId=788&rPId=26497) 下载页面或 [VMware vRealize Operations Manager 6.7.0](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-670&productId=735&rPId=22153#product_downloads) 下载页面。
2. 下载 **Upgrade Assessment Tool**。

   ![](img_053.webp)

   ![](img_054.webp)

   ![](img_055.webp)

3. 对于 vRealize Operations Manager 7.5 及更早版本，请下载 **Virtual Application Operating System upgrade**。您需要先安装此补丁。vRealize Operations Manager 8.0 不再单独提供 Operating System upgrade 下载。

   ![](img_056.webp)

   ![](img_057.webp)

4. 下载 **Virtual Appliance upgrade**。您将在升级操作系统之后安装此升级。

   ![](img_058.webp)

   ![](img_059.webp)

   ![](img_060.webp)

5. 对于 vROps 7.0，请下载安全补丁。它是顶部名为 **vRealize Operations Manager – Virtual Appliance Security Patch**、日期为 2018-12-18 的条目。您将在 vROps 升级之后安装此补丁。

   ![](img_006.webp)

#### 安装补丁或升级 vROps

执行以下操作以升级 vROps 设备或安装补丁。您可能需要多次执行此过程才能完成升级。另请参见 Brandon Lee [Upgrade to VMware vRealize Operations Manager 7.5](https://www.virtualizationhowto.com/2019/04/upgrade-to-vmware-vrealize-operations-manager-7-5/)。

1. 使用浏览器访问 **https://vROpsIP/admin**，并以 **admin** 身份登录。

   ![](img_061.webp)

2. 在左侧，切换到 **Software Update** 页面。
3. 在右侧，单击 **Install a Software Update**。

   ![](img_062.webp)

4. 单击 **Browse**，浏览到从 vmware.com 下载的升级或 Security Patch .pak 文件。

   ![](img_063.webp)

5. 如果要从较旧版本的 vROps 升级，则必须按特定顺序安装多个 .pak 文件：
  1. 从 **Upgrade Assessment Tool** 开始，即名为 APUAT 的文件。

     ![](img_064.webp)

     ![](img_065.webp)

     ![](img_066.webp)

  2. 对于 vRealize Operations Manager 7.5 及更早版本，升级 **operating system**，即名称中包含 **VA-OS** 的文件。vRealize Operations Manager 8.0 及更高版本不需要此步骤。

     ![](img_067.webp)

     ![](img_068.webp)

  3. 然后安装名称中包含 **VA** 但不包含 **OS** 的 .pak 文件，以升级 **vROps 虚拟设备**。

     ![](img_069.webp)

     ![](img_070.webp)

     ![](img_071.webp)

  4. 最后，对于 vROps 7.0，安装 **security patch**。

     ![](img_072.webp)

6. 如果您不升级 vROps 版本，且版本为 vROps Manager 6.7 或 7.0，则只需安装 **Security Patch**。

   ![](img_073.webp)

   ![](img_074.webp)

7. 单击 **Upload**。上传和暂存需要一些时间。
  - 升级到 8.0 – 不再需要单独升级操作系统：

    ![](img_075.webp)

    ![](img_076.webp)

  - 升级到 7.5：

    ![](img_077.webp)

    ![](img_078.webp)![](img_079.webp)
  - 升级到 7.0：

    ![](img_080.webp)

8. 单击 **Next**。
  - 升级到 8.0 – 不再需要单独升级操作系统：

    ![](img_081.webp)

    ![](img_082.webp)

  - 升级到 7.5：

    ![](img_083.webp)

    ![](img_084.webp)

    ![](img_085.webp)

  - 升级到 7.0：

    ![](img_086.webp)

9. 在 *End User License Agreement* 页面，勾选 **I accept the terms** 旁的复选框，然后单击 **Next**。

   ![](img_087.webp)

10. 在 *Update Information* 页面，单击 **Next**。
  - 升级到 8.0：

    ![](img_088.webp)

    ![](img_089.webp)

  - 升级到 7.5：

    ![](img_090.webp)

    ![](img_091.webp)

    ![](img_092.webp)

11. 在 **Install Software Update** 页面，单击 **Install**。

    ![](img_093.webp)

12. 安装需要一段时间。

    ![](img_094.webp)

13. 如果您安装了 **Upgrade Assessment Tool**：
  1. 在左侧，单击 **Support**。
  2. 在右侧，切换到名为 **Support Bundles** 的选项卡。

     ![](img_095.webp)

  3. 单击该捆绑包的 Download 按钮。

     ![](img_096.webp)

  4. 解压下载的 .zip 文件。
  5. 转到 **apuat-data\report** 并双击 **index.html**。

     ![](img_097.webp)

  6. 更多信息请参见 VMware 57283 [Using the Upgrade Assessment Tool for vRealize Operations Manager 7.5](https://kb.vmware.com/s/article/67663?lang=en_US)。
14. 某些升级或补丁需要重新启动。

    ![](img_098.webp)

15. 重新启动并再次登录后，**Software Update** 页面显示更新已完成。

    ![](img_099.webp)

    ![](img_100.webp)

    ![](img_101.webp)

16. vROps 7.0 及更高版本可能会提醒您在 **Administrator Settings** 页面设置 **Password Recovery Settings**。

    ![](img_102.webp)

17. 再次单击 **Install a Software Update**，以安装本节前面所述的更多 .pak 文件。

    ![](img_103.webp)

18. 升级 vROps 之后，安装安全补丁。

<a id="vsphereadapter"></a>

## 配置 vSphere Adapter

### vRealize Operations Manager 8.0 及更高版本

1. 使用 **https://vROps_IP/ui** 登录设备。这里使用的是 **ui** 路径，而不是 **admin** 路径。
2. 登录后，在页面顶部单击 **Administration**。
3. 在左侧，展开 **Solutions** 并单击 **Cloud Accounts**。
4. 在右侧，单击 **Add Account**。

   ![](img_104.webp)

5. 在 **Account Types** 页面，单击 **vCenter**。

   ![](img_105.webp)

6. 为 Cloud Account 指定名称。
7. 在 Connect Information 部分，输入 vCenter Server 的地址。
8. 在 **Credential** 字段旁，单击加号图标。

   ![](img_106.webp)

9. 输入 vCenter 凭据并单击 **OK**。

   ![](img_107.webp)

10. 单击 **Test Connection**。

    ![](img_108.webp)

11. 单击 **Accept** 接受证书。

    ![](img_109.webp)

12. 当提示 **Test connection successful** 时，单击 **OK**。

    ![](img_110.webp)

13. 在 **Action Credentials** 字段旁，单击加号图标。

    ![](img_111.webp)

14. 输入 vCenter 凭据，然后单击 **OK**。

    ![](img_112.webp)

15. 您可以选择单击 **Define Monitoring Goals**。

    ![](img_113.webp)

16. 页面顶部有一个名为 **vSAN** 的选项卡，您可以在其中提供备用 vSAN 凭据。

    ![](img_114.webp)

17. 名为 **Service Discovery** 的选项卡需要最新版本的 VMware Tools（例如 11.0.1）。

    ![](img_115.webp)

18. 完成后单击 **Add**。

    ![](img_116.webp)

### vRealize Operations Manager 7.5 及更早版本

1. 使用 **https://vROps_IP/ui** 登录设备。这里使用的是 **ui** 路径，而不是 **admin** 路径。

   ![](img_117.webp)

2. 转到 **Administration > Solutions**。

   ![](img_118.webp)

3. 突出显示 **VMware vSphere** 解决方案。

   ![](img_119.webp)

4. 在窗口下半部分，突出显示 **vCenter Adapter**，然后单击工具栏上的 **Configure** 图标。

   ![](img_120.webp)

5. 在 **Display Name** 字段，为 vCenter 适配器输入名称。
6. 在 **vCenter Server** 字段，输入 vCenter 服务器的地址。
7. 单击绿色加号图标添加凭据。

   ![](img_121.webp)

8. 在 **Manage Credential** 窗口：
  1. 为凭据指定名称。
  2. 输入 vCenter 服务器的凭据。
  3. 单击 **OK**。

     ![](img_122.webp)

9. 回到 **Manage Solution** 窗口，单击 **Test Connection** 链接。

   ![](img_123.webp)

  1. 在 **Review and Accept Certificate** 窗口，单击 **Accept** 接受证书。

     ![](img_124.webp)

  2. 在 **Info** 窗口，单击 **OK** 确认测试成功。

     ![](img_125.webp)

10. 回到 **Manage Solution** 窗口，在右下角单击 **Save Settings**。

    ![](img_126.webp)

  1. 在 **Info** 窗口，单击 **OK** 确认适配器实例已成功保存。

     ![](img_127.webp)

11. 单击 **Close** 关闭 **Manage Solution** 窗口。

    ![](img_128.webp)

12. 注意：vRealize Operations Manager 需要 **四周** 时间来确定动态阈值。

<a id="sson"></a>

## Active Directory 身份验证

1. 在 vRealize Operations Manager 控制台，页面顶部单击 **Administration**。
2. 在左侧，展开 **Access**，然后单击 **Authentication Sources**。

   ![](img_129.webp)

3. 在右侧，单击绿色加号图标。

   ![](img_130.webp)

4. 在 **Source Display Name** 字段，输入显示名称。此名称将显示在登录页面上，如下所示。

   ![](img_131.webp)

5. 从 **Source Type** 下拉列表中选择 **Active Directory**。

   ![](img_132.webp)

6. 在 **Domain/Subdomain** 字段，输入 Active Directory 域的 DNS 名称。
7. 输入 LDAP 绑定服务账户的凭据。
8. 勾选 **Use SSL/TLS** 旁的复选框。

   ![](img_133.webp)

9. 在窗口底部，单击 **Test**。

   ![](img_134.webp)

  1. 在 **Review and Accept Certificate** 窗口，勾选 **Accept this certificate** 旁的复选框，然后单击 **OK**。

     ![](img_135.webp)

  2. 在 **Info** 窗口，单击 **OK** 确认测试成功。

     ![](img_136.webp)

10. 单击 **OK** 关闭 **Add Source for User and Group Import** 窗口。

    ![](img_137.webp)

11. 在左侧，单击 **Access > Access Control**。

    ![](img_138.webp)

12. 在右侧，切换到 **User Groups** 选项卡。

    ![](img_139.webp)

13. 在工具栏中，单击 **Import Group** 图标。

    ![](img_140.webp)

14. 在 *Import User Groups* 页面，确保已选择 Active Directory 源，输入您的 Horizon Administrators 组名称，单击 **Search**，然后选择该组。单击 **Next**。

    ![](img_141.webp)

15. 在 *Roles and Objects* 页面，从 **Select Role** 下拉列表中选择 **Administrator**。
16. 勾选 **Assign this role to the group** 旁的复选框。

    ![](img_142.webp)

17. 勾选 **Allow access to all objects in the system** 旁的复选框。单击 **Finish**。

    ![](img_143.webp)

18. 当警告您将可访问系统中所有 Objects 时，单击 **Yes**。

    ![](img_144.webp)

19. 在右上角，单击人物图标，然后单击 **Log Out**。

    ![](img_145.webp)

20. 将下拉列表更改为 Active Directory 源，并使用 Active Directory 账户登录。

    ![](img_146.webp)

<a id="timeout"></a>

## 会话超时

1. vRealize Operations 网页默认超时时间为 30 分钟。要更改它，请转到 **Administration > Management > Global Settings**。

   ![](img_147.webp)

2. 在标有 **Session Timeout** 的行中，单击铅笔图标。

   ![](img_148.webp)

3. **Session Timeout** 的最大值为 34560。单击 **Save**。

   ![](img_149.webp)

<a id="alerting"></a>

## 警报

1. 在 vRealize Operations 控制台，转到 **Administration > Outbound Settings**。
2. 在右侧，单击绿色加号图标。

   ![](img_150.webp)

3. 从 **Plugin Type** 下拉列表中选择 **Standard Email Plugin**。

   ![](img_151.webp)

4. 为 **Instance** 指定名称。
5. 输入 SMTP 信息
6. 在底部，单击 **Test**。

   ![](img_152.webp)

  1. 在 **Test Connection** 窗口，单击 **OK** 确认测试成功。

     ![](img_153.webp)

7. 然后单击 **Save** 关闭 **Add/Edit Outbound Instance** 窗口。

   ![](img_154.webp)

8. 然后可以转到 **Alerts > Alert Settings > Notification Settings**，并创建通知。

   ![](img_155.webp)

9. 为通知规则指定名称。
10. 对于 *Method*，选择 **Standard Email Plugin** 以及之前创建的出站实例。

    ![](img_156.webp)

11. 输入 **Recipients**。
12. 选择 **Triggers** 和 **Criticality**。单击 **Save**。

    ![](img_157.webp)

<a id="installadapter"></a>

## 在 vROps 上安装 Horizon Adapter PAK 文件

无论是全新安装还是升级，都请下载 vROps for Horizon 组件：

1. 从 [vRealize Operations for Horizon 6.7.1](https://my.vmware.com/web/vmware/details?productId=924&rPId=38605&downloadGroup=V4H-671-GA) 下载页面或 [vRealize Operations for Horizon 6.6.0](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-660-GA&productId=475&rPId=27133) 下载页面，下载 **vRealize Operations for Horizon Adapter**。

   ![](img_158.webp)

   ![](img_159.webp)

2. 在同一页面上，还下载 **vRealize Operations for Horizon Broker Agent 64-Bit**。

   ![](img_160.webp)

   ![](img_161.webp)

要安装或升级 Horizon Adapter：

1. 登录 vRealize Operations 设备网页（**/ui** 路径）。
2. 转到 **Administration > Solutions > Repository**。

   ![](img_162.webp)

   ![](img_163.webp)

3. 在右侧向下滚动，然后单击 **Add/Upgrade** 或单击 **Add a Management Pack**。

   ![](img_164.webp)

   ![](img_165.webp)

4. 在 *Select Solution* 页面，单击 **Browse**。

   ![](img_166.webp)

5. 浏览并选择 Horizon Adapter .pak 文件。

   ![](img_167.webp)

   ![](img_168.webp)

6. 回到 **Add Solution** 向导，单击 **Upload**。

   ![](img_169.webp)

   ![](img_170.webp)

7. 上传完成后，单击 **Next**。

   ![](img_171.webp)

   ![](img_172.webp)

8. 在 *End User License Agreement* 页面，勾选 **I accept the terms** 旁的复选框，然后单击 **Next**。

   ![](img_173.webp)

9. 出现 *Install* 页面并自动开始安装。
10. 安装完成后，在 *Install* 页面单击 **Finish**。

    ![](img_174.webp)

11. 如果您有 NVIDIA GPU，还应安装 [NVIDIA Virtual GPU Management Pack for vRealize Operations](https://marketplace.vmware.com/vsx/solutions/nvidia-virtual-gpu-management-pack-for-vrealize-operations-1-0)。

    ![](img_175.webp)

<a id="adapterlicensing"></a>

## Horizon Adapter 许可

1. 在 vRealize Operations 网页，转到 **Administration > Management > Licensing**。
2. 在右侧，单击绿色加号图标。

   ![](img_176.webp)

3. 在 **Select product or solution** 下拉列表中选择 **VMware Horizon**。
4. 输入 vROps for Horizon 许可密钥，然后单击 **Validate**。注意：您输入的是 Adapter 密钥（或 Horizon 7 Enterprise 密钥），而不是 vRealize Operations Manager 密钥。

   ![](img_177.webp)

5. 单击 **Save** 关闭 **Add License** 窗口。
6. 您可能需要向 **License Groups** 添加对象，详情请参见 VMware Docs 中的 [Associate Horizon Objects with Your vRealize Operations for Horizon License Key](https://docs.vmware.com/en/VMware-vRealize-Operations-for-Horizon/6.6/com.vmware.vrealize.horizon.install/GUID-76EBAA8A-382E-44AB-B221-F30A08A335E4.html)。

   ![](img_178.webp)

<a id="configureadapter"></a>

## 配置 Horizon Adapter

以下是有关 Horizon Adapter 的一些准则：

- 每个 vRealize Operations 设备只能有一个 Horizon 适配器。
- 每个适配器最多可处理 10,000 个虚拟桌面。
- 多个 Horizon 机群可以指向单个 Adapter。

### vRealize Operations Manager 8.0 及更高版本

执行以下操作以创建并配置 Horizon Adapter：

1. 在页面顶部，单击名为 **Administration** 的选项卡。
2. 在左侧，展开 **Solutions**，然后单击 **Other Accounts**。
3. 在右侧，单击标有 **Add Account** 的按钮。

   ![](img_179.webp)

4. 在 **Account Types** 页面，单击名为 **Horizon Adapter** 的按钮。

   ![](img_180.webp)

5. 为 Account 指定 **Name**。
6. 为 **Adapter ID** 指定名称。
7. 在 **Credential** 字段旁，单击加号图标。

   ![](img_181.webp)

8. 输入 **Credential name**。
9. 输入新的密钥。稍后安装 Broker Agent 时将输入此密钥。
10. 单击 **OK**。

    ![](img_182.webp)

11. 单击 **Test Connection**。

    ![](img_183.webp)

12. 当提示 test connection successful 时，单击 **OK**。

    ![](img_184.webp)

13. 在页面底部，单击 **Add**。

    ![](img_185.webp)

### vRealize Operations Manager 7.5 及更早版本

执行以下操作以创建并配置 Horizon Adapter：

1. 在 vRealize Operations Manager 中，回到 **Administration > Solutions > Configuration**。

   ![](img_186.webp)

2. 在右侧上半部分，突出显示 **VMware Horizon** 解决方案。
3. 在右下角，突出显示 **Horizon Adapter** 并单击 **Configure** 图标。

   ![](img_187.webp)

4. 在顶部，突出显示 **Horizon Adapter**。

   ![](img_188.webp)

5. 在底部，为适配器指定 Display Name 和 Adapter ID。
6. 单击绿色加号图标添加凭据。

   ![](img_189.webp)

  1. 为凭据指定名称。
  2. 输入新密码（共享密钥），然后单击 **OK** 关闭 **Manage Credential** 窗口。稍后配置 Broker Agent 时将使用此密码。

     ![](img_190.webp)

7. 回到 **Manage Solution** 窗口，单击 **Test Connection**。

   ![](img_191.webp)

  1. 在 **Info** 窗口，单击 **OK** 确认测试成功。

     ![](img_192.webp)

8. 在右下角，单击 **Save Settings**。

   ![](img_193.webp)

  1. 在 **Info** 窗口，单击 **OK**。

     ![](img_194.webp)

9. 然后单击 **Close** 关闭 **Manage Solution** 窗口。

   ![](img_195.webp)

<a id="ssh"></a>

## 启用 SSH

如果使用 vROps 7.0 及更高版本：

1. 将浏览器指向 vROps 地址的 **/admin** 路径。

   ![](img_196.webp)

2. 在 **System Status** 页面，包含节点的行最右侧有一个用于启用 SSH 的滑块。

   ![](img_197.webp)

   ![](img_198.webp)

   ![](img_199.webp)

3. 通过 SSH 连接到设备，并以 **admin** 身份登录。
4. 当您 **su** 到 root 账户时，初始 root 密码为空（未定义），系统将提示您输入新的 root 密码。

   ![](img_200.webp)

如果使用 vROps Manager 6.7 或更早版本，请参见 VMware 知识库文章 – [Enabling SSH access in vRealize Operations Manager 6.0.x (2100515)](https://kb.vmware.com/s/article/2100515)：

1. 连接到 vRealize Operations Manager 虚拟机控制台。
2. 按 Alt+F1，并以 **root** 身份登录。
   **注意**：默认情况下未配置 root 密码。只需按 <Enter>，系统将提示您输入 root 密码。

   ![](img_201.webp)

3. 运行以下命令启动 SSH 服务：
   `service sshd start`
4. 运行以下命令配置 SSH 自动启动：
   `chkconfig sshd on`

<a id="installbrokeragent"></a>

## 安装 Horizon Broker Agent

仅在一个机群中的一台 Horizon Connection Server 上安装 Broker Agent。

1. 登录到 Horizon 机群中的一台 Horizon Connection Server。
2. 运行已下载的 [VMware-v4vbrokeragent-x86_64-6.7.1-15585151](https://my.vmware.com/web/vmware/details?productId=924&rPId=38605&downloadGroup=V4H-671-GA) 或 [VMware-v4vbrokeragent-x86_64-6.6.0.exe](https://my.vmware.com/web/vmware/details?downloadGroup=V4H-651-GA&productId=706&rPId=20396)。

   ![](img_202.webp)

   ![](img_203.webp)

3. 在 *Welcome to the VMware vRealize Operations for Horizon Broker Agent Setup Wizard* 页面，单击 **Next**。

   ![](img_204.webp)

   ![](img_205.webp)

4. 在 *End-User License Agreement* 页面，勾选 **I accept the terms in the License Agreement** 旁的复选框，然后单击 **Next**。

   ![](img_206.webp)

5. 在 *Ready to install the Broker Agent* 页面，单击 **Install**。

   ![](img_207.webp)

6. 在 *Completed the VMware vRealize Operations for Horizon Broker Agent Setup Wizard* 页面，单击 **Finish**。

   ![](img_208.webp)

<a id="configurebrokeragent"></a>

## 配置 Horizon Broker Agent

1. 配置工具将在安装后立即出现。或者从开始菜单启动 **vRealize Operations for Horizon Broker Agent Settings**。

   ![](img_209.webp)

2. 在 *Pair Adapter* 页面，输入 vRealize Operations 设备的 IP 地址，端口输入 **3091**，输入适配器密码（之前配置的），然后单击 **Pair**。

   ![](img_210.webp)

3. Broker 配对成功后，单击 **Next**。如果无法配对，请确保在 vRealize Operations 设备上开放了防火墙端口。

   ![](img_211.webp)

4. 在 *Connection Server* 页面，输入 Horizon View 的凭据，然后单击 **Test**。

   ![](img_212.webp)

5. 然后单击 **Next**。

   ![](img_213.webp)

6. 在 *Event DB and Desktop Pool* 页面，输入用于访问 Events 数据库的 SQL 凭据，然后单击 **Test**。

   ![](img_214.webp)

7. 然后单击 **Next**。

   ![](img_215.webp)

8. 在 *Configure App Volumes* 页面，输入 App Volumes 信息，然后单击 **Test**。单击加号图标将其添加到列表。然后单击 **Next**。

   ![](img_216.webp)

9. 在 *Monitor Unified Access Gateway* 页面，输入设备名称，输入 UAG IP，端口输入 **9443**，输入 **admin** 凭据，然后单击 **Test**。

   ![](img_217.webp)

10. 单击加号图标将 Unified Access Gateway 设备添加到列表。然后单击 **Next**。

    ![](img_218.webp)

11. 在 *Intervals and Timeouts* 页面，单击 **Next**。

    ![](img_219.webp)

12. 在 *Logging* 页面，单击 **Next**。

    ![](img_220.webp)

13. 在 *Broker Agent Service* 页面，单击 **Start**。然后单击 **Next**。

    ![](img_221.webp)

14. 在 *Ready to Complete* 页面，单击 **Finish**。

    ![](img_222.webp)

15. 在 vRealize Operations Web 控制台（**/ui**）中，从 **Dashboards** 页面可以查看 **Horizon Adapter Self Health** 仪表板，以验证适配器和 Broker Agent 是否正常运行。

    ![](img_223.webp)

<a id="usevropsforhorizon"></a>

### 使用 vROps for Horizon

Cameron Fore 在 [Location analysis using vROPs for Horizon](http://cameronfore.com/2019/07/09/location-analysis-using-vrops-for-horizon/) 中介绍了如何按分支机构位置创建 Custom Groups，并报告（super metric）每个位置的平均延迟。

![](img_224.webp)

Cameron Fore 在 [How to leverage Historic User Reporting in vROPs for Horizon 6.5](http://cameronfore.com/2018/02/13/how-to-leverage-historic-user-reporting-in-vrops-for-horizon-6-5/) 中提供了一个用于显示 Horizon 用户历史的仪表板。

![](img_225.webp)

### 相关页面

- 返回 [VMware Horizon 7](https://www.carlstalhood.com/vmware-horizon-7/)
