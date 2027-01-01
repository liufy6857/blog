---
title: "将 vSphere 7.0 升级至 vSphere 8.0 U3 以进行 VMware Cloud Foundation (VCF) 转换"
date: 2025-03-24T10:23:24Z
lastmod: 2025-03-24T10:23:24Z
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "VCF", "云平台"]
---

## 概述

如果您过去使用过 VMware 产品，那么您很可能已经对 VMware Cloud Foundation (VCF) 这套产品组合非常熟悉了。VCF 本身并不是单一的产品，也不需要使用公有云；它使您能够构建和维护<em>自己的</em>私有云。

当前公开发布 (GA) 的版本核心包含以下产品：

- VMware Aria Suite
- VMware vCenter Server Appliance
- VMware ESXi
- VMware vSAN
- VMware NSX
- VMware HCX

还可以获取额外的软件许可，例如 VMware Avi Load Balancer 和 VMware vDefend Firewall。

本文首先会将基础架构升级到 vSphere 8。然后，我们将该集群转换为 VMware Cloud Foundation (VCF) 管理工作负载域 (WLD)。

---

## 实验环境配置

在本文中，我使用的是 <strong>VMware</strong> <strong>vCenter Server Appliance 7.0 Update 3p (22837322)</strong> 和 <strong>VMware ESXi 7.0 Update 3n (21930508)</strong>。不过，具体的 7.x 版本<em>应该</em>关系不大。

![图片](img_001.webp)

![图片](img_002.webp)

### 网络

这三个节点通过 vSphere Distributed Switch (VDS) 进行连接。其配置将主机管理网络与虚拟机管理器（例如 vCenter、NSX、NSX Edge 节点和 Aria Suite Lifecycle Manager）隔离开来。

![图片](img_003.webp)

ESXi 主机连接到采用<strong>静态</strong><strong>绑定 (Static binding)</strong> 配置的 <strong>Host Management</strong> 分布式端口组。vCenter 连接到采用<strong>临时 - 无绑定 (Ephemeral – no binding)</strong> 配置的 <strong>VM Management</strong> 分布式端口组。

vCenter 升级<em><strong>需要使用</strong></em>临时端口组（参考：https://knowledge.broadcom.com/external/article/324492/static-nonephemeral-or-ephemeral-port-bi.html）

![图片](img_004.webp)

由于我主要使用 iSCSI 存储，因此分布式交换机配置了巨型帧 (Jumbo Frames)。

![图片](img_005.webp)

### 存储

在存储方面，我使用的是 VMware vSphere 附带的 <strong>iSCSI 软件适配器 (iSCSI Software Adapter)</strong>。

![图片](img_006.webp)

存储设备（即<em>数据存储</em>）基于 iSCSI，并配置了多路径输入/输出 (MPIO)。<em>多路径策略 (Multipathing Policy)</em> 配置为<strong>轮询 (Round Robin)</strong>。

![图片](img_007.webp)

---

## 升级 vCenter

此过程的第一步是升级 vSphere。我将重点升级到物料清单 (BOM) 中指定的版本。

- VMware vCenter Server Appliance – 8.0 Update 3c (24305161)
- VMware ESXi – 8.0 Update 3b (24280767)

较新版本的 <strong>VCF Import Tool</strong> 可以转换更新版本的 vSphere。我们先从 vCenter Server 开始，然后再继续升级 ESXi 主机。

<strong>注意</strong>：在部署新的 vCenter Server 设备之前，请将 <strong>vSphere DRS</strong> 从 <em>Fully Automated（全自动）</em> 配置为 <em>Manual（手动）</em> 或 <em>Partially Automated（部分自动化）</em>。

![图片](img_008.webp)

<strong>注意</strong>：确保 <strong>vCenter Server 拥有最新的备份</strong>，而不仅仅是快照。快照不是备份！在升级过程中，系统会询问是否已对 vCenter Server 进行备份。如果需要配置 vCenter Server 备份，请查看以下部分以获取更多信息。

vCenter Server 备份

---

### 阶段 1：部署新 vCenter Server

挂载并启动安装程序。

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

在下一个屏幕中，系统将要求提供<strong>待升级</strong>的当前 vCenter Server 的地址。

![图片](img_012.webp)

接下来的屏幕将要求提供当前 vCenter 的 SSO 信息以及该设备的 root 密码。它还会要求提供托管当前设备的主机信息。

![图片](img_013.webp)

验证并接受证书的 SHA1 指纹。

![图片](img_014.webp)

提供用于部署<em>新</em>设备的 ESXi 主机的身份凭据信息。

![图片](img_015.webp)

接受证书警告（Certificate Warning）。

![图片](img_016.webp)

为新的 vCenter Server 设备提供虚拟机名称和 root 密码。

![图片](img_017.webp)

选择部署规模（Deployment size）。

![图片](img_018.webp)

选择存储位置。

![图片](img_019.webp)

为新的（替换用）vCenter Server 设备配置网络设置。这将<strong><em>需要</em></strong>一个临时 IP 地址。如果您无法找到所需的网络端口组，请确保 vCenter 所使用的 <em>Distributed Port Group（分布式端口组）</em>已配置为 <strong>Ephemeral – no binding（临时 - 无绑定）</strong> 端口组。（参考：https://knowledge.broadcom.com/external/article/324492/static-nonephemeral-or-ephemeral-port-bi.html）

![图片](img_020.webp)

检查已配置的设置，如有必要，可返回进行修改。

![图片](img_021.webp)

*播放等待音乐 🎶*

![图片](img_022.webp)

*拿了杯饮料 🧋*

![图片](img_023.webp)

此时，阶段 1：部署 vCenter Server 已完成。

---

### 阶段 2：升级源 vCenter Server

点击 <strong>Continue（继续）</strong> 按钮后，将进入阶段 2 的 <strong>Introduction（简介）</strong> 页面。

![图片](img_024.webp)

此时会出现一个检查<strong>升级前（Pre-upgrade）</strong>各项要素的过渡窗口。它会使用您在第 1 阶段填写的源 vCenter 和 ESXi 主机信息。您需要等待其检查完成后才能继续。

![图片](img_025.webp)

随后将显示一个包含所有警告（Warnings）及对应解决方法（Resolutions）的<strong>升级前检查（Pre-Upgrade check）</strong><strong>结果（result）</strong>窗口。

![图片](img_026.webp)

由于对我而言这些都是无害的<strong>警告（Warnings）</strong>，我将点击 <strong>Close</strong> 按钮继续。显然，如果您收到了需要处理的<strong>警告（Warnings）</strong>，您可能需要在继续之前解决它们。这将跳过<strong>Connect to source vCenter Server</strong>任务，并进入下一项。

下一页将询问要从<strong>源（source）</strong> vCenter Server 复制<em>哪些内容</em>。在此处请明智选择！您应该根据数据量的大小、一体机的运行时间，以及部分信息是否已传输至其他位置来进行考量。在本文中，我将仅选择<strong>Configuration and Inventory</strong>（配置和清册）。

![图片](img_027.webp)

![图片](img_028.webp)

请确保 vCenter 具有完整有效的备份，而不仅仅是快照。如果您需要为 vCenter 配置备份，请参见下文。

![图片](img_029.webp)

![图片](img_030.webp)

数据传输可能会花费相当长的时间。现在正是休息一下的好时机。

![图片](img_031.webp)

* 小睡了一会儿 💤 *

![图片](img_032.webp)

* 去健了会儿身 🏋🏻 *

![图片](img_033.webp)

* 看着孩子们长大成人 🧑🏼👨🏻‍🎓 *

![图片](img_034.webp)

在经过漫长的等待后，第 2 阶段终于完成了。您可以看到，URL 保持与源 vCenter Server 相同。

登录 vCenter Server 后，我可以确认 vCenter 版本已成功升级。

![图片](img_035.webp)

查看清册时，我发现还需要删除旧的 vCenter，并将临时一体机重命名回原来的 vCenter 名称。

![图片](img_036.webp)

![图片](img_037.webp)

完成此操作后，<em>应该</em>就可以安全地将<strong>分布式资源调度器（Distributed Resource Scheduler，DRS）</strong>恢复为<strong>完全自动化（Fully Automated）</strong>配置了。

![图片](img_038.webp)

在下一节中，我们将更新 vSAN 硬件兼容性列表（HCL）和发布目录（Release Catalog）。

---

## 更新 vSAN HCL 和发布目录

如果您运行了 vSAN 且 vCenter 未连接到互联网，则在尝试升级 ESXi 主机<strong>之前</strong>，<strong>必须</strong>先更新 vSAN 硬件兼容性列表（HCL）和发布目录（Release Catalog）。

vSAN HCL
https://knowledge.broadcom.com/external/article/315556/updating-the-vsan-hcl-database-manually.html

vSAN 发布目录
https://knowledge.broadcom.com/external/article/326877/vsan-health-service-vsan-build-recommen.html

接下来，我们将升级 ESXi 主机。

---

## 升级 ESXi

升级 ESXi 主机有<em>两种</em>情况。一种是 vCenter 已连接到互联网，可以通过直接下载组件来构建映像；另一种是 vCenter 未连接到互联网，构建映像需要稍多一些工作。在这<em>两种</em>情况下，<em>都将使用</em> vSphere Lifecycle Manager，并针对集群<em>配置</em>映像。

要开始该过程，请在清单中选择集群。在顶部选择 <strong>Updates</strong>（更新）。

![图片](img_039.webp)

除非此前已在使用映像，否则您应该停留在 <strong>Baselines</strong>（基线）页面。选择 <strong>Image</strong>（映像）。请注意，屏幕会提示您 ESXi 主机正在运行某种版本的 ESXi 7.0。接下来点击选择 <strong>Setup Image Manually</strong>（手动设置映像），断开连接的 vCenter 与已连接的 vCenter 的处理流程在此处开始分流。请据此选择后续流程。

![图片](img_040.webp)

### 升级 ESXi 主机 – 断开连接的 vCenter

如果您尝试在离线的 vCenter 上手动设置映像，会发现没有任何可用的 ESXi 版本。

![图片](img_041.webp)

您可以直接从 Broadcom 支持门户下载 ESXi ISO，或者如果组织中有另一个已连接互联网的 vCenter，可以构建一个映像集群并用其构建映像。然后可以导出该映像，并通过“离线传输（sneaker net）”拷贝到未联网的系统。遗憾的是，这里的步骤异常繁琐，我无法在此逐一讨论。

简而言之，就是<strong>以交互方式</strong>将集群中的<em>一台</em>主机升级到目标版本。将该主机置于维护模式，让 DRS 自动迁移所有工作负载，或者手动将所有工作负载移出该主机。进入维护模式后，重启主机；如果是 Dell 主机，请使用 iDRAC，如果是 Cisco 主机，请使用 UCSM，在 HPE 上则使用 iLO。

开始<strong>交互式</strong>升级。

按 <strong>Enter</strong> 继续。

![图片](img_042.webp)

按 <strong>F11</strong> 继续。

![图片](img_043.webp)

选择要升级的磁盘。

![图片](img_044.webp)

如果有多个可用磁盘，请务必按 <strong>F1</strong> 查看磁盘的 <strong>Details</strong>（详细信息）。下方截图显示找到了 ESXi。这表明它<em>很可能</em>是系统盘，应将其用于升级。

![图片](img_045.webp)

执行升级时，请务必选择 <strong>Upgrade</strong>（升级）或 <strong>Preserve</strong> <strong>the VMFS</strong>（保留 VMFS）数据存储的选项。具体显示哪个选项取决于正在升级的版本。

![图片](img_046.webp)

您可能会（极大概率会）遇到关于未来版本不再支持该 CPU 的警告。另一种情况是遇到不受支持的 CPU，就像我实验室中的这台一样。请务必根据 [Broadcom Hardware Compatibility Guide](https://compatibilityguide.broadcom.com/search?program=server&persona=live&column=partnerName&order=asc) 检查主机，以确保支持正确的版本。

![图片](img_047.webp)

询问我是否要强制进行不受支持的安装。

![图片](img_048.webp)

最后，这是实际执行升级前的最后一步。

![图片](img_049.webp)

升级完成后，重启主机并等待其作为已连接的主机重新出现在 vCenter 中。

![图片](img_050.webp)

(ref: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/esxi-upgrade-8-0/upgrading-esxi-hosts-upgrade/upgrade-or-migrate-hosts-interactively-upgrade.html)

现在 ESXi 主机已更新，并在集群中显示为处于维护模式的已连接状态，选择该集群并返回 vSphere Lifecycle Manager。界面上看起来可能没有任何变化。选择 <strong>Check again</strong>（重新检查）。

![图片](img_051.webp)

一旦集群再次检查主机，它<em>应该</em>就能找到已升级的 ESXi 版本。

![图片](img_052.webp)

勾选更新版本的复选框，然后选择 <strong>Proceed with this Image</strong>。

跳过下一节可查看如何将映像应用到集群。

---

### 升级 ESXi 主机 – 已连接的 vCenter

如果 vCenter 已连接到互联网并且 vSphere Lifecycle Manager 已成功执行同步操作，则可用 ESXi 版本列表中应该已填充相应内容。

![图片](img_053.webp)

此外，<strong>Vendor Addon</strong> 选项也应该已填充。

![图片](img_054.webp)

选择相应的 <strong>ESXi Version</strong> 和 <strong>Vendor Addon</strong>。选择 <strong>Save</strong>。

![图片](img_055.webp)

当集群正在检查映像合规性时，选择 <strong>Finish Image Setup</strong>。

![图片](img_056.webp)

系统将弹出一个提示窗口，告知您完成映像设置将<strong>替换</strong>基准。选择 <strong>Yes, Finish Image Setup</strong>。

![图片](img_057.webp)

前往下一节查看如何将映像应用到集群。

---

### 将映像应用到集群

如果您操作有误或需要更改版本，可以在继续之前编辑该映像。不过，这里假定您已准备好将映像应用到集群中。

如果您已离开该界面，请导航回集群的 vSphere Lifecycle Manager。注意，这次您<em>应该</em>位于 Image 菜单上。

![图片](img_058.webp)

现在映像已构建完成，并且已针对集群完成合规性检查，您只需选择 <strong>Remediate All</strong> 即可。

<strong>注意</strong>：如果存在有关 vSAN 设备的<em>任何</em>问题，请确保已更新 vSAN HCL 和 Release Catalog。

vSphere Lifecycle Manager 将处理其余操作。在已配置 DRS 的前提下，工作负载将被迁移出去，主机将进入维护模式、进行更新、重新引导，然后自动退出维护模式。

我的主机有些老旧且已不受支持，但仍可用于测试和实验环境，比如撰写这篇博文。在您的升级过程中，<em>不应该</em>看到有关 <strong>unsupported</strong> CPU 的警告。

![图片](img_059.webp)

选择 <strong>Remediate All</strong>。查看修复的影响摘要（Impact Summary）。如果一切正常，请选择 <strong>Start Remediation</strong>。

![图片](img_060.webp)

集群将继续执行升级。结束后，将显示 <strong>Image Compliance</strong> 消息。

![图片](img_061.webp)

集群中的所有主机升级完成后，即可继续为 VCF 转换准备环境。

---

## VCF 转换

这里我将严格按照既定流程进行。官方文档对此有逐步指引。我会在需要的地方补充说明和截图。

(参考：https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/map-for-administering-vcf-5-2/importing-existing-vsphere-environments-admin/convert-or-import-a-vsphere-environment-into-vmware-cloud-foundation-admin.html)

### 将 VCF Import Tool 复制到目标 vCenter Appliance

![图片](img_062.webp)

### 转换前在目标 vCenter 上运行预检查

```
python3 vcf_brownfield.py precheck --vcenter '<my-vcenter-address>' --sso-user '<my-sso-username>' --sso-password '<my-sso-password>'
```

![图片](img_063.webp)

我们可以在这里看到出现了一个<strong>失败</strong>。（<strong>注意</strong>：这是一个故意制造的失败，旨在展示可能出现的失败状态。在此情况下，尽管主机已连接到 vSphere Distributed Switch，但我将它们连接到了“临时 - 无绑定”（Ephemeral – no binding）端口组。<em>只有</em>虚拟机管理类虚拟机（例如 vCenter 和 SDDC Manager）才应连接到临时端口组。我将所有主机网络调整为静态绑定并重新运行了预检查。）

逐一排查并解决所有故障，然后重新运行预检查，直到所有检查均通过。

![图片](img_064.webp)

在所有检查都成功后，请务必从 vCenter Server 中移除 VCF Import Tool。

```
rm --recursive /tmp/vcfimport/
```

### 在目标 vCenter 上部署 SDDC Manager Appliance

在 Broadcom 支持门户上找到它稍微有点棘手。我将贴出一张截图展示其位置。

```
My Downloads > VMware Cloud Foundation > VMware Cloud Foundation 5.2 > 5.2.1 > Drivers & Tools
```

![图片](img_065.webp)

在部署该设备之前，请确保为 SDDC Manager 添加了正向和反向 DNS 记录。

将下载的 OVA 部署到 vCenter Server。

![图片](img_066.webp)

![图片](img_067.webp)

![图片](img_068.webp)

建议<em>不要</em>勾选“部署虚拟机后自动开机”（Automatically power on deployed VM）复选框，以便在启动前拍摄快照。

![图片](img_069.webp)

![图片](img_070.webp)

![图片](img_071.webp)

选择相应的数据存储。

![图片](img_072.webp)

选择一个 <strong>VM Management</strong> 网络。该网络应采用“临时 - 无绑定”（Ephemeral – no binding）配置。

![图片](img_073.webp)

按要求填写相应的信息。

![图片](img_074.webp)

![图片](img_075.webp)

![图片](img_076.webp)

![图片](img_077.webp)

检查所有设置，如有需要可返回上一步修改。有时，在收集信息填写表单的过程中可能会导致操作超时。只需重新启动部署并再次填写信息即可。

![图片](img_078.webp)

部署成功后，请务必拍摄一个<strong>快照</strong>！

![图片](img_079.webp)

开启虚拟机电源。

### 生成 NSX 部署规范

部署 NSX 需要四个 IP 地址：一个用于 VIP，三个用于节点。所配置的网络<em>应当</em>位于配置为<strong>临时 - 无绑定（Ephemeral – no binding）</strong>的 <strong>VM Management</strong> 端口组上。NSX 集群正是通过该部署规范来进行配置的。

NSX 部署<strong>至少需要</strong> 3 台主机。

```
{
 "license_key": "AAAAA-BBBBB-CCCCC-DDDDD-EEEEE",
 "form_factor": "medium",
 "admin_password": "****************",
 "install_bundle_path": "/nfs/vmware/vcf/nfs-mount/bundle/bundle-133764.zip",
 "cluster_ip": "172.16.11.71",
 "cluster_fqdn": "sfo-m01-nsx01.sfo.rainpole.io",
 "manager_specs": [{
   "fqdn": "sfo-m01-nsx01a.sfo.rainpole.io",
   "name": "sfo-m01-nsx01a",
   "ip_address": "172.16.11.72",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 },
 {
   "fqdn": "sfo-m01-nsx01b.sfo.rainpole.io",
   "name": "sfo-m01-nsx01b",
   "ip_address": "172.16.11.73",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 },
 {
   "fqdn": "sfo-m01-nsx01c.sfo.rainpole.io",
   "name": "sfo-m01-nsx01c",
   "ip_address": "172.16.11.74",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 }]
}
```

### 将所需软件上传至 SDDC Manager 设备

从 Broadcom 支持门户（Broadcom Support Portal）下载 NSX 部署捆绑包（安装捆绑包）。

![图片](img_080.webp)

将以下内容上传至 SDDC Manager：

- 将 VCF Import Tool 5.2.1.2（请勿使用 5.2.1.1 版本）上传至 `/home/vcf/vcf-import-package`
- 将 NSX 部署捆绑包上传至 `/nfs/vmware/vcf/nfs-mount/bundle/`
- 将填写完整的 NSX 部署规范（JSON 文件）复制到 `/home/vcf/`

![图片](img_081.webp)

导航至 `/home/vcf/vcf-import-package` 目录，使用 `su` 切换到 `root` 账户，然后运行 `install.sh` 脚本。

切换回 `vcf` 账户并测试安装。

```
python3 /home/vcf/vcf-import-package/vcf-brownfield-import-5.2.1.2-24494579/vcf-brownfield-toolset/vcf_brownfield.py --help
```

![图片](img_082.webp)

<strong>现在</strong>正是为 SDDC Manager 设备创建快照的好时机。

### 对目标 vCenter 执行详细检查

以 `vcf` 用户身份，在 <strong>SDDC Manager</strong> 上针对要转换的 vCenter 运行以下命令。

```
python3 vcf_brownfield.py check --vcenter '<my-vcenter-address>' --sso-user '<my-sso-username>'
```

运行脚本后，系统会提示输入密码。根据提示提供相应的密码。此外还会进行 SHA256 指纹验证。

![图片](img_083.webp)

很可能会遇到<em>一些</em>需要解决的错误。打开日志文件并搜索 <strong>VALIDATION_FAILED</strong>。日志文件的位置会在检查输出中给出。

![图片](img_084.webp)

有关我遇到的一些错误及解决方案，请参阅下方的<strong>其他事项</strong>（Additional Items）章节。

不断解决问题并重新运行检查，直到看到以下这行内容：

```
Total checks: 84, Successful checks: 84, Failed checks: 0, Internal errors: 0
```

![图片](img_085.webp)

### 将 vSphere 环境转换或导入至 SDDC Manager 清单

若要执行转换：

```
python3 vcf_brownfield.py convert --vcenter '<vcenter-fqdn>' --sso-user '<sso-user>' --domain-name '<wld-domain-name>' --nsx-deployment-spec-path '<nsx-deployment-json-spec-path>'
```

我的实验环境较慢；这耗费了将近两个小时，而且还是将部署修改为仅包含一个 NSX 节点的情况。如果您在资源有限的实验环境中进行测试，请参阅<strong>其他事项</strong>章节。

![图片](img_086.webp)

<To be continued…>

---

## 其他事项

### 所有集群主机已连接到 vDS 检查

在对 vCenter 执行现存环境导入（Brownfield Import）`precheck`时，<em>所有集群主机已连接到 vDS 检查</em>可能会失败。请创建一个 vSphere Distributed Switch (vDS)，并为所需服务（iSCSI、NFS、vMotion、vSAN、主机管理、虚拟机流量等）创建分布式端口组。将主机连接到该 vDS，并相应地配置 VMKernel 适配器。

完成后，重新运行预检查。

---

### 启用了 vSphere Config Profiles (VCP) 的集群存在性验证

该解决方案由 Scott Bell 发现并提供。

```
---
* Object Type: VcManager
  Object Name: vcsa.lab.home
  Day-N Operation: Import
  Severity Level: ERROR
  Status: VALIDATION_FAILED
  Check Name: vSphere Config Profiles (VCP) enabled cluster presence validation
  Description: Validates if vSphere Config Profiles (VCP) enabled cluster presence in vCenter 8f010c2f-a9d9-4db1-ae40-79f8d86f9f16
  Details: Cluster validation - vSphere Config Profiles (VCP) enabled cluster presence is failed.
  Remediation: Please ensure there are no vSphere Config Profiles (VCP) enabled clusters present.
```

创建新集群时，<em>切勿</em>勾选 <strong>Manage configuration at a cluster level</strong> 复选框。如果集群在创建时启用了此项，请新建一个集群并将主机迁移到新集群。

![图片](img_087.webp)

---

### vCenter Server 备份

在要升级的 vCenter（源 vCenter）上，使用 `root` 账户登录 VMware 设备管理界面（VAMI）。

```
https://fqdn:5480
```

选择 <strong>Backup</strong>。

![图片](img_088.webp)

如果尚未配置备份设置，请选择 <strong>Configure</strong>。

![图片](img_089.webp)

根据组织要求配置相应的信息。

（参考：https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/configuring-vcenter-server-8-0/configuring-vcenter-server-using-the-management-interface/configure-and-schedule-backups.html）

![图片](img_090.webp)

若要执行备份，请选择 <strong>Backup Now</strong>。

![图片](img_091.webp)

此时将弹出 <strong>Backup Now</strong> 窗口。勾选复选框以使用先前配置的设置。您仍需提供密码。

![图片](img_092.webp)

验证备份操作进度与结果。

![图片](img_093.webp)

---

### 跨 vCenter 和 SDDC Manager 的 ESXi 升级策略验证

我们需要相应地调整 vSphere Lifecycle Manager 设置。导航至 vSphere Lifecycle Manager。

![图片](img_094.webp)

选择 <strong>Settings</strong>，然后选择 <strong>Cluster lifecycle</strong> 下的 <strong>Images</strong>。

![图片](img_095.webp)

根据此 https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/esx-upgrade-policy-guardrail-failure.html. 调整 <strong>VM migration</strong> 策略

![图片](img_096.webp)

如果您正在 SDDC Manager 上执行 VCF 导入检查，请重新运行该检查。

---

### 集群共享数据存储检查

<strong>说明：</strong> 验证所有主机的共享数据存储是否与 VSAN skyline 健康检查兼容，或者是否使用 NFS3 版本或 FC 存储。

没有公用数据存储（vSAN、NFS 或 FC）符合导入标准。

出现此消息的原因是主机<em>仅</em>使用了 iSCSI 存储。VCF Import Tool 目前尚不支持该存储类型。

如果条件允许，请为群集中的主机挂载一个 NFS 数据存储，然后重新运行检查。

![图片](img_097.webp)

---

## vSAN 群集单网卡默认网关（Per-NIC Default Gateway）验证

<strong>描述</strong>：检查 vSAN 群集中是否禁用了单网卡默认网关

vSAN 默认使用管理 VMkernel 接口的默认网关。推荐采用为 vSAN 流量使用独立 VMkernel 网卡及子网的配置方式。

![图片](img_098.webp)

要解决此问题，请勾选 <strong>Default gateway</strong> 复选框并配置相应的网关地址。请注意，即使流量不需要路由且该子网没有交换式虚拟接口（SVI），也必须进行此项配置。

![图片](img_099.webp)

---

### VCF Import Tool 清理任务

此列表可能并不完整。以下是我发现的残留项，或是从转换中回滚所需执行的操作。

- 移除 NSX Manager 的反亲和性规则
- 从 NSX Manager 中移除主机上的 NSX
- 移除 NSX Manager 虚拟机
- 在 vCenter 中使用 https://fqdn/mob > content > extensionManager 移除 NSX Manager 扩展
- 将 vCenter Server 移出资源池（Resource Pool）
- （可选）如果创建了 SDDC Manager 快照并打算再次执行操作，请将 SDDC Manager 移出资源池
- 移除资源池
- 在 vCenter 中使用 `https://fqdn/mob > content > extensionManager` 移除 SDDC Manager 扩展
- 移除 vCenter 中的 `vcf_imported` 群集标签
- 移除 ESXi 服务账户

---

### 用于实验室测试的单节点 NSX Manager 调整

我的实验室环境配置相当不错，但存储速度不够快。我仍然希望在实验室中测试 VCF Import Tool，但我认为实验室存储性能较慢导致了 NSX 部署工作流失败。

1. 使用 `vcf` 账户登录 SDDC Manager 设备。
2. 使用 `su -` 切换到 `root` 账户。
3. 将以下内容添加到此文件中：`/etc/vmware/vcf/domainmanager/application-prod.properties`
  - `nsxt.manager.cluster.size=1`
  - `nsxt.manager.wait.minutes=120`
4. `systemctl restart domainmanager.service`

NSX 部署规范（Deployment Specification）仍然<strong>必须</strong>包含 <strong>VIP</strong> 和 <strong>四个</strong>节点的信息。即使规格文件中指定了所有节点，实际也只会部署第一个节点。

---
