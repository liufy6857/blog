---
title: "在 Amazon WorkSpaces Core 上的 Horizon Cloud Edge 中配置 Windows 桌面镜像"
date: 2025-06-26T04:39:26
lastmod: 2025-08-06T06:58:35
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "Horizon 8", "AWS", "Windows", "镜像", "桌面池"]
series: ["Horizon 8 on AWS WorkSpaces Core"]
series_order: 4
---

在 Amazon WorkSpaces Core 上的 Horizon Cloud 中，有两种方法可以将镜像从 Amazon EC2 自定义实例或 Workspaces Core 自定义镜像导入到 Edge 环境。本文将概述使用 Amazon EC2 自定义实例方法导入 Windows 11（BYOL）镜像的步骤。

![图片](img_001.webp)

<strong>注意：</strong>自 2025 年 6 月起，从 Amazon EC2 自定义实例导入镜像的流程已将 Horizon Agent 安装程序（HAI）的自动安装作为镜像导入工作流的一部分。然而，从 Workspaces Core 自定义镜像导入镜像时，必须手动安装 HAI。有关管理 Amazon WorkSpaces Core 部署镜像的详细信息，请参阅 [docs.comnissa.com](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/ManagingImageswDeploymentonawc.html)。https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/RepublishingImageVersionwMSAzure.html

导入镜像之前，您必须已在 Horizon Cloud Org（租户）中完成至少 1 个 Edge 部署。如果您尚未部署 Amazon WorkSpaces Core 上的 Horizon Cloud，请参考我之前的[文章](https://www.sharingforbetter.net/deploying-horizon-cloud-next-gen-edge-on-amazon-workspaces-core/)。

Amazon WorkSpaces Core 上 Horizon Cloud 的镜像创建步骤与 Horizon 8 POD 的镜像创建步骤略有不同。不过，如有需要，您可以参考我之前[文章](https://www.sharingforbetter.net/create-windows-desktop-byol-images-in-omnissa-horizon-8-on-amazon-workspace-core/)中的 Horizon 8 镜像步骤。

### 镜像创建任务

- 获取 Windows 11 ISO 镜像
- 创建或使用现有的 S3 存储桶，并上传 Windows 11 ISO 镜像
- 创建用于使用 EC2 Image Builder 导入镜像的 IAM 角色
- 创建用于使用 EC2 Image Builder 导入镜像的基础设施配置
- 使用 EC2 Image Builder 导入镜像
- 创建镜像和捆绑包
- 安装 HAI（Horizon Agent 安装程序）
- 将 Horizon Cloud Next-gen Edge 配对码导入镜像虚拟机
- 发布镜像

## 镜像创建工作流

![图片](img_002.webp)

<strong>创建 S3 存储桶并上传 Windows 11 ISO 镜像</strong>

1. 登录 AWS 控制台，找到 [S3] 服务 > 查找以“hcs-”开头的存储桶名称。该存储桶是在 Edge 部署过程中创建的。为了节省时间，我使用了这个存储桶。

选择 [Upload] 上传 Windows 11 ISO 镜像 > [Add files] > 定位已下载的 Windows 11 ISO 镜像 > 选择 [Upload]。

如果您希望为镜像创建单独的存储桶，这也是可以的。您可以参考我之前的博客[文章](https://www.sharingforbetter.net/create-windows-desktop-byol-images-in-omnissa-horizon-8-on-amazon-workspace-core/)。

![图片](img_003.webp)

![图片](img_004.webp)

![图片](img_005.webp)

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

确认 ISO 镜像上传完成。

![图片](img_009.webp)

创建用于使用 EC2 Image Builder 导入镜像的 IAM 角色

2. 在 AWS 控制台中，导航到 [IAM] > [Role] > [Create Role] > 选择 [AWS Service] 作为受信任实体 > 在用例中选择 [EC2] > [Next]

![图片](img_010.webp)

![图片](img_011.webp)

从下拉列表中选择以下权限 > 为角色命名 > [Create Role] > 确认角色已成功创建。

```
AmazonSSMManagedInstanceCore
EC2InstanceProfileForImageBuilder EC2InstanceProfileForImageBuilderECRContainerBuilds
```

![图片](img_012.webp)

![图片](img_013.webp)

创建用于使用 EC2 Image Builder 导入镜像的基础设施配置

3. 在 AWS 控制台中找到 [EC2 Image Builder]，在控制台左侧窗格中导航到 [Infrastructure Configuration] > 选择 [Create Infrastructure Configuration]

![图片](img_014.webp)

![图片](img_015.webp)

在常规部分中，填写您选择的 [Name] > 选择您在前一节中创建的 [IAM role] > 根据需要定义 [AWS infrastructure] > 使用默认设置创建 [SNS topic]。

![图片](img_016.webp)

在 VPC、Subnet 和 Security Group 部分中，根据您的环境选择 VPC、Subnet 和 Security Group > [Create]

![图片](img_017.webp)

确认 [Infrastructure Configuration] 已成功配置。

![图片](img_018.webp)

使用 EC2 Image Builder 导入镜像

4. 在 EC2 Image Builder 中选择 [Images] > [Import image] > 填写 [Name] 和 [version] > 在基础镜像操作系统部分中，选择 [ISO Import] > 浏览 S3 存储桶并定位之前上传的 Windows 11 ISO 镜像。

![图片](img_019.webp)

![图片](img_020.webp)

从下拉列表中选择之前创建的 [Infrastructure Configurations] > [Import Image]

![图片](img_021.webp)

镜像导入已开始。这可能需要一些时间，具体取决于 ISO 镜像文件的大小。等待 ISO 镜像文件成功上传。

![图片](img_022.webp)

![图片](img_023.webp)

![图片](img_024.webp)

<strong>将镜像导入 Amazon WorkSpaces</strong>

5. 我们将执行以下脚本将镜像导入 Amazon WorkSpaces。打开 AWS Cloud Shell 并执行该脚本。

```
aws workspaces import-workspace-image --ec2-image-id <your ami id> --ingestion-process BYOL_REGULAR_BYOP --image-name <your-image-name> --image-description <your-image-description>
```

```
--ec2-image-id          replace the ami id from previous step
--image-name            you can give any name
--image-description     you can give any description
```

![图片](img_025.webp)

注意：如果脚本执行成功，它将返回 [ImageId]，如上方截图中的“ImageId”：“wsi-gyj3cg4zn”。

导航到 Amazon WorkSpaces 控制台 > [Images] > 找到名为“Windows11”的新创建镜像 > 单击镜像名称超链接 > 您将看到镜像创建处于 [pending] 状态。这可能需要 30 分钟以上。

![图片](img_026.webp)

6. 确认镜像状态现在为 [Available] > 选择该镜像 > [Actions] > [Create Bundle]。

![图片](img_027.webp)

为捆绑包填写 [Name] 和 [Description] > 选择合适的 [Bundle Hardware type] 和 [Storage] > 选择 [Create Bundle] > 确认捆绑包已成功创建且状态为 [Available]。

![图片](img_028.webp)

![图片](img_029.webp)

创建用于安装 Horizon Agent 的 Workspace（计算机）

7. 我们将使用 Amazon Cloud Shell 命令创建 Workspace。请根据您的配置替换 [DirectoryId]、[BundleId] 和 [WorkspaceName]。从 AWS 控制台打开 Cloud Shell 并执行该命令。

<em>注意：您也可以通过控制台 UI 创建 Workspace，但它只允许选择按月计费。出于测试目的，可能不希望选择按月计费。如果您通过 Cloud Shell 创建 Workspace 计算机，则可以在 Horizon 管理控制台中创建自动桌面池时选择按小时计费选项。</em>

脚本格式：

```
aws workspaces create-workspaces --workspaces DirectoryId=<your-directory-id>,UserName="'[UNDEFINED]'",BundleId=<bundle-name-in workspace>,WorkspaceProperties={RunningMode=MANUAL},WorkspaceName=<name-of-your-choice>
```

![图片](img_030.webp)

![图片](img_031.webp)

8. 导航到 Workspaces > [Personal]，确认 Workspace（计算机）创建处于 pending 状态。状态变为 [Available] 可能需要一些时间。一旦状态变为 [Available]，请记下分配给 Workspace 的 IP 地址。

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

在 Workspace 计算机中安装 Horizon Agent

9. 使用域管理员凭据，从某台 EC2 实例通过 RDP 连接到 Workspace 计算机 > 下载或复制 <strong>Horizon Cloud Horizon Agent 安装程序</strong>到 Workspace 计算机。请注意，Horizon 8 和 Horizon Cloud 使用不同的 Agent 安装程序。

注意：要能够通过 RDP 连接到 Workspace 计算机，您需要在与捆绑包网络接口关联的安全组上添加 RDP 规则。详情请参阅此[链接](https://repost.aws/knowledge-center/connect-workspace-rdp)。

![图片](img_035.webp)

运行 Omnissa Horizon Cloud Horizon Agent 安装程序，并按照屏幕上的说明操作。

![图片](img_036.webp)

![图片](img_037.webp)

![图片](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

10. 导航到 Horizon Cloud Universal Console > [Capacity] > 单击 WorkSpaces Core Edge [Name] > [Copy Agent Pairing Spec]

![图片](img_041.webp)

![图片](img_042.webp)

11. 返回 Workspace 计算机 > 在 [C: drive] 下创建名为“AzureData”的文件夹 > 在 [AzureData] 文件夹中创建 txt 文件，并将步骤 10 中复制的 Agent Pairing Spec 粘贴进去 > 将文件另存为 [config.bin]。

![图片](img_043.webp)

![图片](img_044.webp)

![图片](img_045.webp)

12. 以管理员权限运行 PowerShell，执行以下脚本将文件的所有权更改为 SYSTEM。有关此步骤的详细说明，请参阅 [docs.omnissa.com](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/PrepImageawc.html)。

```
   $owner = New-Object System.Security.Principal.NTAccount("NT AUTHORITY\SYSTEM")
   $acl = get-acl "$Env:SystemDrive\AzureData\Config.bin"
   $acl.SetOwner($owner)
   set-acl $Env:SystemDrive"\AzureData\Config.bin" $acl
```

![图片](img_046.webp)

13. 在 Workspace 计算机中设置本地管理员密码。

导航到 [Computer Management] > [Local Users and Groups] > [Users] > [Administrator] >

注意：创建 Workspace 计算机时，本地管理员密码要么未设置，要么随机设置，但我们不知道密码。由于 Workspace 作为域加入的计算机创建，我能够使用域管理员帐户通过 RDP 连接。由于将镜像发布到 Horizon Cloud Edge 时需要本地管理员用户名和密码，因此我们正在将本地管理员密码设置到 Workspace 计算机中。

![图片](img_047.webp)

![图片](img_048.webp)

![图片](img_049.webp)

![图片](img_050.webp)

12. 从已安装 Horizon Cloud HAI 并放置 Agent Pairing Token 的 Workspace 创建镜像。

![图片](img_051.webp)

![图片](img_052.webp)

![图片](img_053.webp)

![图片](img_054.webp)

```

```

确认镜像创建成功且状态为 [Available]。

![图片](img_055.webp)

注意：这就是我们将在后续步骤中导入到 Horizon Cloud Edge 的镜像。

<strong>将镜像导入 Amazon WorkSpaces Core Edge 上的 Horizon Cloud</strong>

13. 登录 Horizon Cloud Universal Console > [Image] > [Add] > [Amazon WorkSpaces Core] > 为镜像填写您选择的名称 > [Next] > [Amazon WorkSpaces Core Custom Image] > [Next]，并按照屏幕上的步骤操作 > [Add]

![图片](img_056.webp)

![图片](img_057.webp)

![图片](img_058.webp)

![图片](img_059.webp)

![图片](img_060.webp)

![图片](img_061.webp)

确认镜像已成功添加并发布。

![图片](img_062.webp)

<strong>从 Amazon WorkSpaces Core 镜像创建桌面池</strong>

14. 导航到 [Pools] > [Add] > [Amazon WorkSpaces Core] > 为池填写您选择的名称 > 根据需要选择/定义其他参数，最后单击 [Save]。

![图片](img_063.webp)

![图片](img_064.webp)

![图片](img_065.webp)

![图片](img_066.webp)

![图片](img_067.webp)

![图片](img_068.webp)

![图片](img_069.webp)

确认池已成功创建，池中的虚拟机已开机（Powered ON），Agent 状态为 Available。

![图片](img_070.webp)

如果您想在 AWS WorkSpaces 控制台中确认虚拟机（Workspace）状态，请导航到 [Personal] > 选择新创建的虚拟机并确认其详细信息。

![图片](img_071.webp)

<strong>创建池组</strong>

15. 选择 [Pool Group] > [Add] > [Single Session] > 为池组填写您选择的名称 > 选择上一步中新创建的池 > 根据需要定义 [Policies] > 最后单击 [Save]。

![图片](img_072.webp)

![图片](img_073.webp)

![图片](img_074.webp)

![图片](img_075.webp)

![图片](img_076.webp)

![图片](img_077.webp)

![图片](img_078.webp)

![图片](img_079.webp)

![图片](img_080.webp)

![图片](img_081.webp)

![图片](img_082.webp)

![图片](img_083.webp)

16. 为池组授予用户/组权限。

![图片](img_084.webp)

![图片](img_085.webp)

17. 访问桌面。您可以使用 Internet 浏览器（即 HTML access）或 Horizon 原生客户端进行访问。我在测试中使用的是 HTML access。

访问 URL：https://cloud.omnissahorizon.com

![图片](img_086.webp)

![图片](img_087.webp)

![图片](img_088.webp)

![图片](img_089.webp)

![图片](img_090.webp)

![图片](img_091.webp)
