---
title: "VMware Horizon 7.9 安装与配置"
date: 2019-07-06T18:16:29
lastmod: 2019-07-17T05:30:29
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 7", "安装部署"]
---

<strong><em>本文内容基于 VMware Cloud on AWS 上的 Horizon 部署</em></strong>

本文将逐步指导您在 Horizon 7.9 管理控制台中安装和配置 Horizon Connection Server 及 Replica Server。

## 安装第一台 Connection Server

Connection Server 安装的前提条件

- 确认您已下载正确版本的 Horizon Connection Server 安装程序。
- Connection Server 必须已加入域
- Connection Server 必须具有静态 IP
- 确认 Horizon Connection Server 所需端口未被其他应用程序占用

1. 使用管理员凭据运行 Connection Server 安装程序。

![图片](img_001.webp)

2. 选择 Next。

![图片](img_002.webp)

3. 接受许可协议条款，选择 Next。

![图片](img_003.webp)

4. 定义 Connection Server 安装目录，选择 Next。

![图片](img_004.webp)

5. 选择安装选项为 <strong>Horizon 7 Standard Server</strong>，勾选 Install HTML Access 选项，将 IP 协议版本指定为 IPv4，然后选择 Next。

![图片](img_005.webp)

6. 输入数据恢复密码，选择 Next。

![图片](img_006.webp)

7. 选择防火墙配置选项，选择 Next。

![图片](img_007.webp)

8. 选择 Authorise a specific domain user or domain group 选项，指定用户名/组，选择 Next。

![图片](img_008.webp)

9. 选择用户体验改进计划，在给定字段中输入信息，选择 Next。

![图片](img_009.webp)

10. 验证您为 Connection Server 配置输入的所有信息，选择 <strong>Install</strong> 继续安装。

![图片](img_010.webp)

11. 确认安装已成功完成。

![图片](img_011.webp)

## 安装 Replica Connection Server

Replica Connection Server 安装的前提条件与第一台 Connection Server 相同。

1. 使用管理员凭据运行 Connection Server 安装程序。

![图片](img_001.webp)

2. 选择 Next。

![图片](img_002.webp)

3. 接受许可协议条款，选择 Next。

![图片](img_003.webp)

4. 定义 Connection Server 安装目录，选择 Next。

![图片](img_004.webp)

5. 选择安装选项为 <strong>Horizon 7 Replica Server</strong>，勾选 Install HTML Access 选项，将 IP 协议版本指定为 IPv4，然后选择 Next。

![图片](img_012.webp)

6. 在 Source Server 中，定义您之前安装的第一台 Connection Server 的主机名或 IP 地址，选择 Next。

![图片](img_013.webp)

7. 选择防火墙配置选项，选择 Next。

![图片](img_007.webp)

8. 验证您为 Connection Server 配置输入的所有信息，选择 Install 继续安装。

![图片](img_010.webp)

9. 确认安装已成功完成。

![图片](img_011.webp)

现在我们已经完成了包含 Replica Server 的 Connection Server 集合的安装。接下来，我们在 Horizon 管理控制台中配置 Connection Server。

## 配置 Horizon 管理组件

##

1. 从浏览器打开 Horizon 7.9 管理控制台。访问 https://<第一台 Connection Server 的 IP 地址>/newadmin，使用您的域用户名和密码登录。

![图片](img_014.webp)

2. 您将看到 Horizon 管理仪表板。

![图片](img_015.webp)

3. 在左侧窗格中，转到 Settings > Servers > vCenter Servers，选择 Add。

4. 输入 vCenter Server 地址、用户名/密码，仅当您在 VMware Cloud on AWS IaaS 之上部署 Horizon 环境时勾选 VMware Cloud on AWS (VMC)，然后选择 Next。

![图片](img_016.webp)

4. 选择 <strong>Do not use Horizon Composer</strong>（目前 VMC 上的 Horizon 不支持 Composer 功能），选择 Next。

![图片](img_017.webp)

5. 勾选 <strong>Reclaim VM disk space</strong>，选择 Next。

![图片](img_018.webp)

6. 验证所有 vCenter 参数，如果一切正常，选择 <strong>Submit</strong>。

![图片](img_019.webp)

7. 确认 vCenter Server 已添加到 vCenter Server 选项卡下。

![图片](img_020.webp)

8. 在左侧窗格中，转到 Settings > Servers > Connection Servers，选择 Add。填写第一台 Connection Server 的详细信息并保存配置。

![图片](img_021.webp)

9. 在中间窗格中选择新添加的 Connection Server，选择 Edit。根据您的需求配置设置，然后选择 OK 保存。

![图片](img_022.webp)

10. 对于 Replica Server，它将自动添加到管理控制台（无需手动添加）。

![图片](img_023.webp)

11. 对 Replica Server 重复步骤 9 的设置。

[返回顶部](https://www.sharingforbetter.net/vmware-horizon-7-9-installation-and-configuration)
