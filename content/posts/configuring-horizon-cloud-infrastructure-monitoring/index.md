---
title: "配置 Horizon Cloud 基础设施监控"
date: 2021-08-22T16:03:03
lastmod: 2021-08-22T16:03:08
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "监控"]
---

## 简介

Horizon Infrastructure Monitoring 提供对基础设施状态和运行状况的全局视图与高级洞察，适用于与云连接的 Horizon Pod。在激活过程中，系统会自动将 Edge 虚拟设备部署到 Azure 订阅，并配置 Pod Manager VM 以收集监控数据。

注意：根据 VMware Horizon Cloud 发行说明，<em>截至 2021 年 1 月，此功能处于 Limited Availability（有限可用性）状态。请参阅 Horizon Cloud [发行说明](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/rn/horizon-service-relnotes.html)以获取最新信息。</em>

## 逻辑架构

![图片](img_001.webp)

## 先决条件

在开始 Horizon Infrastructure Monitoring 入门配置之前，请确保您的 POD 满足以下要求。

- POD 必须运行清单版本 2298.0 或更高版本
- POD 必须已接入 VMware Cloud Services Platform (CSP)，即 Enterprise federation，或已与 Workspace ONE 集成。
- POD 必须已完成 Active Directory 绑定。
- 托管 Azure 上 Horizon Cloud Pod 的 Microsoft Azure 订阅必须满足 Horizon Edge Virtual Appliance 的要求。此虚拟设备需要 Standard_D4_v3 VM 规格。
- 确保管理子网满足该虚拟设备的 [DNS](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.admin15/GUID-E3B769E7-BB17-40FD-9CAB-111B348C767E.html#GUID-E3B769E7-BB17-40FD-9CAB-111B348C767E) 要求以及必要的[端口和协议](https://docs.vmware.com/en/VMware-Horizon-Cloud-Service/services/hzncloudmsazure.getstarted15/GUID-FE6A6C12-2A0A-4C2D-B578-F1D65475801A.html#ports-and-protocols-required-by-the-horizon-edge-virtual-appliance--4)要求。
- 确保 Pod Manager 的 VNet 和管理子网与 10.32.0.0/12（10.32.0.1 – 10.47.255.254）IP 范围之间不存在 IP 范围冲突。此 IP 范围用于虚拟设备上底层 Kubernetes 网络。

## 激活步骤

本文基于 Azure 上的 Horizon Cloud 部署。此 POD 上的 CSP 入门配置已完成。如果您尚未完成 CSP 入门配置，请参阅此[链接](https://www.sharingforbetter.net/azure-active-directory-single-sign-on-sso-for-vmware-horizon-universal-console-login/)中的步骤 1-6（仅限这些步骤）了解 CPS 入门配置的流程。

1. 登录 Horizon Universal Console。

![图片](img_002.webp)

2. 导航到 [Settings] > [General Settings]，确认您已完成 VMware Cloud Service Platform 入门配置。在 Horizon Infrastructure Monitoring 部分中选择 [Manage]。

![图片](img_003.webp)

3. 您可以看到 Horizon Infrastructure Monitoring 的状态为 [Not Activated]。

![图片](img_004.webp)

4. 选择您需要激活此功能的 POD > 接受条款和条件 > [ACTIVATE]。在下一个窗口中选择 [OK]

![图片](img_005.webp)

![图片](img_006.webp)

5. 确保 Edge VM 部署已启动。此任务最多需要 15-30 分钟。

![图片](img_007.webp)

6. Edge VM 部署完成后，状态会变为如下所示。这意味着 Edge VM 本身已成功部署，但配置仍在进行中。

![图片](img_008.webp)

7. 配置完成后，状态变为 [Activated]。

![图片](img_009.webp)

8. 在 Horizon Universal Console 中，导航到 [Settings] > [Capacity] > 确认 Horizon Edge Appliance 配置详情，即名称、IP、电源状态等。

在 [Infrastructure Monitoring] 部分下，Unified Access Gateway (UAG) 和 Pod Manager 状态显示为 [Good]。

![图片](img_010.webp)

9. 导航到 [Monitor] > [Dashboard] > [Infrastructure] > 从下拉列表中选择您已启用基础设施监控功能的 POD > 单击 Pod Manager 列中的 [绿色圆圈] 以查看详细的运行状况和状态。

![图片](img_011.webp)

注意：<em>您只能在 Pod Manager 列中看到一个绿色圆圈，因为我的 POD 部署时未启用高可用性。如果 POD 启用了 HA，您应该会看到 2 个绿色圆圈。</em>

![图片](img_012.webp)

![图片](img_013.webp)

10. 验证 Unified Access Gateway 的运行状况和状态。

[Dashboard] > [Infrastructure] > 在 gateway 列中，将鼠标光标悬停在其中一个 [绿色圆圈] 上，验证 Name/IP Address/Status/Detail。对另一个网关重复相同操作。

![图片](img_014.webp)

![图片](img_015.webp)

11. 单击 [绿色圆圈] 分别查看网关的详细运行状况和状态。

![图片](img_016.webp)

![图片](img_017.webp)

[RETURN TO TOP](https://www.sharingforbetter.net/configuring-horizon-cloud-infrastructure-monitoring/)
