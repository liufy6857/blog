---
title: "VMware Cloud Foundation：SDDC Manager 缺少 VMware 兼容性数据"
date: 2023-07-16T00:00:00Z
lastmod: 2023-07-16T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC", "云平台", "排错"]
---

最近在将我管理的一个 VCF 环境从 4.5 升级到 5.0 时，升级 SDDC Manager 后遇到了以下 LCM 错误：

```fallback
1Failed to retrieve silenced health checks. A problem has occurred on the server. Please retry or contact the service provider and provide the reference token.
2Retrieving update patches bundles failed. Unable to retrieve aggregated LCM bundles: Error in getDomainBomVersion(): Encountered error requesting http://127.0.0.1/v1/system/upgradables api: 409 - "{\"errorCode\":\"LCM_ERROR_MGMT_DOMAIN_NOT_FOUND\",\"arguments\":[],\"message\":\"Management Domain not found\",\"referenceToken\":\"QLMSVA\"}"
3Retrieving update patches bundles failed. Unable to retrieve aggregated LCM bundles: Error in getDomainBomVersion(): Encountered error requesting http://127.0.0.1/v1/system/upgradables api: 500 - "{\"errorCode\":\"VCF_ERROR_INTERNAL_SERVER_ERROR\",\"arguments\":[],\"message\":\"A problem has occurred on the server. Please retry or contact the service provider and provide the reference token.\",\"causes\":[{\"type\":\"com.vmware.evo.sddc.lcm.model.error.LcmException\",\"message\":\"Failed to validate if SDDC Manager with version 5.0.0.0-21822418 is compatible with system.\"}],\"referenceToken\":\"76UR6K\"}"
4Retrieving update patches bundles failed. Unable to retrieve aggregated LCM bundles: Error in getDomainBomVersion(): Encountered error requesting http://127.0.0.1/v1/system/upgradables api: 500 - "{\"errorCode\":\"VCF_ERROR_INTERNAL_SERVER_ERROR\",\"arguments\":[],\"message\":\"A problem has occurred on the server. Please retry or contact the service provider and provide the reference token.\",\"causes\":[{\"type\":\"com.vmware.evo.sddc.lcm.model.error.LcmException\",\"message\":\"Failed to validate if SDDC Manager with version 5.0.0.0-21822418 is compatible with system.\"}],\"referenceToken\":\"EEVA7E\"}"
5Retrieving update patches bundles failed. Unable to retrieve aggregated LCM bundles: Error in getDomainBomVersion(): Encountered error requesting http://127.0.0.1/v1/system/upgradables api: 500 - "{\"errorCode\":\"VCF_ERROR_INTERNAL_SERVER_ERROR\",\"arguments\":[],\"message\":\"A problem has occurred on the server. Please retry or contact the service provider and provide the reference token.\",\"causes\":[{\"type\":\"com.vmware.evo.sddc.lcm.model.error.LcmException\",\"message\":\"Failed to validate if SDDC Manager with version 5.0.0.0-21822418 is compatible with system.\"}],\"referenceToken\":\"IPC75R\"}"
6Retrieving update patches bundles failed. Unable to retrieve aggregated LCM bundles: Error in getDomainBomVersion(): Encountered error requesting http://127.0.0.1/v1/system/upgradables api: 500 - "{\"errorCode\":\"VCF_ERROR_INTERNAL_SERVER_ERROR\",\"arguments\":[],\"message\":\"A problem has occurred on the server. Please retry or contact the service provider and provide the reference token.\",\"causes\":[{\"type\":\"com.vmware.evo.sddc.lcm.model.error.LcmException\",\"message\":\"Failed to validate if SDDC Manager with version 5.0.0.0-21822418 is compatible with system.\"}],\"referenceToken\":\"UM61AQ\"}"
7VMware compatibility data is missing. To download and update the compatibility data, see the documentation.
```

![图片](img_001.webp)

我管理的大多数 VCF/VCF on VxRail 环境都是物理隔离（air-gapped）环境，没有代理服务器或互联网访问权限。在查阅日志和文档后，我意识到 SDDC Manager 中缺少了一个“Compatibility Matrix”（兼容性列表）JSON 文件。查阅 VMware Docs 中的离线 bundle 文档后，我发现自己跳过了导入兼容性列表的步骤。同时我还找到了一篇 VMware KB，其中介绍了如何禁用“升级兼容性检查”（upgrade compatibility checks）作为权宜之计。

在本演练中，我将详细介绍如何下载兼容性数据并上传到 SDDC Manager，或者如何绕过升级兼容性检查。

## 将兼容性数据下载并上传至 SDDC Manager

### 前提条件

---

在继续之前，您需要满足以下条件：

- 具有 VMware Cloud Foundation 授权的 VMware Customer Connect 账户。
- 具有互联网连接的终端（Linux 或 Windows）。
  - 在本演示中，我将使用一台 Windows 工作站。
- 已安装 Java Runtime Environment
  - 可在[此处](https://www.java.com/en/download/manual.jsp)下载
- 已安装 WinSCP
  - 可在[此处](https://winscp.net/eng/index.php)下载
- 与安全团队敲定流程，以便将 JSON 文件从外部环境带入内部。

### 下载 Bundle Transfer Utility

---

1. 在具有互联网访问权限的计算机上下载 Bundle Transfer Utility。
  - 登录 VMware Customer Connect 并浏览至“Download VMware Cloud Foundation”页面。
  - 在“Select Version”字段中，选择您要升级的目标版本。
  - 点击“Drivers & Tools”
  - 展开“VMware Cloud Foundation Tools”并点击“Go To Downloads”。
  - 点击 Bundle Transfer Utility 旁的“Download Now”。

![图片](img_002.webp)

1. 在已连接互联网的工作站上解压 lcm-tools-prod.tar.gz

### 下载兼容性数据

---

#### 在连接互联网的工作站上下载兼容性数据

> 这是一个结构化的元数据文件，包含该版本物料清单（Bill of Materials）中所包含的 VMware 产品版本信息。

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符（Command Prompt）。
2. 切换目录到您刚才下载的“lcm-tools”文件夹
3. 切换目录到“bin”文件夹
   ![图片](img_003.webp)
   ![图片](img_004.webp)
4. 输入以下命令：（注意区分大小写！）
   此步骤需要一个拥有 VMware Cloud Foundation 授权的 MyVMware 账户。

```powershell
1.\lcm-bundle-transfer-util --download --compatibilityMatrix --depotUser Username
2
```

> 如果您使用的是 VCF on VxRail，也可以使用以下命令。此部分需要拥有 VMware Cloud Foundation 授权的 MyVMware 账户以及 Dell 账户。

```powershell
1.\lcm-bundle-transfer-util --download --compatibilityMatrix --depotUser Username --pdu Username
2
```

![图片](img_005.webp)

### 将 Bundle Transfer Utility 上传至 SDDC Manager

---

1. 将第 1 步下载的“lcm-tools-prod.tar.gz”传输到能够访问 SDDC Manager 设备（Appliance）的计算机上。
2. 将“lcm-tools-prod.tar.gz”复制到 SDDC Manager 设备中。

> 注意：我将使用 WinSCP 来完成此任务，并将“lcm-tools-prod.tar.gz”复制到 SDDC Manager 设备上的 /home/vcf/ 目录。
>
> 如何使用 WinSCP 连接到 SDDC Manager
>
> 1. 打开 WinSCP
> 2. 将文件协议设置为“SCP”
> 3. 提供 SDDC Manager 的主机名或 IP（例如：sddc-manager.sddc.esx.lab）
> 4. 端口号应为 22
> 5. 用户名应为“vcf”
> 6. 输入“vcf”的密码并点击登录 ![图片](img_006.webp)

![图片](img_007.webp)

1. 使用“vcf”用户账户通过 SSH 登录到 SDDC Manager 设备。
2. 输入“su”切换到 root 用户。
3. 创建 lcm-tools 目录

```bash
1 mkdir /opt/vmware/vcf/lcm/lcm-tools
```

1. 将“lcm-tools-prod.tar.gz”解压到新建的“lcm-tools”目录中。

```bash
1tar -xvzf /home/vcf/lcm-tools-prod.tar.gz -C /opt/vmware/vcf/lcm/lcm-tools/
```

![图片](img_008.webp)

1. 将“lcm-tools-prod.tar.gz”解压到新的“lcm-tools”目录后，需要设置权限。

```bash
1cd /opt/vmware/vcf/lcm/
2chown vcf_lcm:vcf -R lcm-tools
3chmod 750 -R lcm-tools
```

1. 在“lcm-tools”目录上设置权限后，“exit”退出“su”用户

![图片](img_009.webp)

1. 导航到 /opt/vmware/vcf/lcm/lcm-tools/bin/ 目录
2. 验证实用程序版本是否与目标版本匹配。运行以下命令显示实用程序版本：

> ./lcm-bundle-transfer-util -v

![图片](img_010.webp)

> 注意：您可能需要以“root”身份回应 CEIP（客户体验改进计划）提示

### 将兼容性数据上传并导入到 SDDC Manager

---

#### 将兼容性数据上传到 SDDC Manager

1. 打开 WinSCP 并连接到 SDDC Manager 虚拟机
2. 在 WinSCP 中切换目录
3. 通过 WinSCP 或命令行创建一个名为“Compatibility”的新目录。

> 注意：文件夹名称区分大小写。

![图片](img_011.webp)

1. 将下载的兼容性数据复制到 SDDC Manager 上的某个目录（例如 /home/vcf/Compatibility）

![图片](img_012.webp)

### 导入兼容性数据

1. 通过 SSH 登录 SDDC Manager 虚拟机
2. 切换到以下目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. 运行以下命令：

```bash
1./lcm-bundle-transfer-util --update --compatibilityMatrix --inputDirectory /home/vcf/ --sddcMgrFqdn FQDN -sddcMgrUser administrator@vsphere.local
2
```

1. 等待工具验证兼容性数据 JSON 文件。
2. 流程完成后，您应该会看到以下输出。

![图片](img_013.webp)

### 在 SDDC Manager 客户端中验证兼容性数据导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转到“Developer Center”
2. 选择“API Explorer”和“CompatibilityMatrix”

![图片](img_014.webp)

1. 展开“GET”并选择“Execute”
2. 在 Response 下选择“PageOfCompatibilityMatrix”并查看输出，以验证其是否已成功上传。

![图片](img_015.webp)

大功告成！您已成功将兼容性数据导入 SDDC Manager。

## 绕过 SDDC Manager 升级兼容性检查

### 禁用升级兼容性检查

1. 使用 vcf 用户通过 SSH 登录到 SDDC Manager 设备
2. 切换（su）到 root 用户
3. 编辑以下文件

```fallback
1vi /opt/vmware/vcf/lcm/lcm-app/conf/compatibility.flag
2
```

![图片](img_016.webp)

1. 将属性“vcf.compatibility.controllers.compatibilityCheckEnabled”更新为 false

![图片](img_017.webp)

1. 保存并关闭文件
2. 运行以下命令重启 Lifecycle Management

```fallback
1systemctl restart lcm
2
```

![图片](img_018.webp)

1. 继续进行升级

> 升级完成后，请重新启用兼容性检查，以确保针对未来升级的物料清单（BOM）兼容性防护机制生效。

### 重新启用兼容性检查

1. 使用 vcf 用户通过 SSH 登录到 SDDC Manager 设备
2. 切换（su）到 root 用户
3. 编辑以下文件

```fallback
1vi /opt/vmware/vcf/lcm/lcm-app/conf/compatibility.flag
2
```

![图片](img_016.webp)

1. 将属性 vcf.compatibility.controllers.compatibilityCheckEnabled 更新为 true

![图片](img_019.webp)

1. 保存并关闭文件
2. 运行以下命令重启 Lifecycle Management

```fallback
1systemctl restart lcm
2
```

![图片](img_018.webp)

## 参考来源

[下载 VMware Cloud Foundation 升级包](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.0/vcf-lifecycle/GUID-1670629D-ABAC-4349-9C8F-CECCF370DB5E.html#GUID-4D553D24-9DBA-47C6-A4FE-D737329C1C26__GUID-7772A450-FE57-4BDF-B751-D9F0C448369B)

[当因缺少兼容性数据导致升级不可用时绕过 SDDC Manager 升级兼容性检查 (90074)](https://kb.vmware.com/s/article/90074)
