---
title: "通过ansible自动化部署NSX-T 2.5.1"
date: 2021-11-04T11:19:37
lastmod: 2021-11-04T11:22:52
categories:
  - "network"
tags: ["虚拟化", "ansible", "Github", "liunx", "NSX", "NSX-T", "ubuntu", "vc", "vCenter", "自动化部署"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2098"
aliases:
  - "/posts/通过ansible自动化部署nsx-t-2-5-1/"
---
在安装NSX-T的时候，我们需要安装nsxmgr、配置TZ、安装edge-node节点等组件，而且安装这些组件的时候，需要一定安装顺序并手工安装。要成功安装NSX-T，要我们对NSX-T的架构有一定的了解决。另外，在我自己的lab里边，需要经常搭建NSX-T的测试环境，每次手工安装测试环境都需要至少一天的时间，耗时耗力。那么我们有没有办法以代码的形式安装NSX-T呢？

Ansible是一款运维自动化的工具，通过它可以实现NSX-T的自动化部署，并且代码可以重用。使用ansible之后，安装NSX-T只需1小时即可完成，在安装之前，我们只需将相应的参数填入到yml文件中即可。安装过程全部自动化。后续NSX-T环境出现问题，我们还可以通过ansible删除NSX-T，然后再重新安装。

在 [ansible模块](https://github.com/vmware/ansible-for-nsxt)，本文主要介绍通过ansible以代码的方式安装NSX-T基础架构。

# 安装要求和环境准备

1. 安装好3台ESX主机（当然更多台也可以）

2. 安装VC，并将3台ESX主机加入到VC

3. 安装ubuntu linux，我安装的是16.04.6，当然安装centos也可以

4. 在unbutu上安装ansible，采用以下命令

```c
apt install make git make python-setuptools gcc python-dev libffi-dev libssl-dev python-packaging
apt-get install software-properties-common
apt-add-repository ppa:ansible/ansible
apt-get update
apt-get install ansible
apt-get install python-pip
pip install --upgrade pyvmomi pyvim requests
```
5. 准备NSX-T安装包，并将它copy到指定的目录/home/vmware

在linux中创建一个目录，/home/vmware/，把NSX-T 2.5.1的安装包放到这个目录下。

安装包的文件名：nsx-unified-appliance-2.5.1.0.0.15314292.ova

6. 在ubuntu上安装ovftool

下载 VMware-ovftool-4.3.0-7948156-lin.x86_64.bundle，然后将它cop到linuxe的home目录下
```C
chmod +x VMware-ovftool-4.3.0-7948156-lin.x86_64.bundle
sudo ./VMware-ovftool-4.3.0-7948156-lin.x86_64.bundle
```
查看ovftool版本，ovftool –version

# NSX-T ansible脚本下载

https://github.com/vmware/ansible-for-nsxt

将ansible自动化安装脚本下载到本地linux中，并且将它解压到/root/ansible-for-nsxt-master下，进入examples下，里边有两个目录，分别是deploy_nsx_cluster和setup_infra，将这两个目录下的文件全部copy到/root/ansible-for-nsxt-master下，注意，一定要copy到/root/ansible-for-nsxt-master/下，否则会出现ansible脚本无法执行的情况
```C
cp /root/ansible-for-nsxt-master/examples/deploy_nsx_cluster/* /root/ansible-for-nsxt-master/
cp /root/ansible-for-nsxt-master/examples/setup_infra/* /root/ansible-for-nsxt-master/
```
##  自动化安装NSX-Manager，并加入VC

1. 编辑deploy_nsx_cluster_vars.yml

```C
# Copyright 2018 VMware, Inc.
# SPDX-License-Identifier: BSD-2-Clause OR GPL-3.0-only
#
# Variables file for deploying NSX-T Cluster
#
{

#
# Common NSX Appliance variables
# 以下是nsx-manager的用户名和密码
&quot;nsx_username&quot;: &quot;admin&quot;,
&quot;nsx_password&quot;: &quot;VMware123456&quot;,
&quot;validate_certs&quot;: False,

#
# OVA/OVF Information. Path can be on local file system or a HTTP URL
# nsx-manager ova的文件路径
&quot;nsx_ova_path&quot;: &quot;/home/vmware&quot;,
&quot;nsx_ova&quot;: &quot;nsx-unified-appliance-2.5.1.0.0.15314292.ova&quot;,

#
# Common network details. This assumes all NSX appliance nodes are on the
# same subnet. If there is a need to deploy NSX appliance nodes which are
# on different subnets, add node specific details in the blocks below and
# use them in the playbooks instead.
# 为nsx-manager配置子网掩码、网关、dns和ntp
&quot;domain&quot;: &quot;corp.local&quot;,
&quot;netmask&quot;: &quot;255.255.255.0&quot;,
&quot;gateway&quot;: &quot;192.168.110.1&quot;,
&quot;dns_server&quot;: &quot;192.168.110.10&quot;,
&quot;ntp_server&quot;: &quot;192.168.110.10&quot;,

#
# First NSX appliance node. Defined separate based on the consumption.
# Accepts both IP (IPv4) and FQDN for &#039;mgmt_ip&#039;
# 部署第一个nsx-manager，在vc中显示的名称是nsxmgr-01b.corp.local
# mgmt_ip为nsx-manager的管理IP
# datacenter为在vc中显示的Datacenter，cluster为VC中显示的cluster名称
# nsx-manager这个VM要安装到哪一个datastore上，它的管理网连接到VM Network
&quot;nsx_node1&quot;: {
&quot;hostname&quot;: &quot;nsxmgr-01b.corp.local&quot;,
&quot;mgmt_ip&quot;: &quot;192.168.110.199&quot;,
&quot;datacenter&quot;: &quot;Datacenter&quot;,
&quot;cluster&quot;: &quot;Cluster&quot;,
&quot;datastore&quot;: &quot;datastore1&quot;,
&quot;portgroup&quot;: &quot;VM Network&quot;
},

#
# Additional nodes defined as an array so that its easier to iterate
# through them in the playbook.
# NOTE: The Datacenter/Cluster/Datastore/Network requires the vCenter MOID
# (Module Object ID) and not the name
# 如果是需要一个nsx-manager，下边的additional_nodes不需要配置。
&quot;additional_nodes&quot;: [
{
&quot;hostname&quot;: &quot;mynsx-02.mylab.local&quot;,
&quot;mgmt_ip&quot;: &quot;10.114.200.12&quot;,
&quot;prefix&quot;: &quot;27&quot;,
&quot;datacenter_moid&quot;: &quot;datacenter-2&quot;,
&quot;cluster_moid&quot;: &quot;domain-c7&quot;,
&quot;datastore_moid&quot;: &quot;datastore-15&quot;,
&quot;portgroup_moid&quot;: &quot;network-16&quot;
},
{
&quot;hostname&quot;: &quot;mynsx-03.mylab.local&quot;,
&quot;mgmt_ip&quot;: &quot;10.114.200.13&quot;,
&quot;prefix&quot;: &quot;27&quot;,
&quot;datacenter_moid&quot;: &quot;datacenter-2&quot;,
&quot;cluster_moid&quot;: &quot;domain-c9&quot;,
&quot;datastore_moid&quot;: &quot;datastore-21&quot;,
&quot;portgroup_moid&quot;: &quot;network-16&quot;
}
],

#
# One or more compute managers that have to be registered with NSX
# 把VC注册到nsx-manager上，vc的名称是vcsa-01b，管理IP是192.168.110.200，密码是XXX
&quot;compute_managers&quot;: [
{
&quot;display_name&quot;: &quot;vcsa-01b&quot;,
&quot;mgmt_ip&quot;: &quot;192.168.110.200&quot;,
&quot;origin_type&quot;: &quot;vCenter&quot;,
&quot;credential_type&quot;: &quot;UsernamePasswordLoginCredential&quot;,
&quot;username&quot;: &quot;administrator@vsphere.local&quot;,
&quot;password&quot;: &quot;VMware12&quot;
}
]
}
```

> 如果通过ansbile安装nsx-t 2.5，需要修改01_deploy_first_node.yml，将role改为NSX-Manager

```C
# Note: In case of deploying NSX 2.5, the role should be &quot;NSX Manager&quot;. The below
# is valid for NSX 2.4 release
# role: &quot;nsx-manager nsx-controller&quot;
role: &quot;NSX Manager&quot;
```
2. 创建一个名称为create_nsxmgr.yml的文件，文件中包括自动执行01_deploy_first_node.yml和02_configure_compute_manager.yml，文件内容如下：
```C
root@AnsibleVM:~/ansible-for-nsxt-master# cat create_nsxmgr.yml
---
- import_playbook: 01_deploy_first_node.yml
- import_playbook: 02_configure_compute_manager.yml
```
3. 执行ansible自动化创建nsxmgr的脚本文件
```C
root@AnsibleVM:~/ansible-for-nsxt-master#ansible-planbook create_nsxmgr.yml -v
```
4. 到vc中查看，已经创建了nsxmgr-01b.corp.local，然后登录到nsxmgr，vc已经注册到nsxmgr.

## ansible自动化安装NSX其它组件

1. 编辑 setup_infra_vars.yml

```C
# 每台esx主机带4块网卡，vmnic0用于管理，vmnic1用于overlay，vmnic1用于vlan
# 创建两个nvds，分别是nvds-overlay和nvds-vlan，创建两个TZ，分别是overlay-TZ和VLAN-TZ
# 将部署两个edge-node，并加入edge-cluster，edge-node的eth0用于管理，fp-eth0用于overlay，fp-eth1用于vlan，将edge-node虚拟机部署在esx主机上
# Copyright 2018 VMware, Inc.
# SPDX-License-Identifier: BSD-2-Clause OR GPL-3.0-only
#
#
# Variables file for Day-0/1 setup
# Creates the following:
# - 2 Transport Zones
# - 1 IP Pool (used by Edge)
# - 1 Transport Node Profile with 2 TZ endpoints
# - 2 Edge Transport Nodes
# - 2 ESX Host Transport Nodes
# - 1 Edge Cluster with the 2 Edge Nodes
#
{

#
# Flag to create or delete all the objects
# Accepts: &#039;present&#039; to create; &#039;absent&#039; to delete
#
&quot;state&quot;: &quot;present&quot;,

#
# Common NSX Appliance variables
#
&quot;nsx_username&quot;: &quot;admin&quot;,
&quot;nsx_password&quot;: &quot;VMware1!VMware1!&quot;,
&quot;validate_certs&quot;: False,

#
# First NSX appliance node. Defined separate based on the consumption.
# Accepts both IP (IPv4) and FQDN for &#039;mgmt_ip&#039;
#
&quot;nsx_node1&quot;: {
&quot;hostname&quot;: &quot;msxmgr-01b.corp.local&quot;,
&quot;mgmt_ip&quot;: &quot;192.168.110.199&quot;,
&quot;datacenter&quot;: &quot;Datacenter&quot;,
&quot;cluster&quot;: &quot;Cluster&quot;,
&quot;datastore&quot;: &quot;datastore1&quot;,
&quot;portgroup&quot;: &quot;VM Network&quot;
},

&quot;transport_zones&quot;: [
{
&quot;display_name&quot;: &quot;Overlay-TZ&quot;,
&quot;description&quot;: &quot;NSX Configured Overlay Transport Zone&quot;,
&quot;transport_type&quot;: &quot;OVERLAY&quot;,
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;
},
{
&quot;display_name&quot;: &quot;VLAN-TZ&quot;,
&quot;description&quot;: &quot;NSX Configured VLAN Transport Zone&quot;,
&quot;transport_type&quot;: &quot;VLAN&quot;,
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;
}
],

# 指定TEP的地址池，网关IP地址
&quot;ip_pools&quot;: [
{
&quot;display_name&quot;: &quot;TEP-IP-Pool&quot;,
&quot;subnets&quot;: [
{
&quot;allocation_ranges&quot;: [
{
&quot;start&quot;: &quot;1.1.1.201&quot;,
&quot;end&quot;: &quot;1.1.1.210&quot;
}
],
&quot;gateway_ip&quot;: &quot;1.1.1.1&quot;,
&quot;cidr&quot;: &quot;1.1.1.0/24&quot;
}
]
}
],

&quot;transport_node_profiles&quot;: [
{
&quot;display_name&quot;: &quot;Compute-Profile-1&quot;,
&quot;description&quot;: &quot;Compute Transport Node Profile&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;:
{
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic2&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
]
}
],

&quot;transport_nodes&quot;: [
{
&quot;display_name&quot;: &quot;EdgeNode-01&quot;,
&quot;description&quot;: &quot;NSX Edge Node 01&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-edge-single-nic-uplink-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;fp-eth0&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;:
{
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-edge-single-nic-uplink-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;fp-eth1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
],
# vm_name是在nsxmgr中显示的名字，
# compute_id代于的是vc中cluster的ID，storage_id/host_id/management_network_id都可以通过https://vc-fqdn/mod中获得
# data_network_ids可以通过https://vc-fqdn/mod中获得，第一行的network-20代表要将edge-node管理口连接的VM Network，
# 第二行和第三行的network-20代表将edge-node ovelay和vlan连接的VM Network
&quot;node_deployment_info&quot;: {
&quot;deployment_type&quot;: &quot;VIRTUAL_MACHINE&quot;,
&quot;deployment_config&quot;: {
&quot;vm_deployment_config&quot;: {
&quot;vc_name&quot;: &quot;vcsa-01b&quot;,
&quot;compute_id&quot;: &quot;domain-c7&quot;,
&quot;storage_id&quot;: &quot;datastore-21&quot;,
&quot;host_id&quot;: &quot;host-15&quot;,
&quot;management_network_id&quot;: &quot;network-20&quot;,
&quot;hostname&quot;: &quot;edgenode-01.corp.local&quot;,
&quot;data_network_ids&quot;: [
&quot;network-20&quot;,
&quot;network-20&quot;,
&quot;network-20&quot;
# &quot;dvportgroup-24&quot;
],
&quot;management_port_subnets&quot;: [
{
&quot;ip_addresses&quot;: [ &quot;192.168.110.204&quot; ],
&quot;prefix_length&quot;: 24
}
],
&quot;default_gateway_addresses&quot;: [ &quot;192.168.110.1&quot; ],
&quot;allow_ssh_root_login&quot;: true,
&quot;enable_ssh&quot;: true,
&quot;placement_type&quot;: &quot;VsphereDeploymentConfig&quot;
},
&quot;form_factor&quot;: &quot;MEDIUM&quot;,
&quot;node_user_settings&quot;: {
&quot;cli_username&quot;: &quot;admin&quot; ,
&quot;root_password&quot;: &quot;VMware123456&quot;,
&quot;cli_password&quot;: &quot;VMware123456&quot;,
&quot;audit_username&quot;: &quot;audit&quot;,
&quot;audit_password&quot;: &quot;VMware123456&quot;
}
},
&quot;resource_type&quot;: &quot;EdgeNode&quot;,
&quot;display_name&quot;: &quot;EdgeNode-01&quot;
},
},
{
&quot;display_name&quot;: &quot;EdgeNode-02&quot;,
&quot;description&quot;: &quot;NSX Edge Node 02&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-edge-single-nic-uplink-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;fp-eth0&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;:
{
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-edge-single-nic-uplink-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;fp-eth1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
],
&quot;node_deployment_info&quot;: {
&quot;deployment_type&quot;: &quot;VIRTUAL_MACHINE&quot;,
&quot;deployment_config&quot;: {
&quot;vm_deployment_config&quot;: {
&quot;vc_name&quot;: &quot;vcsa-01b&quot;,
&quot;compute_id&quot;: &quot;domain-c7&quot;,
&quot;storage_id&quot;: &quot;datastore-23&quot;,
&quot;host_id&quot;: &quot;host-18&quot;,
&quot;management_network_id&quot;: &quot;network-20&quot;,
&quot;hostname&quot;: &quot;edgenode-02.corp.local&quot;,
&quot;data_network_ids&quot;: [
&quot;network-20&quot;,
&quot;network-20&quot;,
&quot;network-20&quot;
],
&quot;management_port_subnets&quot;: [
{
&quot;ip_addresses&quot;: [ &quot;192.168.110.205&quot; ],
&quot;prefix_length&quot;: 24
}
],
&quot;default_gateway_addresses&quot;: [ &quot;192.168.110.1&quot; ],
&quot;allow_ssh_root_login&quot;: true,
&quot;enable_ssh&quot;: true,
&quot;placement_type&quot;: &quot;VsphereDeploymentConfig&quot;
},
&quot;form_factor&quot;: &quot;MEDIUM&quot;,
&quot;node_user_settings&quot;: {
&quot;cli_username&quot;: &quot;admin&quot; ,
&quot;root_password&quot;: &quot;VMware123456&quot;,
&quot;cli_password&quot;: &quot;VMware123456&quot;,
&quot;audit_username&quot;: &quot;audit&quot;,
&quot;audit_password&quot;: &quot;VMware123456&quot;
}
},
&quot;resource_type&quot;: &quot;EdgeNode&quot;,
&quot;display_name&quot;: &quot;EdgeNode-02&quot;
},
},
{
&quot;resource_type&quot;: &quot;TransportNode&quot;,
&quot;display_name&quot;: &quot;esx-01b&quot;,
&quot;description&quot;: &quot;Host Transport Node for first ESXi host&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;: {
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic2&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
],
# thumbprint通过ssh登录到每台ESX中获得，openssl x509 -in /etc/vmware/ssl/rui.crt -fingerprint -sha256 -noout
&quot;node_deployment_info&quot;: {
&quot;resource_type&quot;: &quot;HostNode&quot;,
&quot;ip_addresses&quot;: [&quot;192.168.110.201&quot;],
&quot;os_type&quot;: &quot;ESXI&quot;,
&quot;host_credential&quot;: {
&quot;username&quot;: &quot;root&quot;,
&quot;password&quot;: &quot;VMware12&quot;,
&quot;thumbprint&quot;: &quot;E1:52:39:84:A9:D1:A1:13:3E:74:12:CD:B2:10:EA:B3:D9:47:5C:3C:F3:AD:45:A4:BB:3F:3F:ED:DB:52:E9:49&quot;
}
}
},
{
&quot;resource_type&quot;: &quot;TransportNode&quot;,
&quot;display_name&quot;: &quot;esx-02b&quot;,
&quot;description&quot;: &quot;Host Transport Node for second ESXi host&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;: {
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic2&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
],
&quot;node_deployment_info&quot;: {
&quot;resource_type&quot;: &quot;HostNode&quot;,
&quot;ip_addresses&quot;: [&quot;192.168.110.202&quot;],
&quot;os_type&quot;: &quot;ESXI&quot;,
&quot;host_credential&quot;: {
&quot;username&quot;: &quot;root&quot;,
&quot;password&quot;: &quot;VMware12&quot;,
&quot;thumbprint&quot;: &quot;B1:97:F3:72:70:59:A9:6E:22:9B:8B:ED:AC:CB:82:F9:30:B3:23:FF:B0:92:1E:49:27:0B:92:ED:09:7C:36:03&quot;
}
}
},
{
&quot;resource_type&quot;: &quot;TransportNode&quot;,
&quot;display_name&quot;: &quot;esx-03b&quot;,
&quot;description&quot;: &quot;Host Transport Node for third ESXi host&quot;,
&quot;host_switches&quot;: [
{
&quot;host_switch_name&quot;: &quot;nvds-overlay&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic1&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;: {
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
},
{
&quot;host_switch_name&quot;: &quot;nvds-vlan&quot;,
&quot;host_switch_profiles&quot;: [
{
&quot;name&quot;: &quot;nsx-default-uplink-hostswitch-profile&quot;,
&quot;type&quot;: &quot;UplinkHostSwitchProfile&quot;
},
{
&quot;name&quot;: &quot;nsx-default-nioc-hostswitch-profile&quot;,
&quot;type&quot;: &quot;NiocProfile&quot;
},
{
&quot;name&quot;: &quot;LLDP [Send Packet Disabled]&quot;,
&quot;type&quot;: &quot;LldpHostSwitchProfile&quot;
}
],
&quot;pnics&quot;: [
{
&quot;device_name&quot;: &quot;vmnic2&quot;,
&quot;uplink_name&quot;: &quot;uplink-1&quot;
}
],
&quot;ip_assignment_spec&quot;: {
&quot;resource_type&quot;: &quot;StaticIpPoolSpec&quot;,
&quot;ip_pool_name&quot;: &quot;TEP-IP-Pool&quot;
}
}
],
&quot;transport_zone_endpoints&quot;: [
{
&quot;transport_zone_name&quot;: &quot;Overlay-TZ&quot;
},
{
&quot;transport_zone_name&quot;: &quot;VLAN-TZ&quot;
}
],
&quot;node_deployment_info&quot;: {
&quot;resource_type&quot;: &quot;HostNode&quot;,
&quot;ip_addresses&quot;: [&quot;192.168.110.203&quot;],
&quot;os_type&quot;: &quot;ESXI&quot;,
&quot;host_credential&quot;: {
&quot;username&quot;: &quot;root&quot;,
&quot;password&quot;: &quot;VMware12&quot;,
&quot;thumbprint&quot;: &quot;A9:D8:90:C6:E8:3C:4C:44:85:42:A4:C9:47:62:D7:8C:04:01:0E:C0:7B:BA:96:F1:90:6A:AF:A7:C1:A5:BC:C5&quot;
}
}
}
],

# cluster_profile_binding_id需要登录到nsxmgr中去查看
&quot;edge_clusters&quot;: [
{
&quot;display_name&quot;: &quot;Edge-Cluster-01&quot;,
&quot;cluster_profile_binding_id&quot;: &quot;91bcaa06-47a1-11e4-8316-17ffc770799b&quot;,
&quot;members&quot;: [
{
&quot;transport_node_name&quot;: &quot;EdgeNode-01&quot;
},
{
&quot;transport_node_name&quot;: &quot;EdgeNode-02&quot;
}
]
}
]
}
```

2. 创建一个名称为create_everything.yml的文件，用于自动执行所有的安装工作

root@AnsibleVM:~/ansible-for-nsxt-master# cat create_everything.yml
```C
---
- import_playbook: 01_deploy_transport_zone.yml
- import_playbook: 02_define_TEP_IP_Pools.yml
- import_playbook: 03_create_transport_node_profiles.yml
- import_playbook: 04_create_transport_nodes.yml
- import_playbook: 05_create_edge_cluster.yml
```
3. 执行ansible脚本，创建所有的资源
```C
root@AnsibleVM:~/ansible-for-nsxt-master# ansible-playbook create_everything.yml
```
4. 登录nsxmgr，验证创建的资源

部署了两个TZ，分别是Overlay-TZ和VLAN-TZ，每个TZ有不同的nvds

部署了两个edge-node虚拟机，并将他们加入到一个edge-cluster中

ESX主机变成了传输节点

# 总结

我们通过ansible自动化安装nsxmgr，只需将相应的参数填入到yml文件中即可。我们可以执行ansible-playbook自动化安装nsxmgr、vc加入到nsxmgr、加esx主机加入到传输节点，edge-node自动化安装，并加入到edge-cluster中。
