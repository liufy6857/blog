---
title: "将 Unified Access Gateway 升级到 3.9"
date: 2020-03-30T08:18:01
lastmod: 2020-03-30T08:18:01
categories:
  - "virtual-desktop"
tags: ["UAG", "升级"]
---

VMware Unified Access Gateway（UAG）3.9 新版本已于 2020 年 3 月 17 日发布。截至发布之日，3.9 版支持 Horizon 7 的 7.5 至 7.12 版本。有关更多详细信息，请访问 VMware 产品互操作性矩阵[页面](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop)。

VMware Unified Access Gateway 3.9 [版本说明](https://docs.vmware.com/en/Unified-Access-Gateway/3.9/rn/Release-Notes-for-VMware-Unified-Access-Gateway-39.html) VMware 文档

VMware Unified Access Gateway 3.9 [兼容性说明](https://www.vmware.com/resources/compatibility/sim/interop_matrix.php#interop&260=&326=3943) VMware 文档

## 此版本的新增功能

VMware Unified Access Gateway 3.9 提供以下新功能和增强功能：

- 新增对将 Horizon 第三方 SAML 身份验证与 Horizon 7 及更高版本结合使用的支持，以用于未身份验证访问功能。
  此选项允许从 Horizon 客户端或基于浏览器的 HTML Access 对 RDSH 已发布应用程序进行单点登录远程访问，该访问基于使用 Active Directory 中简单的基于角色的用户别名的授权。使用 SAML 身份提供程序（IdP）中的独立用户账户，且用户必须成功通过 IdP 身份验证。对于此功能，Horizon 中只需要基于角色的用户别名账户。包括通过 RADIUS 和 SecurID 未身份验证方法对 Horizon 7 及更高版本的未身份验证访问功能的支持。
- 扩展了对 OPSWAT 终端合规性检查集成的支持
  - 允许管理员选择性地将适用于 Windows 和 macOS 的 OPSWAT MetaAccess 按需代理可执行文件上传到 Unified Access Gateway。随后，Windows 和 macOS Horizon 客户端会根据需要自动下载并运行这些可执行文件。此选项是使用持续运行的 OPSWAT MetaAccess 持久代理的替代方案，并且不要求最终用户手动在其客户端设备上安装按需代理。
  - 允许 Unified Access Gateway 在已身份验证的 Horizon 用户会话期间为 Horizon 客户端配置定期终端合规性检查。这些定期检查是可选的，并且是在启动桌面或应用程序会话时执行的初始合规性检查之外的补充检查。
- 新增对 Horizon 智能卡证书或直通身份验证与 Horizon Connection Server 上同时配置预登录消息相结合的支持。
- 新增对用于身份验证的智能卡 X.509 证书中非 ASCII 字符的支持。
- 新增对通过 PAC 文件路径或 .ini 文件中的 URL 配置 VMware Tunnel Proxy 的支持，该配置在通过 PowerShell 部署期间完成。
- 对 AVI Networks 负载均衡器提供合格支持，该负载均衡器用于为 Horizon 和 Web 反向代理边缘服务前端部署 Unified Access Gateway。
- 新增对在部署期间配置 SSH 选项的支持，可以通过 OVF 模板或 .ini 文件完成，后者在通过 PowerShell 部署期间配置。
- 新增对 Unified Access Gateway 在通过 Workspace ONE UEM Console 配置为键-值对时使用 VMware Tunnel 和 Content Gateway 服务的自定义设置的支持。
- 在 Unified Access Gateway 管理 UI 中新增设置每个会话最大 TCP 连接数的选项。
- 默认情况下禁用 TLS 1.1。Honor Cipher Order 设置不再使用，因为它已针对 Horizon 和 Web 反向代理边缘服务自动启用。

## 升级现有 UAG

在进行 UAG 升级之前，请不要忘记检查 VMware 官方产品互操作性矩阵。无论您是升级现有 UAG 还是进行全新部署，都需要从 vCenter 控制台部署 UAG 设备。或者，您可以使用 UAG 附带的 PowerShell 脚本自动执行部署。

1. 登录现有 UAG 管理控制台并下载 config.JSON 文件。

![图片](img_001.webp)

![图片](img_002.webp)

2. 从 myvmware.com 下载页面下载 UAG 3.9 ova 文件。您应拥有有效的 Horizon 合同才能下载 UAG ova 文件。

![图片](img_003.webp)

3. 从 vCenter 服务器控制台部署 UAG 3.9 ova 模板。如果您使用与现有 UAG 设备相同的 IP 地址，请在部署新设备之前关闭现有 UAG 设备的电源。如果您的环境中有多个 UAG 设备，您可以逐个升级，以减少停机时间。

![图片](img_004.webp)

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

![图片](img_014.webp)

![图片](img_015.webp)

4. 确认 UAG 设备部署已完成，并从 vCenter 控制台将其开机。

![图片](img_016.webp)

5. 以 root 身份登录 UAG，并验证 IP 地址和 DNS 是否按预期配置。

![图片](img_017.webp)

6. 访问 UAG 管理控制台并使用用户名和密码登录。您可能需要等待几分钟才能访问管理控制台，因为启动 UAG 服务需要一些时间。

![图片](img_018.webp)

7. 导入您在第 1 步导出的 UAG config.JSON 文件。

![图片](img_019.webp)

8. 在 Import Settings 下点击 [Select] > [Browse] > 选择 config.JSON 文件 > [Import]。

![图片](img_020.webp)

![图片](img_021.webp)

8. 转到 UAG 管理控制台主页 > 在 [Configure Manually] 下点击 [Select] > 显示 [Edge Services Settings] > 展开 [Horizon Settings]，并根据您的配置确认所有边缘服务均显示为 GREEN。

![图片](img_022.webp)

## 上传证书

证书不包含在 config.JSON 文件中。因此，您需要手动上传证书。

9. 转到 UAG 管理控制台主页 > 在 [Configure Manually] 下点击 [Select] > [Advanced Settings] > 点击 [TLS Server Certificate Settings] 旁边的齿轮按钮。

![图片](img_023.webp)

10. 上传现有 UAG 中使用的证书，然后 [Save]。

![图片](img_024.webp)

11. 确认下方消息。

![图片](img_025.webp)

12. 点击 [System configuration] 旁边的齿轮按钮，为新 UAG 指定您选择的名称，然后 [Save]。

![图片](img_026.webp)

13. 登录 Horizon Connection Server 管理控制台 > [Settings] > 选择 [Servers]。

![图片](img_027.webp)

14. 选择 [Gateways] > 取消注册现有 UAG > 使用您在第 12 步指定的名称进行注册。稍后您将看到 UAG 版本、IP 地址和位置的详细信息。

![图片](img_028.webp)

## UAG 新部署

如果您是为新的 Horizon 部署部署 UAG，则过程与第 3 步到第 6 步相同。此外，您需要根据您的需求配置 Edge Services Setting。

15. 登录 UAG 管理控制台 > 在 [Configure Manually] 选项下点击 [Select] > [Edge Service Settings] > 点击 [Horizon Settings] 旁边的齿轮图标。

![图片](img_029.webp)

16. 根据您的配置确认所有边缘服务均显示为 GREEN。

![图片](img_030.webp)

17. 从 View Client 或浏览器访问桌面/应用程序，并确认会话也显示在 UAG 管理控制台中。

![图片](img_031.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/upgrading-unified-access-gateway-to-3-9/)
