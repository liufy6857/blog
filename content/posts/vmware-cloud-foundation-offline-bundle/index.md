---
title: "VMware Cloud Foundation 离线捆绑包"
date: 2022-06-07T00:00:00Z
lastmod: 2022-06-07T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC", "云平台", "离线包", "部署"]
---

最近我被指派负责公司内部的一个项目，要在我们其中一个完全隔离环境（Dark Site）中部署 VMware Cloud Foundation 4.x。团队开始研究如何在隔离环境中更新 VMware Cloud Foundation。我们查阅了介绍该流程的 VMware 官方文档。周末我决定在家庭实验室中使用 Intel NUC 部署嵌套式（Nested）VMware Cloud Foundation。另一篇博文将详细介绍如何在 Intel NUC 上部署嵌套式 VMware Cloud Foundation。

本篇实操指南将介绍如何下载 lcm-tools、清单（manifest）文件以及升级隔离/断网环境下的 VMware Cloud Foundation 所需的离线包（offline bundles）。

## 前提条件

---

在继续之前，您需要准备以下内容：

- 具有 VMware Cloud Foundation 授权权限的 VMware Customer Connect 账号。
- 一台具备互联网连接的终端（Linux 或 Windows）。
  - 在本演示中，我将使用一台 Windows 工作站。
- 已安装 Java Runtime Environment（JRE）
  - 可在[此处](https://www.java.com/en/download/manual.jsp)下载
- 已安装 WinSCP
  - 可在[此处](https://winscp.net/eng/index.php)下载
- 若要从 Windows 计算机上传清单文件，必须安装并配置好 OpenSSL。
- 与安全团队敲定流程，以便将 JSON 和 MD5 文件带出您的隔离环境。

## 下载 Bundle Transfer Utility

1. 在一台可访问互联网的计算机上下载 Bundle Transfer Utility。
  - 登录 VMware Customer Connect 并浏览至“Download VMware Cloud Foundation”页面。
  - 在“Select Version”字段中，选择您要升级到的目标版本。
  - 单击“Drivers & Tools”
  - 展开“VMware Cloud Foundation Tools”并单击“Go To Downloads”。
  - 单击 Bundle Transfer Utility 旁的“Download Now”。

![图片](img_001.webp)

1. 在连接到互联网的工作站上解压 lcm-tools-prod.tar.gz

## 下载 LCM 清单和离线包

---

### 在连网工作站上下载清单文件

> 这是一个结构化的元数据文件，其中包含有关版本物料清单（Bill of Materials，BOM）中包含的 VMware 产品版本信息。

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符（Command Prompt）。
2. 切换目录至您刚下载的“lcm-tools”文件夹
3. 切换目录至“bin”文件夹
   ![图片](img_002.webp)
   ![图片](img_003.webp)
4. 输入以下命令：（注意区分大小写！）
   此步骤需要一个拥有 VMware Cloud Foundation 授权权限的 MyVMware 账号。

```fallback
1./lcm-bundle-transfer-util --download --manifestDownload --depotUser Username
```

### 在连网工作站上下载离线包

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符（Command Prompt）。
2. 切换目录至您刚下载的“lcm-tools”文件夹
3. 切换目录至“bin”文件夹
   ![图片](img_004.webp)
   ![图片](img_003.webp)
4. 输入以下命令：（注意区分大小写！）

```fallback
1./lcm-bundle-transfer-util --download --outputDirectory absolute-path-output-dir --depotUser depotUser --sv current-vcf-version --p target-vcf-version
```

![图片](img_005.webp)

> 此步骤需要一个拥有 VMware Cloud Foundation 授权权限的 MyVMware 账号。（注意：如果使用的是 VxRail，则需添加 –pdu 或 –partnerDepotUser 参数。）注意：VCF 4.4.1 的 lcm-tools 新增了两个参数“–sv”和“–p”，不再需要生成 markerfile。

| 选项 | 说明 |
| --- | --- |
| –sv | current-vcf-version，当前的 VMware Cloud Foundation 版本。例如 4.3.1.1。如果未指定当前版本，该实用程序将默认使用 4.1.0.0。 |
| –p | target-vcf-version，目标 VMware Cloud Foundation 版本。例如 4.4.0.0。 |

1. 输入您的 MyVMware 密码
2. 针对提示“Do you want to download vRealize bundles?”进行确认，按 y 或 n
3. 指定您想要下载的软件包类型。输入以下选项之一：
  - all
  - install
  - patch

| 选项 | 描述 |
| --- | --- |
| all | 这将同时下载安装和升级 bundle。 |
| install | 这将仅下载用于部署新工作负载域的 INSTALL（安装）bundle。不会下载任何升级 bundle。 |
| patch | 这将仅下载用于升级管理域的 UPGRADE（升级）bundle。不会下载任何安装 bundle。 |

> 您也可以输入以逗号分隔的 bundle 名称列表来下载特定的 bundle。例如：bundle-38371, bundle-38378。

![图片](img_006.webp)

1. 下载完成后，您应该会看到以下输出。

![图片](img_007.webp)

## 将 Bundle Transfer Utility 上传到 SDDC Manager

---

1. 将步骤 1 中下载的“lcm-tools-prod.tar.gz”传输到能够访问 SDDC Manager 设备的计算机上。
2. 将“lcm-tools-prod.tar.gz”复制到 SDDC Manager 设备。

> 注意：我将使用 WinSCP 完成此任务，并把“lcm-tools-prod.tar.gz”复制到 SDDC Manager 设备的 /home/vcf/ 目录下。
>
> 如何使用 WinSCP 连接到 SDDC Manager
>
> 1. 打开 WinSCP
> 2. 将文件协议设置为“SCP”
> 3. 提供 SDDC Manager 的主机名或 IP（例如，sddc-manager.esx.lab）
> 4. 端口号应为 22
> 5. 用户名应为“vcf”
> 6. 输入“vcf”的密码并点击登录 ![图片](img_008.webp)

![图片](img_009.webp)

1. 使用“vcf”用户帐户通过 SSH 登录到 SDDC Manager 设备。
2. 输入“su”切换到 root 用户。
3. 创建 lcm-tools 目录

```bash
1 mkdir /opt/vmware/vcf/lcm/lcm-tools
```

1. 将“lcm-tools-prod.tar.gz”解压到新建的“lcm-tools”目录中。

```bash
1tar -xvzf /home/vcf/lcm-tools-prod.tar.gz -C /opt/vmware/vcf/lcm/lcm-tools/
```

![图片](img_010.webp)

1. 将“lcm-tools-prod.tar.gz”解压到新的“lcm-tools”目录后，需要设置权限。

```bash
1cd /opt/vmware/vcf/lcm/
2chown vcf_lcm:vcf -R lcm-tools
3chmod 750 -R lcm-tools
```

1. 在“lcm-tools”目录上设置权限后，“exit”退出“su”用户

![图片](img_011.webp)

1. 导航至 /opt/vmware/vcf/lcm/lcm-tools/bin/ 目录
2. 验证实用工具版本是否与目标版本匹配。运行以下命令以显示该工具的版本：

> ./lcm-bundle-transfer-util -v

![图片](img_012.webp)

> 注意：您可能需要以“root”身份应答 CEIP

## 在 SDDC Manager 上上传并导入 LCM 清单 (manifest)

---

### 将清单 (manifest) 文件上传到 SDDC Manager

1. 打开 WinSCP 并连接到 SDDC Manager 虚拟机
2. 在 WinSCP 中切换目录

```fallback
1/home/vcf/
```

1. 将下载的清单 (manifest) 文件复制到 SDDC Manager 上的某个目录中（例如 /home/vcf/）

```fallback
1lcmManifestv1.json
```

### 导入清单 (manifest) 文件

1. 通过 SSH 登录到 SDDC Manager 虚拟机
2. 切换到以下目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. 运行以下命令：

```fallback
1./lcm-bundle-transfer-util --update --sourceManifestDirectory Manifest-Downloaded-Directory --sddcMgrFqdn "SDDC Manager FQDN" --sddcMgrUser administrator@vsphere.local
2
```

![图片](img_013.webp)

1. 等待工具验证清单（manifest）文件
2. 流程完成后，您应该会看到以下输出。

![图片](img_014.webp)

### 在 SDDC Manager 客户端中验证清单导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转到“Developer Center”
2. 选择“API Explorer”和“APIs for managing LCM Manifest”

![图片](img_015.webp)

1. 展开“GET”并选择“Execute”
2. 在 Response 下选择“Manifest”并检查输出，以验证清单已上传。

![图片](img_016.webp)

大功告成！您已成功将清单文件导入到 SDDC Manager 中。

## 在 SDDC Manager 上上传并导入离线包（Offline Bundles）

---

### 将更新包上传到 SDDC Manager 虚拟机

> 在本演示中，我们假设已将更新包复制回隔离网络（dark site）环境。

1. 打开 WinSCP 并连接到 SDDC Manager 虚拟机
2. 在 WinSCP 中切换目录

```fallback
1/nfs/vmware/vcf/nfs-mount/
```

1. 创建一个文件夹（例如 VCF_Offline_Upload）
2. 将下载的以下内容复制到 SDDC Manager 上新建的目录中

```fallback
1  ├── bundles (Folder)
2  ├── manifests (Folder)
3  ├── tmp (folder)
4  ├── deltafileDownloaded
5  ├── deltafileDownloaded.md5
6  ├── index.v3
```

![图片](img_017.webp)

### 在 SDDC Manager 虚拟机中，更改已上传 bundle 的所有权和权限

1. 通过 SSH 登录到 SDDC Manager 虚拟机
2. 运行以下命令：

```fallback
1chmod -R 0777 /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_018.webp)

### 在 SDDC Manager 虚拟机中，导入更新包

1. 通过 SSH 登录到 SDDC Manager 虚拟机
2. 切换到以下目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. 运行以下命令：

```fallback
1./lcm-bundle-transfer-util -upload -bundleDirectory /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_019.webp)

1. 等待工具验证所有文件。这可能需要一段时间。* 注意：如果您登录到 SDDC Manager 管理界面，可以查看到导入过程。

> 请等待所有 bundle 上传完成后，再继续进行升级。

1. 流程完成后，您应该会看到以下输出。

![图片](img_020.webp)

### 在 SDDC Manager 客户端中验证导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转到“生命周期管理”（Lifecycle Management）并选择“捆绑包管理”（Bundle Management）
   ![图片](img_021.webp)
2. 您应该可以在“生命周期管理”中看到适用于您环境的捆绑包。单击“下载历史记录”（download history）将显示所有已导入的组件。
   ![图片](img_022.webp)
   ![图片](img_023.webp)

大功告成！您已成功将离线捆绑包导入到 SDDC Manager 中。

## 参考来源

[VMware Cloud Foundation 的离线捆绑包下载](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.4/vcf-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html)

[深入探究 VMware Cloud Foundation – 第 1 部分 构建嵌套实验环境](https://blogs.vmware.com/cloud-foundation/2020/01/31/deep-dive-into-vmware-cloud-foundation-part-1-building-a-nested-lab/)
