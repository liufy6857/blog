---
title: "VMware Cloud Foundation 4.2 未找到 LCM 清单 (Manifest)"
date: 2021-07-25T00:00:00Z
lastmod: 2021-07-25T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC", "云平台", "排错"]
---

### 问题：VCF 版本信息调用失败且 LCM MANIFEST NOT FOUND

![图片](img_001.webp)

最近，我被分配到公司内部的一个项目中，负责在我们的一个隔离机房（Dark Site）中部署 VMware Cloud Foundation 4.2。在成功部署并首次登录 SDDC Manager 后，界面上出现了一条红色横幅，内容如下：

```fallback
1VCF version information call failed. http failure for https://<sddc manager url>/ui/api/v1/release?domainid=56a7183-5e47-4cd2-982b-4ea5d87be95: 404 error not found
2
```

访问相关 URL 时显示“LCM MANIFEST NOT FOUND”。在查阅 VCF 4.2 发行说明（Release Notes）后，我们在已知问题中找到了“LCM MANIFEST NOT FOUND”。当 Manifest 文件过期或不存在时，就会显示此错误。发行说明中给出的解决方案是下载最新的 Manifest，并使用 LCM 工具将其上传到 SDDC Manager。

下面我将详细介绍如何下载最新的 LCM Manifest 并将其上传到 SDDC Manager 中。

### 前提条件

在继续之前，您需要准备好以下内容：

- 处于物理隔离（Airgap）环境之外的 LCM 工具（Bundle Transfer Utility）。LCM 工具已内置在 SDDC Manager 中。
  - 注意：也可以在 VMware Cloud Foundation 下载页面的 [“Drivers and Tools”](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=VCF420_TOOLS&productId=1121) 下找到。
- 拥有 VMware Cloud Foundation 授权的 MyVMware 账号。
- 具备互联网连接的终端设备（Linux 或 Windows）。
  - 本次演示将使用 Windows 10 工作站。
- 已安装 Java 运行时环境（JRE）
  - 可在[此处](https://www.java.com/en/download/manual.jsp)下载
- 已安装 WinSCP
  - 可在[此处](https://winscp.net/eng/index.php)下载

### 如何通过 SSH 登录 SDDC Manager

> 您可以使用从 1803 版本开始内置于 Windows 10 的 openSSH 客户端，也可以使用 PuTTY

1. 使用用户名“vcf”及对应密码

![图片](img_002.webp)

## 如何下载 LCM Manifest 并导入至 SDDC Manager

##### 1. 获取 LCM 工具

获取 LCM 工具的方法有两种：

1. 从 MyVMware 下载 LCM 工具。该工具可在 VMware Cloud Foundation 下载页面的 [“Drivers and Tools”](https://my.vmware.com/group/vmware/downloads/details?downloadGroup=VCF420_TOOLS&productId=1121) 下找到。
2. 将 LCM 工具从内部 SDDC Manager 虚拟机复制到具有互联网连接的外部工作站。

```fallback
1Note: You can skip the section below if you choose to download the LCM tools from MyVMware.
2
```

#### 将 LCM 工具从内部 SDDC Manager 虚拟机复制到具有互联网连接的外部工作站。

###### 使用 WinSCP 连接到 SDDC Manager

1. 打开 WinSCP
2. 将文件协议设置为“SCP”
3. 提供 SDDC Manager 的主机名或 IP 地址（例如 sddc-manager.esx.lab）
4. 端口号应为 22
5. 用户名应为“vcf”
6. 输入“vcf”的密码并点击登录

![图片](img_003.webp)

###### 将 LCM 工具从内部 SDDC Manager 复制到工作站。

1. 在 WinSCP 中切换目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/
```

1. 将以下文件夹复制到复制 markerfile 的同一目录下：* bin * conf * lib

![图片](img_004.webp)

###### 验证目录内容

```fallback
 1 ├── bin
 2 	├── bundle-signing-tool
 3 	├── bundle-signing-tool.bat
 4 	├── lcm-bundle-transfer-util
 5 	├── lcm-bundle-transfer-util.bat
 6 	├── lcm-create-bundle
 7 	├── lcm-create-bundle.bat
 8 	├── lcm-debug-tool
 9 	├── lcm-debug-tool.bat
10 	├── lcm-validate-bundle
11 	├── lcm-validate-bundle.bats
12 	├── sddcmanager-skip-level-upgrade
13 	├── sddcmanager-skip-level-upgrade.bat
14├── conf
15        ├── skiplevelupgrade
16 	├── telemetry
17 	├── application-prod.properties
18 	├── application-skiplevelupgrade.properties
19 	├── feature.properties
20 	├── logback-prod.xml
21 	├── logback-skiplevelupgrade.xml
22 	├── logback.xml
23 	├── README.txt
24 ├──  lib
25        ├── *.jar files
```

###### 将你在内部工作站上创建的目录内容复制到具有互联网连接的外部工作站。

> 在本演示中，我们将假定我已经将 LCM 工具复制到了暗网站点（dark site）环境之外。

#### 2. 在连接互联网的工作站上下载清单（Manifest）

> 此部分需要一个具有 VMware Cloud Foundation 权利的 MyVMware 帐户。

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符。
2. 切换目录到解压 LCM 工具的文件夹。
3. 切换目录到“bin”文件夹
   ![图片](img_005.webp)
   ![图片](img_006.webp)
4. 输入以下命令：（注意区分大小写！）

```fallback
1.\lcm-bundle-transfer-util --download --manifestDownload --outputDirectory C:\temp\VCF-Demo\ --depotUser 'MyVMware Account' 
2
```

1. 输入你的 MyVMware 密码
2. 该工具应开始下载所需的清单文件
3. 下载完成后，你应该会看到以下输出。

![图片](img_007.webp)

#### 3. 将清单文件上传到 SDDC Manager 虚拟机

> 在本演示中，我们将假定我已经将更新包复制回了暗网站点（dark site）环境中。

1. 打开 WinSCP 并连接到 SDDC Manager 虚拟机
2. 在 WinSCP 中切换目录

```fallback
1/home/vcf
```

1. 将下载的清单文件复制到 SDDC Manager 上的某个目录（例如 /home/vcf/）中

```fallback
1 lcmManifestv1.json
2
```

![图片](img_008.webp)

#### 4. 导入清单文件

1. 通过 SSH 连接到 SDDC Manager 虚拟机
2. 切换到以下目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. 运行以下命令：（注意区分大小写！）

```fallback
1./lcm-bundle-transfer-util --update --sourceManifestDirectory Manifest-Downloaded-Directory --sddcMgrFqdn "SDDC Manager FQDN" --sddcMgrUser administrator@vsphere.local
2
```

![图片](img_009.webp)

1. 等待工具验证清单文件
2. 该过程完成后，你应该会看到以下输出。

![图片](img_010.webp)

#### 5. 在 SDDC Manager 客户端中验证导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转至“Developer Center”
2. 选择“API Explorer”，然后选择“APIs for managing LCM Manifest”

![图片](img_011.webp)

1. 展开“GET”并选择“Execute”
2. 在 Response 下选择“Manifest”，并查看输出以验证清单是否已上传。

![图片](img_012.webp)

1. 你应该会看到 SDDC Manager 中不再显示红色横幅

![图片](img_013.webp)

大功告成！您已成功将清单文件导入 SDDC Manager。
