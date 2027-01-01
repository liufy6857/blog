---
title: "Horizon Cloud Connector 安装与升级"
date: 2019-08-14T03:38:10
lastmod: 2019-08-14T03:38:49
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon Cloud", "安装", "升级"]
---

## 概述

Horizon Cloud Connector 用于将 Horizon POD 连接到 Horizon Cloud Service 控制平面。这些 POD 可以位于本地数据中心的 Horizon 中，也可以位于 VMware Cloud on AWS 中，或两者混合。Horizon Cloud Connector 的主要用途是激活 Horizon 订阅许可证，但它也提供了在单一 Horizon Cloud Service 管理控制台内对云连接 POD 进行健康监控和帮助台服务的能力。多个 POD 可以连接到单个 Horizon Cloud Service 账户，但每个单独的 POD 都应拥有专用的 Connector。当前版本 1.3.0 不支持 Cloud Connector 的高可用配置。

![图片](img_001.webp)

在本文中，我将提供部署、配置和升级 Horizon Cloud Connector 的分步指导。

## <strong>规</strong>划

1. 购买 VMware Horizon Cloud Service 后，您将收到来自 “VMware Horizon Team” 的“欢迎”电子邮件，其中包含 Cloud Connector OVA 模板的下载链接。您需要拥有有效的 MYvmware 账户才能下载 Connector OVA。

![图片](img_002.webp)

2. 下载最新版本的 Horizon Cloud Connector。截至 2019 年 7 月底，Horizon Cloud Connector 的最新版本为 1.3.0。

![图片](img_003.webp)

3. 为您的 Cloud Connector 部署确定 IP 和 FQDN，并在 DNS 服务器中创建正向查找 ‘A’ 记录。同时还应配置反向查找区域。

![图片](img_004.webp)

## <strong>Horizon Cloud Connector 1.3.0 全新部署</strong>

4. 登录 vCenter Web Client，启动 OVF 部署向导。找到 Connector OVA 文件，并按照屏幕提示操作。

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

5. Connector 部署完成后，启动 VM，并确认 Connector VM 的 IP 地址与您在 OVF 部署期间定义的地址一致。

![图片](img_014.webp)

6. 使用 root/password 登录 Connector 设备，并执行以下命令验证主机配置。

![图片](img_015.webp)

7. 如果您未在步骤 #3 中为 Connector 配置 DNS 正向查找，则必须将 Connection Server 的主机名添加到 Connector 的 ‘hosts’ 文件中。如果步骤 #3 未完成，请执行以下操作。（如果已完成 #3，则跳过此步骤。）

![图片](img_016.webp)

添加 POD 中存在的所有 Connection Server 的 IP 和 FQDN。在我的示例中有 2 台 Connection Server。

```
#vi /etc/hosts
>press 'i' key to insert the entry of Horizon connection server
>Add Horizon connection servers' IP and FQDN.
>Press 'ESC' key
>press ':wq' to save change.
```

执行 ‘cat /etc/hosts’ 命令，确认 Horizon Connection Server 已存在于 hosts 文件中。

![图片](img_017.webp)

8. 通过 https://connector-IP 或 FQDN 访问 Horizon Cloud Connector 管理控制台，并使用与您的 Horizon Cloud 服务关联的 MYvmware 账户登录。

![图片](img_018.webp)

9. 定义 Horizon 7 Connection Server 的 FQDN，然后选择 [Connect]。

![图片](img_019.webp)

10. 勾选 ‘I have verified the above certificate and would liek to continue’，输入 Horizon 7 凭据（域名、用户名、密码），然后选择 [Connect] 继续。

![图片](img_020.webp)

11. 在 Horizon 7 POD 描述页面中：输入名称和数据中心位置，如适用则勾选 ‘<strong><em>Pod deployed in VMware Cloud on AWS</em></strong>‘，然后选择 [Save]。

![图片](img_021.webp)

12. Horizon Cloud Connector 配对开始。

![图片](img_022.webp)

13. 配对完成后，您将看到如下 ‘Congratulations!’ 消息。至此，Horizon Cloud Connector 部署完成。

![图片](img_023.webp)

## <strong>Active Directory 绑定</strong>

14. 访问 ‘https://cloud.horizon.vmware.com’，并使用您在步骤 #8 中使用的 MYvmware 账户登录。如果这是首次登录，您将看到 ‘Terms of Service’ 弹出消息，选择 ‘Accept’ 继续。

![图片](img_024.webp)

![图片](img_025.webp)

15. 登录 Horizon Cloud 管理控制台后，您会被引导到 ‘Getting Started’ 页面。在 ‘General Setup’ 部分，选择 ‘Active Directory’ 配置右侧的 ‘CONFIGURE’，并注册域绑定、域加入和管理员组。

![图片](img_026.webp)

15. ‘Active Directory’ 配置完成后，将提示您进入 Horizon Cloud 控制台登录窗口。使用 MYvmware 账户登录，随后会看到第二个用于 AD 登录的登录窗口。使用属于上一步所注册管理员组的 AD 用户登录。

![图片](img_027.webp)

16. 登录 Horizon Cloud 管理控制台后，您将看到 ‘Dashboard’，其中显示您的数据中心位置、footprint 健康状况和利用率。

![图片](img_028.webp)

17. 展开 ‘Settings’ 并选择 ‘Active Directory’。在页面中部验证最近注册的 Active Directory 详细信息。您可以在此处添加、编辑和删除 Active Directory 信息。

![图片](img_029.webp)

17. 展开左侧窗格中的 ‘Settings’ 选项卡并选择 ‘Capacity’，您将看到当前活动的 Pod 信息。在我的示例中此时只有一个 POD。（多 POD 环境的外观请参见步骤 #26）

![图片](img_030.webp)

18. 点击 Pod 名称，查看 Horizon POD 和 Cloud Connector 的状态与详细信息。

![图片](img_031.webp)

19. 现在，登录 Horizon Connection Server 管理控制台，确认您的 Horizon 订阅许可证已激活。

<strong><em>说明：</em></strong>有时 Horizon 许可证激活在 Connector 配对完成后可能需要最多 24 小时。

![图片](img_032.webp)

20. 返回 Horizon Cloud Service 管理控制台，在左侧窗格的 ‘Monitor’ 下选择 ‘Reports’。您将看到桌面列表。点击桌面名称即可查看桌面的性能、健康状况和详细信息。

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

## Horizon Cloud Connector 升级

如果您的环境中已有旧版本的 Cloud Connector（1.2.0），可以部署新版本（1.3.0）的 Cloud Connector，并将配置从现有 Connector 迁移到新的 Connector。

21. 按照步骤 #1-8 部署新版本的 Cloud Connector。

![图片](img_036.webp)

22. 如果已有活动 Connector 与您的 Horizon Cloud 账户配对，您会看到弹出消息，要求选择 ‘Upgrade’ 或 ‘New Install’。请选择 ‘Upgrade’。

![图片](img_037.webp)

23. 输入现有 Connector 的 IP 地址或 FQDN，然后选择 ‘Connect’。

![图片](img_038.webp)

24. 勾选 ‘I have verified the above thumbprints for SSH connection’，然后选择升级。

![图片](img_039.webp)

25. 如果升级顺利，您将看到显示 “Congratulations!” 的升级完成消息。登录 Horizon Cloud 管理控制台，确认 POD 状态为绿色。

![图片](img_040.webp)

## 多 POD 环境下 Cloud Connector 的部署

每个单独的 Horizon POD 都应拥有专用的 Connector，无论该 POD 是位于本地数据中心的 Horizon、位于 VMware Cloud on AWS，还是两者混合。部署和配置多个 Cloud Connector 时，请遵循与第一个 Connector 相同的流程。

26. 第二个 Connector 的部署和配置完成后，您将在 Horizon Cloud Service 管理控制台的 Setting>Capacity 下看到新的 POD。

![图片](img_041.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/horizon-cloud-connector-install-and-upgrade/)
