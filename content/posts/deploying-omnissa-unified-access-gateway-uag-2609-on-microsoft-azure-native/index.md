---
title: "在 Microsoft Azure Native 上部署 Omnissa Unified Access Gateway（UAG）2609"
date: 2026-11-05T06:48:55
lastmod: 2026-11-05T06:48:57
categories:
  - "virtual-desktop"
tags: ["UAG", "Omnissa", "Microsoft Azure", "部署", "安装"]
---

部署步骤 | 前提条件、Azure 托管映像、INI 配置与网络验证

## 简介

本指南介绍如何使用 PowerShell 在 Microsoft Azure Native 上部署 Omnissa Unified Access Gateway (UAG) 2609。UAG 为 Horizon 虚拟桌面和应用程序提供安全的远程访问。部署过程使用 UAG VHD、Azure PowerShell、Azure 托管映像以及部署 INI 文件。

本示例使用装有 PowerShell 7 的 macOS 准备 Azure 资源，并使用 Windows PowerShell 环境运行 UAG 部署脚本。请遵循您所用 UAG 版本支持的客户端平台指南。

## 前提条件

### 前提条件 1：准备 Microsoft Azure 环境

准备一个具有足够权限的 Azure 订阅，以便管理资源组、存储、托管映像、虚拟机、网络接口和公共 IP 地址。创建或复用存储账户和 Blob 容器，用于暂存 UAG VHD。

| Azure 资源 | 示例 | 状态 |
| --- | --- | --- |
| 资源组 | ushrestha-rg | 已存在 |
| 存储账户 | storageaccountuag2412 | 手动创建 |
| Blob 容器 | uag2412-vhd | 手动创建 |
| Azure 区域 | westus2 | 已选择 |
| Azure 订阅 | 您的 Azure 订阅 | 已存在 |

#### 准备虚拟网络和子网

本示例使用双网卡 UAG 部署选项，包含一个面向公网的接口和一个管理接口。请确保虚拟网络、子网、路由、DNS 解析和防火墙规则均已就绪。

| 接口 | 子网 | 用途 |
| --- | --- | --- |
| eth0 | Subnet_DESKTOP | 面向公网的 UAG 流量 |
| eth1 | Subnet_MGMT | 管理流量 |

<strong>注意</strong>子网名称仅为示例。生产环境中请适当隔离外部访问和管理访问。

### 前提条件 2：下载 UAG 2609 文件

从 Omnissa Customer Connect [下载页面](https://customerconnect.omnissa.com/downloads/#all_products)下载 "Unified Access Gateway (UAG) 2609 for Microsoft Azure"（按需选择 FIPS 或 Non-FIPS）以及 "Unified Access Gateway (UAG) 2609 PowerShell Scripts"。

- euc-unified-access-gateway-26.09.0.0-40481840070_OVF10.vhd
- Unified Access Gateway (UAG) 2609 PowerShell Scripts

## UAG 部署步骤

### 步骤 1：在 macOS 上导航到 Homebrew 目录

打开终端，导航到 Homebrew，然后启动 PowerShell。

```
>cd /opt/homebrew
>pwsh
>PS /opt/homebrew>
```

<strong>注意</strong>Homebrew 目录仅用于本示例；PowerShell 命令可在任意目录下运行。

### 步骤 2：安装 Azure PowerShell 模块

安装 Azure Az 模块，该模块提供用于身份验证和资源操作的命令。

```
>Install-Module -Name Az -Force

>Get-InstalledModule -Name Az
```

### 步骤 3：连接到 Microsoft Azure

#### 步骤 3.1：清除现有的 Azure 上下文（可选）

如有需要，清除现有的 Azure 上下文，以避免选择错误的订阅。如果已连接到正确的上下文，请跳过此步骤。

Clear-AzContext

#### 步骤 3.2：连接到您的 Azure 账户

以交互方式进行身份验证，或使用设备代码身份验证。

```
>Connect-AzAccount

# Alternative

>Connect-AzAccount -DeviceCode
```

#### 步骤 3.3：选择正确的 Azure 订阅

```
>Set-AzContext -SubscriptionName "your_subscription_name"

>Get-AzContext
```

如果您的电子邮件账户关联了多个 Azure 订阅，请在上传镜像或部署资源之前验证当前的订阅和租户。

### 步骤 4：定义 Azure 部署变量

指定源 VHD 文件路径、目标 Azure Blob URL、区域和资源组。

# UAG 2609 – Azure Deployment Variables

```
>$imageURI = "https://storageaccountuag2412.blob.core.windows.net/uag2412-vhd/euc-unified-access-gateway-26.09.0.0-40481840070_OVF10.vhd"

>$imagePath = "/Users/ushrestha/Downloads/euc-unified-access-gateway-26.09.0.0-40481840070_OVF10.vhd"

>$location = "westus2"

>$resourceGroup = "ushrestha-rg"
```

| 变量 | 说明 |
| --- | --- |
| $imageURI | VHD 的目标 Blob URL |
| $imagePath | 本地 VHD 文件路径 |
| $location | Azure 区域 |
| $resourceGroup | 目标资源组 |

### 步骤 5：将 UAG VHD 镜像上传到 Azure Blob 存储

使用 Add-AzVhd 将本地 UAG 镜像上传到 Blob 容器。

```
>Add-AzVhd -ResourceGroupName $resourceGroup -LocalFilePath $imagePath -Destination $imageURI -NumberOfUploaderThreads 32
```

在 Azure 门户中，浏览到 Storage Accounts → storageaccountuag2412 → Containers → uag2412-vhd，确认 VHD 已存在。

### 步骤 6：创建 Azure 托管映像

从上传的 UAG VHD 创建 Azure 托管映像。这是 Azure 停用非托管磁盘后当前托管磁盘部署工作流的一部分。

1. 打开 Azure 门户，搜索 Images，选择 Create。
2. 选择正确的订阅、资源组和 Azure 区域。
3. 提供托管映像名称。
4. 使用上传的 UAG VHD 配置映像源（或者如果门户工作流有要求，先从该 VHD 创建托管磁盘）。
5. 根据所提供的 UAG 镜像设置 Linux 操作系统属性、OS 状态和 Hyper-V 代次。
6. 检查设置，创建映像，并确认其显示在 Images 下。

Managed Image Name : UAG2609-ManagedImage

Resource Group : ushrestha-rg

Azure Region : westus2

Operating System : Linux

Source : UAG 2609 VHD

<strong>注意</strong>请在部署 INI 文件中使用完全一致的托管映像名称。并对照您的 UAG VHD 验证映像源和代次设置。

### 步骤 7：创建 UAG 部署 INI 文件

创建文件 uag12-azure.ini，包含以下配置。将所有占位符值替换为您的 Azure 环境详细信息。以下是最小参数的示例，您可以根据需要进行修改。

```
[General]

# Name of the Azure virtual machine
name=H8-UAG02

# Enable SSH access if needed
sshEnabled=true
sshPasswordAccessEnabled=true

# UAG OS hostname: use the same name as the Azure VM
uagName=H8-UAG02

# Two-NIC deployment option
deploymentOption=twonic
honorCipherOrder=true

[Azure]

# Azure subscription and deployment location
subscriptionID=your_azure_subscription_ID
resourceGroupName=your_azure_rg_name
location=westus2

# Managed image created in Step 6
managedImageName=UAG2609-ManagedImage

# VM size and Azure virtual network as needed
vmSize=Standard_A2_v2
virtualNetworkName=your_vnet_name

# eth0: Internet-facing network
subnetName0=Subnet_DESKTOP
publicIPAddressName0=UAG_Public_IP

# eth1: Management network
subnetName1=Subnet_MGMT

# Optional: NSG can be associated after deployment
#networkSecurityGroupName0=UAGInternetSG
```

### 步骤 8：使用 PowerShell 部署 UAG

#### 步骤 8.1：注册 Azure 标准安全类型功能（可选）

检查或注册 UseStandardSecurityType，前提是所选部署脚本和 Azure 订阅需要此功能。请在运行部署之前执行此检查。

```
>az feature register --namespace Microsoft.Compute --name UseStandardSecurityType
```

或者，使用 Azure PowerShell：

```
>Get-AzProviderFeature -FeatureName UseStandardSecurityType -ProviderNamespace Microsoft.Compute

>Register-AzProviderFeature -FeatureName UseStandardSecurityType -ProviderNamespace Microsoft.Compute

>Get-AzProviderFeature -FeatureName UseStandardSecurityType -ProviderNamespace Microsoft.Compute

>Register-AzResourceProvider -ProviderNamespace Microsoft.Compute
```

等待注册状态显示为 Registered。注册通常是一次性的订阅操作。

#### 步骤 8.2：执行 UAG 部署脚本

导航到包含 UAG 部署脚本和 uag12-azure.ini 的目录，然后执行脚本。

```
>.\uagdeployaz_ps.ps1 .\uag12-azure.ini
```

按照脚本提示操作，包括在适用情况下输入管理员和 root 密码的提示。脚本将根据 INI 文件中定义的配置创建虚拟机和相关资源。

<strong>注意</strong><em>部署可能会覆盖同名的现有虚拟机。请仔细检查虚拟机名称，尤其是在生产环境中。</em>

### 步骤 9：关联网络安全组 (NSG)

UAG 部署完成后，将适当的 NSG 关联到面向公网的网络接口 (eth0)，公共 IP 即附加在该接口上。在 Azure 门户中，打开 Virtual Machines → H8-UAG02 → Networking，识别面向公网的网络接口，并关联 NSG。

Network Interface : eth0

Subnet : Subnet_DESKTOP

Public IP : UAG_Public_IP

NSG : UAGInternetSG

仅配置 Horizon 部署中已启用协议所需的入站规则。

| 协议 | 端口 | 用途 |
| --- | --- | --- |
| TCP | 443 | HTTPS / Horizon XML-API |
| UDP | 443 | UDP 隧道（配置时） |
| TCP | 8443 | Blast Extreme |
| UDP | 8443 | Blast Extreme |
| TCP | 4172 | PCoIP |
| UDP | 4172 | PCoIP |
| TCP | 9443 | UAG 管理 UI — 仅限管理网络 |
| TCP | 22 | SSH — 仅限受信任网络 |

![图片](img_001.webp)

<strong>注意</strong>仅关联 NSG 本身并不会启用远程访问。还必须配置 UAG 边缘服务、路由、DNS 以及必要的防火墙规则。

### 步骤 10：验证 UAG 部署

验证 UAG 虚拟机正在运行、两块网卡均已配置、公共 IP 已分配给预期的网卡，并且 NSG 允许必要的流量。从授权的管理网络访问 UAG 管理 UI：

https://<UAG-IP-Address>:9443/admin

根据需要配置 Horizon Settings、Connection Server 连接、TLS 证书以及 Blast 和 Tunnel 外部 URL。然后从外部客户端测试 Horizon Client 连接。

![图片](img_002.webp)

## 参考资料

Omnissa UAG 2609 — 使用 PowerShell 部署到 Microsoft Azure：

https://docs.omnissa.com/UnifiedAccessGatewayDeployandConfigure-V2609/PowerShelldeploymenttoMicrosoftAzure

Omnissa UAG — 准备客户端：

https://docs.omnissa.com/bundle/UnifiedAccessGatewayDeployandConfigureV2412/page/PreparetheClient.html

Microsoft Learn — Add-AzVhd：

https://learn.microsoft.com/en-us/powershell/module/az.compute/add-azvhd
