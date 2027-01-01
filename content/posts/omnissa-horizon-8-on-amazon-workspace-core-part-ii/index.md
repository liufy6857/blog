---
title: "在 Amazon WorkSpace Core 上的 Omnissa Horizon 8（第 2 部分）"
date: 2025-03-27T08:23:14
lastmod: 2025-03-27T08:23:18
categories:
  - "virtual-desktop"
tags: ["Horizon", "Horizon 8", "Omnissa", "AWS", "部署"]
series: ["Horizon 8 on AWS WorkSpaces Core"]
series_order: 2
---

## <strong>概述</strong>

在本文的[第一部分](https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/)中，我们介绍了 Amazon VPC、网络、目录服务、IAM 角色、Omnissa Horizon 8 以及 Unified Access Gateway（UAG）等的配置与安装。第二部分将介绍在 Amazon WorkSpaces 中创建映像和 Bundle（捆绑包）、将映像与 Horizon 8 配对，以及使用 WorkSpaces Bundle 在 Horizon 中创建池。

### <strong>从映像/Bundle 创建到池部署的工作流程</strong>

-
  - 从 Amazon WorkSpaces 公共 Bundle 创建 Workspace
  - 在 Workspace 计算机中安装 Horizon 8 Agent
  - Agent 与 Horizon Connection Server 配对
  - 从 Workspace 计算机创建映像
  - 在 Amazon WorkSpaces 中从映像创建 Bundle（已安装 Horizon Agent 的 Bundle，即黄金映像，用于在 Horizon 8 中创建池）
  - 在 Horizon 8 管理控制台中创建池
  - 从 Horizon 8 用户门户访问池桌面

### <strong>从 Amazon WorkSpaces 中可用的公共 Bundle 创建 Workspace（计算机）</strong>

1. 登录 Amazon 控制台，导航到 [WorkSpaces] > [Bundles]，并按 [hardware]、[operating system]、[protocol]、[public bundles] 筛选 Bundle。

记下用于在下一步中创建 Bundle 的 Bundle ID。

![图片](img_001.webp)

2. 我们将使用 Amazon CloudShell 命令创建 Workspace。请将 [DirectoryId]、[BundleId] 和 [WorkspaceName] 替换为与您的配置匹配的值。从 AWS 控制台打开 CloudShell 并执行命令。

<em>说明：您也可以通过控制台 UI 创建 Workspace，但那样只能选择按月计费。出于测试目的，您可能不希望选择按月计费。如果使用 CloudShell 创建 Workspace 计算机，则在 Horizon 管理控制台创建自动化桌面池时可以选择按小时计费选项。</em>

<strong>脚本格式：</strong>

```
aws workspaces create-workspaces --workspaces DirectoryId=<your-directory-id>,UserName="'[UNDEFINED]'",BundleId=<bundle-name-in workspace>,WorkspaceProperties={RunningMode=MANUAL},WorkspaceName=<name-of-your-choice>
```

![图片](img_002.webp)

3. 导航到 [Personal] 选项卡，确认 Bundle 导入正在进行中。导入可能需要一段时间才能变为可用。

![图片](img_003.webp)

### 在 Bundle 计算机中安装 Horizon 8 Agent

4. 从某台 EC2 实例使用域管理员凭据通过 RDP 连接到 Workspace 计算机 > 将 Horizon 8 Agent 安装程序下载或复制到 Workspace 计算机。

说明：要通过 RDP 连接到 Workspace 计算机，您需要在与 Bundle 网络接口关联的安全组上添加 RDP 规则。详细信息请参阅此[链接](https://repost.aws/knowledge-center/connect-workspace-rdp)。

![图片](img_004.webp)

![图片](img_005.webp)

5. 在 Workspace 计算机上执行 Horizon Agent 安装程序，并按照屏幕提示完成安装。

说明：在基于服务器操作系统的桌面上安装 Agent 时，必须选择 [Desktop Mode]。其余选项可以保留默认值，也可以根据需要进行配置。

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

![图片](img_012.webp)

说明：为避免映像计算机多次重启，我建议在点击 [Finish] 之前完成配对（见下方步骤 7）。但如果您不小心点击了 [Finish] 也没关系，可以在映像重启完成后继续进行步骤 7。

6. 在完成安装之前，登录 Horizon 8 管理控制台 > [Global Settings] > [General Settings] > [Edit] > 勾选 [Enable Windows Server Desktops] > [OK]。

这是必需的，因为我们将使用 Amazon WorkSpaces 中可用的基于 Windows Server 操作系统桌面的公共 Bundle 来创建映像。

![A screenshot of a computer Description automatically generated](img_013.webp)

![A screenshot of a computer Description automatically generated](img_014.webp)

7. 导航到 [Registered Machines] > [Others] > 此时您应该能在列表中看到该 Bundle 计算机。选择 [Workspace] 名称 > [Set the Golden Image] > [OK]。这将启动 Agent 与 Bundle 计算机以及 Horizon Connection Server 的配对。

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

8. 返回 Workspace 计算机的 RDP 会话，点击 [Finish] > [Yes]。映像重启后，再次通过 RDP 连接到 Workspace 计算机，检查是否已正确安装相应的 Horizon Agent。![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

9. 导航到 Amazon WorkSpaces 控制台 > [Personal] > 点击已安装 Horizon Agent 的 [Workspace Name] 超链接 > 选择 [Create Image] > 为映像取一个您选择的名称 > [Create Image]。

![图片](img_021.webp)

![图片](img_022.webp)

10. 确认映像已创建成功，且状态为 [Available]。映像创建可能需要 30-40 分钟。如果您可以

![图片](img_023.webp)

![图片](img_024.webp)

说明：映像创建可能需要 30-40 分钟。您可以在映像属性中监控状态。点击映像名称超链接。

![图片](img_025.webp)

![图片](img_026.webp)

### <strong>创建供 Horizon 8 池使用的 Bundle</strong>

11. 映像创建完成且状态变为 [available] 后，选择 [Image] > [Action] > [Create Bundle] > 在 [Bundle Name] 中为 Bundle 取一个您选择的名称 > 根据需要选择 [Bundle hardware type] 和 [Storage] > 选择 [Create Bundle]。

![图片](img_027.webp)

![图片](img_028.webp)

![A screenshot of a computer Description automatically generated](img_029.webp)

12. 确认 Bundle 已创建成功，且状态显示为 “Available”。

![图片](img_030.webp)

![图片](img_031.webp)

### <strong>在 Horizon 8 管理控制台中创建池</strong>

13. 登录 Horizon 8 管理控制台 > [Desktops] > [Add] > [Automated Desktop Pool] > [Next]。

![图片](img_032.webp)

![图片](img_033.webp)

14. 选择在安装和配置期间注册的 Amazon WorkSpaces Core 容量提供程序（[第二部分](https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/)步骤 #29）> [Next] > 将分配类型设置为 [Floating] 或 [Dedicated]。我的测试目的选择 floating。

![A screenshot of a computer Description automatically generated](img_034.webp)

![图片](img_035.webp)

15. 选择 [Directory] 和在 Amazon WorkSpaces 中创建的 [Bundle]。

<strong>Directory：</strong>池桌面会遵循 Workspaces 目录中配置的设置，即 DNS、网络子网等。Horizon 池向导中显示的目录名称格式为 <DNS name> – <Directory Organization name>。在我的示例中：

DNS = eucworld.net

Workspaces 目录组织名称 = eucworld-servers（[第一部分](https://www.sharingforbetter.net/omnissa-horizon-8-on-amazon-aws-workspace-core-part-i/)文章步骤 #7）

<em>说明：</em>组织名称可以取您选择的任意名称，但它必须在公网范围内唯一。

<strong>Bundle：</strong>Bundle 是黄金映像模板，池桌面即从中克隆或创建。

![A screenshot of a computer Description automatically generated](img_036.webp)

![图片](img_037.webp)

16. 根据需要提供其余池置备参数，然后 [Submit] 创建池。

![A screenshot of a computer Description automatically generated](img_038.webp)

![图片](img_039.webp)

![图片](img_040.webp)

![图片](img_041.webp)

![图片](img_042.webp)

![图片](img_043.webp)

17. 点击 [Pool Name] 超链接 > [Machines] > 在提交池创建后，您会立即看到计算机的 Agent 状态为未知。池创建可能需要 10-12 分钟才能完成，之后 Agent 状态将变为可用。

![图片](img_044.webp)

![图片](img_045.webp)

![图片](img_046.webp)

### <strong>向用户/用户组授权并访问池桌面</strong>

18. 在 Horizon 8 管理控制台 > [Desktops] 中为池授予 AD 用户组权限。

![图片](img_047.webp)

![图片](img_048.webp)

![图片](img_049.webp)

19. 目前我的环境中尚未部署 Unified Access Gateway，因此我通过 Connection Server FQDN 在内部访问桌面。

![图片](img_050.webp)

![图片](img_051.webp)

20. 确认我可以成功启动运行在 Amazon WorkSpaces Core 上的 Horizon 8 桌面！

![图片](img_052.webp)

```

```
