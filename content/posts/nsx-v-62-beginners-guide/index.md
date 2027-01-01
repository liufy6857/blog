---
title: "VMware NSX-V 6.2 入门指南：从零到完整部署"
date: 2016-04-29T22:06:47+02:00
lastmod: 2020-02-26T20:05:14+01:00
categories:
  - "network"
tags: ["NSX", "NSX-V", "VXLAN", "VMware", "网络", "实验环境"]
aliases:
---
![NSX](img_001.webp)

VMware NSX-V 是面向 SDDC 的网络技术。如果说 ESX 曾经改变了服务器，那么 NSX 现在正在改变网络。我强烈建议大家尽早熟悉这项技术。NSX 的全部功能相当复杂，但入门其实很简单，只需要基础的 vSphere 和网络知识。这份新手指南将介绍如何在家庭实验室中部署 NSX，即使物理资源有限，也可以通过缩减 NSX Manager 和 NSX Controller 虚拟机的规格来完成部署。指南从零开始，快速讲解如何部署 NSX，并把第一台虚拟机连接到基于 VXLAN 的逻辑交换机，再通过 NSX Edge 网关与物理网络通信。

**搭建实验环境需要什么？**

- vCenter 6 及若干物理 ESXi 主机
- vSphere Distributed Switch（dvSwitch）
- NSX Manager 虚拟设备（下载：[NSX 6.2.2](https://my.vmware.com/web/vmware/details?productId=417&downloadGroup=NSXV_622)）
- 对物理交换机没有特殊要求

本指南并非全面讲解 NSX 所有功能的完整教程，而是一份面向低资源家庭实验室、带有一些优化调整的快速部署指南。

1. 准备 vSphere 平台（vCenter Server Appliance、ESXi 主机、集群和 dvSwitch）。建议把所有组件更新到当时的最新版本，即 vSphere 6.0 Update 2 和 NSX 6.2.2。
2. 为 ESXi 主机和 vCenter Server 配置 NTP 服务器，确保时间一致。
3. 部署以 OVA 形式提供的 NSX Manager 虚拟设备（下载：[NSX 6.2.2](https://my.vmware.com/web/vmware/details?productId=417&downloadGroup=NSXV_622)）。部署向导很直观，如果你部署过模板就没有什么特别之处。记得配置 NTP 服务器并启用 SSH。
4. NSX Manager 默认配置为 4 vCPU 和 16GB 内存，对于小型家庭实验室来说可能偏大。如果硬件资源有限，可以关闭 NSX Manager 并降低配置。2 vCPU 和 8GB 内存通常可以在没有明显影响的情况下运行（当然，这不受 VMware 支持）。还可以进一步降低配置，但要留意内存使用情况。可以通过 SSH 登录 NSX Manager（密码在 OVA 部署时设置），运行命令 **`show system memory`** 查看：
    ![nsx-manager-show-system-memory](img_002.webp)
5. NSX Manager 需要注册到 vCenter Server。用浏览器打开 NSX Manager，使用 **admin** 登录，密码为部署时配置的密码。
    ![nsx-manager-webinterface-login](img_003.webp)
6. 进入“Manage vCenter Registration”页面。
    ![nsx-manager-webinterface-homescreen](img_004.webp)
7. 配置 Lookup Service，填写 Platform Services Controller 的 IP 地址，并配置与 vCenter Server 的连接。对于内嵌 PSC 的 vCenter，Lookup Service 就运行在 vCenter Server 本身。需要填写以下信息：
    - Lookup Service IP
    - Lookup Service 端口（默认：7444）
    - SSO 管理员凭据
    - vCenter Server 地址（IP 或 DNS 名称）
    - vCenter Server 管理员凭据

    确认两个服务都已连接：
    ![nsx-manager-webinterface-configure-vcenter-connection](img_005.webp)
8. 登录 vCenter Server Web Client。此时应该能看到用于配置 NSX 的“网络与安全（Network & Security）”图标，打开它：
    ![nsx-webclient-network-and-security-icon](img_006.webp)
9. 配置的第一部分是部署 NSX Controller 节点，它们组成 NSX 的控制平面。NSX Controller 是虚拟机，为了保证冗余至少需要部署 3 个。点击加号部署第一个 Controller：
    ![nsx-installation-add-nsx-controller](img_007.webp)
10. 按向导配置 NSX Controller，直到 IP Pool 配置界面，点击 **Select** 选择或创建 IP Pool：
    ![nsx-installation-first-controller-configuration](img_008.webp)
11. 点击 **New IP Pool...**：
    ![nsx-installation-add-ip-pool](img_009.webp)
12. 填写网络信息。该网络应与 vCenter Server、ESXi 主机和 NSX Manager 位于同一个二层网络。NSX Controller 会自动使用 **Static IP Pool** 中定义的 IP 地址。根据要为 NSX Controller 预留的 IP 数量配置地址范围：
    ![nsx-installation-add-static-ip-pool](img_010.webp)
13. 完成 IP Pool 配置，选中它，然后完成 Controller 配置：
    ![nsx-install-finish-controller-configuration](img_011.webp)
14. 等待部署完成：
    ![nsx-installation-deploying-nsx-controller](img_012.webp)
15. 使用同一个 IP Pool 再部署两个 Controller，等待所有 Controller 节点部署完成并连接：
    ![nsx-installation-3-controllers-deployed](img_013.webp)
16. NSX Controller 默认配置为 2 vCPU 和 4GB 内存。对于小型（不受支持的）家庭实验室，也可以缩减 Controller 的资源，但这会稍微麻烦一些，因为 vCenter 会阻止“编辑设置”功能。要绕过 vCenter 的保护，需要从 `VPX_DISABLED_METHODS` 表中删除相应条目。具体方法也可以参考 [Tom Fojta 的文章](https://fojta.wordpress.com/2014/12/05/downsizing-nsx-controller/)。
    - SSH 登录 vCenter Server
    - 启用 Bash
    - 连接 vCenter 的 Postgres 数据库
    - 确认相关对象的 ID
    - 删除对应条目
    - 重启 vCenter Server 服务

    ```
    Command> shell.set --enabled True
    Command> shell
    vcsa:~ # /opt/vmware/vpostgres/current/bin/psql -U postgres
    psql.bin (9.3.9 (VMware Postgres 9.3.9.0-2921310 release))
    Type "help" for help.

    postgres=# \connect VCDB
    You are now connected to database "VCDB" as user "postgres".
    VCDB=# select * from VPX_DISABLED_METHODS;
     entity_mo_id_val |          method_name           | source_id_val | reason_id_val
    ------------------+--------------------------------+---------------+---------------
     vm-68            | vim.VirtualMachine.reconfigure | vShield_SVM   | vShield_SVM
     vm-81            | vim.VirtualMachine.reconfigure | vShield_SVM   | vShield_SVM
     vm-82            | vim.VirtualMachine.reconfigure | vShield_SVM   | vShield_SVM
    (3 rows)

    VCDB=# delete from VPX_DISABLED_METHODS where entity_mo_id_val = 'vm-68';
    DELETE 1
    VCDB=# delete from VPX_DISABLED_METHODS where entity_mo_id_val = 'vm-81';
    DELETE 1
    VCDB=# delete from VPX_DISABLED_METHODS where entity_mo_id_val = 'vm-82';
    DELETE 1
    VCDB=# select * from VPX_DISABLED_METHODS;
     entity_mo_id_val | method_name | source_id_val | reason_id_val
    ------------------+-------------+---------------+---------------
    (0 rows)
    postgres=# \q
    vcsa:~ # service-control --stop vmware-vpxd
    vcsa:~ # service-control --start vmware-vpxd
    ```
    ![nsx-install-unlock-VPX_DISABLED_METHODS-vcsa](img_014.webp)
17. vCenter Server 服务重启后，就可以编辑 NSX Controller 的资源了。通常可以把 NSX Controller 调整为 2GB 内存而不会出现明显问题。如果希望进一步降低，可以先 SSH 登录 NSX Controller，运行命令 **`show system statistics graph memory/memory-used:value`** 查看内存消耗。下图中的内存使用量约为 800MB：
    ![nsx-controller-memory-consumption](img_015.webp)
18. 接下来需要准备 ESXi 主机，使其与 NSX 兼容。进入 **Network and Security > Installation > Host Preparation**，选择集群并点击 **Install**。这会在集群中的所有 ESXi 主机上安装 2 个 VIB。安装过程对虚拟机完全透明，不需要进入维护模式。
    ![nsx-host-preparation](img_016.webp)
19. 刷新 vSphere Client 查看状态，等待安装完成：
    ![nsx-host-preparation-finished](img_017.webp)
20. 为了让 ESXi 主机之间以及主机与物理网络通信，需要配置隧道端点（VTEP 接口）。在 VXLAN 选项卡中点击 **Not Configured**，配置 VXLAN 设置并为 VTEP 接口添加 IP Pool。IP Pool 的大小应与 ESXi 主机数量匹配：
    ![nsx-configure-vxlan](img_018.webp)
    ![nsx-add-static-pool-for-vtep-interfaces](img_019.webp)
21. 进入 **Network and Security > Installation > Logical Network Preparation > Segment ID**，根据计划使用的 VXLAN 数量配置 Segment ID 池：
    ![nsx-installation-logical-network-preparation](img_020.webp)
    ![nsx-edit-segment-ids](img_021.webp)
22. 为了确定 VXLAN 网络的复制边界，需要一个全局传输区域（Global Transport Zone）。进入 **Network and Security > Installation > Logical Network Preparation > Transport Zones**，点击加号：
    ![nsx-installation-add-transport-zone](img_022.webp)
23. 添加 Global Transport Zone，并将复制模式设置为 Unicast。这样 NSX Controller 之间可以直接通信，物理交换机无需支持组播。选择需要加入该传输区域的所有集群：
    ![nsx-installation-transport-zone-configuration](img_023.webp)
24. 现在 NSX 的初始配置已经完成，可以创建第一个逻辑交换机（Logical Switch）了。逻辑交换机本质上是一个 VXLAN 网络或端口组，虚拟机连接到其中。进入 **Network and Security > Logical Switches**，点击加号：
    ![nsx-add-logical-switch](img_024.webp)
25. 为逻辑交换机命名，并将复制模式设置为 Unicast：
    ![nsx-add-logical-switch-configuration](img_025.webp)
26. 要让“虚拟”逻辑交换机连接到 VXLAN 之外的网络，需要 **NSX Edge**。Edge 网关是一台具有两个网络接口的虚拟机，一个接口连接 VXLAN，另一个接口连接外部网络。Edge 网关在此充当路由器。进入 **Network and Security > NSX Edge**，点击加号：
    ![nsx-add-edge-gateway](img_026.webp)
27. 将安装类型设置为 **Edge Services Gateway**，并输入名称：
    ![nsx-edge-configuration-name](img_027.webp)
28. 设置管理员凭据并启用 SSH：
    ![nsx-edge-configuration-settings](img_028.webp)
29. 设置设备规格，并配置 NSX Edge 的部署位置：
    ![nsx-edge-configuration-deployment](img_029.webp)
    ![nsx-edge-configuration-placement](img_030.webp)
    ![nsx-edge-configuration-deployment-finished](img_031.webp)
30. 配置 Edge 接口：将一个接口连接到物理网络端口组，另一个接口连接到内部逻辑交换机：
    ![nsx-edge-interfaces](img_032.webp)
    ![nsx-edge-outside-interface](img_033.webp)
    ![nsx-edge-outside-portgroup](img_034.webp)
    ![nsx-edge-internal-interface](img_035.webp)
    ![nsx-edge-internal-logical-switch](img_036.webp)
31. 完成部署向导，等待部署结束。
32. 此时 VXLAN 已经连接到物理网络。为了使用方便，接下来在逻辑交换机上启用 DHCP。双击新建的 Edge 网关，打开 DHCP 选项卡：
    ![nsx-edge-dhcp-service](img_037.webp)
33. 添加 DHCP 地址池配置：
    ![nsx-edge-add-dhcp-pool](img_038.webp)
34. 启用 DHCP 并发布更改：
    ![nsx-edge-enable-dhcp](img_039.webp)
35. 进入 **Network and Security > Logical Switches**，把一台虚拟机连接到逻辑交换机：
    ![nsx-add-vm-to-logical-switch](img_040.webp)

**恭喜！你已经成功在家庭实验室中部署了 NSX。**虚拟机现在可以通过 Edge 网关与物理网络通信：

![nsx-communication](img_041.webp)
