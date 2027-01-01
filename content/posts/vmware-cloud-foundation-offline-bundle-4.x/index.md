---
title: "VMware Cloud Foundation 4.2 离线包"
date: 2021-01-25T00:00:00Z
lastmod: 2021-01-25T00:00:00Z
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC", "云平台", "离线包", "部署"]
---

### 博客文章更新于 2022 年 6 月 7 日

请[点击此处](https://www.vjonathan.com/post/vmware-cloud-foundation-offline-bundle/#uploading-and-importing-the-offline-bundles-on-the-sddc-manager)查看介绍 lcm-tool 最新变化的新博文。

目前这篇博文介绍了如何使用 markerfile 下载 VCF bundle 升级包。随着随 VCF 4.4.1 推出的全新 LCM Tools，该流程已不再需要。

### 博客文章更新于 2022 年 3 月 4 日，以包含 VMware Cloud Foundation 4.4 的变更

---

> 在将环境从 4.3 升级到 4.4 以及部署新的 VMware Cloud Foundation 4.4 环境时，我发现 SDDC Manager Appliance 内不再内置“lcm-tools”。经过一番调研后，我注意到[有关升级到 4.4 版本时离线 bundle 流程的 VMware 文档已经发生变化](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.4/vcf-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html)。

最近我被分配到公司内部的一个项目中，负责在我们的一处隔离站点（dark site）内部署 VMware Cloud Foundation 4.x。团队开始调研在隔离站点内部署 VMware Cloud Foundation 时的更新方法。我们找到了一份介绍该流程的 [VMware 文档](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.1/vcf-41-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html)。在周末，我决定使用 Intel NUC 在[我的家庭实验室中部署嵌套的 VMware Cloud Foundation](https://blogs.vmware.com/cloud-foundation/2020/01/31/deep-dive-into-vmware-cloud-foundation-part-1-building-a-nested-lab/)。另一篇博文将详细介绍如何在 Intel NUC 上部署嵌套的 VMware Cloud Foundation。

本演练将介绍如何下载 lcm-tools、清单（manifest）文件以及升级隔离站点/离线断网 VMware Cloud Foundation 环境所需的离线 bundle 包。

## 前提条件

---

在继续之前，您需要具备以下条件：

- 拥有 VMware Cloud Foundation 授权权限的 VMware Customer Connect 账户。
- 一台具备互联网连接的终端设备（Linux 或 Windows）。
  - 在本次演示中，我将使用一台 Windows 工作站。
- 已安装 Java Runtime Environment（JRE）
  - 可在此处[下载](https://www.java.com/en/download/manual.jsp)
- 已安装 WinSCP
  - 可在此处[下载](https://winscp.net/eng/index.php)
- 要从 Windows 计算机上传清单文件，必须安装并配置 OpenSSL。
- 与安全团队制定好将 JSON 和 MD5 文件带出环境的相关流程。

## 将 Bundle Transfer Utility 上传至 SDDC Manager

---

### 下载 Bundle Transfer Utility

1. 在具备互联网访问权限的计算机上下载 Bundle Transfer Utility。
  - 登录 VMware Customer Connect 并浏览至“下载 VMware Cloud Foundation”页面。
  - 在“选择版本（Select Version）”字段中，选择您要升级到的版本。
  - 点击“驱动程序和工具（Drivers & Tools）”
  - 展开“VMware Cloud Foundation Tools”并点击“转至下载（Go To Downloads）”。
  - 点击 Bundle Transfer Utility 的“立即下载（Download Now）”。

![图片](img_001.webp)

### 将 Bundle Transfer Utility 上传至 SDDC Manager

1. 将在步骤 1 中下载的“lcm-tools-prod.tar.gz”传输到能够访问 SDDC Manager Appliance 的计算机上。
2. 将“lcm-tools-prod.tar.gz”复制到 SDDC Manager Appliance 上。

> 注意：我将使用 WinSCP 来完成此任务，并将“lcm-tools-prod.tar.gz”复制到 SDDC Manager Appliance 的 /home/vcf/ 目录下。
>
> 如何使用 WinSCP 连接到 SDDC Manager
>
> 1. 打开 WinSCP
> 2. 将文件协议设置为“SCP”
> 3. 提供 SDDC Manager 的主机名或 IP（例如，sddc-manager.esx.lab）
> 4. 端口号应为 22
> 5. 用户名应为“vcf”
> 6. 输入“vcf”的密码并点击登录 ![图片](img_002.webp)

![图片](img_003.webp)

1. 使用“vcf”用户账户通过 SSH 登录到 SDDC Manager 设备。
2. 输入“su”切换到 root 用户。
3. 创建 lcm-tools 目录

> mkdir /opt/vmware/vcf/lcm/lcm-tools

1. 将“lcm-tools-prod.tar.gz”解压到新建的“lcm-tools”目录中。

> tar -xvzf /home/vcf/lcm-tools-prod.tar.gz -C /opt/vmware/vcf/lcm/lcm-tools/

![图片](img_004.webp)

1. 将“lcm-tools-prod.tar.gz”解压到新的“lcm-tools”目录后，需要设置权限。

```bash
1cd /opt/vmware/vcf/lcm/
2chown vcf_lcm:vcf -R lcm-tools
3chmod 750 -R lcm-tools
```

1. 在“lcm-tools”目录上设置权限后，“exit”（退出）“su”用户

![图片](img_005.webp)

1. 导航到 /opt/vmware/vcf/lcm/lcm-tools/bin/ 目录
2. 验证该工具的版本是否与目标版本匹配。运行以下命令以显示该工具的版本：

> ./lcm-bundle-transfer-util -v

![图片](img_006.webp)

## 如何生成标记文件 (Marker File)

---

### 通过 SSH 登录 SDDC Manager 虚拟机

> 您可以使用从 1803 版本开始内置于 Windows 10 中的 openSSH 客户端，也可以使用 Putty

1. 使用用户名“vcf”和密码

![图片](img_007.webp)

1. 切换目录至以下位置：

> cd /opt/vmware/vcf/lcm/lcm-tools/bin

![图片](img_008.webp)

1. 运行以下命令以生成标记文件

> 引用自 VMware：“标记文件（名为 markerFile）是一个 JSON 文件，其中包含有关 SDDC Manager 上当前运行的软件版本的信息。它还包含生成此文件之前下载的 Bundle ID。markerFile.md5 包含 markerFile 的校验和。”

```fallback
1./lcm-bundle-transfer-util --generateMarker
```

如果您看到“Succesfully created Marker file: /home/vcf/markerFile and Marker MD5 file: /home/vcf/markerFile.md5”，则说明生成命令已成功执行。

![图片](img_009.webp)

### 将标记文件从内部 SDDC Manager 虚拟机复制到具有 Internet 连接的外部工作站

1. 通过 WinSCP 连接到 SDDC Manager 后，确认您处于“/home/vcf”目录中。
2. 将以下文件复制到您在工作站上创建的目录中（例如 c:\temp\vcf-upgrade） * markerFile * markerFile.MD5

![图片](img_010.webp)

1. 将您在内部工作站上创建的目录内容复制到具有 Internet 连接的外部工作站。

> 在本演示中，我们将假设我已经下载了 lcm-tools，并且标记文件已复制到暗室/离线环境之外。

## 下载清单 (Manifest) 和离线 Bundle

---

### 在连接了 Internet 的工作站上下载清单文件

> 这是一个结构化的元数据文件，其中包含有关发行版物料清单 (Bill of Materials) 中所包含的 VMware 产品版本的信息。

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符（Command Prompt）。
2. 切换目录到从内部工作站复制过来的文件夹。
3. 切换目录到“bin”文件夹
   ![图片](img_011.webp)
   ![图片](img_012.webp)
4. 输入以下命令：（注意区分大小写！）
   此部分需要一个拥有 VMware Cloud Foundation 授权的 MyVMware 帐户。

```fallback
1./lcm-bundle-transfer-util --download --manifestDownload --depotUser Username
```

### 在连接互联网的工作站上下载离线包

1. 在可访问互联网的工作站上，以管理员身份运行 PowerShell 或命令提示符（Command Prompt）。
2. 切换目录到从内部工作站复制过来的文件夹。
3. 切换目录到“bin”文件夹
   ![图片](img_011.webp)
   ![图片](img_012.webp)
4. 输入以下命令：（注意区分大小写！）
   此部分需要一个拥有 VMware Cloud Foundation 授权的 MyVMware 帐户。（注意：如果您使用的是 VxRail，则需要添加 –pdu 或 –partnerDepotUser 开关。）

```fallback
1.\lcm-bundle-transfer-util --download --outputDirectory C:\temp\VCF-Demo\ --depotUser 'MyVMware Account' --markerFile C:\temp\VCF-Demo\markerFile --markerMd5File C:\temp\VCF-Demo\markerFile.md5
```

1. 输入您的 MyVMware 密码
2. 验证正在下载的文件和版本
3. 输入“y”继续
4. 该工具应开始下载所需的文件
   ![图片](img_013.webp)
   ![图片](img_014.webp)
   ![图片](img_015.webp)
5. 下载完成后，您应该会看到以下输出。

## 在 SDDC Manager 上上传并导入清单文件（Manifest）

---

### 将清单文件上传到 SDDC Manager

1. 打开 WinSCP 并连接到 SDDC Manager 虚拟机
2. 在 WinSCP 中切换目录

```fallback
1/home/vcf/
```

1. 将下载的清单文件复制到 SDDC Manager 上的某个目录中（例如 /home/vcf/）

```fallback
1lcmManifestv1.json
```

### 导入清单文件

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

![图片](img_016.webp)

1. 等待工具验证清单文件
2. 该流程完成后，您应该会看到以下输出。

![图片](img_017.webp)

### 在 SDDC Manager 客户端中验证清单导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转到“Developer Center”（开发人员中心）
2. 选择“API Explorer”（API 浏览器）和“APIs for managing LCM Manifest”（用于管理 LCM 清单的 API）

![图片](img_018.webp)

1. 展开“GET”并选择“Execute”（执行）
2. 在 Response（响应）下选择“Manifest”，并检查输出以验证清单是否已成功上传。

![图片](img_019.webp)

大功告成！您已成功将清单文件导入到 SDDC Manager 中。

## 在 SDDC Manager 上上传并导入离线包

---

### 将更新包上传到 SDDC Manager 虚拟机

> 在本演示中，我们将假设已将更新包复制回暗室（离线）环境中。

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

![图片](img_020.webp)

### 在 SDDC Manager 虚拟机中，更改已上传 bundle 的所有权和权限

1. 通过 SSH 登录到 SDDC Manager 虚拟机
2. 运行以下命令：

```fallback
1chmod -R 0777 /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_021.webp)

### 在 SDDC Manager 虚拟机中，导入更新 bundle

1. 通过 SSH 登录到 SDDC Manager 虚拟机
2. 切换到以下目录

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. 运行以下命令：

```fallback
1./lcm-bundle-transfer-util -upload -bundleDirectory /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_022.webp)

1. 等待工具验证所有文件。这可能需要一些时间。* 注意：如果登录 SDDC Manager 管理界面，可以查看到导入进度。

> 请等待所有 bundle 上传完成后再继续进行升级。

1. 流程完成后，您应该会看到以下输出。

![图片](img_023.webp)

### 在 SDDC Manager 客户端中验证导入

1. 使用 Web 浏览器登录 SDDC Manager 客户端。

```fallback
1https://sddc-manager.esx.lab
```

1. 转到“Lifecyle Management”（生命周期管理）并选择“Bundle Management”（Bundle 管理）
   ![图片](img_024.webp)
2. 您应该会在 Lifecyle Management 中看到适用于您环境的 bundle。单击“Download History”（下载历史记录）将显示所有已导入的组件。
   ![图片](img_025.webp)
   ![图片](img_026.webp)

大功告成！您已成功将离线 bundle 导入到 SDDC Manager 中。

## 参考来源

[VMware Cloud Foundation 离线 Bundle 下载](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.4/vcf-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html)

[深入探究 VMware Cloud Foundation – 第 1 部分：构建嵌套实验环境](https://blogs.vmware.com/cloud-foundation/2020/01/31/deep-dive-into-vmware-cloud-foundation-part-1-building-a-nested-lab/)
