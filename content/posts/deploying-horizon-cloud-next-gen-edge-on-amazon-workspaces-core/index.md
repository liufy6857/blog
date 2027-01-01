---
title: "在 Amazon WorkSpaces Core 上部署 Horizon Cloud 下一代 Edge"
date: 2026-04-23T07:45:15
lastmod: 2026-04-23T07:45:16
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "AWS", "Edge", "部署"]
---

Omnissa 近期宣布了一项名为“Amazon Workspace Core 上的 Horizon Cloud Server”的新功能[正式发布](https://docs.omnissa.com/bundle/HorizonCloudService-next-gen-ReleaseNotes/page/HorizonCloudService-nextgen-ReleaseNotes.html#may_29_2025_-_service_release_2505)，管理员现在可以将 Amazon Workspaces Core 注册为容量提供商，并直接在 AWS 原生基础设施上部署 Horizon Edge。与 Amazon Workspace Core 上的 Horizon 8 不同，Amazon Workspaces Core 上的 Horizon Cloud 服务不需要 Horizon 8 Connection Server 软件。用户身份验证、会话管理和代理（brokering）等 Connection Server 功能由 Omnissa Inc. 完全托管的 Horizon Cloud Service 控制平面提供。

在本文中，我们将介绍先决条件以及端到端的部署步骤，包括 Edge 部署、[镜像导入](https://www.sharingforbetter.net/importing-windows-desktop-image-to-horizon-cloud-edge-on-amazon-workspaces-core/)和桌面池部署。

## 先决条件

以下是开始部署 Amazon Workspace Core 上的 Horizon Edge 之前需要具备的先决条件。有关更多详细信息，请查阅 [docs.omnissa](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/RequirementsChecklistforDeployinganAmazonEdge.html) 中的检查清单。

1. Horizon Cloud Service 账户
2. 在受支持的 AWS 区域中拥有有效的 Amazon Web Services 账户
3. 已配置适用于 WorkSpaces Personal 的 Amazon 可用区
4. 适用于 Windows 11 和 10 桌面的 Amazon Workspaces BYOL
5. 任一受支持的用户身份提供商：Microsoft Entra ID、Omnissa Access SaaS/本地部署、Omnissa 身份服务（新）
6. 用于计算机身份的域服务和 Active Directory
7. 用于 UAG 部署的 SSL 证书
8. 网络
9. 端口

## 部署工作流

在 Horizon Cloud Edge 部署期间，我们需要在 AWS 和 Horizon Cloud 控制台中来回执行多项任务。以下是这些任务的高层级列表。

需要在 AWS/Workspaces 控制台中执行的任务列表

1. 创建 Amazon VPC
2. 在 AWS 中创建子网和路由表
3. 创建 NAT Gateway（用于管理/桌面）和 Internet GW（用于 UAG 外部访问）
4. 创建 DHCP 选项集并将其附加到 VPC
5. 创建 IAM 角色和策略
6. 在 Amazon Workspaces 中启用 BYOL（Windows 11/10 桌面必需）
7. 创建目录和 AD 连接器（ADC）
8. 导入 Windows 镜像并创建镜像

需要在 Horizon Cloud Universal Console 中执行的任务列表

1. 注册并登录 Horizon Cloud Service Universal Console
2. 注册 Active Directory 和用户 IdP
3. 将“Amazon Workspace Core”注册为提供商
4. Edge 部署
5. 从 Amazon Workspaces Core 或 EC2 导入镜像
6. 创建桌面池/池组并为用户授权
7. 访问桌面

注意：如果您已经执行了与 AWS 相关的任务，可以从第 8 步开始参考 Amazon Workspaces Core 上 Horizon Edge 的部署。

## 创建 AWS VPC、子网、目录、BYOL

1. 登录您的 AWS 控制台，并在您希望部署 Horizon Cloud Edge 的区域中创建 VPC。

![图片](img_001.webp)

2. 创建 4 个子网。在 4 个子网中，需要有一个子网位于不同的可用区。因为，在 Amazon Workspaces 中创建目录时，我们需要定义来自不同可用区的 2 个子网。在我的情况下，我在 apne1-az1 中有 3 个子网，在 apne1-az4 中有 1 个子网。

![图片](img_002.webp)

![图片](img_003.webp)

3. 创建 Internet Gateway 和 NAT gateway。

![图片](img_004.webp)

![图片](img_005.webp)

4. 为公有和私有创建 2 个路由表。

![图片](img_006.webp)

对于私有：编辑路由，将 0.0.0.0/0 指向 NAT Gateway。导航到 [Subnet Associations]，选择用于管理和桌面的子网。

![图片](img_007.webp)

![图片](img_008.webp)

对于公有：编辑路由，将 0.0.0.0/0 指向 Internet Gateway。导航到 [Subnet Associations]，选择用于 UAG 外部访问的 DMZ 子网。

![图片](img_009.webp)

![图片](img_010.webp)

完成第 4 步后，导航到 VPC > [Resource map]，确认路由是否配置正确。单击子网名称以查看路由映射。

![图片](img_011.webp)

![图片](img_012.webp)

![图片](img_013.webp)

![图片](img_014.webp)

5. 创建 DHCP 选项集并将其附加到 VPC。

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

![图片](img_018.webp)

6. 创建 IAM 角色和策略

创建策略：

导航到 IAM > [Policies] > [Create Policy] > [JSON]

![图片](img_019.webp)

![图片](img_020.webp)

复制下方 JSON 并粘贴到 [Policy Editor] > [Next] > 定义 [Policy Name] > [Create Policy]。JSON 详细信息可在 [doc.omnissa.com](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/CreateIAMPolicyandRoles.html) 中找到。

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "ec2:*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "workspaces:*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "fsx:*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ds:DescribeDirectories",
                "ds:AuthorizeApplication",
                "ds:UnauthorizeApplication",
                "ds:UpdateAuthorizedApplication"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "cloudformation:CreateStack",
                "cloudformation:UpdateStack",
                "cloudformation:DeleteStack",
                "cloudformation:DescribeStacks",
                "cloudformation:TagResource",
                "cloudformation:UntagResource",
                "cloudformation:DescribeStackEvents",
                "cloudformation:ListStackResources",
                "cloudformation:GetTemplate"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "resource-groups:GetGroup",
                "resource-groups:CreateGroup",
                "resource-groups:DeleteGroup",
                "resource-groups:UpdateGroup",
                "resource-groups:Tag",
                "resource-groups:Untag",
                "resource-groups:GetTags",
                "resource-groups:ListGroups",
                "resource-groups:ListGroupResources",
                "resource-groups:ListResourceTypes",
                "resource-groups:AssociateResource",
                "resource-groups:DisassociateResource"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "elasticloadbalancing:AddTags",
                "elasticloadbalancing:RemoveTags",
                "elasticloadbalancing:RegisterTargets",
                "elasticloadbalancing:DeregisterTargets",
                "elasticloadbalancing:DescribeTargetHealth",
                "elasticloadbalancing:CreateListener",
                "elasticloadbalancing:DeleteListener",
                "elasticloadbalancing:DescribeListeners",
                "elasticloadbalancing:CreateTargetGroup",
                "elasticloadbalancing:DeleteTargetGroup",
                "elasticloadbalancing:ModifyTargetGroup",
                "elasticloadbalancing:DescribeTargetGroups",
                "elasticloadbalancing:CreateLoadBalancer",
                "elasticloadbalancing:DeleteLoadBalancer",
                "elasticloadbalancing:DescribeLoadBalancers",
                "elasticloadbalancing:ModifyLoadBalancerAttributes",
                "elasticloadbalancing:ModifyTargetGroupAttributes"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:PutObject",
                "s3:ListBucket",
                "s3:ListAllMyBuckets",
                "s3:CreateBucket",
                "s3:DeleteObject",
                "s3:DeleteBucket",
                "s3:PutBucketPolicy",
                "s3:GetBucketPolicy",
                "s3:DeleteBucketPolicy",
                "s3:PutBucketTagging",
                "s3:GetBucketLocation",
                "s3:PutLifecycleConfiguration",
                "s3:PutBucketPublicAccessBlock",
                "s3:PutEncryptionConfiguration"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:GetRole",
                "iam:PassRole",
                "iam:CreateRole",
                "iam:GetPolicy",
                "iam:PutRolePolicy",
                "iam:GetPolicyVersion",
                "iam:ListAttachedUserPolicies",
                "iam:GetInstanceProfile",
                "iam:CreateInstanceProfile",
                "iam:DeleteInstanceProfile",
                "iam:CreateServiceLinkedRole",
                "iam:AddRoleToInstanceProfile",
                "iam:RemoveRoleFromInstanceProfile",
                "iam:SimulatePrincipalPolicy",
                "iam:DeleteRole",
                "iam:AttachRolePolicy",
                "iam:DetachRolePolicy",
                "iam:ListAttachedRolePolicies",
                "iam:ListInstanceProfilesForRole"

            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "tag:GetResources",
                "tag:TagResources",
                "tag:UntagResources"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "kms:Encrypt",
                "kms:Decrypt",
                "kms:ReEncrypt*",
                "kms:GenerateDataKey*",
                "kms:DescribeKey",
                "kms:ListKeys",
                "kms:ListAliases"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ssm:SendCommand",
                "ssm:StartSession",
                "ssm:CreateAssociation",
                "ssm:DescribeAssociation",
                "ssm:GetCommandInvocation",
                "ssm:ListCommandInvocations",
                "ssm:DescribeInstanceInformation"
            ],
            "Resource": "*"
        }
    ]
}
```

```

```

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

确认您已创建策略。

![图片](img_024.webp)

创建角色：

在 AIM 控制台中 > 选择 [Role] > [Create Role] > [Custom trust policy]

![图片](img_025.webp)

![图片](img_026.webp)

复制下方 JSON 并粘贴到 Policy Editor > [Next] > 定义 [Policy Name] > [Create Policy]。JSON 详细信息可在 [doc.omnissa.com](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/CreateIAMPolicyandRoles.html) 的“Create IAM Roles”部分找到。但是，您必须修改以下 2 行以匹配您的 AWS 账户。

```
"sts:ExternalId": "{create a custom ExternalId}"
```

任意指定一个您选择的 External ID。

```
"aws:SourceAccount": "{this should be your AWS Account ID}"
```

定义您的 AWS 账户 ID

```
    {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "arn:aws:iam::211125714243:user/svc.hcs-ng-prod-svc-user"
                ]
            },
            "Action": "sts:AssumeRole",
            "Condition": {
                "StringEquals": {
                    "sts:ExternalId": "{create a custom ExternalId}"
                }
            }
        },
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "ec2.amazonaws.com"
            },
            "Action": "sts:AssumeRole",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "{this should be your AWS Account ID}"
                }
            }
        }
    ]
}
```

![图片](img_027.webp)

在添加权限部分，选择您在上一步中创建的策略。在我的情况下，策略名称为“hcs-policy” > [Next] > 为正在创建的角色命名 > [Create Role]。

![图片](img_028.webp)

![图片](img_029.webp)

![图片](img_030.webp)

确认角色已成功创建。

![图片](img_031.webp)

6. 在 Workspace core 中配置 BYOL。

注意：在配置 BYOL 之前，您需要向 AWS 支持请求在您的账户和 AWS 区域中启用 BYOL 功能。BYOL 需要按区域启用，不能一次性在全局所有区域启用。

如果 BYOL 已在您的账户和 AWS 区域中启用，您会看到 [Set UP BYOL] 处于激活状态 > 单击 [Set Up BYOL] > 根据需要选择 CIDR 范围 > [Create]。完成 BYOL 配置可能需要一些时间。

![图片](img_032.webp)

![图片](img_033.webp)

![图片](img_034.webp)

确认 BYOL 已在您的账户和 AWS 区域中启用。

![图片](img_035.webp)

7. 创建 AWS 目录服务和 AD 连接器

在创建 AWS 目录之前，您需要配置 Microsoft Active Directory 域服务。在我的情况下，我在 AWS EC2 机器中配置了 Microsoft Windows ADDS。

![图片](img_036.webp)

在此步骤中，我们首先创建一个目录并将其注册到 AWS Directory Service。

创建 Amazon Workspace 目录：

导航到 Amazon Workspaces > [Directories] > [Create Directories] > [Personal] > [AWS Directory Service] > [Create directory]

![图片](img_037.webp)

![图片](img_038.webp)

选择 [AD Connector] > [Next] > [Small] > [Next]

![图片](img_039.webp)

![图片](img_040.webp)

从下拉列表中选择您的 [VPC] 和子网。子网必须来自 2 个不同的可用区 > [Next]。

![图片](img_041.webp)

在 [Connect to AD] 部分中，填写您选择的 [Organization name]，但该名称必须唯一。在创建池时，此目录名称将出现在 Horizon Universal Console 中 > [Next] > [Create Directory]。

![图片](img_042.webp)

![图片](img_043.webp)

在 [Unregistered directory… ] 部分下，确认目录已成功创建且状态为 [Active]。

![图片](img_044.webp)

选择 [Directory] > 从 2 个不同的 AWS 可用区中选择子网 > [Register]

注意：此处定义的子网将用于创建 Workspaces VM（池 VM）。因此，您需要选择您希望放置池/镜像 VM 的子网。

![图片](img_045.webp)

确认目录已成功注册且状态显示为 [Registered]。

![图片](img_046.webp)

## 从 Horizon Universal Console 部署 Edge

8. 为计算机身份注册域。

从 https://connect.omnissa.com 登录 Horizon Cloud Universal Console > Horizon Cloud > [Integration] > [Domains] > [Add] > 定义 [domain name]、[Domain bind] 和 [Domain join] 账户 > [Save]。

注意：对于域绑定和域加入账户，有一些特定的权限要求。要求详情可在 [doc.omnissa.com](https://docs.omnissa.com/bundle/HorizonCloudServicesUsingNextGenGuide/page/CreatingActiveDirectoryDomainBindandDomainJoinAccounts.html) 中找到。

![图片](img_047.webp)

![图片](img_048.webp)

![图片](img_049.webp)

![图片](img_050.webp)

![图片](img_051.webp)

![图片](img_052.webp)

![图片](img_053.webp)

![图片](img_054.webp)

9. 为用户身份注册身份提供商。

Azure Entra ID、Omnissa Access SaaS/本地部署或 Omnissa Identity Service 中的任意一个都可以用作用户身份提供商。在我的情况下，我使用的是 Omnissa Access。

![图片](img_055.webp)

10. 将 Amazon Workspace Core 注册为容量提供商

![图片](img_056.webp)

![图片](img_057.webp)

![图片](img_058.webp)

![图片](img_059.webp)

11. 在 Amazon Workspaces Core 上部署 Horizon Edge

导航到 Horizon Universal Console 的左侧窗格 > Capacity > [Horizon Edges] > [Amazon Workspaces Core]

![图片](img_060.webp)

为 Horizon Edge 命名 > [Next]

![图片](img_061.webp)

从下拉菜单中选择您在上一步中注册的提供商 > [Next]

![图片](img_062.webp)

选择或创建一个 [Site] 名称 > [Next]

![图片](img_063.webp)

[Next]

![图片](img_064.webp)

目前，我们尚未配置 App Volumes。直接单击 [Next] 即可。

![图片](img_065.webp)

您可以看到 Edge 创建已启动。进入 UAG 配置部分可能需要一些时间 > [Next]

![图片](img_066.webp)

![图片](img_067.webp)

在 [Unified Access Gateway] 部分中，定义 [Access type] > 您想要使用的 [FQDN] > [Certificate] > [VM Model] > [Networking] 等，然后 [Save]。

![图片](img_068.webp)

您可能会看到下方关于部署的弹出提示 > 单击 [Ok]

![图片](img_069.webp)

确认您的 Edge 部署已开始。完成此过程最多可能需要 20-25 分钟。

![图片](img_070.webp)

确认您的 Amazon Workspace Core 上的 Horizon Edge 已成功部署。

![图片](img_071.webp)

您还可以在 AWS 控制台的 EC2 Instances 下确认 Horizon Edge 和 UAG VM。

![图片](img_072.webp)

##

如果您需要为 Amazon Workspaces Core Edge 配置 TrueSSO，请遵循以下链接：

如果需要在 Amazon Workspaces Core 上的 Horizon Cloud Edge 中配置 Windows 桌面镜像，请遵循以下链接：
