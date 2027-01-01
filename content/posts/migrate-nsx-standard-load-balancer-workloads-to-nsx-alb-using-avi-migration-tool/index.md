---
title: "使用 Avi Migration Tool 将 NSX 标准负载均衡器工作负载迁移到 NSX ALB"
date: 2023-09-07T12:51:10Z
lastmod: 2023-09-07T12:51:10Z
categories:
  - "network"
tags: ["VMware", "NSX", "NSX ALB", "Avi", "负载均衡"]
---

## 概述

随着 VMware NSX 4.0 的发布，VMware 宣布废弃 NSX 标准负载均衡器（NSX standard load balancer），并计划由 NSX Advanced Load Balancer（前身为 Avi Networks）取而代之。这算不上什么新消息，因为在全新部署（greenfield deployments）中建议采用 NSX ALB 的指引早已推出并推行了相当一段时间。NSX 标准负载均衡器是可以通过 NSX UI 进行配置的内置负载均衡服务，且需要驻留在 T1 网关上。尽管它提供了多种负载均衡功能，但无法提供 NSX ALB 所具备的高级负载均衡、WAF、Kubernetes Ingress 以及分析等同等级别的功能，因此便有了转向 NSX Advanced Load Balancer 的迁移计划。NSX Advanced Load Balancer（Avi Networks）是一套独立的解决方案，不需要 NSX 即可为您的物理机、虚拟机或容器化工作负载提供负载均衡。不过在本文中，我将重点介绍如何将现有的 NSX 标准负载均衡器迁移至 NSX Advanced Load Balancer。

在探讨本文将要使用的迁移方法/工具之前，我先回顾一下 NSX 标准负载均衡器的基础组件定义：

<strong>负载均衡器（Load Balancer）：</strong> 负载均衡器将传入的服务请求均匀分发到多个服务器之间，且负载分发对用户完全透明。NSX 标准负载均衡器连接到 Tier-1 网关。负载均衡器上托管单个或多个虚拟服务器（Virtual Server）。

<strong>虚拟服务器（Virtual Server）：</strong> 虚拟服务器是应用程序服务的抽象，映射到唯一的 IP、端口和协议。虚拟服务器关联到单个或多个服务器池（Server Pool）。

<strong>服务器池（Server Pool）：</strong> 服务器池由一组服务器（物理机、虚拟机或 Pod）组成。

<strong>应用程序配置文件（Application Profile）：</strong> 如果负载均衡器需要根据第 7 层信息（例如 HTTP URL）在服务器池中的服务器之间平衡流量负载，则用户需要定义一个应用程序负载均衡配置文件。

<strong>健康状况监控器（Health Monitors）：</strong> 主动监控器（包括 HTTP、HTTPS、TCP、UDP 和 ICMP）以及被动监控器。

### NSX ALB (Avi) 迁移工具

Avi 迁移工具是用 Python 编写的开源工具，旨在提供一个简单的两阶段迁移工作流（配置迁移和割接），以将 NSX 标准负载均衡器服务迁移到 NSX Advanced Load Balancer。该工具支持特定的 NSX 标准负载均衡器拓扑，可以从 Linux/Mac 机器上运行，也可以直接从 NSX ALB 控制器运行（从 22.1.2 和 21.1.6 版本开始）。在本博文中，我将把 Avi 迁移工具部署在 Ubuntu Linux 上，以便独立于 NSX ALB 控制器版本运行。

Avi 迁移工具需要在启动该工具的客户端上安装以下软件包：

- Python3
- Pip3
- avimigrationtools <–（你需要将此仓库克隆到本地机器 https://github.com/vmware/alb-sdk.git）
- NSX 和 vSphere SDK

该迁移工具还支持大多数常用的 NSX 标准负载均衡器拓扑，包括单臂（one-arm）和直连（in-line）两种运行模式，并且同时支持基于 VLAN 或 Overlay 的服务器池。以下是受支持的 NSX 负载均衡器拓扑汇总：

- 单臂（One-Arm）拓扑 
  ![图片](img_001.webp)

左侧为 NSX 标准负载均衡器拓扑，右侧为迁移后的 NSX ALB 对应拓扑。

![图片](img_002.webp)

- 直连（In-line）拓扑：

![图片](img_003.webp)

如果 Web 服务器池（Pool）连接到基于 VLAN 的网段（VLAN backed segments），上述方案同样支持。请注意，在我的实验环境中，我在 NSX 标准负载均衡器配置上启用了 SNAT，这意味着负载均衡器在将请求发送到服务器池中的后端服务器之前，会重写客户端的源地址。如果您的拓扑禁用了 SNAT，则需要确保在 NSX ALB (Avi) 中启用了“保留客户端 IP”（preserve client IP）选项，并且在该场景下需要特别注意路由和数据包流向。

## 参考架构

以下是我在环境中使用的架构：右侧是 Avi 组件域，虽然为 Avi Service Engine 配置专用 T1 并不是强制先决条件，但强烈建议这样做。这是必须的，因为在迁移过程中，您需要在 Avi 中将 NSX 实例作为云提供程序（Cloud Provider）添加为 NSX-T Cloud，并指定哪些逻辑网段将用于连接 Service Engine 的管理和数据接口。

左侧是我的 NSX 标准负载均衡器设置，这是一种直连（In-line）部署，在 T1（名为 Prod）上具有服务接口（Service Interface），为连接到 Overlay 网段（172.160.110.0/24）的后端 Web 服务器提供标准 L4 负载均衡。

![图片](img_004.webp)

每个网段的详细拆解如下：

- <strong>172.160.110.0/24</strong>：这是一个 Overlay 网段，2 台 Web 服务器虚拟机连接至该网段（172.160.110.10 和 172.160.110.20），Avi Service Engine 的数据接口也将连接至此。
- <strong>172.160.140.0/24</strong>：这是一个启用了 DHCP 的 Overlay 网段，将用于连接 Avi Service Engine 的管理接口。该子网必须被通告，或者必须在名为 Avi_SE_mgmt 的 T1 上配置源 NAT（SNAT），以允许 Service Engine 访问位于外部管理/基础设施网络上的 Avi Controller。
- <strong>172.160.130.10/32</strong>：这是 NSX 标准负载均衡器使用的浮动 VIP IP，客户端将连接到该 IP 地址以访问托管在后端 Web 服务器上的网页。该 IP 地址也需要通告到外部网络。

## 实验清单

软件版本方面，我使用了以下配置：

-
  - VMware ESXi 8.0U1
  - vCenter Server 版本 8.0U1
  - VMware NSX 4.1.0.2
  - NSX Advanced Load Balancer 22.1.3
  - TrueNAS 12.0-U7，用于向 ESXi 主机置备 NFS 数据存储。
  - VyOS 1.3，用作实验骨干路由器和 DHCP 服务器。
  - Windows Server 2019 作为 DNS 服务器。
  - Windows 10 Pro 作为用于访问 UI 的管理主机。
  - Ubuntu Linux 18.04 LTS 作为 Linux 客户端。

虚拟主机和设备规格方面，我使用了以下配置：

-
  - 2 台 ESXi 主机，每台配备 12 个 vCPU、2 块网卡和 128 GB 内存。
  - vCenter Server Appliance 配备 2 个 vCPU 和 24 GB 内存。

## 部署工作流

- 准备 Linux 客户端并安装 Avi Migration Tools。
- 检查 NSX 标准负载均衡器拓扑。
- 准备 NSX ALB (Avi)。
- 运行并验证迁移工作流。
- 执行割接并验证对 Web 服务器的访问。

## 准备 Linux 客户端并安装 Avi Migration Tools

### 步骤 1：安装 Python3 和 Pip

Avi 迁移工具采用 Python 编写，需要 Python3 才能运行。我使用的是 Ubuntu Linux，因此按照以下步骤安装 Python3 和 Pip：

```
sudo apt update
sudo apt install python3-pip
pip3 install --upgrade pip
```

### 步骤 2：下载 NSX 和 vSphere SDK

在 VMware Customer Connect 中，导航至 <strong>Products and Accounts</strong> > <strong>All Products</strong> > <strong>Networking & Security > VMware NSX</strong>，选择您拥有的 NSX 版本（我运行的是 4.1.0.2），点击 <strong>Drivers & Tools</strong>，然后展开 <strong>Automation Tools and SDK(s)</strong>，最后针对 Python 工具点击 <strong>GO TO DOWNLOADS</strong>：

![图片](img_005.webp)

然后您需要下载下方突出显示的两个 whl 文件：

![图片](img_006.webp)

### 步骤 3：安装 Avi Migration Tools

```
mkdir avi_migration_tool
cd avi_migration_tool/
git clone https://github.com/vmware/alb-sdk.git
```

git clone 命令会将上述 GitHub 仓库克隆到本地机器，进入克隆仓库保存的目录，并运行以下命令以开始安装迁移工具：

```
pip3 install avimigrationtools
```

如果该工具安装成功，你可以进入路径 <strong><em><installation directory>/alb-sdk/python/avi/migrationtools/nsxt_converter</em></strong> 并运行以下命令：

```
python3 nsxt_converter.py -h
```

![图片](img_007.webp)

上述输出表明 Avi 迁移工具已成功安装。

## 检查 NSX 标准负载均衡器拓扑

在此步骤中，我们将验证我们的 NSX 标准负载均衡拓扑是否受迁移工具支持。如下所示，我使用的是服务接口 VIP 类型的直路（in-line）负载均衡器模式，这是一种非常常见的部署模式，且如前所述受到迁移工具的支持。

![图片](img_008.webp)

导航至 <strong>Networking > Load Balancing</strong>，可以看到我配置了一个小型规格（Small）的 LB，其中定义了一个虚拟服务器。

![图片](img_009.webp)

Virtual Servers 选项卡显示已配置一个名为 HTTP_VS（VIP 为 172.160.130.10）的虚拟服务器，该服务器基于标准 L4 负载均衡算法，负责处理发往名为 WebServerPool 的后端服务器池的流量。

![图片](img_010.webp)

该服务器池由 2 台名为 WebServer1 和 WebServer2 的 Web 服务器组成，IP 地址分别为 172.160.110.10 和 .20。

![图片](img_011.webp)

至此，我们已确认了 NSX 标准负载均衡器拓扑以及 Avi 迁移工具对其的支持情况，下一步是准备用于迁移的 NSX ALB (Avi)。

## 准备 NSX ALB (Avi)

在运行 Avi 迁移工具迁移 NSX 标准负载均衡器工作负载之前，需要满足以下先决条件：

- 需要在 NSX ALB (Avi) 中将 NSX 添加为云提供程序（Cloud Provider）。
- 如果在 NSX 标准负载均衡器配置中禁用了 SNAT（即需要保留客户端 IP），则需要在迁移工作流中将要创建的虚拟服务中启用保留客户端 IP 功能。在这种情况下，必须为 Service Engine 配置一个浮动 IP，该 IP 将被配置为后端服务器的默认网关。
- 运行迁移工具的机器必须能够同时访问 NSX Manager 和 NSX ALB (Avi) Controller。

### 步骤 1：将 vCenter 和 NSX 凭据添加到 NSX ALB

登录 NSX ALB UI，导航至 Administration > User Credentials，然后单击 CREATE，分别为 vCenter 和 NSX 创建凭据。需要 vCenter 凭据是因为 NSX ALB 需要在 vCenter 实例下启动 Service Engine 虚拟机。我的 vCenter 和 NSX 凭据如下所示。

![图片](img_012.webp)

![图片](img_013.webp)

配置完成后，你应该会看到如下列出的凭据

![图片](img_014.webp)

### 步骤 2：添加 NSX 作为云提供程序

下一步是在 NSX ALB 基础架构云中将我们的 NSX 实例添加为云提供程序。在 NSX ALB UI 中导航至 <strong>Infrastructure > Clouds</strong>，并从 <strong>CREATE</strong> 下拉菜单中选择 <strong>NSX-T Cloud</strong>

![图片](img_015.webp)

指定一个云实例名称；如果该云允许 DHCP IP 地址管理，请选择 DHCP，这用于为 Service Engine 管理接口分配 IP 地址。然后，你需要添加 NSX Manager IP 地址以及 NSX ALB 连接到该实例所使用的凭据。

![图片](img_016.webp)

此外，你还需要指定我们为 Avi Service Engine 管理接口创建的逻辑分段，以及用于 Service Engine 数据接口的逻辑分段。后者与我的 Web 服务器连接的逻辑分段相同（参见参考架构）。在底部，你需要添加一个 vCenter 及其凭据（我们在前面创建的）。

![图片](img_017.webp)

点击 <strong>SAVE</strong> 并等待 NSX 云成功添加，然后导航至 <strong>Cloud Resources</strong>，选择您的 NSX 云，并在 Cloud Resources 下展开 Networks，添加子网 <strong>172.160.110.0/24</strong> 以及相应的地址池。该子网将用于分配 Service Engine 的数据网卡地址。从 NSX 标准负载均衡器迁移过来的 VS 的 VIP 将使用在 NSX 中配置的相同 IP 地址，在我的环境中是 <strong>172.160.130.10</strong>，它将被 Service Engine 视为浮动 IP。Service Engine 还会在我们的 T1 网关（名为 Prod）上插入一条静态路由，以便 T1 将发往 172.160.130.10 的所有流量路由到 Service Engine。

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

定义上述子网后，我们需要创建一个将上述网络作为可用网络的 IPAM，并将其添加到我们在 Avi 中的 NSX 云实例中。在 Avi UI 中导航至 <strong>Templates>IPAM/DNS Profiles</strong>，并按如下所示创建 IPAM 配置文件。

![图片](img_021.webp)

此时，我们需要导航回 Infrastructure 并编辑我们的 NSX 云，以包含上述创建的 IPAM 配置文件。

![图片](img_022.webp)

在此阶段，我们的 NSX ALB (Avi) 已准备好接收通过 Avi 迁移工具（将在下一节运行）迁移过来的 NSX 负载均衡器配置。

## 运行并验证迁移工作流

在安装了 Avi 迁移工具的计算机上，定义以下两个环境变量

```
export alb_controller_password=<STRONG_AVI_PSSWD>
export nsxt_password=<STRONG_NSX_PSSWD>
```

上述环境变量是 NSX ALB 和 NSX 的登录密码，该工具将使用它们访问 NSX 和 NSX ALB 以拉取并应用负载均衡器配置。

切换到 Avi 迁移工具脚本所在的目录（对于 NSX，默认路径为 <strong>alb-sdk/python/avi/migrationtools/nsxt_converter</strong>），并运行以下命令以启动迁移工作流

```
python3 nsxt_converter.py --nsxt_ip 192.168.11.50 --nsxt_user admin --alb_controller_ip 192.168.11.2 --alb_controller_user admin --option auto-upload
```

![图片](img_023.webp)

从上面的输出中可以看到，迁移过程已成功完成，并且迁移工具已将使用的 Avi 配置上传到了一个名为 avi_config.json 的 json 文件中。查看该文件的内容，您将看到迁移工具为迁移 NSX 标准负载均衡器配置而应用到我们 NSX ALB 上的配置。

```json
nsxbaas@services-linux:~/avi_migration_tool/alb-sdk/python/avi/migrationtools/nsxt_converter/output/192.168.11.50/output$ cat avi_config.json |jq
{
  "ApplicationProfile": [],
  "NetworkProfile": [
    {
      "name": "default-tcp-lb-app-profile",
      "tenant_ref": "/api/tenant/?name=admin",
      "profile": {
        "type": "PROTOCOL_TYPE_TCP_FAST_PATH",
        "tcp_fast_path_profile": {
          "session_idle_timeout": 1800
        }
      },
      "connection_mirror": false
    }
  ],
  "SSLProfile": [],
  "PKIProfile": [],
  "SSLKeyAndCertificate": [],
  "ApplicationPersistenceProfile": [],
  "HealthMonitor": [
    {
      "name": "default-icmp-lb-monitor",
      "failed_checks": 3,
      "receive_timeout": 5,
      "send_interval": 5,
      "successful_checks": 3,
      "tenant_ref": "/api/tenant/?name=admin",
      "type": "HEALTH_MONITOR_PING"
    }
  ],
  "IpAddrGroup": [],
  "VSDataScriptSet": [],
  "Pool": [
    {
      "lb_algorithm": "LB_ALGORITHM_ROUND_ROBIN",
      "name": "WebServerPool",
      "servers": [
        {
          "ip": {
            "addr": "172.160.110.20",
            "type": "V4"
          },
          "description": "member-1",
          "port": 80,
          "enabled": true
        },
        {
          "ip": {
            "addr": "172.160.110.10",
            "type": "V4"
          },
          "description": "member-1",
          "port": 80,
          "enabled": true
        }
      ],
      "tenant_ref": "/api/tenant/?name=admin",
      "conn_pool_properties": {
        "upstream_connpool_server_max_cache": 6
      },
      "min_servers_up": 1,
      "health_monitor_refs": [
        "/api/healthmonitor/?tenant=admin&name=default-icmp-lb-monitor"
      ],
      "tier1_lr": "/infra/tier-1s/Prod",
      "cloud_ref": "/api/cloud/?tenant=admin&name=nsx-l-04a"
    }
  ],
  "PoolGroup": [],
  "VirtualService": [
    {
      "name": "HTTP_VS",
      "traffic_enabled": false,
      "enabled": true,
      "cloud_ref": "/api/cloud/?tenant=admin&name=nsx-l-04a",
      "tenant_ref": "/api/tenant/?name=admin",
      "vsvip_ref": "/api/vsvip/?tenant=admin&name=HTTP_VS-vsvip&cloud=nsx-l-04a",
      "services": [
        {
          "port": 80,
          "enable_ssl": false
        }
      ],
      "network_profile_ref": "/api/networkprofile/?tenant=admin&name=default-tcp-lb-app-profile",
      "application_profile_ref": "/api/applicationprofile/?tenant=admin&name=System-L4-Application",
      "se_group_ref": "/api/serviceenginegroup/?tenant=admin&name=Default-Group&cloud=nsx-l-04a",
      "pool_ref": "/api/pool/?tenant=admin&name=WebServerPool&cloud=nsx-l-04a"
    }
  ],
  "VsVip": [
    {
      "name": "HTTP_VS-vsvip",
      "tier1_lr": "/infra/tier-1s/Prod",
      "cloud_ref": "/api/cloud/?tenant=admin&name=nsx-l-04a",
      "tenant_ref": "/api/tenant/?name=admin",
      "vip": [
        {
          "vip_id": "1",
          "ip_address": {
            "addr": "172.160.130.10",
            "type": "V4"
          }
        }
      ]
    }
  ],
  "HTTPPolicySet": [],
  "ServiceEngineGroup": [],
  "NetworkService": [],
  "NetworkSecurityPolicy": []
}
nsxbaas@services-linux:~/avi_migration_tool/alb-sdk/python/avi/migrationtools/nsxt_converter/output/192.168.11.50/output$
```

一旦执行迁移工作流，NSX ALB (Avi) 将开始在 NSX 云下的默认 Service Engine 组（即我们之前定义的组）中部署 Service Engine

![图片](img_024.webp)

等待部署完成，然后进入下一步。

## 运行割接工作流并验证 Web 服务器访问

在迁移工具中启动割接阶段之前，请确保您的 NSX 标准负载均衡器配置已正确迁移到您的 NSX ALB (Avi)。导航至 NSX ALB UI，在 <strong>Applications>Dashboards</strong> 下确保对应于从 NSX 迁移的虚拟服务器对象的 Virtual Service 显示为绿色，这表示 Avi 中的 Virtual Service 已成功配置并且可以访问后端服务器池（172.160.110.10 和 172.160.110.20）

![图片](img_025.webp)

您还应该能够在 NSX ALB Pools 下看到迁移过来的 WebServerPool

![图片](img_026.webp)

此时，切换到运行 Avi 迁移工具的计算机并启动割接阶段，此时迁移工具将禁用 NSX 标准负载均衡器中的虚拟服务器实例，并将流量切换到 NSX ALB 中的 Virtual Service。

![图片](img_027.webp)

此时，NSX 中的虚拟服务器应被标记为已禁用 (disabled)

![图片](img_028.webp)

![图片](img_029.webp)

现在为了验证对后端 Web 服务器的访问，打开两个 Web 浏览器并建立到 VIP 地址 172.160.130.10 的 HTTP 会话，您应该会看到类似于下面的响应。

![图片](img_030.webp)

希望您觉得这篇文章对您有所帮助。
