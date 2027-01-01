---
title: "用于 Horizon 7.9 的 VMware vRealize Operations Manager 7.5"
date: 2019-07-17T05:22:16
lastmod: 2019-07-17T05:28:34
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 7", "vRealize Operations", "监控"]
---

Horizon 部署中包含许多动态组件。监控这些动态组件的健康状况和性能对管理员而言始终是一项具有挑战性的工作。vROPs 可帮助管理员以简化的可视化形式提供 Horizon 堆栈及其底层基础设施的健康状况、性能和利用率指标。

本文为您提供有关如何为 Horizon 部署和配置 vROPs 的指导。本文基于 VMware Cloud on AWS (VMC) 上的 Horizon 部署，但与本地 Horizon 部署没有显著差异。

### 面向 Horizon 的 vRealize Operations (vROPs) Manager 架构

![图片](img_001.webp)

[发行说明](https://docs.vmware.com/en/vRealize-Operations-Manager/7.5/rn/vRealize-Operations-Manager-75.html) VMware 文档

[参考架构](https://docs.vmware.com/en/vRealize-Operations-Manager/7.0/vrealize-operations-manager-70-reference-architecture-guide.pdf) VMware 文档

[兼容性指南](https://www.vmware.com/resources/compatibility/search.php) VMware 文档

[规模估算工具](https://blogs.vmware.com/management/2019/03/introducing-the-vrealize-operations-sizing-tool.html) VMware 文档

### 面向 Horizon 的 vROPs 规模估算方法

vROPs 有多种可用的部署模型。找到合适的部署模型始终非常重要。您可以通过[此处](https://vropssizer.vmware.com/sizing-wizard/choose-installation)的链接找到 VMware 发布的规模估算工具。

1. 打开基于 Web 的规模估算工具，选择版本和规模估算指南选项。

![图片](img_002.webp)

2. 填写对象详细信息，然后点击页面右上角的 VIEW RECOMMENDATIONS。

![图片](img_003.webp)

3. 您将看到 VMware 根据第 2 步所填详细信息给出的建议，如下所示。

![图片](img_004.webp)

### vRealize Operations Manager 7.5 安装

<strong>部署 vROPs 7.5 一体机</strong>

在继续 vROPs OVF 部署之前，请从 my.vmware.com 的[下载](https://my.vmware.com/web/vmware/details?downloadGroup=VROPS-750&productId=875&rPId=32117)页面下载 vROPs OVA。

![图片](img_005.webp)

1. 登录 VMC vCenter Web 控制台。打开 OVF 部署工具，定位到已下载的 OVA 模板。选择 NEXT 继续。

![图片](img_006.webp)

2. 确认模板详细信息，选择 NEXT。

![图片](img_007.webp)

3. 接受所有许可协议，选择 NEXT。

![图片](img_008.webp)

4. 根据您的需求选择部署规模，选择 NEXT。

![图片](img_009.webp)

5. 为 vROPs 一体机选择目标网络，选择 NEXT。

![图片](img_010.webp)

6. 选择目标数据存储，选择 NEXT。

![图片](img_011.webp)

7. 输入自定义部署所需的全部信息，选择 NEXT。

![图片](img_012.webp)

![图片](img_013.webp)

8. 验证配置，选择 FINISH 以继续 OVA 部署。

![图片](img_014.webp)

9. OVA 部署完成后，从 vSphere Client 打开虚拟机电源。

![图片](img_015.webp)

10. 打开 Web 控制台，确认虚拟机已完全启动并正在运行。验证一体机的 IP 地址是否正确。

![图片](img_016.webp)

11. 打开 Web 浏览器，使用 https://<最近部署的一体机的 IP 地址> 访问 vROPs 管理控制台。在 Get Started 页面选择 NEW INSTALLATION。

![图片](img_017.webp)

11. 在 New Cluster 页面选择 NEXT。

![图片](img_018.webp)

12. 设置管理员账户凭据，选择 NEXT。

![图片](img_019.webp)

13. 如果您有自己的证书，选择 "Install a certificate"。如果没有，选择 "use the default certificate"，然后选择 NEXT。

![图片](img_020.webp)

14. 为 vROPs 集群主节点定义一个易于识别的名称，添加 NTP 服务器地址，选择 NEXT。

![图片](img_021.webp)

15. 如果您以 HA 方式部署 vROPs，可在此处添加其他节点。如果没有其他一体机，选择 NEXT。

![图片](img_022.webp)

16. 选择 FINISH 继续配置。

![图片](img_023.webp)

17. 系统将根据您提供的信息开始配置一体机。完成此过程需要几分钟时间。

![图片](img_024.webp)

18. 配置完成后，"Start vRealize Operations Manager" 按钮将变为可用。点击该按钮。

![图片](img_025.webp)

19. 如果是首次启动 vROPs Manager，您将看到以下确认弹窗。选择 YES。

![图片](img_026.webp)

20. 确认 vROPs Manager 状态为 "Online"。至此，您已成功部署 vROPs Manager 一体机。

![图片](img_027.webp)

21. vROPs Manager 一体机部署完成后，您可以通过 https://vrops-ip-address/ui 访问 vROPs 管理控制台。使用本地用户凭据登录。默认用户名为 "Admin"，密码是您在步骤 12 中设置的密码。

![图片](img_028.webp)

22. 您将看到以下欢迎页面，选择 NEXT。

![图片](img_029.webp)

23. 接受协议条款，选择 NEXT。

![图片](img_030.webp)

24. 如果已有产品密钥，请输入并点击 VALIDATE LICENSE KEY。如果没有产品密钥，请以评估模式继续。评估期为 60 天。

![图片](img_031.webp)

25. 选择 VMware Customer Experience Improvement Program，选择 NEXT。

![图片](img_032.webp)

26. 如果一切正常，选择 FINISH。

![图片](img_033.webp)

<strong>为 vROPs 配置 vCenter</strong>

1. 转到 Administration > Solution > Configuration。在 Solutions 下选择 "VMware vSphere"，在 Configured Adapter Instances 下选择 "vCenter Adapter"，然后点击齿轮按钮继续配置。

![图片](img_034.webp)

2. 定义 Display Name 和 vCenter IP/DNS 名称。点击 "Credential" 右侧的绿色加号，在 "Credential Name" 中输入友好名称，并输入用于 vCenter 登录的用户名/密码，然后选择 OK。

![图片](img_035.webp)

3. 选择 Accept

![图片](img_036.webp)

4. 点击 TEST CONNECTION 测试 vCenter 连接。您将看到 "Test Connection Successful" 提示。选择 OK。

![图片](img_037.webp)

5. 展开 Advanced Settings，选择适当的参数，然后选择 SAVE SETTINGS 保存 vCenter 配置。

![图片](img_038.webp)

<strong>为 vROPs 管理配置 Active Directory 组</strong>

1. 转到 Administration > Access > Authentication Sources，点击绿色加号。

![图片](img_039.webp)

2. 输入易于识别的 Display Name，选择 Active Directory 作为 Source Type，填写域信息，然后点击左侧的 TEST 按钮测试 Active Directory 连接。

![图片](img_040.webp)

3. 如果 Active Directory 连接成功，您将看到以下消息。选择 OK。

![图片](img_041.webp)

4. 转到 Access Control > User Groups，点击 Users' Group 符号。

![图片](img_042.webp)

5. 选择在步骤 2 中配置的组名称，点击 ADD。根据您的需求选择其他选项，然后选择 NEXT。

![图片](img_043.webp)

6. 从下拉列表中选择角色为 Administrator，勾选 "Assign this role to the group" 和 "Allow access to all objects in the system"，然后选择 FINISH。

![图片](img_044.webp)

7. 您将看到以下警告，选择 YES。

![图片](img_045.webp)

8. 如果 Active Directory 配置正确，您应该能够使用 AD 用户登录 vROPs 管理控制台。使用 https://vrops-ip-address/ui 打开 vROPs 管理控制台。从下拉列表中选择您的 AD 组，并使用 AD 用户名/密码登录。

![图片](img_046.webp)

9. 确认您能够使用 AD 凭据登录管理控制台。

![图片](img_047.webp)

[返回顶部](https://www.sharingforbetter.net/vmware-vrealize-operations-manager-7-5-for-horizon-7-9/)

[vROPs 安装与配置第二部分](https://www.sharingforbetter.net/vmware-vrealize-operations-manager-7-5-for-horizon-7-9-part-ii/)
