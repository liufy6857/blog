---
title: "在 AWS EC2 实例中部署 VMware Unified Access Gateway"
date: 2019-06-22T16:15:02
lastmod: 2020-04-29T13:56:12
categories:
  - "virtual-desktop"
tags: ["UAG", "AWS", "部署", "安装"]
---

## 在 AWS 上以 EC2 实例方式部署 VMware Unified Access Gateway（UAG）

在本文中，我将指导您如何在 AWS Amazon 原生 VPC 中以 EC2 实例方式部署 VMware Unified Access Gateway。

<strong>为 Unified Access Gateway 创建 AMI：</strong>

1. 请确保您已从 myvmware.com 下载页面下载 Unified Access Gateway 3.5.x 版本的 OVA。

2. 使用 7zip 或任何您拥有的软件将 ova 文件解压到本地计算机。就我而言，我将 OVA 解压到本地计算机的“C:\UAG\”文件夹下。

![图片](img_001.webp)

3. 从 Web 浏览器登录您的 Amazon AWS 账户 > 创建访问密钥并获取 Access Key ID 和 Secret Access Key。

4. 以管理员权限在本地计算机上运行 Windows PowerShell。

5. 执行以下命令在计算机上安装 AWS PowerShell 模块。

```
Install-Module -Name AWSPowerShell -Force
Install-Package 7Zip4PowerShell
```

6. 在默认配置文件中设置您的 AWS 凭据。

```
Set-AWSCredential -AccessKey AKIAI6428NKYOAME  -SecretKey bvfhkvvfhsbvhsdbhfbvfhfhvfhdskvbhfvbfhAME -StoreAs default
```

7. 设置默认 AWS 区域（可选）

```
Set-DefaultAWSRegion -Region ap-northeast-1
```

8. 验证您的默认 AWS 区域（可选）

```
Get-DefaultAWSRegion
```

9. 如果尚无 Amazon S3 存储桶，则创建一个以存储 UAG .vmdk 映像。

```
$bucket="vmw-uag"
New-S3Bucket -BucketName $bucket -Region ap-northeast-1
```

10. 在 Amazon AWS 中创建一个名为“vmimport”的 IAM 角色，并为该角色应用策略。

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
$bucket="vmw-uag"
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

11. 将 *.vmdk 映像上传到 S3 存储桶。

```
$vmdkImage="euc-unified-access-gateway-x.y.0.0-12345678-system.vmdk"
$bucket="vmw-uag"
$region="ap-northeast-1"
$params = @{
"BucketName"=$bucket
"File"="C:\uag\"+$vmdkImage
"key"="/"+$vmdkImage
"Region"=$region
}
Write-S3Object @params
```

12. 导入 EC2 快照。

```
$params = @{
"DiskContainer_Format"="VMDK"
"DiskContainer_S3Bucket"=$bucket
"DiskContainer_S3Key"=$vmdkImage
"Region"=$region
}
$impId=Import-EC2Snapshot @params
```

13. 您可以使用以下命令检查上传进度。

```
(Get-EC2ImportSnapshotTask -ImportTaskId $impId.ImportTaskId).SnapshotTaskDetail
```

注意：创建快照可能需要一些时间。确认状态显示为 `completed`。

![图片](img_002.webp)

14. 您可以使用以下命令确认 snapshotID。

```
(Get-EC2ImportSnapshotTask -ImportTaskId $impId.ImportTaskId).SnapshotTaskDetail.SnapshotId
```

15. 将 UAG 映像注册为 Amazon Machine Image（AMI）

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

注意：<em>如果 AMI 导入成功，您将看到下方以红色突出显示的 AMI 编号。</em>

![图片](img_003.webp)

16. 转到您的 AWS 控制台 > AMIs，确认您的 AMI 存在于列表中。

![图片](img_004.webp)

17. 转到您的 AWS 控制台 > EC2 Service > Lunch Instance > My AMIs。您应该会看到您的 AMI 可用于 EC2 部署。

![图片](img_005.webp)

<strong>从您的 AMI 部署 UAG：</strong>

从 myvmware.com 下载页面下载 uagdeploy PowerShell 脚本 zip 文件并解压。该 zip 文件也包含用于 VMware 和 Azure 部署的脚本。您将看到如下文件。您将需要“uag11-ec2.ini”、“uagpeploy.psm1”和“uagdeployec2.ps1”。

![图片](img_006.webp)

18. 在文本编辑器中打开 uag11-ec2.ini 文件，并修改其中的 UAG 参数以匹配您的 AWS 环境和需求。下面是我在 AWS 环境中部署具有 2 个 NIC 的 UAG 所使用的 ini 文件（uag1.ini）。

![图片](img_007.webp)

19. 完成 .ini 文件准备后，以管理员权限在本地计算机上运行 Windows PowerShell，如果您尚未设置，请在默认配置文件中设置您的 AWS 凭据。

```
Set-AWSCredential -AccessKey AKIAI6428NKYOAME  -SecretKey bvfhkvvfhsbvhsdbhfbvfhfhvfhdskvbhfvbfhAME -StoreAs default
```

20. 执行以下 PowerShell 脚本。

![图片](img_008.webp)

21. 登录 AWS 控制台，确认“uag01-az1”已成功部署，且实例状态显示为“running”。

![图片](img_009.webp)

22. 在 Web 浏览器中使用 `https://uag-ip or dnsname:9443/admin` 登录 UAG 管理控制台，并根据您的需求继续配置。

![图片](img_010.webp)

有关更多信息：https://docs.vmware.com/en/Unified-Access-Gateway/3.5/uag-35-deploy-config-guide.pdf

[return to top](https://www.sharingforbetter.net)
