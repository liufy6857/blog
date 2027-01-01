---
title: "在 AWS EC2 实例中部署 Unified Access Gateway"
date: 2021-05-19T10:07:59
lastmod: 2021-05-19T10:08:03
categories:
  - "virtual-desktop"
tags: ["UAG", "AWS", "部署", "安装"]
---

在本文中，我将解释如何在 AWS EC2 实例中部署 VMware Unified Access Gateway（UAG）。我将使用 2 个 NIC 部署 UAG，使用的 UAG 软件版本为 21.03。

## 规划

您需要准备以下组件以进行部署。

- Unified Access Gateway 软件
- 在您的工作 PC 上安装 AWSPowerShell 和 7Zip 应用程序
- 具有足够权限部署 EC2 实例的 AWS 帐户和控制台访问权限
- AWS AccessKey 和 SecretKey
- 用于 UAG 的 AWS VPC/IGW/RouteTables/Subnets、用于 UAG 的安全组、用于 UAG 的弹性 IP（根据您的要求准备）

## 逻辑架构：具有 2 个 NIC 的 UAG

![图片](img_001.webp)

## 准备工作

1. 执行以下命令在您的工作 PC 上安装 AWS PowerShell 模块和 7Zip。

```
Install-Module -Name AWSPowerShell -Force
Install-Package 7Zip4PowerShell
```

2. 从 myvmware.com 下载页面下载 Unified Access Gateway 软件。

3. 使用 7zip 在您的工作 PC 上解压 UAG ova 文件。在本例中，我将 OVA 解压到“c:\uag\”文件夹下。

![图片](img_002.webp)

4. 从 Web 浏览器登录您的 Amazon AWS 帐户 > 创建 Access Key 并获取 Access Key ID 和 Secret Access Key。

![图片](img_003.webp)

5. 以管理员权限在您的工作 PC 上运行 Windows PowerShell，并在默认配置文件中设置 AWS 凭据。

```
Set-AWSCredential -accesskey YOUR_ACCESS_KEY_ID -secretkey YOUR_SECRET_ACCESS_KEY -Storeas default
```

![图片](img_004.webp)

6. 设置默认 AWS 区域。

```
Set-DefaultAWSRegion -Region ap-northeast-1
```

![图片](img_005.webp)

7. 如果尚不存在，请在 Amazon S3 中创建一个存储桶以存储 UAG vmdk 镜像。在本例中，我将创建一个名为“vmw-uag2103”的存储桶。

```
$bucket="vmw-uag2103"
New-S3Bucket -BucketName $bucket -Region ap-northeast-1
```

![图片](img_006.webp)

## 创建 Amazon Machine Image（AMI）

8. 在 Amazon AWS 中创建一个名为“vmimport”的 IAM 角色，并将策略应用于该角色。

```
$importPolicyDocument = @"
{
"Version":"2012-10-17",
"Statement":[
{
"Sid":"",
"Effect":"Allow",
"Principal":{
"Service":"vmie.amazonaws.com"
},
"Action":"sts:AssumeRole",
"Condition":{
"StringEquals":{
"sts:ExternalId":"vmimport"
}
}
}
]
}
"@
New-IAMRole -RoleName vmimport -AssumeRolePolicyDocument $importPolicyDocument
$bucket="vmw-uag2103"
$rolePolicyDocument = @"
{
"Version": "2012-10-17",
"Statement": [
{
"Effect": "Allow",
"Action": [
"s3:GetBucketLocation",
"s3:GetObject",
"s3:ListBucket"
],
"Resource": [
"arn:aws:s3:::$bucket",
"arn:aws:s3:::$bucket/*"
]
},
{
"Effect": "Allow",
"Action": [
"ec2:ModifySnapshotAttribute",
"ec2:CopySnapshot",
"ec2:RegisterImage",
"ec2:Describe*"
],
"Resource": "*"
}
]
}
"@

Write-IAMRolePolicy -RoleName vmimport -PolicyName vmimport -PolicyDocument $rolePolicyDocument
```

![图片](img_007.webp)

9. 将 *.vmdk 镜像上传到 S3 存储桶。

```
$vmdkImage="euc-unified-access-gateway-21.03.0.0-17766288-system.vmdk"
$bucket="vmw-uag2103"
$region="ap-northeast-1"
$params = @{
"BucketName"=$bucket
"File"="C:\uag\"+$vmdkImage
"key"="/"+$vmdkImage
"Region"=$region
}
Write-S3Object @params
```

![图片](img_008.webp)

10. 导入 EC2 快照。

```
$params = @{
"DiskContainer_Format"="VMDK"
"DiskContainer_S3Bucket"=$bucket
"DiskContainer_S3Key"=$vmdkImage
"Region"=$region
}
$impId=Import-EC2Snapshot @params
```

![图片](img_009.webp)

11. 您可以使用以下命令检查上传进度。

注意：创建快照可能需要一些时间。请等待状态显示为“`completed`”。

```
(Get-EC2ImportSnapshotTask -ImportTaskId $impId.ImportTaskId).SnapshotTaskDetail
```

![图片](img_010.webp)

12. 您可以使用以下命令确认 snapshotID（可选）。

```
(Get-EC2ImportSnapshotTask -ImportTaskId $impId.ImportTaskId).SnapshotTaskDetail.SnapshotId
```

![图片](img_011.webp)

13. 将 UAG 镜像注册为 Amazon Machine Image（AMI）。

```
$bdm=New-Object Amazon.EC2.Model.BlockDeviceMapping
$bd=New-Object Amazon.EC2.Model.EbsBlockDevice
$bd.SnapshotId=(Get-EC2ImportSnapshotTask -ImportTaskId $impId.ImportTaskId).SnapshotTaskDetail.SnapshotId
$bd.DeleteOnTermination=$true
$bdm.DeviceName="/dev/sda1"
$bdm.Ebs=$bd
$params = @{
"BlockDeviceMapping"=$bdm
"RootDeviceName"="/dev/sda1"
"Name"=$vmdkImage
"Architecture"="x86_64"
"VirtualizationType"="hvm"
"EnaSupport"=$true
}
Register-EC2Image @params
```

![图片](img_012.webp)

14. 转到 AWS 控制台 > AMIs，确认您的 AMI 存在于列表中。

![图片](img_013.webp)

## 从 AMI 部署 UAG

15. 从 myvmware.com 下载页面下载 uagdeploy PowerShell 脚本 zip 文件并解压。该 zip 文件包含适用于 VMware、AWS EC2 和 Azure 部署的脚本。您将看到如下文件。您需要“uag11-ec2.ini”、“uagpeploy.psm1”和“uagdeployec2.ps1”。

![图片](img_014.webp)

16. 在文本编辑器中打开 uag11-ec2.ini 文件并进行修改，使 UAG 参数与您的 AWS 环境和需求相匹配。以下是我在 AWS 环境中部署具有 2 个 NIC 的 UAG 时使用的示例 ini 文件内容。

注意<em>：以下配置允许从公共互联网访问 UAG 管理控制台。如果您不想将 UAG 管理控制台暴露到公共互联网，请注释掉（#）以下行：“routes0=0.0.0.0/0 10.10.1.1”</em> 和 “forwardrules=tcp/9443/127.0.0.1:9443”

```
[General]
name=UAG2103
deploymentOption=twonic
routes0=0.0.0.0/0 10.10.1.1
forwardrules=tcp/9443/127.0.0.1:9443
sshEnabled=true

[AmazonEC2]
# authentication
credentialProfileName=default

# type, region and image
instanceType=c4.large
region=ap-northeast-1

# UAG 21.03
amiId=ami-08c5d976ef679e70c

# eth0 settings
subnetId0=subnet-093a2c66725f37bc2
securityGroupId0=sg-0407737f7f0b4a6eb
publicIPId0=eipalloc-008f0d4904881242e

# eth1 settings
subnetId1=subnet-0b7532f83b1fa0ff3
securityGroupId1=sg-0407737f7f0b4a6eb
```

17. 准备好 .ini 文件后，以管理员权限在您的工作 PC 上运行 Windows PowerShell，并在默认配置文件中设置您的 AWS 凭据（如果您尚未设置）。（与步骤 5 相同）

```
Set-AWSCredential -accesskey YOUR_ACCESS_KEY_ID -secretkey YOUR_SECRET_ACCESS_KEY -Storeas default
```

18. 指定在步骤 16 中准备的 .ini 文件，执行“uagdeployec2.ps1”PowerShell 脚本，并按照屏幕上下方高亮显示的说明操作。如果部署没有问题，最后您将看到“UAG deployed successfully to AWS EC2…”。

注意：请按照红色高亮显示的步骤操作。

![图片](img_015.webp)

19. 登录 AWS 控制台，确认“UAG2103”已成功部署。同时确认实例状态显示为“Running”、vNIC 数量、公有/私有 IP 地址、安全组等。

![图片](img_016.webp)

![图片](img_017.webp)

![图片](img_018.webp)

20. 使用 `https://uag-ip 或 FQDN:9443/admin` 在 Web 浏览器中访问 UAG 管理控制台，并根据您的要求继续进行配置。

![图片](img_019.webp)

![图片](img_020.webp)

[返回顶部](https://www.sharingforbetter.net/deploying-unified-access-gateway-in-aws-ec2-instance/)
