---
title: "为 Horizon 8 部署 Horizon Cloud 下一代 Edge"
date: 2022-12-23T13:35:49
lastmod: 2022-12-23T13:35:56
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Horizon 8", "Edge", "部署"]
---

根据 VMware Horizon Cloud Service（HCS）2022 年 12 月[更新](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/rn/vmware-horizon-cloud-service--nextgen-release-notes/index.html#VMware%20Horizon%20Cloud%20Service%20-%20next-gen%20-%20December%202022)，Horizon 8（即 Horizon Enterprise）Pod 现在可以连接到 Horizon Cloud Service Next-gen 以使用许可证。需要部署 Next-gen Horizon Edge Gateway 设备，以将 Horizon 8 POD 连接到 HCS Next-gen 控制平面。Horizon Edge Gateway 相当于 HCS First-gen（即 HCS V1）中的 Horizon Cloud Connector。

<strong><em>注意：</em></strong><em>截至 2022 年 12 月更新，Horizon Edge Gateway 仅通过 HCS Next-gen 控制平面为 Horizon Enterprise POD 启用许可证（Universal named/concurrent 和 Enterprise Plus）。其他 HCS 功能（如 Cloud Monitoring、Universal Broker 和 Image Management Service（IMS））不可用。Next-gen Horizon Edge 部署仅适用于 VMware vSphere 平台。</em>

下面我们来看看 Horizon Edge Gateway 的部署过程。

## 先决条件

- 运行 Horizon POD 7.13.2 或更高版本。
- 具有有效许可证的 Horizon Cloud Next-gen 账户（即租户）。
- 您已完成 VMware Cloud Service Platform（CSP）入门流程。如果您尚未完成 CSP 入门，请按照本[指南](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-09C4BD9C-02A8-43C2-A710-682D26ACFAB5.html)操作。
- 端口和 URL [列表](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service---next-gen/services/hzncloud.nextgen/GUID-B2DD1976-0C21-4AF1-BFC5-6BA31163698E.html#GUID-B2DD1976-0C21-4AF1-BFC5-6BA31163698E)
- 在您的 DNS 服务器中为 Horizon Edge Gateway 虚拟机配置静态 IP 和 DNS 正向记录。

## 部署

1. 使用管理员权限登录 Next-gen Universal Console。

![图片](img_001.webp)

2. 导航到 [Resource] > [Capacity] > [Add] > 选择 [Horizon 8]，将显示 Horizon Edge 部署向导。

![图片](img_002.webp)

3. 在 [Requirements] 部分，勾选以确认满足 Horizon Edge 部署的所有要求，然后选择 [Next]。

![图片](img_003.webp)

4. 在 [General Information] 部分，为 Horizon Edge 输入名称和描述，然后选择 [Next]。

![图片](img_004.webp)

5. 在“容量提供”中，默认选中 [Private data center]。您需要定义将要部署 Horizon Edge 的位置。要搜索位置，可以输入城市名称的前 3 个字母，例如日本东京输入 tok > 选择 [Next]。

![图片](img_005.webp)

6. 为 Horizon Edge Gateway 虚拟机定义 FQDN。FQDN 将是您作为先决条件创建的 DNS 正向记录名称 > 选择 [Next]。

![图片](img_006.webp)

单击 [Next] 后，创建 Horizon Edge 需要一些时间，但请注意这 NOT 是 Horizon Edge 设备部署。Horizon Edge 设备 OVA 需要手动部署到您的 vCenter/vSphere 环境中。

![图片](img_007.webp)

7. 下载 Horizon Edge Gateway 的 OVA 设备，然后选择 [Next]。根据您环境的互联网速度，下载 OVA 文件可能需要一些时间。

![图片](img_008.webp)

![图片](img_009.webp)

8. 在此部分，您将看到配对状态为 “Not Paired”，因为您尚未完成 Horizon Edge 部署。

在 vSphere 环境中开始 Horizon Edge 部署之前，请将 “Pairing Code” 复制到记事本中的某个位置。

![图片](img_010.webp)

9. 登录已部署 Horizon Connection Server 和其他 Horizon 组件的 vCenter Server 控制台。

启动 OVF 部署向导 > 选择 [Local File] > 找到您在步骤 #7 中下载的 OVA 文件。

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

10. 为 Horizon Edge 虚拟机输入您选择的名称 > 选择适当的 Resource Group 和 Cluster > 选择 [Next]。

![图片](img_014.webp)

![图片](img_015.webp)

![图片](img_016.webp)

11. 在 License Agreement 部分，勾选以接受许可协议 > 选择 [Next] > 选择适当的数据存储 > [Next]。

![图片](img_017.webp)

![图片](img_018.webp)

12. 选择您希望放置 Horizon Edge 虚拟机的适当虚拟网络 > [Next]。

![图片](img_019.webp)

13. 在 [Customize Template] 部分，输入 root 密码。将您在步骤 #8 中复制的 “Pairing Code” 粘贴到 [Connection String] 旁边。代理相关参数为可选。

<em>注意：请不要忘记粘贴配对码。没有配对码，Horizon Edge 配对将无法完成。</em>

![图片](img_020.webp)

14. 为 Horizon Edge 虚拟机定义网络参数 > 选择 [Next] > 在下一页选择 [Finish]。

![图片](img_021.webp)

![图片](img_022.webp)

<em>注意：如果您尚未为 Horizon Edge 虚拟机创建 DNS 正向记录，请在继续部署之前创建。</em>

![图片](img_023.webp)

15. 确认 Horizon Edge 虚拟机已成功部署并将其开机。

![图片](img_024.webp)

16. 导航到 Horizon Universal Console > Capacity 页面。您将看到部署状态为 “Deploying”，Horizon Edge 网关状态为 “Connect Pending”。您可能需要在此等待几分钟，直到状态发生变化。

![图片](img_025.webp)

17. 几分钟后，您将看到 Horizon Edge Gateway 的状态为 “Not Configured”。单击超链接 [Not Configured]，将显示 Connection Server 配置页面。

![图片](img_026.webp)

18. 定义 Connection Server URL、域和用户名/密码 > [Save] > 确认 Connection Server 证书。

![图片](img_027.webp)

![图片](img_028.webp)

19. 导航到 Capacity 页面，确认 Horizon Edge 状态为 “Connected” 且带有绿色勾选标记。

![图片](img_029.webp)

20. 单击 Horizon Edge 名称的超链接并确认详细信息。如果提供商连接状态显示 [OK]、Horizon Edge Gateway 部署显示 [Ready] 且连接状态显示 [Connected]，则 Horizon Edge 部署已全部完成。

![图片](img_030.webp)

21. 登录 Horizon Connection Server 管理控制台 > 在 [Settings] 部分下导航到 [Product Licensing and Usage]，并验证您的 Horizon POD 已获得订阅许可证授权！！！

![图片](img_031.webp)

[返回顶部](https://www.sharingforbetter.net/deploying-horizon-cloud-next-gen-edge-for-horizon-8/)
