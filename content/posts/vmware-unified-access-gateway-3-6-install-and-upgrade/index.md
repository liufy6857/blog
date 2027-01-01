---
title: "VMware Unified Access Gateway 3.6 安装与升级"
date: 2019-07-08T09:58:35
lastmod: 2019-07-09T10:50:51
categories:
  - "virtual-desktop"
tags: ["UAG", "安装", "升级"]
---

新版 VMware Unified Access Gateway（UAG）3.6 已于 2019 年 7 月 2 日发布。截至发布日期，版本 3.6 仅支持 Horizon 7.9。

VMware Unified Access Gateway 3.6 [发行说明](https://docs.vmware.com/en/Unified-Access-Gateway/3.6/rn/Unified-Access-Gateway-36-Release-Notes.html)文档 VMware

VMware Unified Access Gateway 3.6 [兼容性说明](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&326=3462&23=)文档 VMware

<strong>本版本新增内容</strong>

VMware Unified Access Gateway 3.6 提供以下新功能和增强特性：

- Secure Email Gateway（SEG）与 Unified Access Gateway 集成
- Unified Access Gateway 支持基于 class 属性的 RADIUS 授权限制
- 支持用于验证 JSON Web Token 的公钥。
- 用于网络时间协议同步的 NTP 服务器。
- 简单网络管理协议（SNMP）支持，使 Unified Access Gateway 可收集系统统计信息、内存以及 VMware Tunnel 服务器 MIB 信息。
- REST API 和管理 UI 支持添加、修改和删除静态路由。

本文提供在现有 Horizon 环境中将 UAG 升级到 3.6，以及作为新 Horizon 安装的一部分进行部署的指导。

## UAG 3.6 的部署

与之前的 UAG 版本类似，您可以通过 vSphere Client GUI 或 PowerShell 脚本部署 UAG 3.6。从 myvmware.com 的[下载](https://my.vmware.com/group/vmware/details?downloadGroup=VIEW-790-STD&productId=896&rPId=34484)页面下载 UAG 的 OVA 和 PowerShell 脚本。

![图片](img_001.webp)

1. 使用 vSphere Client 登录 vCenter Server，启动 UAG OVA 部署。
2. 根据您的需求，可以选择 1、2 或 3 块 NIC 的部署选项。在本文中，我采用 2 块 NIC 的选项进行部署。NIC1（eth0）用于互联网访问，NIC2（eth1）用于内部管理。
3. 从下拉菜单中选择适当的网段。

![图片](img_002.webp)

4. 在部署属性页面中输入必要的信息（IP、网关、路由、掩码、DNS、密码等），然后点击底部的“下一步”。在下一页中核对所有参数，然后点击“完成”启动 UAG 部署。

![图片](img_003.webp)

![图片](img_004.webp)

<strong><em>重要：</em></strong>UAG 3.6 存在一个问题：如果在部署期间定义了 DNS 搜索域名，UAG 管理控制台将变得无法访问。因此，必须将 “DNS Search Domain” 留空，或者将 “DNS Server Address” 和 “DNS Search Domain” 都留空。

![图片](img_005.webp)

![图片](img_006.webp)

5. 在 vCenter Server 中确认新部署的 UAG 虚拟机并将其开机。

6. 通过浏览器访问 UAG 管理控制台（https://ip-address:9443/admin），并使用管理员凭据登录。

![图片](img_007.webp)

7. 在右侧窗格中选择 Configure Manually。

![图片](img_008.webp)

8. 选择 <strong>Network Settings</strong>，分别验证面向互联网的接口和管理接口的设置。

![图片](img_009.webp)

![图片](img_010.webp)

9. 如果您是作为新 Horizon 安装的一部分部署 UAG 3.6，请前往 <strong>General Settings</strong>，根据需要配置各字段并保存配置。

![图片](img_011.webp)

![图片](img_012.webp)

10. 确认所有 <strong>Edge Service Settings</strong> 的状态均为绿色。

![图片](img_013.webp)

## 导入现有 UAG 配置

如果您是作为现有 Horizon 环境的一部分升级 UAG，请按照以下步骤操作。

11. 登录现有 UAG 的管理控制台，导出配置文件以便导入到新的 UAG。

![图片](img_014.webp)

12. 将 JSON 配置文件保存到本地计算机。

![图片](img_015.webp)

13. 返回新部署的 UAG 管理控制台，选择 <strong>Import Settings</strong> > <strong>Browse</strong> > 选择在步骤 10-11 中导出的配置文件，然后选择 <strong>import</strong>。

![图片](img_016.webp)

14. 配置导入完成后，在右侧选择 <strong>Configure Manually</strong> > 前往 <strong>General Settings</strong>，并确认所有 <strong>Edge Service Settings</strong> 的状态均为绿色。

![图片](img_017.webp)

## 为 UAG 导入服务器证书

15. 在 Advanced Settings 下，点击 <strong>TLS Server Certificate Settings</strong> 旁的齿轮按钮，导入适当的证书并 <strong>Save</strong> 配置。

![图片](img_018.webp)

![图片](img_019.webp)

## 连接测试

16. 访问您环境中的 VDI，确认 Security Gateway 会话是否位于新部署的 UAG 上。

![图片](img_020.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/vmware-unified-access-gateway-3-6-upgrade/)
