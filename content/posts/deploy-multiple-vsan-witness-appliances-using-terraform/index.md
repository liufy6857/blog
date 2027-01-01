---
title: "使用 Terraform 部署多个 vSAN 见证设备"
date: 2025-04-07T09:03:47Z
lastmod: 2025-04-07T09:03:47Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "Terraform", "部署"]
---

我曾参与一个需要更换 vSAN Witness Appliance 的项目。我对客户说，既然我们已经重复做过多次，就应该使用像 Terraform 这样的工具将这个过程自动化！客户对这个决定也感到非常满意！

如果您曾通过 vCenter 手动部署过 vSAN Witness Appliance，就会知道这是一项重复且耗时的任务，有时还容易导致人为失误。

我的建议是采用自动化——无论是使用 Terraform，还是像我最喜欢的 PowerShell 等其他工具。不过，鉴于我正在拓展自己的 Terraform 知识，我决定使用 Terraform 来完成这项任务。

在这篇博文中，我将向您展示如何使用 Terraform 部署多个 vSAN Witness 节点（OVF）——包括配置静态 IP 以及完整的 OVF 自定义设置。

在开始之前，请确保您具备：

- vCenter 访问权限
- vSAN Witness OVA 文件
- 已安装 Terraform
- vSphere Terraform provider
- 对 Terraform 的基本了解

> 我假设您已经对 Terraform 有基本的了解，但我仍会尽量详细地解释每一步。

<strong>在开始之前</strong>，您需要一个包含以下文件的文件夹。

```css
vsan-witness/
├── main.tf
├── variables.tf
├── terraform.tfvars
```

您的 Terraform 项目结构应该如下所示，在当前步骤中不需要其他文件，因为 Terraform 会自动生成它们。

![图片](img_001.webp)

但是，我们为什么需要这些文件中的每一个呢？

- <strong>main.tf:</strong>主配置文件，您在其中定义部署 vSAN Witness Appliance 的逻辑——例如 Provider 设置、资源定义（如虚拟机、网络接口、OVF 配置）。可以将这个文件理解为<strong>“我想要构建什么！”</strong>
- <strong>variables.tf:</strong>该文件用于声明 Terraform 配置的输入变量，包括您将在 main.tf 中使用的变量的结构、类型和默认值。实际上，您是在这里定义基础设施所需的输入参数。
- <strong>terraform.tfvars:</strong>在该文件中，您为 variables.tf 中声明的变量赋予实际值。例如用户名、IP、密码、名称等等。

在学习 Terraform 的过程中，我了解到将变量定义和具体取值拆分在两个文件（variables.tf 和 terraform.tfvars）中是常见的最佳实践。这样可以通过仅修改 terraform.tfvars 文件来复用相同的配置代码，而无需改动核心逻辑。就我的情况而言，我在 terraform.tfvars 中定义了每个节点各自变化的值，而在 <strong>variables.tf</strong> 中定义了所有 vSAN Witness 节点通用的值，例如 DNS、网关等。

现在，我将在 <strong>variables.tf</strong> 中定义 OVF 配置以及所有 Witness 节点通用的其他配置：

variable "vsphere_user" {} variable "vsphere_password" {} variable "vsphere_server" {} variable "mgmt_ips" { description = "List of management IP addresses for witness VMs" type = list(string) } variable "vsan_ips" { description = "List of vSAN network IP addresses for witness VMs" type = list(string) } variable "hostnames" { description = "List of vSAN network IP addresses for witness VMs" type = list(string) } variable "datacenter" { default = "NRW" } variable "cluster" { default = "Cluster01" } variable "host" { default = "esxi01.vmware.local" } variable "datastore" { default = "DataStore01" } variable "cpu" { default = "2" } variable "memory" { default = "32768" } variable "network1" { default = "VLAN_10" } variable "network2" { default = "VLAN_20" } variable "resource_pool" { default = "Resources" } variable "root_password" {default = "VMware123!" } variable "mgmt_netmask" {default = "255.255.255.0" } variable "mgmt_gateway" {default = "10.10.10.1" } variable "dns_domain" {default = "vmware.local" } variable "dns_servers" {default = "10.10.10.2, 10.10.10.3" } variable "ntp_servers" {default = "10.10.10.30, 10.10.10.31" } variable "vsan_netmask" {default = "255.255.255.0" } variable "vsan_gateway" {default = "10.10.20.1" } variable "ovf_path" { description = "Path to the local vSAN Witness OVF" default = "C:\\VMware-VirtualSAN-Witness-7.0U3l-21424296.ova" }

现在我们通过修改 <strong>terraform.tfvars</strong> 来赋值，实际的 IP 和凭据就是放在这里的：

vsphere_user = "administrator@vsphere.local" vsphere_password = "P@ssw0rd" vsphere_server = "vc01.vmware.local" mgmt_ips = [ "10.10.10.11", "10.10.10.12" ] vsan_ips = [ "10.10.20.78", "10.10.20.79" ] hostnames = [ "wit01", "wit02" ]

最后在 <strong>main.tf</strong> 中，我定义了整个流程以及我期望达到的状态。

provider "vsphere" { user = var.vsphere_user password = var.vsphere_password vsphere_server = var.vsphere_server allow_unverified_ssl = true } # Get datacenter data "vsphere_datacenter" "dc" { name = var.datacenter } # Get cluster data "vsphere_compute_cluster" "cluster" { name = var.cluster datacenter_id = data.vsphere_datacenter.dc.id } # Get datastore data "vsphere_datastore" "datastore" { name = var.datastore datacenter_id = data.vsphere_datacenter.dc.id } # Get Host data "vsphere_host" "host" { name = var.host datacenter_id = data.vsphere_datacenter.dc.id } # Get network data "vsphere_network" "management" { name = var.network1 datacenter_id = data.vsphere_datacenter.dc.id } # Get network data "vsphere_network" "vsan" { name = var.network2 datacenter_id = data.vsphere_datacenter.dc.id } # Deploy vSAN Witness OVF resource "vsphere_virtual_machine" "vsan_witness" { count = 1 name = var.hostnames[count.index] resource_pool_id = data.vsphere_compute_cluster.cluster.resource_pool_id datastore_id = data.vsphere_datastore.datastore.id host_system_id = data.vsphere_host.host.id datacenter_id = data.vsphere_datacenter.dc.id num_cpus = var.cpu memory = var.memory ovf_deploy { local_ovf_path = var.ovf_path ip_allocation_policy = "fixed" ip_protocol = "IPv4" disk_provisioning = "thin" enable_hidden_properties = true deployment_option = "large" } network_interface { network_id = data.vsphere_network.management.id adapter_type = "vmxnet3" } network_interface { network_id = data.vsphere_network.vsan.id adapter_type = "vmxnet3" } vapp { properties = { "guestinfo.passwd" = var.root_password "guestinfo.vsannetwork" = "Secondary" "guestinfo.ipaddress0" = var.mgmt_ips[count.index] "guestinfo.netmask0" = var.mgmt_netmask "guestinfo.gateway0" = var.mgmt_gateway "guestinfo.dnsDomain" = var.dns_domain "guestinfo.hostname" = var.hostnames[count.index] "guestinfo.dns" = var.dns_servers "guestinfo.ntp" = var.ntp_servers "guestinfo.ipaddress1" = var.vsan_ips[count.index] "guestinfo.netmask1" = var.vsan_netmask "guestinfo.gateway1" = var.vsan_gateway } } wait_for_guest_net_timeout = 0 wait_for_guest_ip_timeout = 0 }

> 通过设置 count = 1，我定义了需要部署多少台虚拟设备（Appliance）。

起初，我并没有在 <strong>main.tf</strong> 中指定 CPU 和内存，因为 <strong>vSAN Witness OVA</strong> 本身包含不同的部署选项（例如 medium、large 等），这些选项预定义了 <strong>CPU、内存和磁盘</strong> 的大小。但我遇到了解释为紫屏（PSOD）的问题，并且 OVF 配置中的 <strong>CPU</strong> 和 <strong>内存</strong> 在 Terraform 中被忽略了。

![图片](img_002.webp)

因此，我显式定义了 `num_cpus` 和 `memory`，以防止出现紫屏问题，并为其应用正确的数值。

现在是时候进行部署了！打开终端并导航到存放 Terraform 文件的目录，然后使用命令“<em><strong>terraform init</strong></em>”初始化 Terraform。此步骤将设置 Terraform 环境、下载正确的 vSphere Provider，并准备好您的工作目录。

![图片](img_003.webp)

> 如果该命令已执行过一次，则无需再次运行，因为 Provider 已经下载完毕。

现在我需要查看执行计划（Execution Plan），它向我展示了 Terraform 即将执行的操作概览。我还使用了 –out=vsan-witness 选项保存了该计划，以便更轻松、更安全地应用该计划。

```text
terraform plan -out=vsan-witness
```

现在您将看到 Terraform plan 命令的输出，其中指出：

- 即将创建的 1 台虚拟机（Plan: <strong>1 to add</strong>）
- 将要使用的 OVF 配置
- 分配的所有网络和 IP 地址

![图片](img_004.webp)

正如您在屏幕截图中所见，下一步是使用以下命令运行该计划：

```text
terraform apply "vsan-witness"
```

接下来就是见证奇迹的时刻！我在不到一分钟的时间内就部署了 7 台 vSAN-Witness 虚拟设备！

![图片](img_005.webp)
