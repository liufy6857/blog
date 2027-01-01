---
title: "AWS 上的 Horizon Cloud：Core Managed Instance 镜像与池创建"
date: 2026-12-21T14:13:48
lastmod: 2026-12-21T14:13:50
categories:
  - "virtual-desktop"
tags: ["Horizon Cloud", "AWS", "镜像", "桌面池"]
---

## 概述

Amazon Core Managed Instance（CMI）允许 Horizon Cloud 使用现有的 AWS Amazon Machine Image（AMI）作为镜像源。该 AMI 是预先构建并安装了 Horizon Agent 的通用化 Windows 镜像。在 AWS 上部署 Horizon Edge 后，您在 Horizon Cloud 中为 AWS 提供商注册该 AMI，并使用已发布的镜像创建 CMI 池。该功能处于有限可用性（LA）阶段。

本指南涵盖端到端工作流：将 Windows ISO 导入 AWS，使用 EC2 Image Builder（组件、配方、管道）构建基础 AMI 并通过 Horizon Agent 安装程序对其进行自定义，在 Horizon Cloud 中将该 AMI 注册为镜像，然后创建池。

Core Managed Instance 镜像遵循其自身的流程，与 Amazon WorkSpaces Core 所使用的镜像方法不同。请单独按照本指南中的步骤操作，不要将其与 WorkSpaces Core 镜像步骤混用。

### 工作流概览

![图片](img_001.webp)

![图片](img_002.webp)

## 先决条件

- <strong>已部署 AWS EKS Edge。</strong>
- 组织中已启用 <strong>Core Managed Instance（LA）功能</strong>。
- 拥有 Horizon Cloud 管理员访问权限。
- 拥有对 S3、IAM 和 EC2 Image Builder 的 AWS 访问权限。
- 来自 Microsoft 的受支持 Windows ISO（此处为 Windows 11 Enterprise 25H2）。
- 符合条件的 Windows 许可证。
- 构建子网具备出站 HTTPS（443）连接。
- 从 Edge 可访问的域（机器标识）。
- Edge 角色具有 workspaces-instances IAM 权限（参见步骤 16）。

## 第 A 部分。准备 AWS 资源

<em>Windows ISO、S3 存储桶、IAM 角色以及 EC2 Image Builder 基础设施配置。</em>

### 步骤 1. 将 Windows ISO 上传到 Amazon S3

从 Microsoft 官方网站下载受支持的 Windows ISO（本指南使用 Windows 11 Enterprise 25H2），然后将其上传到 EC2 Image Builder 可访问的 Amazon S3 通用存储桶。

![图片](img_003.webp)

在左侧导航中选择 <strong>[General purpose buckets]</strong>，然后打开存储桶 hcs-cmi-image。在 <strong>[Objects]</strong> 选项卡上，确认已上传的 ISO 已列出：en-us_windows_11_business_editions_version_25h2_updated_nov_2026_x64_dvd_5b2e5628.iso（类型 iso，8.5 GB，存储类 Standard）。请记住对象名称，因为步骤 6 中需要用到其 S3 URI。

<strong>说明</strong>

- 有关创建 S3 存储桶和上传 ISO 的详细步骤，请参阅 https://www.sharingforbetter.net/create-windows-desktop-byol-images-in-omnissa-horizon-8-on-amazon-workspace-core/。

### 步骤 2. 为 EC2 Image Builder 创建 IAM 角色

在 AWS 控制台中，转到 <strong>[IAM] > [Roles] > [Create role]</strong>，然后按以下操作执行。

将 <strong>[Trusted entity type]</strong> 设置为 <strong>[AWS service]</strong>，将 <strong>[Use case]</strong> 设置为 <strong>[EC2]</strong>，然后单击 <strong>[Next]</strong>。

附加以下权限策略：

- <strong>AmazonSSMManagedInstanceCore</strong>
- <strong>EC2InstanceProfileForImageBuilder</strong>
- <strong>EC2InstanceProfileForImageBuilderECRContainerBuilds</strong>

单击 <strong>[Next]</strong>，输入唯一的 <strong>[Role name]</strong>，检查设置并单击 <strong>[Create role]</strong>。在此示例中，使用 EC2InstanceProfileForImageBuilder 作为角色名称。

<strong>说明</strong>

- 有关创建 IAM 角色的详细步骤，请参阅 https://www.sharingforbetter.net/create-windows-desktop-byol-images-in-omnissa-horizon-8-on-amazon-workspace-core/ 的步骤 4。

### 步骤 3. 创建 EC2 Image Builder 基础设施配置

在 AWS 控制台中打开 <strong>[EC2 Image Builder] > [Saved resources] > [Infrastructure configurations] > [Create infrastructure configuration]</strong>。选择步骤 2 中的 IAM 角色、实例类型、VPC、子网、安全组以及（可选的）SNS 主题。

![图片](img_004.webp)

在左侧导航中，选择 <strong>[Saved resources]</strong> 下的 <strong>[Infrastructure configurations]</strong>，确认 hcs-cmi-infra 已列出，其实例类型为 t3.medium，IAM 角色为 EC2InstanceProfileForImageBuilder。如果未列出，请单击 <strong>[Create infrastructure configuration]</strong> 并先创建它。

<strong>说明</strong>

- 根据 Omnissa 文档的网络要求：出站 TCP 443；网络 ACL 入站 1024-65535，出站 443。对于公有子网，启用 <em>Auto-assign public IPv4</em>；对于私有子网，配置 NAT 网关和互联网网关。

## 第 B 部分。创建 EC2 Image Builder 组件

<em>构建用于安装 Horizon Agent 并准备镜像的组件。</em>

### 步骤 4. 创建 Horizon Agent 安装程序组件

在 <strong>[EC2 Image Builder] > [Components]</strong> 中，单击 <strong>[Create component]</strong> 并填写表单。

![图片](img_005.webp)

导航到 EC2 Image Builder / Components / Create component。在 <strong>[Component Name]</strong> 中输入 hcs-cmi-component-install-hai，并保持版本为 1.0.0。在 <strong>[Image operating system (OS)]</strong> 中选择 <strong>[Windows]</strong>，然后在 <strong>[Definition document]</strong> 下选择 <strong>[Define document content]</strong>。在 <strong>[Content]</strong> 编辑器中粘贴 YAML。下面提供了示例。

对组件 2（OOBE）重复相同的过程。输入 hcs-cmi-component-oobe 作为 <strong>[Component Name]</strong>，保持版本为 1.0.0，选择 <strong>[Windows]</strong> 和 <strong>[Define document content]</strong>，将下面提供的组件 2 YAML 粘贴到 <strong>[Content]</strong> 编辑器中，然后单击 <strong>[Create component]</strong>。

对组件 3（RunOnce）重复相同的过程。输入 hcs-cmi-PreInstallRunOnce 作为 <strong>[Component Name]</strong>，保持版本为 1.0.0，选择 <strong>[Windows]</strong> 和 <strong>[Define document content]</strong>，将下面提供的组件 3 YAML 粘贴到 <strong>[Content]</strong> 编辑器中，然后单击 <strong>[Create component]</strong>。

<strong>组件 1：安装 Omnissa Horizon Agents</strong>

示例来源：https://docs.omnissa.com/UsingManagingHorizonCloud/ConfiguringresourcesforAmazonCoreManagedInstance/

```
# DISCLAIMER:
# This script/YAML file is provided as a sample for reference purposes only.
# It is not intended for production use without proper review, testing, and validation.
# Users are responsible for evaluating and modifying the content to meet their
# security, compliance, and operational requirements.
# No warranties or guarantees are provided.

name: InstallOmnissaHorizonAgents
description: Downloads and silently installs Omnissa Horizon Agents Installer 26.3.0 (resilient, reboot-and-retry on 1603)
schemaVersion: 1.0

phases:

- name: build
steps:

- name: CheckPendingReboot
action: ExecutePowerShell
onFailure: Continue
inputs:
commands:

- |
$pending = @()
if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') { $pending += 'CBS' }
if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') { $pending += 'WindowsUpdate' }
$pfro = (Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -Name PendingFileRenameOperations -ErrorAction SilentlyContinue).PendingFileRenameOperations
if ($pfro) { $pending += 'PendingFileRename' }
if ($pending.Count -gt 0) {
Write-Warning "Pending reboot detected ($($pending -join ', ')). Skipping reboot and continuing installation."
} else {
Write-Host "No pending reboot detected."
}
exit 0

- name: DownloadHorizonAgents
action: WebDownload
maxAttempts: 3
timeoutSeconds: 1800
onFailure: Abort
inputs:

- source: https://softwareupdate.omnissa.com/horizoncloud-v2-agents/packages/HAI-Agent/26.3.0/40775428445/Omnissa-Horizon-Agents-Installer-26.3.0-40775428445-x64.exe
destination: C:\Windows\Temp\Omnissa-Horizon-Agents-Installer.exe
overwrite: true

- name: InstallHorizonAgents
action: ExecutePowerShell
maxAttempts: 2
timeoutSeconds: 3600
onFailure: Abort
inputs:
commands:

- |
$ErrorActionPreference = 'Stop'
$installer = 'C:\Windows\Temp\Omnissa-Horizon-Agents-Installer.exe'
$sourceUrl = 'https://softwareupdate.omnissa.com/horizoncloud-v2-agents/packages/HAI-Agent/26.3.0/40775428445/Omnissa-Horizon-Agents-Installer-26.3.0-40775428445-x64.exe'
$log = 'C:\Windows\Temp\HorizonAgents_install_wrapper.log'
$retryFile = 'C:\Windows\Temp\HorizonAgents_1603_retry.txt' # survives reboot
$maxRebootRetries = 2
$installArgs = '/silent /norestart REMOVE=V4V VDM_SKIP_ADD_LDAP_MACHINE_ENTRY=1 VDM_SUPPRESS_RUNONCE_CHECK=1 VDM_SKIP_BROKER_REGISTRATION=1 ADDLOCAL=HznVaudio,GEOREDIR,RTAV,USB,RDP,TSMMR,HelpDesk,PrintRedir,AV,Core,HorizonCloud'

function Log($m) { "$(Get-Date -Format s) $m" | Out-File $log -Append; Write-Host $m }

$retryCount = 0
if (Test-Path $retryFile) { $retryCount = [int](Get-Content $retryFile -Raw) }
if ($retryCount -gt 0) { Log "Resuming after reboot (1603 retry #$retryCount)." }

# Idempotency check - skipped during 1603 retries (failed installs can leave partial uninstall entries)
if ($retryCount -eq 0) {
$keys = @(
'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*',
'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*'
)
$existing = Get-ItemProperty $keys -ErrorAction SilentlyContinue |
Where-Object { $_.DisplayName -like '*Omnissa Horizon*' }
if ($existing) { Log "Already installed: $($existing.DisplayName -join ', '). Skipping."; exit 0 }
}

# Re-download if installer is missing after reboot
if (-not (Test-Path $installer)) {
Log "Installer missing. Re-downloading..."
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Invoke-WebRequest -Uri $sourceUrl -OutFile $installer -UseBasicParsing
if (-not (Test-Path $installer)) { Log "ERROR: Re-download failed."; exit 1 }
}

Log "Starting install with args: $installArgs"
$p = Start-Process -FilePath $installer -ArgumentList $installArgs -Wait -PassThru
$code = $p.ExitCode
Log "Installer exit code: $code"

switch ($code) {
0 { Remove-Item $retryFile -Force -ErrorAction SilentlyContinue; Log "Install succeeded."; exit 0 }
3010 { Remove-Item $retryFile -Force -ErrorAction SilentlyContinue; Log "Install succeeded; reboot handled by next step."; exit 0 }
1641 { Remove-Item $retryFile -Force -ErrorAction SilentlyContinue; Log "Install succeeded; installer initiated reboot."; exit 0 }
1603 {
if ($retryCount -lt $maxRebootRetries) {
$retryCount++
Set-Content -Path $retryFile -Value $retryCount
Log "1603 received. Rebooting and retrying ($retryCount of $maxRebootRetries)..."
exit 3010 # AWSTOE: reboot the instance, then re-run this step
}
Log "ERROR: 1603 persisted after $maxRebootRetries reboot/retry cycles."
Remove-Item $retryFile -Force -ErrorAction SilentlyContinue
exit 1603
}
default { Log "ERROR: Install failed with exit code $code"; exit $code }
}

- name: RebootAfterInstall
action: Reboot
onFailure: Continue
inputs:
delaySeconds: 30

- name: CleanupInstaller
action: ExecutePowerShell
onFailure: Continue
inputs:
commands:

- |
Remove-Item 'C:\Windows\Temp\Omnissa-Horizon-Agents-Installer.exe' -Force -ErrorAction SilentlyContinue
Remove-Item 'C:\Windows\Temp\HorizonAgents_1603_retry.txt' -Force -ErrorAction SilentlyContinue
exit 0

- name: validate
steps:

- name: VerifyInstallation
action: ExecutePowerShell
onFailure: Continue
inputs:
commands:

- |
$keys = @(
'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*',
'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*'
)
$found = Get-ItemProperty $keys -ErrorAction SilentlyContinue |
Where-Object { $_.DisplayName -like '*Omnissa Horizon*' }
if ($found) {
$found | ForEach-Object { Write-Host "Installed: $($_.DisplayName) $($_.DisplayVersion)" }
} else {
Write-Warning "Omnissa Horizon Agents not found"
}
exit 0
```

<strong>组件 2：配置预安装 RunOnce</strong>

```
# DISCLAIMER:
# This script/YAML file is provided as a sample for reference purposes only.
# It is not intended for production use without proper review, testing, and validation.
# Users are responsible for evaluating and modifying the content to meet their
# security, compliance, and operational requirements.
# No warranties or guarantees are provided.

name: PreInstallRunOnce
description: Registers and executes pre-HAI RunOnce task
schemaVersion: 1.0
phases:
- name: build
steps:
- name: RunPreInstall
action: ExecutePowerShell
onFailure: Abort
inputs:
commands:
- |
$dir = 'C:\ProgramData\ImageBuild'
New-Item $dir -ItemType Directory -Force | Out-Null
$script = "$dir\preinstall.ps1"
@'
# === your pre-install tasks here ===
'@ | Set-Content $script

$rk = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce'
$name = '!PreInstall'
$cmd = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$script`""
Set-ItemProperty $rk -Name $name -Value $cmd

# No logon during the build, so execute it now
$p = Start-Process powershell.exe -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$script`"" -Wait -PassThru
if ($p.ExitCode -ne 0) { Write-Host "PreInstall failed: $($p.ExitCode)"; exit $p.ExitCode }
Remove-ItemProperty $rk -Name $name -ErrorAction SilentlyContinue
Remove-Item $script -Force -ErrorAction SilentlyContinue
- name: RebootAfterPre
action: Reboot
inputs:
delaySeconds: 30
```

<strong>组件 3：配置 OOBE Unattend</strong>

```
# DISCLAIMER:
# This script/YAML file is provided as a sample for reference purposes only.
# It is not intended for production use without proper review, testing, and validation.
# Users are responsible for evaluating and modifying the content to meet their
# security, compliance, and operational requirements.
# No warranties or guarantees are provided.

name: ConfigureOOBEUnattend
description: Adds OOBE, UserAccounts, AutoLogon and locale/keyboard settings to the EC2Launch v2 Sysprep unattend file
schemaVersion: 1.0

phases:
- name: build
steps:
- name: UpdateEC2LaunchUnattend
action: ExecutePowerShell
onFailure: Abort
inputs:
commands:
- |
$path = 'C:\ProgramData\Amazon\EC2Launch\sysprep\unattend.xml'
if (-not (Test-Path $path)) { Write-Host "ERROR: $path not found"; exit 1 }
Copy-Item $path "$path.bak" -Force

[xml]$xml = Get-Content $path
$uri = 'urn:schemas-microsoft-com:unattend'
$ns = New-Object System.Xml.XmlNamespaceManager($xml.NameTable)
$ns.AddNamespace('u', $uri)

$shell = $xml.SelectSingleNode("//u:settings[@pass='oobeSystem']/u:component[@name='Microsoft-Windows-Shell-Setup']", $ns)
if (-not $shell) { Write-Host "ERROR: oobeSystem Shell-Setup component not found"; exit 1 }

# Create/set a nested element path under a parent, e.g. Set-Node $shell @('OOBE','HideEULAPage') 'true'
function Set-Node($parent, [string[]]$names, [string]$value) {
$cur = $parent
foreach ($name in $names) {
$child = $cur.SelectSingleNode("u:$name", $ns)
if (-not $child) { $child = $xml.CreateElement($name, $uri); [void]$cur.AppendChild($child) }
$cur = $child
}
$cur.InnerText = $value
}

# Random throwaway password generated at build time (never logged, never stored in source).
# EC2Launch resets the Administrator password at instance launch.
$bytes = New-Object byte[] 18
[Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
$pw = [Convert]::ToBase64String($bytes) + 'aA1!'

# UserAccounts
Set-Node $shell @('UserAccounts','AdministratorPassword','Value') $pw
Set-Node $shell @('UserAccounts','AdministratorPassword','PlainText') 'true'

# AutoLogon
Set-Node $shell @('AutoLogon','Username') 'Administrator'
Set-Node $shell @('AutoLogon','Enabled') 'true'
Set-Node $shell @('AutoLogon','LogonCount') '1'
Set-Node $shell @('AutoLogon','Password','Value') $pw
Set-Node $shell @('AutoLogon','Password','PlainText') 'true'

# OOBE
$oobe = [ordered]@{
HideEULAPage = 'true'
ProtectYourPC = '3'
HideWirelessSetupInOOBE = 'true'
HideOnlineAccountScreens = 'true'
NetworkLocation = 'Work'
}
foreach ($k in $oobe.Keys) { Set-Node $shell @('OOBE', $k) $oobe[$k] }

# Locale / keyboard (pre-answers the Country, Keyboard layout and Second keyboard OOBE pages)
$settingsNode = $shell.ParentNode
$intl = $settingsNode.SelectSingleNode("u:component[@name='Microsoft-Windows-International-Core']", $ns)
if (-not $intl) {
$intl = $xml.CreateElement('component', $uri)
$attrs = [ordered]@{ name='Microsoft-Windows-International-Core'; processorArchitecture='amd64'; publicKeyToken='31bf3856ad364e35'; language='neutral'; versionScope='nonSxS' }
foreach ($a in $attrs.Keys) { $intl.SetAttribute($a, $attrs[$a]) }
[void]$settingsNode.AppendChild($intl)
}
$locale = [ordered]@{
InputLocale = '0409:00000409' # single US keyboard; no secondary layout page
SystemLocale = 'en-US'
UILanguage = 'en-US'
UserLocale = 'en-US' # sets country/region format
}
foreach ($k in $locale.Keys) { Set-Node $intl @($k) $locale[$k] }

$xml.Save($path)
Write-Host "Updated $path"

- name: validate
steps:
- name: VerifyUnattendSettings
action: ExecutePowerShell
onFailure: Abort
inputs:
commands:
- |
$path = 'C:\ProgramData\Amazon\EC2Launch\sysprep\unattend.xml'
[xml]$xml = Get-Content $path
$ns = New-Object System.Xml.XmlNamespaceManager($xml.NameTable)
$ns.AddNamespace('u', 'urn:schemas-microsoft-com:unattend')
$base = "//u:settings[@pass='oobeSystem']/u:component[@name='Microsoft-Windows-Shell-Setup']"
$ic = "//u:settings[@pass='oobeSystem']/u:component[@name='Microsoft-Windows-International-Core']"

$checks = [ordered]@{
"$base/u:OOBE/u:HideEULAPage" = 'true'
"$base/u:OOBE/u:ProtectYourPC" = '3'
"$base/u:OOBE/u:HideWirelessSetupInOOBE" = 'true'
"$base/u:OOBE/u:HideOnlineAccountScreens" = 'true'
"$base/u:OOBE/u:NetworkLocation" = 'Work'
"$base/u:AutoLogon/u:Username" = 'Administrator'
"$base/u:AutoLogon/u:Enabled" = 'true'
"$base/u:AutoLogon/u:LogonCount" = '1'
"$ic/u:InputLocale" = '0409:00000409'
"$ic/u:SystemLocale" = 'en-US'
"$ic/u:UILanguage" = 'en-US'
"$ic/u:UserLocale" = 'en-US'
}
$failed = $false
foreach ($xp in $checks.Keys) {
$n = $xml.SelectSingleNode($xp, $ns)
if (-not $n -or $n.InnerText -ne $checks[$xp]) { Write-Host "ERROR: missing/incorrect $xp"; $failed = $true }
}
# Presence-only checks for password nodes (values are never printed)
foreach ($xp in @("$base/u:UserAccounts/u:AdministratorPassword/u:Value", "$base/u:AutoLogon/u:Password/u:Value")) {
$n = $xml.SelectSingleNode($xp, $ns)
if (-not $n -or [string]::IsNullOrEmpty($n.InnerText)) { Write-Host "ERROR: missing $xp"; $failed = $true }
}
if ($failed) { exit 1 }
Write-Host "OOBE, UserAccounts, AutoLogon and locale settings present in $path"
```

### 步骤 5. 确认三个构建组件均已存在

打开组件列表（筛选所有者：<strong>[Owned by me]</strong>），检查三个组件是否均已创建。

![图片](img_006.webp)

## 第 C 部分。将 ISO 导入为基础 AMI

<em>EC2 Image Builder ISO 导入。</em>

### 步骤 6. 导入镜像：名称、ISO 导入和 S3 位置

转到 <strong>[EC2 Image Builder] > [Images] > [Import image]</strong>。

![图片](img_007.webp)

导航到 EC2 Image Builder / Images / Import image。在 <strong>[Name]</strong> 中输入 w11-25h2，并保持版本为 1.0.0。在 <strong>[Import type]</strong> 下选择 <strong>[ISO Import]</strong>。在 <strong>[S3 destination]</strong> 中，输入 ISO 的 S3 URI（s3://hcs-cmi-image/en-us_windows_11_business_editions_version_25h2_updated_nov_2026_x64_dvd_5b2e5628.iso），或单击 <strong>[Browse S3]</strong> 并在存储桶 hcs-cmi-image 中选择该 ISO 对象。

<strong>说明</strong>

- 截图中显示的 IAM 角色：<em>Use the default Image Builder service-linked role</em>；已启用 Secure Boot。向下滚动以继续。

### 步骤 7. 导入镜像：基础设施配置并启动

![图片](img_008.webp)

在 <strong>[ISO infrastructure configuration]</strong> 下选择 <strong>[Use existing infrastructure configuration]</strong>。在 <strong>[Configuration name]</strong> 中选择 hcs-cmi-infra（在步骤 3 中创建），并检查摘要（实例类型 t3.medium、IAM 角色、VPC、安全组、子网、SNS 主题）。单击 <strong>[Import image]</strong> 开始导入。

### 步骤 8. 验证基础 AMI

打开 <strong>[EC2 Image Builder] > [Images]</strong> 并搜索镜像名称。

![图片](img_009.webp)

搜索 w11-25h2/1.0.0，确认其已列出，类型为 AMI，平台为 Windows，镜像源为 ISO。继续之前，确认镜像状态为 Available，并记下 AMI ID 以供步骤 9 使用。

<strong>说明</strong>

- 记下基础 AMI ID（步骤 9 中会使用）。此截图中导入状态列位于屏幕之外。

## 第 D 部分。创建镜像配方

<em>基础 AMI 加上三个构建组件（按顺序）。</em>

### 步骤 9. 创建镜像配方

转到 <strong>[EC2 Image Builder] > [Image recipes] > [Create image recipe]</strong>。

![图片](img_010.webp)

在 <strong>[Name]</strong> 中输入 hcs-cmi-recipe，并保持版本为 1.0.x。在 <strong>[Base image]</strong> 下选择 <strong>[Use custom AMI]</strong>，在 <strong>[AMI source]</strong> 下选择 <strong>[AMI ID]</strong>。在 <strong>[AMI ID]</strong> 字段中，输入 ami-012129d5293defe9c，即由 ISO 导入创建的 AMI，并确认其下方显示的名称（w11-25h2 2026-12-10T14-04-18…）就是所导入的镜像。

<strong>说明</strong>

- AWS 会提示硬编码的 AMI ID 可能会过时；替代方案是使用 SSM 参数。本指南使用静态 AMI ID。

向下滚动到 <strong>[Components]</strong> 部分。

![图片](img_011.webp)

单击 <strong>[Add build components]</strong> 并选择 <strong>[Owned by me]</strong>，以列出您在第 B 部分创建的组件。

![图片](img_012.webp)

在侧面板 <strong>[Choose build components to add to your recipe]</strong> 中，勾选 hcs-cmi-component-install-hai、hcs-cmi-component-oobe 和 hcs-cmi-PreInstallRunOnce。为每个组件保持 <strong>[Use latest version available]</strong>，然后单击侧面板顶部的 <strong>[Add to recipe]</strong>。

![图片](img_013.webp)

拖动组件，直到顺序为 1 hcs-cmi-PreInstallRunOnce、2 hcs-cmi-component-install-hai 和 3 hcs-cmi-component-oobe。顺序至关重要。

向下滚动到底部。本实验中的存储默认值：EBS 卷 1、/dev/sda1、70 GiB、通用型 SSD（gp2）、终止时删除。未配置水印或标签。

![图片](img_014.webp)

单击 <strong>[Create recipe]</strong>（右下角）。

### 步骤 10. 验证配方

打开 <strong>[EC2 Image Builder] > [Image recipes]</strong> 并按名称筛选。

![图片](img_015.webp)

搜索 hcs-cmi-recipe，确认其已列出，版本为 1.0.0，镜像操作系统为 Windows，基础镜像为 ami-012129d5293defe9c。

## 第 E 部分。创建并运行镜像管道

<em>使用默认工作流进行构建，然后测试。</em>

### 步骤 11. 创建管道

转到 <strong>[EC2 Image Builder] > [Image pipelines] > [Create image pipeline]</strong>。

![图片](img_016.webp)

导航到 EC2 Image Builder / Image pipelines / Create pipeline。在 <strong>[Pipeline name]</strong> 中输入 hcs-cmi-pipeline。在 <strong>[Build schedule]</strong> 下选择 <strong>[Manual]</strong>，使管道仅在您触发时运行。在 <strong>[Recipe name]</strong> 中选择 hcs-cmi-recipe，并保持 <strong>[Use latest version available]</strong> 和 <strong>[Use default workflows]</strong>。

向下滚动。分发设置使用 <em>Create with default settings</em>（区域 ap-northeast-1），执行角色使用服务关联角色 AWSServiceRoleForImageBuilder。

![图片](img_017.webp)

检查分发设置和执行角色，然后单击 <strong>[Create pipeline]</strong>（右下角）。

该管道将显示在 Image pipelines 列表中。

![图片](img_018.webp)

在 <strong>Image pipelines</strong> 列表中，确认 hcs-cmi-pipeline 的管道状态为 <strong>Enabled</strong>，类型为 AMI，且尚无运行记录。

### 步骤 12. 运行管道

![图片](img_019.webp)

勾选 <strong>[hcs-cmi-pipeline]</strong> 的复选框，打开 <strong>[Actions]</strong> 菜单并单击 <strong>[Run pipeline]</strong>。

### 步骤 13. 监控构建

默认工作流会构建镜像（启动构建实例、运行组件、创建 AMI），然后对其进行测试。

![图片](img_020.webp)

确认 hcs-cmi-pipeline 的 <strong>Last run status</strong> 显示 <strong>Building</strong>。

### 步骤 14. 确认 AMI 状态为 Available

![图片](img_021.webp)

单击刷新，直到 <strong>Last run status</strong> 显示 <strong>Available</strong>。自定义 AMI 现已准备就绪。

在左侧导航中单击 <strong>[Images]</strong>，选择 <strong>[Owned by me]</strong> 选项卡，确认 hcs-cmi-recipe/1.0.0 已创建。

![图片](img_022.webp)

## 第 F 部分。在 Horizon Cloud 中注册 AMI

<em>Horizon Universal Console，Images。</em>

### 步骤 15. 在 Horizon Cloud 中将 AMI 注册为镜像

登录 Horizon Cloud（Horizon Universal Console）。

![图片](img_023.webp)

在左侧导航中单击 <strong>[Images]</strong>。

![图片](img_024.webp)

单击 <strong>[Add]</strong>，指向 <strong>[Horizon Cloud]</strong>，然后在子菜单中选择 <strong>[Amazon WorkSpaces Core]</strong>。

![图片](img_025.webp)

在 <strong>[Image name]</strong> 中输入 cmi-image，添加可选描述，保留默认标记并单击 <strong>[Next]</strong>。在 <strong>[Image source]</strong> 中选择 <strong>[Amazon Machine Image for CMI]</strong> 磁贴并单击 <strong>[Next]</strong>。

选择目标以及在部分 E 中构建的 AMI。

![图片](img_026.webp)

在 <strong>[Destination]</strong> 下，选择 <strong>[Site]</strong> aws-core、<strong>[Horizon Edge]</strong> aws-edge 和 <strong>[Provider]</strong> aws-core-sme。在 <strong>[Select AMI]</strong> 下，选择行 hcs-cmi-recipe 2026-12-11T00-14-46.417207Z（AMI ID ami-0354ea8e3fad53790，Windows BYOL，x86_64，70 GiB）。在 <strong>[OS]</strong> 中选择 <strong>[Windows 11 Enterprise]</strong>，GPU 类型保留为 None。在 <strong>[Admin credentials for VM]</strong> 下，输入管理员 <strong>[User name]</strong> administrator 以及桌面管理员账户的 <strong>[Password]</strong>，然后单击 <strong>[Next]</strong>。

<strong>说明</strong>

- 在此定义镜像管理员的用户名和密码。

切换镜像上安装的代理功能。根据需要选择功能。

![图片](img_027.webp)

检查代理功能开关，使其与镜像上安装的功能相匹配，然后单击 <strong>[Add]</strong>。

<strong>说明</strong>

- 功能以开关形式列出（例如 DEM、客户端驱动器重定向、USB 重定向）。之后可在 Edit image version 页面上更改这些功能。

返回 Images 列表，等待镜像状态更新。

![图片](img_028.webp)

在 Images 列表中，确认 <strong>cmi-image</strong> 显示状态 <strong>Available</strong>、源为 Amazon Machine Image for CMI、1 个版本以及操作系统为 Windows 11 Enterprise。

## 第 G 部分。创建 CMI 池

<em>Pools，Amazon WorkSpaces Core，Core Managed Instances。</em>

### 步骤 16. 创建 CMI 池

在左侧导航中单击 <strong>[Pools]</strong>，然后单击 <strong>[Add]</strong>。

![图片](img_029.webp)

单击 <strong>[Add]</strong>，指向 <strong>[Horizon Cloud]</strong>，然后选择 <strong>[Amazon WorkSpaces Core]</strong>。

![图片](img_030.webp)

在 <strong>[Pool name]</strong> 中输入 cmi-pool。在 <strong>[Pool type]</strong> 下，保留 <strong>[Dedicated single-session]</strong>（或选择 Floating single-session 或 Multi-session）。

展开步骤 1 <strong>[Desktops]</strong>。

![图片](img_031.webp)

在 <strong>[Destination]</strong> 下，选择 <strong>[Site]</strong> aws-core、<strong>[Horizon Edge]</strong> aws-edge 和 <strong>[Provider]</strong> aws-core-sme。在 <strong>[Provision model]</strong> 下选择 <strong>[Core Managed Instances]</strong>，而不是 Core Bundle。在 <strong>[Image]</strong> 中选择 cmi-image，在 <strong>[Marker]</strong> 中选择 default，并勾选 <strong>[I confirm that I have an eligible license for this Windows OS]</strong>。

<strong>说明</strong>

- 本实验中的虚拟机详细信息：型号 c5.12xlarge，磁盘类型 gp2，磁盘大小 127。

继续向下浏览 Desktops 部分。

![图片](img_032.webp)

在 <strong>[Machine identity]</strong> 中选择 green-euc.net。必须能从 Horizon Edge 访问该域，否则池创建会失败。在 <strong>[Maximum VMs]</strong> 中输入 1，在 <strong>[VM name prefix]</strong> 中输入 cmi-pool。

<strong>说明</strong>

- 其他值：计算机 OU CN=Computers,DC=green-euc,DC=net，时区 Asia/Tokyo（UTC+09:00）。

展开步骤 2 <strong>[Networks]</strong>。从两个不同的可用区中选择两个租户子网。

![图片](img_033.webp)

在 <strong>[Select availability zones and tenant subnets]</strong> 下，勾选子网 <strong>[hcs-dt1]</strong>（可用区 ap-northeast-1c）和 <strong>[hcs-dt2]</strong>（可用区 ap-northeast-1a），然后单击 <strong>[Next]</strong>。

步骤 1 到 3 显示已完成的勾选标记。在步骤 4（<strong>[Workspace ONE unified endpoint management (UEM)]</strong>）中，保持 <em>Enroll in UEM</em> 关闭。

![图片](img_034.webp)

单击 <strong>[Save]</strong>。

如果保存失败，错误会列出未分配给 Horizon Edge 所代入角色（此处为 hcs-role）的必需 AWS IAM 权限。

![图片](img_035.webp)

阅读错误横幅并记下缺失的权限：workspaces-instances:CreateWorkspaceInstance、TagResource、GetWorkspaceInstance、DeleteWorkspaceInstance、CreateVolume、DeleteVolume、AssociateVolume 和 DisassociateVolume。将 HCSWorkspacesInstances 语句添加到错误中所述角色的策略中，然后再次在池上单击 <strong>[Save]</strong>。

<strong>IAM 策略语句：HCSWorkspacesInstances</strong>

```
{
"Sid": "HCSWorkspacesInstances",
"Effect": "Allow",
"Action": [
"workspaces-instances:CreateWorkspaceInstance",
"workspaces-instances:TagResource",
"workspaces-instances:GetWorkspaceInstance",
"workspaces-instances:DeleteWorkspaceInstance",
"workspaces-instances:CreateVolume",
"workspaces-instances:DeleteVolume",
"workspaces-instances:AssociateVolume",
"workspaces-instances:DisassociateVolume"
],
"Resource": "*"
}
```

![图片](img_036.webp)

<strong>说明</strong>

- 更改 IAM 属于 AWS 管理员操作。应用前请与您的 AWS 管理员共同审核；截图使用了 “Resource”: “*”。

打开该池并选择 <strong>[VMs]</strong> 选项卡。

![图片](img_037.webp)

确认虚拟机 cmi-pool000 的 <strong>Lifecycle status</strong> 显示 <strong>Provisioning</strong>。池状态为 Expanding。

![图片](img_038.webp)

单击 <strong>[Refresh]</strong>，确认虚拟机行 cmi-pool000 显示 Powered on、生命周期为 <strong>Provisioned</strong>、代理版本为 26.3.x，且代理状态为 <strong>Available</strong>。
