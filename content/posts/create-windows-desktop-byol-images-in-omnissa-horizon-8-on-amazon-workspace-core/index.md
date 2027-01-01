---
title: "在 Amazon WorkSpace Core 上的 Omnissa Horizon 8 中创建 Windows 桌面 BYOL 镜像"
date: 2025-04-10T02:46:59
lastmod: 2025-04-10T02:47:00
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 8", "Omnissa", "AWS", "Windows", "镜像", "黄金镜像"]
series: ["Horizon 8 on AWS WorkSpaces Core"]
series_order: 3
---

本文介绍如何导入 Windows 11 BYOL 镜像，并在 Amazon WorkSpaces 中为 Horizon 8 桌面池创建捆绑包（bundle）。我们将使用 EC2 Image Builder 工具创建 Windows 11 镜像。Windows 10 的镜像创建步骤也基本相同。

### <strong>BYOL 镜像的前提条件</strong>

-
  - 已在 Amazon 账户中启用并配置 BYOL

![A screenshot of a computer Description automatically generated](img_001.webp)

-
  - Directory Service 已配置专用的 WorkSpaces BYOL 选项

![A screenshot of a computer Description automatically generated](img_002.webp)

-
  - BYOL 支持的 Windows 版本（[AWS 参考](https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html)）

### 镜像创建任务

-
  - 获取 Windows 11 ISO 镜像
  - 创建 S3 存储桶并上传 Windows 11 ISO 镜像
  - 为使用 EC2 Image Builder 导入镜像创建 IAM 角色
  - 为使用 EC2 Image Builder 导入镜像创建基础设施配置（Infrastructure Configuration）
  - 使用 EC2 Image Builder 导入镜像
  - 创建包含 Horizon Agent 的镜像和捆绑包
  - 在 Horizon 8 中创建桌面池

### 镜像创建工作流

##### ![图片](img_003.webp)

##### <strong>创建 S3 存储桶并上传 Windows 11 ISO 镜像</strong>

1. 登录 AWS 控制台，找到 [S3] 服务 > [Create bucket] > [General Purpose] > 为存储桶指定您选择的名称 > [Create]。

![A screenshot of a web page Description automatically generated](img_004.webp)

![A screenshot of a computer Description automatically generated](img_005.webp)

![A screenshot of a computer Description automatically generated](img_006.webp)

![A screenshot of a computer Description automatically generated](img_007.webp)

![A screenshot of a computer Description automatically generated](img_008.webp)

2. 展开新建的 S3 存储桶 > 选择 [Upload] 上传 Windows 11 ISO 镜像 > [Add files] > 定位到已下载的 Windows 11 ISO 镜像 > 选择 [Upload]。

注意：请确保 .ISO 扩展名为全大写。

![A screenshot of a computer Description automatically generated](img_009.webp)

![A screenshot of a computer Description automatically generated](img_010.webp)

![A screenshot of a computer Description automatically generated](img_011.webp)

![A screenshot of a computer Description automatically generated](img_012.webp)

![A blue rectangular object with red border Description automatically generated](img_013.webp)

3. 确认 ISO 镜像上传成功。

![A screenshot of a computer Description automatically generated](img_014.webp)

##### 为使用 EC2 Image Builder 导入镜像创建 IAM 角色

4. 在 AWS 控制台中，导航到 [IAM] > [Role] > [Create Role]

![A screenshot of a search box Description automatically generated](img_015.webp)

![A screenshot of a computer Description automatically generated](img_016.webp)

5. 选择 [AWS Service] 作为受信任实体 > 在用例中选择 [EC2] > [Next]

![A screenshot of a computer Description automatically generated](img_017.webp)

![A screenshot of a computer Description automatically generated](img_018.webp)

6. 从下拉列表中选择以下权限 > 为角色指定名称 > [Create Role] > 确认角色已成功创建。

```
AmazonSSMManagedInstanceCore
EC2InstanceProfileForImageBuilder
EC2InstanceProfileForImageBuilderECRContainerBuilds
```

![A screenshot of a computer Description automatically generated](img_019.webp)

![A screenshot of a computer Description automatically generated](img_020.webp)

![A screenshot of a computer Description automatically generated](img_021.webp)

![A screenshot of a computer Description automatically generated](img_022.webp)

##### 为使用 EC2 Image Builder 导入镜像创建基础设施配置

7. 在 AWS 控制台中找到 [EC2 Image Builder]，在控制台左侧窗格中导航到 [Infrastructure Configuration] > 选择 [Create Infrastructure Configuration]

![A screenshot of a computer Description automatically generated](img_023.webp)

![A screenshot of a screenshot of a computer Description automatically generated](img_024.webp)

![A screenshot of a computer Description automatically generated](img_025.webp)

8. 在常规（General）部分，填写您选择的 [Name] > 选择您在上一步中创建的 [IAM role] > 按需定义 [AWS infrastructure] > 使用默认设置创建 [SNS topic]。

![A screenshot of a computer Description automatically generated](img_026.webp)

![A screenshot of a computer Description automatically generated](img_027.webp)

9. 在 VPC、Subnet 和 Security Group 部分，根据您的环境选择相应的 VPC、Subnet 和 Security Group > [Create]

![A screenshot of a computer Description automatically generated](img_028.webp)

10. 确认 [Infrastructure Configuration] 已成功配置。

![A screenshot of a computer Description automatically generated](img_029.webp)

##### 使用 EC2 Image Builder 导入镜像

11. 在 EC2 Image Builder 中选择 [Images] > [Import image] > 填写 [Name] 和 [version]

![A screenshot of a computer Description automatically generated](img_030.webp)

![A screenshot of a computer Description automatically generated](img_031.webp)

12. 在基础镜像操作系统部分，选择 [ISO Import] > 浏览 S3 存储桶并定位到之前上传的 Windows 11 ISO 镜像。

![A screenshot of a computer Description automatically generated](img_032.webp)

![A screenshot of a computer Description automatically generated](img_033.webp)

![A screenshot of a computer Description automatically generated](img_034.webp)

13. 从下拉列表中选择之前创建的 [Infrastructure Configurations] > [Import Image]

![A screenshot of a computer Description automatically generated](img_035.webp)

14. 镜像导入已启动。根据 ISO 镜像文件的大小，此过程可能需要一段时间。请等待 ISO 镜像文件成功上传。

![A screenshot of a computer Description automatically generated](img_036.webp)

![A screenshot of a computer Description automatically generated](img_037.webp)

15. 确认镜像已成功导入。点击镜像名称超链接，并记下导入镜像的 [AMI ID]。该 ID 将在后续步骤中使用。

![A screenshot of a facebook page Description automatically generated](img_038.webp)

![A screenshot of a computer Description automatically generated](img_039.webp)

##### <strong>将镜像导入 Amazon WorkSpaces</strong>

16. 我们将执行以下脚本，将镜像导入 Amazon WorkSpaces。打开 AWS Cloud Shell 并执行该脚本。

<em><strong>示例脚本</strong></em>

```
aws workspaces import-workspace-image --ec2-image-id <your ami id> --ingestion-process BYOL_REGULAR_BYOP --image-name <your-image-name> --image-description <your-image-description>
```

```
--ec2-image-id        replace the ami id from previous step

--image-name          you can give any name

--image-description   you can give any description
```

![图片](img_040.webp)

注意：如果脚本执行成功，它会返回 [ImageId]，如上方截图所示："ImageId": "wsi-1t1d7ld61"

17. 导航到 Amazon WorkSpaces 控制台 > [Images] > 找到新建的名为 "Windows11" 的镜像 > 点击镜像名称超链接 > 您将看到镜像创建处于 [pending] 状态。这可能需要 30 分钟以上。

![A screenshot of a computer Description automatically generated](img_041.webp)

![A screenshot of a computer Description automatically generated](img_042.webp)

18. 确认镜像状态现在为 [Available] > 选择该镜像 > [Actions] > [Create Bundle]。

![A screenshot of a phone Description automatically generated](img_043.webp)

![A screenshot of a box Description automatically generated](img_044.webp)

注意：此镜像不用于创建 Horizon 8 桌面池。我们将使用此镜像创建另一个 WorkSpace（机器），在其上安装 Horizon Agent，然后为创建 Horizon 8 桌面池再创建另一个镜像/捆绑包。

19. 为捆绑包填写 [Name] 和 [Description] > 选择合适的 [Bundle Hardware type] 和 [Storage] > 选择 [Create Bundle] > 确认捆绑包已成功创建且状态为 [Available]。

![A screenshot of a computer Description automatically generated](img_045.webp)

![A screenshot of a computer Description automatically generated](img_046.webp)

##### 创建用于安装 Horizon Agent 的 WorkSpace（机器）

20. 我们将使用 Amazon Cloud Shell 命令创建 WorkSpace。请将 [DirectoryId]、[BundleId] 和 [WorkspaceName] 替换为与您配置相符的值。在 AWS 控制台中打开 Cloud Shell 并执行命令。

<em>注意：您也可以通过控制台 UI 创建 WorkSpace，但这种方式只允许选择按月计费。出于测试目的，可能不希望选择按月计费。如果使用 Cloud Shell 创建 WorkSpace 机器，则在 Horizon 管理控制台中创建自动桌面池时可以选择按小时计费选项。</em>

<strong>脚本格式：</strong>

```
aws workspaces create-workspaces --workspaces DirectoryId=<your-directory-id>,UserName="'[UNDEFINED]'",BundleId=<bundle-name-in workspace>,WorkspaceProperties={RunningMode=MANUAL},WorkspaceName=<name-of-your-choice>
```

![A screenshot of a computer Description automatically generated](img_047.webp)

21. 导航到 Workspaces > [Personal]，确认 WorkSpace（机器）创建处于 pending 状态。状态变为 [Available] 可能需要一段时间。状态变为 [Available] 后，记下分配给 WorkSpace 的 IP 地址。

![A screenshot of a computer Description automatically generated](img_048.webp)

#####

##### ![A screenshot of a computer Description automatically generated](img_049.webp)

##### 在 WorkSpace 机器中安装 Horizon Agent

22. 使用域管理员凭据，从某台 EC2 实例通过 RDP 连接到 WorkSpace 机器 > 将 Horizon 8 Agent 安装程序下载或复制到 WorkSpace 机器。

注意：要通过 RDP 连接到 WorkSpace 机器，您需要在与捆绑包网络接口关联的安全组上添加 RDP 规则。详情请参阅此[链接](https://repost.aws/knowledge-center/connect-workspace-rdp)。

运行 Horizon Agent 安装程序，并按照屏幕提示操作。

![A screenshot of a computer Description automatically generated](img_050.webp)

![A screenshot of a computer Description automatically generated](img_051.webp)

![A screenshot of a computer Description automatically generated](img_052.webp)

![A screenshot of a computer Description automatically generated](img_053.webp)

![A screenshot of a computer Description automatically generated](img_054.webp)

![A screenshot of a computer Description automatically generated](img_055.webp)

![A screenshot of a computer Description automatically generated](img_056.webp)

![A screenshot of a computer Description automatically generated](img_057.webp)

注意：为了避免镜像机器多次重启，我建议在点击 [Finish] 之前先完成配对（步骤 23）；但如果不小心已经点击了 [Finish] 也没关系，您可以在镜像重启完成后继续执行步骤 23。

23. 在 Horizon 8 管理控制台中，导航到 [Registered Machines] > [Others] > 您应该能在列表中看到该 WorkSpace 机器。选择 [Workspace] 名称 > [Set the Golden Image] > [OK]。这将启动 Agent 与捆绑包机器及 Horizon Connection Server 的配对。

![A screenshot of a computer Description automatically generated](img_058.webp)

![A screenshot of a computer Description automatically generated](img_059.webp)

![A screenshot of a video game Description automatically generated](img_060.webp)

24. 返回 WorkSpace 机器的 RDP 会话，点击 [Finish] > [Yes]。镜像重启后，再次通过 RDP 连接到 WorkSpace 机器，检查相应的 Horizon Agent 是否已正确安装。

![A screenshot of a computer Description automatically generated](img_061.webp)

![A screenshot of a computer error Description automatically generated](img_062.webp)

![A screen shot of a computer Description automatically generated](img_063.webp)

25. 导航到 Amazon WorkSpaces 控制台 > [Personal] > 点击已安装 Horizon Agent 的 [Workspace Name] 超链接 > 选择 [Create Image] > 为镜像指定您选择的名称 > [Create Image]。

![A screenshot of a computer Description automatically generated](img_064.webp)

![A screenshot of a computer Description automatically generated](img_065.webp)

![A screenshot of a computer Description automatically generated](img_066.webp)

![A screenshot of a computer Description automatically generated](img_067.webp)

![A screenshot of a computer Description automatically generated](img_068.webp)

![A screenshot of a computer Description automatically generated](img_069.webp)

![A screenshot of a computer Description automatically generated](img_070.webp)

26. 确认镜像已成功创建，且状态为 [Available]。镜像创建可能需要 30-40 分钟。如果您可以

![A screenshot of a software package Description automatically generated](img_071.webp)

##### <strong>创建供 Horizon 8 桌面池使用的捆绑包</strong>

27. 镜像创建完成且状态变为 [Available] 后，选择 [Image] > [Action] > [Create Bundle] > 在 [Bundle Name] 中为捆绑包指定您选择的名称 > 按需选择 [Bundle hardware type] 和 [Storage] > 选择 [Create Bundle]。

注意：这就是我们用于在 Horizon 8 中创建桌面池的捆绑包。

![A screenshot of a box Description automatically generated](img_072.webp)

![A screenshot of a computer Description automatically generated](img_073.webp)

![A screenshot of a computer Description automatically generated](img_074.webp)

##### <strong>在 Horizon 8 管理控制台中创建桌面池</strong>

在之前的步骤中，我们已经创建了名为 "gp-image01" 的捆绑包。现在我们可以使用该捆绑包创建桌面池。

28. 登录 Horizon 8 管理控制台 > [Desktops] > [Add] > [Automated Desktop Pool] > [Next]。

![A screenshot of a computer Description automatically generated](img_075.webp)

![A screenshot of a chat Description automatically generated](img_076.webp)

![A screenshot of a computer Description automatically generated](img_077.webp)

29. 选择在安装和配置过程中注册的 Amazon WorkSpaces Core 容量提供程序（[part-I](https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/) 第 29 步）> [Next] > 将分配类型设置为 [Floating] 或 [Dedicated]。出于测试目的，我选择 Dedicated。

![A screenshot of a computer Description automatically generated](img_078.webp)

![A screenshot of a computer Description automatically generated](img_079.webp)

30. 定义 [Pool ID] > 选择您在 Amazon WorkSpaces 中创建的 [Directory] 和 [Bundle]。

注意：由于我们要创建 Windows 11 BYOL 桌面池，如果您的环境中有多个目录，此处选择的目录必须已关联/启用专用的 WorkSpaces BYOL。

![A screenshot of a computer Description automatically generated](img_080.webp)

![A screenshot of a computer Description automatically generated](img_081.webp)

![A screenshot of a computer Description automatically generated](img_082.webp)

![A screenshot of a computer Description automatically generated](img_083.webp)

32. 根据您的需求选择 [Monthly Billing] 或 [Hourly Billing]。我选择的是 [Power Optimised Hourly Billing] > [Next] > [Submit]。

![A screenshot of a computer Description automatically generated](img_084.webp)

![A screenshot of a computer Description automatically generated](img_085.webp)

注意：您可以根据自己的使用场景和需求设置 [Idle timeout suspend]。

![A screenshot of a computer Description automatically generated](img_086.webp)

![A screenshot of a computer Description automatically generated](img_087.webp)

33. 桌面池创建任务已启动。这可能需要 10-12 分钟，直到 Horizon Agent 状态变为 [Available] 并可供使用。

![A screenshot of a computer Description automatically generated](img_088.webp)

34. 点击 [Pool Name] 超链接 > [Machines] > Agent 状态未显示为 [available]。

![A screenshot of a computer Description automatically generated](img_089.webp)
