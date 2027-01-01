---
title: "OpenStack 这一篇就够了！"
date: 2022-08-08T11:10:00+08:00
lastmod: 2022-08-08T11:11:00+08:00
categories:
  - "virtualization"
tags: ["OpenStack", "云计算", "Keystone", "Glance", "Nova", "Neutron", "Cinder", "Swift"]
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/16561169.html"
---
## OpenStack 简介

### OpenStack 背景介绍

![img](img_001.svg)

OpenStack 是一个自由、开源的云计算平台。它主要作为基础设施即服务（IaaS）部署在公用云和私有云中，提供虚拟服务器和其他资源给用户使用。该软件平台由相互关联的组件组成，控制着整个数据中心内不同的厂商的计算、存储和网络资源的硬件池。用户可以通过基于网络的仪表盘、命令行工具或 RESTful 网络服务来管理。

OpenStack 始于 2010 年，是 Rackspace 和美国国家航空航天局 NASA 的合作项目。截至 2012 年，它由 2012 年 9 月成立的非营利组织 OpenStack 基金会管理，旨在促进 OpenStack 软件及其社区。到 2018 年，已经有 500 多家公司加入了该项目。在 2020 年，该基金会宣布它将在 2021 年更名为 Open Infrastructure Foundation（开放基础设施基金会）。

### OpenStack 应用场景

![OpenStack Cloud Software](img_002.svg)

OpenStack 是基础设施即服务（IaaS）软件，让任何人都可以自行创建和提供云计算服务。

此外，OpenStack 也用作创建防火墙内的"私有云"（Private Cloud），提供机构或企业内各部门共享资源。

### OpenStack 发展历程

![图片](img_003.webp)

OpenStack 每半年会发布一个版本，版本从字母 A 开始向后按顺序的命名；OpenStack 社区为了方便描述，因此他们为每一个字母来进行投票，来选出一个单词。

| 版本 | 状态 | 发布时间 | 下一阶段 | 停止时间 |
| --- | --- | --- | --- | --- |
| [Zed](https://releases.openstack.org/zed/index.html) | 开发中 | 2022-10-05 （预估） | 保持维护 |  |
| [Yoga](https://releases.openstack.org/yoga/index.html) | 保持维护 | 2022-03-30 | 保持维护 |  |
| [Xena](https://releases.openstack.org/xena/index.html) | 保持维护 | 2021-10-06 | 保持维护 |  |
| [Wallaby](https://releases.openstack.org/wallaby/index.html) | 保持维护 | 2021-04-14 | 保持维护 |  |
| [Victoria](https://releases.openstack.org/victoria/index.html) | 延长维护 | 2020-10-14 | 不再维护 |  |
| [Ussuri](https://releases.openstack.org/ussuri/index.html) | 延长维护 | 2020-05-13 | 不再维护 |  |
| [Train](https://releases.openstack.org/train/index.html) | 延长维护 | 2019-10-16 | 不再维护 |  |
| [Stein](https://releases.openstack.org/stein/index.html) | 延长维护 | 2019-04-10 | 不再维护 |  |
| [Rocky](https://releases.openstack.org/rocky/index.html) | 延长维护 | 2018-08-30 | 不再维护 |  |
| [Queens](https://releases.openstack.org/queens/index.html) | 延长维护 | 2018-02-28 | 不再维护 |  |
| [Pike](https://releases.openstack.org/pike/index.html) | 延长维护 | 2017-08-30 | 不再维护 |  |
| [Ocata](https://releases.openstack.org/ocata/index.html) | 已终止 | 2017-02-22 |  | 2021-06-15 |
| [Newton](https://releases.openstack.org/newton/index.html) | 已终止 | 2016-10-06 |  | 2017-10-25 |
| [Mitaka](https://releases.openstack.org/mitaka/index.html) | 已终止 | 2016-04-07 |  | 2017-04-10 |
| [Liberty](https://releases.openstack.org/liberty/index.html) | 已终止 | 2015-10-15 |  | 2016-11-17 |
| [Kilo](https://releases.openstack.org/kilo/index.html) | 已终止 | 2015-04-30 |  | 2016-05-02 |
| [Juno](https://releases.openstack.org/juno/index.html) | 已终止 | 2014-10-16 |  | 2015-12-07 |
| [Icehouse](https://releases.openstack.org/icehouse/index.html) | 已终止 | 2014-04-17 |  | 2015-07-02 |
| [Havana](https://releases.openstack.org/havana/index.html) | 已终止 | 2013-10-17 |  | 2014-09-30 |
| [Grizzly](https://releases.openstack.org/grizzly/index.html) | 已终止 | 2013-04-04 |  | 2014-03-29 |
| [Folsom](https://releases.openstack.org/folsom/index.html) | 已终止 | 2012-09-27 |  | 2013-11-19 |
| [Essex](https://releases.openstack.org/essex/index.html) | 已终止 | 2012-04-05 |  | 2013-05-06 |
| [Diablo](https://releases.openstack.org/diablo/index.html) | 已终止 | 2011-09-22 |  | 2013-05-06 |
| [Cactus](https://releases.openstack.org/cactus/index.html) | 已终止 | 2011-04-15 |  |  |
| [Bexar](https://releases.openstack.org/bexar/index.html) | 已终止 | 2011-02-03 |  |  |
| [Austin](https://releases.openstack.org/austin/index.html) | 已终止 | 2010-10-21 |  |  |

扩展：Icehouse 版本，当时是在香港召开的，而它的英文名恰好就是 Ice house Street。

## OpenStack 架构

### 架构设计原则

学习 OpenStack 的部署和运维之前，应当熟悉它的系统架构和运行机制，作为一个开源的、可扩展、富有弹性的操作系统，遵从以下的一些设计原则：

1. 按照不同的功能和通用性划分不同项目，拆分子系统

> 按照不同功能，划分不同服务，将一个整体功能拆分成各个子功能，并且服务之间相互隔离，只通过 API 作为统一交互入口相互对接，方便管理，排障。

1. 按照逻辑计划、规范子系统之间的通信

> API 之间进行交互会有特定/通用的格式，各个子功能模块会通过一个公共的 API 进行交互/通讯，比如：nova-api。

1. 通过分层设计整个系统架构

> 当一个请求进入的时候，首先会去找到 keystone 进行认证鉴权，然后发送给对应的 API 入口，接着交由对应的子功能模块执行具体的逻辑。

### 架构全景图

![img](img_004.webp)

### 核心服务组件

![image-20220725152414242](img_005.webp)

<strong>全局组件：</strong>

- `Keystone`：管理全局认证和授权的组件；
- `Ceilometer`：监控集群的状态，监控集群虚拟机的使用量；
- `Horizon`：控制台可以控制 OpenStack 架构内部的所有功能；

<strong>辅助组件：</strong>

- `Ironic`：裸金属管理和控制基础硬件资源；
- `Trove`：管理数据库的服务，管理关系型数据库和非关系型数据库，可以存储虚拟机和各组件调用的数据，以及各种日志；
- `Heat` 和 `Sahara`：做数据的分析，编排和处理，精细化的管理；

<strong>核心组件：</strong>为虚拟机/实例提供服务

- `Nova`：负责虚拟机实例的生命周期管理、网络管理、存储卷管理、用户管理以及其他的相关云平台管理功能，支持虚拟机核心资源的横向扩展，支持虚拟机数量的横向扩展（将资源提供给虚拟机）；
- `Neutron`：实现实例与实例之间以及实例与外部网络之间的通信；
- `Cinder`：提供对 Volume 从创建到删除整个生命周期的管理；
- `Glance`：提供发现、注册和下载的镜像服务，虚拟机镜像的集中式仓库；通过虚拟机镜像创建虚拟机，对镜像进行精细化管理，提供管理镜像的服务（快照），修改镜像的元数据；
- `Swift`：使用普通硬件来构建冗余的、可扩展的分布式对象存储集群，存储容量可达 PB 级。
  Swift 属于对象存储，用于永久类型的静态数据的长期存储(如虚拟机镜像、图片存储、邮件存储和存档备份)。

> <strong>OpenStack 创建实例工作流简述：</strong>
> 云平台用户在经过 Keystone 服务认证授权后，通过 Horizon 或者 Rest API 来创建虚拟机实例，创建过程中包括利用 Nova 服务创建虚拟机实例，虚拟机实例采用 Glance 提供镜像服务，然后使用 Neutron 为新建的虚拟机分配 IP 地址，并将其纳入虚拟网络中，之后再通过 Cinder 创建的卷为虚拟机挂载存储块，整个过程都在 Ceilometer 模块资源的监控下，Cinder 产生的卷（Volume）和 Glance 提供的镜像（Image）可以通过 Swift 的对象存储进行保存。

### 系统通信机制

在 OpenStack 系统中，有许多服务（Nova、Cinder、Neutron 等），每个服务中有非常多的子功能模块（比如：Nova，有 nova-api、nova-scheduler 等），那么这些不同服务以及其中的子功能模块是如何进行通信的呢？

主要分为两类：

- RESTful API
- RPC

#### RESTful API

> REST，表示性状态转移（representation state transfer）。简单来说，就是用 URI 表示资源，用 HTTP 方法(GET, POST, PUT, DELETE)表征对这些资源的操作。

- Resource: 资源，即数据，存在互联网上的可被访问的实体
- Representation： 数据的某种表现形式，如 HTML, JSON。
- State Transfer：状态变化，HTTP 方法实现

> RESTful API 是一套架构约束条件和原则，通过 URL 来定位资源，用 HTTP 动词（GET、POST、PUT、DELETE）描述操作。

![image-20220725173022608](img_006.webp)

REST 定义的原则：

- 所有事务都定义了 ID，OpenStack 中每个资源都有唯一的 UUID
- 所有事务都链接在一起，在 OpenStack 中将资源的 ID 放在 URL 中
- 使用标准的 HTTP 方法，如 GET/POST/PUT/DELETE 来获取/新增/修改/删除资源

使用 RESTful API 有什么好处：

- <strong>客户端与服务端解耦：</strong>在 API 接口不变的情况下，客户端和服务端可以独立进行更新迭代。
- <strong>无状态性：</strong>用户的状态保存在客户端，服务端无需保存用户的状态。客户端向服务端发送请求时，必须发送所有的数据，包括用户状态。
- <strong>统一的接口：</strong>RESTful API 的 URL 格式需要遵从统一的规范

利用 PasteDeploy 定制 WSGI 服务（OpenStack 中所有 Web 服务都是通过 WSGI 部署的）

#### RPC

> RPC，远程过程调用（Remote Procedure Call Protocol）

RPC 采用 AMQP 协议实现进程间的通信，在 OpenStack 中采用的是 RabbitMQ 和 qpid 。

AMQP 协议：高级消息队列，基于消息的中间件提供的开放的应用层标准协议，能够有效地支持各种通信模型或者 报文传送方面的应用。

特点：二进制的应用层通信协议，进程之间对称的异步通信协议，消息格式，一系列标准化的但可拓展的消息能力（订阅者和发布者，两个节点无需知道对方是什么节点，也不用管对方节点怎么去处理发送消息）

组成：生产者（Publisher）、消费者（Comsumer）、中间件（Broker）

流程：生产者将消息发布到中间件中，中间件将消息存储到消息队列中，最后订阅者从消息队列中获取消息。

> Tips：
>
> ​ 生产者无需知道消费者的位置
>
> ​ 客户端与服务端无需同步运行，客户端可以先发 RPC 调用，然后存储在消息队列中
>
> ​ 远程调用的随即均衡性，当客户端发起 RPC 调用时，可以随机选择一个服务器来处理消息

![image-20220726104902727](img_007.webp)

两种交换方式：

- 直接交换方式（direct exchange）：主要用于服务端返回 rpc.call 调用的结果，订阅者直接点名要哪台服务器进行响应
- 主题交换方式（topic exchange）：主要用户客户端发起远程调用 rpc.call 和 rpc.cast，发布者不指定响应的服务器，可实现负载均衡

<strong>区别：</strong>

只需要记住一点：RPC 是以动词为中心的， REST 是以名词为中心的，此处的动词指的是一些方法，名词是指资源。

- RPC 以动词为中心，意味着，当你要需要加入新功能时，你必须要添加更多的动词，这时候服务器端需要实现相应的动词（方法），客户端需要知道这个新的动词并进行调用。
- 而 REST 以名词为中心， 假使我请求的是 hostname/friends/， 无论这个 URI 对应的服务怎么变化，客户端是无需关注和更新的，而这种变化对客户端也是透明的。

## 认证服务【Keystone】

### 作用

1. 用户管理：验证用户身份信息合法性
2. 认证服务：提供了其余所有组件的认证信息/令牌的管理，创建 ，修改等，用专门的数据库来统一存放（以前是 MySQL，后面变成 MariaDB）
3. Keystone 是 OpenStack 用来进行身份验证及高级授权的身份识别服务，目前支持基于口令的 authN 和用户服务授权

### 概念

![img](img_008.webp)

- 租户（Project）：个人或服务所拥有的资源集合。在一个 Project(Tenant)中可以包含多个 User，每一个 User 都会根据权限的划分来使用 Project(Tenant)中的资源。
- 用户（User）：访问 OpenStack 的对象。用户拥有证书（credentials），且可能分配给一个或多个租户。经过验证后，会为每个单独的租户提供一个特定的令牌。
- 证书（Credentials）：确认用户身份的凭证。可以是用户名和密码、用户名和 API Key 和 Token。
- 令牌（Token）：一个字符串表示，作为访问资源的令牌。Token 包含了在指定范围和有效时间内可以被访问的资源，具有时效性。
- 角色（Role）：用于划分权限。可以通过给 User 指定 Role，使 User 获得 Role 对应的操作权限。Keystone 返回给 User 的 Token 包含了 Role 列表，被访问的 Services 会判断访问它的 User 和 User 提供的 Token 中所包含的 Role。
- Policy：用来控制 User 对 Project 中资源(包括 Services)的操作权限。对于 Keystone service 来说，Policy 就是一个 JSON 文件，默认是/etc/keystone/policy.json。
- Authentication：确定用户身份的过程
- 服务（Service）：Openstack 中运行的组件服务
- Endpoint：通过网络来访问和定位某个 Openstack service 的地址，通常是一个 URL，分为三类：
  1. admin url —>管理员用户使用 ，Port：35357
  2. internal url —>openstack 内部组件间互相通信（内部访问）， Port：5000 （组件之间通信基于 Restful api）
  3. public url —> 其他用户访问地址（全局访问），Port：5000

### 工作原理

![img](img_009.webp)

1. 首先 User 向 Keystone 提供自己的 Credentials（凭证：用于确认用户身份的数据，例如：username/password）；
2. Keystone 根据 User 提供的 Credentials 从 SQL Database 中进行身份和权限校验，验证通过返回 User 一个 Token 和 Endpoint；
3. User 得到授权（Token）和 Endpoint 后根据自身权限操作 OpenStack 的资源。

### 在各个组件中的作用

![img](img_010.webp)

1. User 通过命令行或者 API 的方式登录后，提供自己的 Credentials(凭证：用于确认用户身份的数据，例如：username/password)。
2. Keystone 根据 User 提供的 Credentials 从 SQL Database 中进行身份和权限校验，验证通过返回 User 一个 Token 和 Endpoint。
3. 此后 User 所有的 Request 都会使用该 Token 进行身份验证。

> Tips：
> 从以上过程可以看出，用户的角色管理在 Keystone 中是很重要的工作。在 Keystone V3 之前，用户的权限管理以每一个用户为单位，需要对每一个用户进行角色分配，并不存在一种对一组用户进行统一管理的方案，这给系统管理员带来了额外的工作和不便。此外，Keystone V3 之前的版本中，资源分配是以 Tenant 为单位的，这不太符合现实世界中的层级关系。如一个公司在 Openstack 中拥有两个不同的项目，他需要管理两个 Tenant 来分别对应这两个项目，并对这两个 Tenant 中的用户分别分配角色。由于在 Tenant 之上并不存在一个更高层的概念，无法对 Tenant 进行统一的管理，所以这给多 Tenant 的用户带来了不便。为了解决这些问题，Keystone V3 提出了新的概念 Domain 和 Group。

### 访问流程

![img](img_011.webp)

1. User/API 想创建一个实例，首先会将自己的 Credentials 发给 Keystone。认证成功后，keystone 会颁给 User/API 一个临时的令牌(Token)和一个访问服务的 Endpoint；
2. User/API 把临时 Token 提交给 Keystone，Keystone 返回一个 Tenant(Project)；
3. User/API 向 Keystone 发送带有特定租户的凭证（交互权限），告诉 Keystone User/API 在哪个项目中，Keystone 收到请求后，会发送一个项目的 Token 到 User/API （访问权限），User/API 拿着 Token 和 Endpoint 找到可访问服务；
4. 服务向 keystone 进行认证，Token 是否合法，它允许访问使用该服务（判断用户/API 中 role 权限）；
5. Keystone 向服务提供额外的信息。User/API 是允许方法服务，这个 Token 匹配请求，这个 Token 是 User/API 的；
6. 服务执行 User/API 发起的请求，创建实例；
7. 服务会将状态报告给用户/API。最后返回结果，实例已经创建。

### 常用操作

![img](img_012.webp)

![img](img_013.webp)

## 镜像服务 【Glance】

### 作用

1. Glance 是 OpenStack 镜像服务，用来注册、登陆和检索虚拟机镜像；
2. Glance 服务提供了一个 REST API，使你能够查询虚拟机镜像元数据和检索的实际镜像；
3. 通过镜像服务提供的虚拟机镜像可以存储在不同的位置，从简单的文件系统对象存储到类似 OpenStack 对象存储系统；
4. 提供了对虚拟机部署的时候所能提供的镜像的管理，包含镜像的导入，格式，以及制作相应的模板。

### 镜像状态

![img](img_014.webp)

Queued：初始化镜像状态，在镜像文件刚刚被创建，在 glance 数据库中已经保存了镜像标示符，但还没有上传至 glance 中，此时的 glance 对镜像数据没有任何描述，其存储空间为 0；

Saving：镜像的原始数据在上传中的一种过度状态，它产生在镜像数据上传至 glance 的过程中，一般来讲，glance 收到一个 image 请求后，才将镜像上传给 glance；

Active：镜像成功上传完毕以后的一种状态，它表明 glance 中可用的镜像；

Killed：镜像上传失败或者镜像文件不可读的情况下，glance 将镜像状态设置成 Killed；

Deleted：镜像文件马上会被删除，只是当前 glance 这种仍然保留该镜像文件的相关信息和原始镜像数据；

Pending_delete：镜像文件马上会被删除，镜像文件不能恢复。

### 磁盘格式

RAW：RAW 即常说的裸格式，它其实就是没有格式，最大的特点就是简单，数据写入什么就是什么，不做任何修饰，所以再性能方面很不错，甚至不需要启动这个镜像的虚拟机，只需要文件挂载即可直接读写内部数据。并且由于 RAW 格式简单，因此 RAW 和其他格式之间的转换也更容易。在 KVM 的虚拟化环境下，有很多使用 RAW 格式的虚拟机。

QCOW2：它是 QEMU 的 CopyOn Write 特性的磁盘格式，主要特性是磁盘文件大小可以随着数据的增长而增长。譬如创建一个 10GB 的虚拟机，实际虚拟机内部只用了 5GB，那么初始的 qcow2 磁盘文件大小就是 5GB。与 RAW 相比，使用这种格式可以节省一部分空间资源。

VHD：VHD 也是一种通用的磁盘格式。微软公司的 Virtual PC 和 Hyper-V 使用的就是 VHD 格式。VirtualBox 也提供了对 VHD 的支持。如果要在 OpenStack 上使用 Hyper-V 的虚拟化，就应该上传 VHD 格式的镜像文件。

VMDK：VMware 创建的一个虚拟机磁盘格式，目前也是一个开放的通用格式，除了 VMware 自家的产品外，QEMU 和 VirtualBox 也提供了对 VMDK 格式的支持。

VDI：Oracle 公司的 VirtualBox 虚拟软件所使用的格式。

ISO：ISO 是指一种存档数据文件在光盘上的格式。

AKI、ARI、AMI：Amazon 公司的 AWS 所使用的镜像格式。

### 容器格式

BARE：没有容器的一种镜像元数据格式。

OVF：开放虚拟化格式。

OVA：开放虚拟化设备格式。

AKI、ARI：Amazon 公司的 AWS 所使用的镜像格式。

![img](img_015.webp)

### 核心架构

![img](img_016.webp)

<strong>Glance-api：</strong>接收 REST API 的请求，然后通过其他模块（glance-registry 及 image store）来完成诸如镜像的查找、获取、上传、删除等操作，默认监听端口 9292。

<strong>Glance-registry：</strong>用于与 MariaDB 数据库交互，用于存储或获取镜像的元数据（metadata），默认监听端口 9191。

<strong>Store Adapter：</strong>通过提供的存储接口来获取镜像

<strong>Database：</strong>Image 的 metadata 会保持到 database 中，主要使用 MySQL 和 SQLite。

### 配置文件

1. glance-api.conf：Glance api 服务配置文件
  - Glance 服务安装的日志和调试信息，例如：debug、日志文件路径 log_file 等参数。
  - Glance 服务的 API 服务器的相关信息。例如：服务绑定的 IP 地址、端口 bind_port 等参数。
  - Registry 服务的相关信息，例如：Registry 服务的网络地址、监听的端口号、Glance 与 Registry 间通信的协议等。
  - 系统消息相关参数，该部分主要配置 Glance 与系统消息的收发，消息队列 RabbitMQ 的 IP 地址、监听端口等参数。
  - 镜像后端存储的相关配置，一般情况下，glance-api.config 中包含普通文件存储、Swfit、S3、RBD 等较为常见的存储设备的信息配置。
2. glance-registry.conf：glance-registry 服务配置文件，用户存储镜像有关的元数据。
3. glance-scrubber.conf：用于清理已删除的镜像的服务。
4. policy.json：镜像服务的访问控制。在这里，我们可以定义角色和策略，是 OpenStack Glance 中的安全特性。

### 工作流程

![image-20220727105308771](img_017.webp)

### 常用操作

![img](img_018.webp)

## 计算服务【Nova】

### 概念

1. Nova 和 Swift 是 OpenStack 最早的两个组件，nova 分为控制节点和计算节点。
2. 计算节点通过 Nova Compute 进行虚拟机创建，通过 libvirt 调用 kvm 创建虚拟机，nova 之间通信通过 rabbitMQ 队列进行通信。
3. Nova 位于 Openstack 架构的中心，其他服务或者组件（比如 Glance、Cinder、Neutron 等）对它提供支持，另外它本身的架构也比较复杂。

### 作用

1. Nova 是 OpenStack 最核心的服务模块，负责管理和维护云计算环境的计算资源，负责整个云环境虚拟机生命周期的管理。
2. Nova 是 OpenStack 的计算服务，负责维护和管理的网络和存储，提供计算服务。

### 核心架构

![img](img_019.webp)

### 组件

<strong>nova-api：</strong>实现了 RESTful API 功能，是外部访问 Nova 的唯一途径。接收外部的请求并通过 Message Queue 将请求发送给其他的服务组件，同时也兼容 EC2 API，所以也可以用 EC2 的管理工具对 nova 进行日常管理。

<strong>nova-scheduler：</strong>决策虚拟机创建在哪个主机（计算节点）上。决策一个虚拟机应该调度到某物理节点，需要分为两个步骤：

1. 过滤（filter）：过滤出可以创建虚拟机的主机。

![img](img_020.webp)

1. 计算权值（weight）：根据权重大小进行分配，默认根据资源可用空间进行权重排序。

![img](img_021.webp)

<strong>nova-compute：</strong>负责虚拟机的生命周期管理，创建并终止虚拟机实例的工作后台程序 Hypervisor api

![img](img_022.webp)

<strong>nova-conductor：</strong>计算节点访问数据的中间件，nova-compute 服务和数据库之间的中间件。它消除了对云数据库的直接访问。

<strong>nova-api-metadata：</strong>从实例中接收元数据请求。nova-api-metadata 服务通常在 nova-network 安装时使用的是多宿主模式运行。

<strong>nova-placement-api：</strong>跟踪每个计算提供者的仓库和使用情况。

<strong>nova-consoleauth：</strong>用于控制台的授权验证，授权控制台代理提供的用户令牌。此服务必须运行用于控制台代理工作。您可以运行任何类型的代理，而不是集群配置中的单 nova-consoleauth 服务。

<strong>Queue：</strong>在守护进程之间传递消息的中心。通常使用 RabbitMQ 也可以用另一个基于 AMQP 的消息队列，例如 ZeroMQ。

![img](img_023.webp)

### 工作流程

Nova 创建虚拟机的过程中，会与 Keystone、Glance、Cinder、Neutron 等组件联动

![图片](img_024.webp)

<strong>Nova 创建虚拟机的过程：</strong>

1. 通过 Web 界面或命令行通过 RESTful API 向 keystone 获取认证信息。
2. keystone 通过用户请求认证信息，并生成 auth-token 返回给对应的认证请求。
3. 界面或命令行通过 RESTful API 向 nova-api 发送一个 boot instance 的请求（携带 auth-token）。
4. nova-api 接受请求后向 keystone 发送认证请求，查看 token 是否为有效用户和 token。
5. keystone 验证 token 是否有效，如有效则返回有效的认证和对应的角色（注：有些操作需要有角色权限才能操作）。
6. 通过认证后 nova-api 和数据库通讯。
7. 初始化新建虚拟机的数据库记录。
8. nova-api 通过 rpc.call 向 nova-scheduler 请求是否有创建虚拟机的资源(Host ID)。
9. nova-scheduler 进程侦听消息队列，获取 nova-api 的请求。
10. nova-scheduler 通过查询 nova 数据库中计算资源的情况，并通过调度算法计算符合虚拟机创建需要的主机。
11. 对于有符合虚拟机创建的主机，nova-scheduler 更新数据库中虚拟机对应的物理主机信息。
12. nova-scheduler 通过 rpc.cast 向 nova-compute 发送对应的创建虚拟机请求的消息。
13. nova-compute 会从对应的消息队列中获取创建虚拟机请求的消息。
14. nova-compute 通过 rpc.call 向 nova-conductor 请求获取虚拟机消息。（Flavor）
15. nova-conductor 从消息队队列中拿到 nova-compute 请求消息。
16. nova-conductor 根据消息查询虚拟机对应的信息。
17. nova-conductor 从数据库中获得虚拟机对应信息。
18. nova-conductor 把虚拟机信息通过消息的方式发送到消息队列中。
19. nova-compute 从对应的消息队列中获取虚拟机信息消息。
20. nova-compute 通过 keystone 的 RESTfull API 拿到认证的 token，并通过 HTTP 请求 glance-api 获取创建虚拟机所需要镜像。
21. glance-api 向 keystone 认证 token 是否有效，并返回验证结果。
22. token 验证通过，nova-compute 获得虚拟机镜像信息(URL)。
23. nova-compute 通过 keystone 的 RESTfull API 拿到认证 k 的 token，并通过 HTTP 请求 neutron-server 获取创建虚拟机所需要的网络信息。
24. neutron-server 向 keystone 认证 token 是否有效，并返回验证结果。
25. token 验证通过，nova-compute 获得虚拟机网络信息。
26. nova-compute 通过 keystone 的 RESTfull API 拿到认证的 token，并通过 HTTP 请求 cinder-api 获取创建虚拟机所需要的持久化存储信息。
27. cinder-api 向 keystone 认证 token 是否有效，并返回验证结果。
28. token 验证通过，nova-compute 获得虚拟机持久化存储信息。
29. nova-compute 根据 instance 的信息调用配置的虚拟化驱动来创建虚拟机。

### 常用操作

<strong>生命周期和虚拟机管理</strong>

![img](img_025.webp)

<strong>云主机规格和安全组管理</strong>

![img](img_026.webp)

<strong>网络、浮动 IP 密钥和配额管理</strong>

![img](img_026.webp)

## 网络服务【Neutron】

### 概述

1. 传统的网络管理方式很大程度上依赖于管理员手工配置和维护各种网络硬件设备；而云环境下的网络已经变得非常复杂，特别是在多租户的场景里，用户随时都可能需要创建、修改和删除网络，此时网络的连通性和隔离就不能通过手工配置来保证了。
2. 如何快速响应业务的需求，这无疑对网络管理提出了更高的要求。传统的网络管理方式已经很难胜任这项工作，而"软件定义网络（Software-defined networking，SDN）"所具有的灵活性和自动化优势使其成为云时代网络管理的主流。
3. Neutron 的设计目标是实现"网络即服务（Networking as a Service）"。为了达到这一目标，在设计上遵从了基于 SDN 实现网络虚拟化的原则，充分利用了 Linux 系统上的各种网络虚拟化技术。
4. 最开始在 OpenStack 负责网络的组件叫做 Quantum，后面从 nova 体系中分离出来，独立成 Neutron 项目。

### 基本概念

<strong>Network：</strong>是一个隔离的二层广播域。Neutron 支持多种类型的 Network，包括 Local, Flat, VLAN, VxLAN 和 GRE。

- `Local`网络与其他网络和节点隔离。Local 网络中的 instance 只能与位于同一节点上同一网络的 Instance 通信，主要用于单机测试。
  ![图片](img_027.webp)
- `Flat` 网络是无 VLAN Tag 的网络，它要求宿主机的物理网卡直接与 Linux Bridge 连接。Flat 网络中的 instance 能与位于同一网络的 instance 通信，并且可以跨多个节点。
  ![图片](img_028.webp)
  上面图中 eth1 桥接到 brqXXX，为 instance 提供 flat 网络
  如果需要创建多个 flat network，就得准备多个物理网卡，如下图所示：
  ![图片](img_029.webp)
  因为 flat 网络与物理网卡一一对应，一般情况下租户网络不会采用 flat，接着需要指明 flat 网络与物理网卡的对应关系。

  - 在 [ml2_type_flat] 中通过 flat_networks 定义了一个 flat 网络，label 为"default"。
  - 在 [linux_bridge] 中通过 physical_interface_mappings 指明 default 对应的物理网卡为 eth1。
- `VLAN` 网络是具有 802.1q tag 的网络，是一个二层的广播域，同一 VLAN 中的 instance 可以通信，不同 VLAN 只能通过 Router 通信。VLAN 网络可跨节点，是应用最广泛的网络类型。

![图片](img_030.webp)

> 1. 三个 Instance 通过 TAP 设备连接到名为 "brqXXXX" Linux Bridge。
> 2. 在物理网卡 eth1 上创建了 eth1.100 的 VLAN Interface，eth1.100 连接到 brqXXXX。
> 3. Instance 通过 eth1.100 发送到 eth1 的数据包就会打上 VLAN100 的 Tag。

如果再创建一个 VLAN Network 101，eth1 上会相应的创建 VLAN Interface eth1.101，并且连接到新的 Linux Bridge "brqYYYY"。每个 VLAN Network 有自己的 Bridge，从而也就实现了基于 VLAN 的隔离。

![图片](img_031.webp)

因为物理网卡 eth1 上面可以走多个 VLAN 的数据，那么物理交换机上与 eth1 相连的 Port 要设置成 trunk 模式，而不是 access 模式。
那么，不同的 VLAN 设备怎么样才可以通信呢？那就需要 Router 来提供数据转发服务，如下图。

![图片](img_032.webp)

- `VxLAN` 是一种在现有物理网络设施中支持大规模多租户网络环境的解决方案，它的传输协议是 IP + UDP。VXLAN 定义了一个 MAC-in-UDP 的封装格式，在原始的 Layer 2 网络包前加上 VXLAN header，然后放到 UDP 和 IP 包中，通过 MAC-in-UDP 封装，VXLAN 能够在 Layer 3 网络上建立起了一条 Layer 2 的隧道。因为二层的包通过封装在三层传输，能够克服 VLAN 和物理网络基础设施的限制。
  ![img](img_033.webp)
  上图是 VxLAN 的数据包格式，从图中我们可以得知，VXLAN 引入了 8Bytes 的 VXLAN Header，其中 VNI 占 24bit。

  VXLAN 和原始的 L2 Frame 被封装到 UDP 包中，这 24bit 的 VNI 用于标识不同的二层网段，能够支持 2^24=16777216 个网段。
- `GRE` 是与 VxLAN 类似的一种 overlay 网络。主要区别在于使用 IP 包而非 UDP 进行封装。
  （补充这里）

<strong>Subnet：</strong>是一个 IPv4 或者 IPv6 地址段。实例（Instance）的 IP 从 Subnet 中分配。每个 Subnet 需要定义 IP 地址的范围和掩码。

- Network 与 Subnet 是 1 对多 关系。同一个 Network 的 Subnet 可以是不同的 IP 段，但 CIDR 不能重叠。
  - 有效配置示例：
    ```bash
    network A
    subnet A-a: 10.10.1.0/24 {"start":"10.10.1.1","end":"10.10.1.50"}
    subnet A-b: 10.10.2.0/24 {"start":"10.10.2.1","end":"10.10.2.50"}
    ```
  - 无效配置示例：
    ```bash
    # 同一个Network中的Subnet的CIDR重叠了，因此是无效配置
    network A
    subnet A-a: 10.10.1.0/24 {"start":"10.10.1.1","end":"10.10.1.50"}
    subnet A-b: 10.10.1.0/24 {"start":"10.10.1.51","end":"10.10.1.100"}
    ```
- 不同 Network 的 Subnet 的 CIDR 和 IP 都是可以重叠的。因此 Neutron 的 Router 是通过 Linux network namespace 实现的。
  ```bash
  # 通过namespace隔离，因此CIDR和IP都是可以重叠的
  network A subnet A-a: 10.10.1.0/24 {"start":"10.10.1.1","end":"10.10.1.50"}
  network B subnet B-a: 10.10.1.0/24 {"start":"10.10.1.1","end":"10.10.1.50"}
  ```
- Network Namespace：是一种网络隔离机制，通过网络命名空间的每个 Router 都有自己独立的路由表
  1. 如果两个 Subnet 是通过同一个 Router 路由，根据 Router 的配置，只有指定的一个 Subnet 可被路由。
  2. 如果两个 Subnet 是通过不同 Router 路由，因为 Router 的路由表是独立的，所以两个 Subnet 都可以被路由。

<strong>Port：</strong>是虚拟交换机上的一个端口。Port 上定义了 MAC 地址 和 IP 地址 ，当 instance 的虚拟网卡 VIF（Virtual Interface）绑定到 Port 时，Port 会将 MAC 和 IP 分配给 VIF。

### 功能

1. Neutron 为整个 OpenStack 环境提供网络支持，包括二层交换，三层路由，负载均衡，防火墙和 VPN 等。Neutron 提供了一个灵活的框架，通过配置，无论时开源还是商业软件都可以被用来实现这些功能。
2. 二层交换 Switch
  - Nova 的 Instance 是通过虚拟交换机连接到虚拟二层网络的。Neutron 支持多种虚拟交换机，包括 Linux 原生的 Linux Bridge 和 Open vSwitch。 Open vSwitch（OVS）是一个开源的虚拟交换机，它支持标准的管理接口和协议。
  - 利用 Linux Bridge 和 OVS，Neutron 除了可以创建传统的 VLAN 网络，还可以创建基于隧道技术的 Overlay 网络，比如 VxLAN 和 GRE（Linux Bridge 目前只支持 VxLAN）。
3. 三层路由 Route
  - Instance 可以配置不同网段的 IP，Neutron 的 Router（虚拟路由器）实现 Instance 跨网段通信。Router 通过 IP forwarding，iptables 等技术来实现路由和 NAT。
  - Neutron 路由器是一个三层的（L3）抽象，其模拟物理路由器，为用户提供路由、NAT 等服务，在 OpenStack 网络中，不用子网之间的通信需要路由器，网络与外部网络之间的通信更需要路由器。
  - Neutron 提供虚拟路由器，也支持物理路由器。例如，两个隔离的 VLAN 网络之间需要实现通信，可以通过物理路由器实现，由物理路由器提供相应的 IP 路由表，确保两个 IP 子网之间的通信，将两个 VLAN 网络中的虚拟机默认网关分别设置为路由器的接口 A 和 B 的 IP 地址。VLAN A 中的虚拟机要与 VLAN B 中的虚拟机通信时，数据包将通过 VLAN A 中的物理网卡到达路由器，由物理路由器转发到 VLAN B 中的物理网卡，再到达目的虚拟机。
   ![图片](img_034.webp)
4. 负载均衡 Load Balance
  - Openstack 在 Grizzly 版本第一次引入了 Load-Balancing-as-a-Service（LBaaS），提供了将负载分发到多个 instance 的能力。
  - LBaaS 支持多种负载均衡产品和方案，不同的实现以 Plugin 的形式集成到 Neutron，目前默认的 Plugin 是 HAProxy。
5. 防火墙 Firewall
  - Neutron 通过 Security Group 和 Firewall-as-a-Service 两种方式来保障 instance 和网络的安全性。
  - Security Group 通过 iptables 限制进出的 instance 的网络包。
  - Firewall-as-a-Service FWaas 通过 iptables 限制进出虚拟路由器的网络包。

### 核心架构

![img](img_035.webp)

<strong>Neutron Server：</strong>对外提供 OpenStack 网络 API，接收请求，并调用 Plugin 处理请求。

<strong>Plugin：</strong>处理 Neutron Server 发来的请求，维护 OpenStack 逻辑网络状态， 并调用 Agent 处理请求。

<strong>Agent：</strong>处理 Plugin 的请求，负责在 network provider 上真正实现各种网络功能。

<strong>Network Provider：</strong>提供网络服务的虚拟或物理网络设备，例如 Linux Bridge，Open vSwitch 或者其他支持 Neutron 的物理交换机。

<strong>Queue：</strong>Neutron Server，Plugin 和 Agent 之间通过 Messaging Queue 通信和调用。

<strong>Database：</strong>存放 OpenStack 的网络状态信息，包括 Network, Subnet, Port, Router 等。

### 组件详解

<strong>Neutron Server 详解：</strong>

![图片](img_036.webp)

`Core API`：对外提供管理 Network，Subnet 和 Port 的 RESTful API。

`Extension API`：对外提供管理 Router，Load Balance，Firewall 等资源的 RESTful API。

`Common Service`：认证和校验 API 请求。

`Neutron Core`：Neutron Server 的 核心处理程序，通过调用相应的 Plugin 处理请求。

`Core Plugin API`：定义了 Core Plugin 的抽象功能集合，Neutron Core 通过该 API 调用相应的 Core Plugin。

`Extension Plugin API`：定义了 Service Plugin 的抽象功能集合，Neutron Core 通过该 API 调用相应的 Service Plugin。

`Core Plugin`：实现了 Core Plugin API，在数据库中维护 Network，Subnet 和 Port 的状态，并负责调用相应的 Agent 在 Network Provider 上执行相关的操作。

`Service Plugin`：实现了 Extension Plugin API，在数据库中维护 Router，Load Balance，Security Group 等资源的状态，并调用相应的 Agent 在 Network Provider 上执行相关的操作，例如创建 Router。

<strong>ML2 Core Plugin 详解：</strong>

![img](img_037.webp)

- Neutron 可以通过开发不同的 plugin 和 agent 支持不同的网络技术，但是随着支持的 network provider 数量的增加，开发人员发现两个突出的问题：
  1. 只能在 OpenStack 中使用一种 Core Plugin，多种 Network Provider 无法共存。只使用一个 Core Plugin 本身没有问题。但问题在于传统的 Core Plugin 与 Core Plugin agent 是一一对应的。也就是说，如果选择了 Linux Bridge Plugin，那么 Linux Bridge agent 将是唯一选择，就必须在 OpenStack 的所有节点上使用 Linux Bridge 作为虚拟交换机（即 network provider）。
  2. 不同 Plugin 之间存在大量重复代码，开发新的 Plugin 工作量大。所有传统的 Core Plugin 都需要编写大量重复和类似的数据库访问的代码，大大增加了 Plugin 开发和维护的工作量。
- `Moduler Layer 2（ML2）`：是 Neutron 在 Havana 版本实现的一个新的 Core Plugin，用于替代原有的 Linux Bridge Plugin 和 Open vSwitch Plugin。作为新一代的 Core Plugin，提供了一个框架，允许在 OpenStack 网络中同时使用多种 Layer 2 网络技术，不同的节点可以使用不同的网络实现机制。
- ML2 对两层网络进行抽象和建模，引入了 type driver 和 mechansim driver。type driver 负责维护网络类型的状态，执行验证，创建网络等。
  1. `Type Driver`：Neutron 支持的每一种网络类型都有一个对应的 ML2 type driver。type driver 负责维护网络类型的状态，执行验证，创建网络等。ML2 支持的网络类型包括 ML2 支持的网络类型包括 Local, Flat, VLAN, VxLAN 和 GRE。
  2. `Mechanism Driver`：Neutron 支持的每一个网络机制都有一个对应的 ML2 mechansim driver。mechanism driver 负责获取由 type driver 维护的网络状态，并确保在相应的网络设备上（物理或虚拟）上正确实现这些状态。
    - Agent-based 类型：包括 Linux Bridge，Open vSwitch 等
    - Controller-based 类型：包括 OpenDaylight，VMware NSX 等
    - 基于物理交换机：包括 Cisco Nexus，Arista，Mellanox 等

<strong>Service Plugin / Agent 详解：</strong>

![img](img_038.webp)

`Core Plugin` 和`Agent` 负责管理核心实体：Net，Subnet 和 Port。而对于更高级的网络服务，则由 Service Plugin/Agent 管理。

`Service Plugin` 及其 Agent 提供更丰富的扩展功能，包括路由，Load Balance，Firewall 等。

`DHCP`：DHCP Agent 通过 dnsmasq 为 instance 提供 DHCP 服务。

`Routing`：L3 Agent 可以为 Project（租户）创建 Router，提供 Neutron Subnet 之间的路由服务，路由功能默认通过 IPtables 实现。

`Firewall`：L3 Agent 可以在 Router 上配置防火墙策略，提供网络安全防护。另一个与安全相关的功能是 Security Group，也是通过 IPtables 实现。Firewall 与 Security Group 的区别在于：

- Firewall ：安全策略位于 Router，保护的是某个 Project 的所有 network。
- Security Group：安全策略位于 instance，保护的是单个 instance。

`Load Balance`：Neutron 默认通过 HAProxy 为 Project 中的多个 instance 提供 Load Balance 服务。

### 部署方式

① 计算节点 和 控制节点

![img](img_039.webp)

这里使用的是物理交换机，实现的网络互通。

② 多个节点，适合大规模的 OpenStack 平台

![img](img_040.webp)

这里使用的是虚拟交换机，通过网络节点实现的网络互通。

### 常用操作

<strong>网络、子网、路由、端口管理</strong>

![img](img_041.webp)

<strong>防火墙管理</strong>

![img](img_042.webp)

<strong>负载均衡管理</strong>

![img](img_043.webp)

### 扩展：Open vSwitch

#### 简介

概念：Open vSwitch，简称 OVS，是一个虚拟交换软件，主要用于虚拟机 VM 环境，作为一个虚拟交换机，支持 Xen/XenServer，KVM 和 VirtualBox 多种虚拟化技术。

作用：让大规模网络自动化可以通过编程扩展，支持跨越多个物理服务器的分布式环境，同时仍然支持标准的管理接口和协议（例如：NetFlow，sFlow，SPAN，RSPAN，CLI，LACP，802.1ag）

工作原理：

1. 在虚拟化环境中，一个虚拟交换机主要有两个作用：①传递虚拟机之间的流量，以及 ②实现虚拟机和外界网络的通信。
2. 内核模块实现了多个"数据路径"（类似于网桥），每个都可以有多个"vports"（类似于桥内的端口）。每个数据路径也通过关联流表（Flow Table）来设置操作，而这些流表中的流都是用户空间在报文头和元数据的基础上映射的关键信息，一般的操作都是将数据包转发到另一个 vport。当一个数据包到达一个 vport，内核模块所做的处理是提取其流的关键信息并在流表中查找这些关键信息。当有一个匹配的流时它执行对应的操作。如果没有匹配，它会将数据包送到用户空间的处理队列中（作为处理的一部分，用户空间可能会设置一个流用于以后碰到相同类型的数据包可以在内核中执行操作）

#### 组成

![img](img_044.webp)

`ovs-vswitchd`：守护程序，实现交换功能，和 Linux 内核兼容模块一起，实现基于流的交换 flow-based switching。

`ovsdb-server`：轻量级的数据库服务，主要保存了整个 OVS 的配置信息，包括接口，交换内容，VLAN 等等。ovs-vswitchd 会根据数据库中的配置信息工作。

`ovs-dpctl`：一个工具，用来配置交换机内核模块，可以控制转发规则。

`ovs-vsctl`：网桥、接口等的创建、删除、设置、查询等。

`ovs-appctl`：主要是向 OVS 守护进程发送命令的，一般用不上。

`ovsdbmonitor`：GUI 工具来显示 ovsdb-server 中数据信息。

`ovs-controller`：一个简单的 OpenFlow 控制器

`ovs-ofctl`：用来控制 OVS 作为 OpenFlow 交换机工作时候的流表内容。

#### 工作流程

![img](img_045.webp)

![img](img_046.webp)

1. VM 实例 instance 产生一个数据包并发送至实例内的虚拟网络接口 VNIC，图中就是 instance 中的 eth0.
2. 这个数据包会传送到物理节点上的 VNIC 接口，如图就是 vnet 接口 vnet1。
3. 数据包从 vnet NIC 出来，到达桥（虚拟交换机）br100 上.
4. 数据包经过交换机的处理，从物理节点上的物理接口发出，如图中物理节点上的 eth0.
5. 数据包从 eth0 出去的时候，是按照物理节点上的路由以及默认网关操作的，这个时候该数据包其实已经不受我们的 linux-box 的控制了,进入报文的传输环节。

#### Open vSwitch 管理常用命令

![img](img_047.webp)

## 块存储服务【Cinder】

### 简介

1. 块存储服务，为运行实例提供稳定的数据块存储服务
2. 块存储服务，提供对 Volume 从创建到删除整个生命周期的管理。

<strong>Block Storage：</strong>

- 操作系统获得存储空间的方式一般有两种：
  1. 通过某种协议（SAS、SCSI、SAN、iSCSI 等）挂接裸硬盘，然后分区、格式化、创建文件系统；或者使用裸硬盘存储数据（数据库）。
  2. 通过 NFS、CIFS 等协议，mount 远程的文件系统。
- 第一种裸硬盘的方式叫做 Block Storage（块存储），每个裸硬盘通常也称作 Volume（卷），第二种叫作文件系统存储。NAS 和 NFS 服务器，以及各种分布式文件系统提供的都是这种类型的存储。

<strong>Block Storage Service：</strong>

- 块存储服务提供对 Volume 从创建到删除整个生命周期的管理。从 instance 的角度看，挂载的每一个 Volume 都是一块硬盘。OpenStack 提供 Block Storage Service 的是 Cinder，其具体功能是：
  1. 提供 REST API 使用户能够查询和管理 volume、volume snapshot 以及 volume type。
  2. 提供 scheduler 调度 volume 创建请求，合理优化存储资源的分配。
  3. 通过 driver 架构支持多种 back-end（后端）存储方式，包括 LVM、NFS、Ceph 和其它诸如 EMC、IBM 等商业存储产品和方案。

### 架构

Cinder 采用的是松散的架构理念，由 `cinder-api` 统一管理外部对 cinder 的调用，`cinder-scheduler` 负责调度合适的节点去构建 volume 存储。`volume-provider` 通过对 driver 负责具体的存储空间，然后 cinder 内部依旧通过消息队列 queue 沟通，解耦各子服务支持异步调用。

![图片](img_048.webp)

`cinder-scheduler`：通过 filter 进行筛选，允许使用第三方的 filter，自定义筛选内容。

![图片](img_049.webp)

### 核心组件

<strong>cinder-api：</strong>接收 API 请求，调用 cinder-volume 执行操作。cinder-api 对接收到的 HTTP API 请求会做如下处理：

1. 检查客户端传入的参数是否合法有效
2. 调用 cinder 其它子服务的处理客户端请求
3. 将 cinder 其它子服务返回的结果序列号并返回给客户端

![图片](img_050.webp)

<strong>cinder-scheduler：</strong>Cinder 可以有多个存储节点，当需要创建 volume 时，cinder-scheduler 会根据存储节点的属性和资源使用情况选择一个最合适的节点来创建 volume。

![图片](img_051.webp)

<strong>cinder-volume：</strong>cinder-volume 在存储节点上运行，OpenStack 对 Volume 的操作，最后都是交给 cinder-volume 来完成的。（cinder-volume 自身并不管理真正的存储设备 ，存储设备是由 volume provider 管理的。cinder-volume 与 volume provider 一起实现 volume 的生命周期管理）。

1. 通过 Driver 架构支持多种 volume provider。
2. 定期向 OpenStack 报告计算节点的状态。cinder-volume 会定期向 cinder 报告存储节点的空闲容量来做筛选启动 volume。
3. 实现 volume 生命周期管理。cinder 对 volume 的生命周期的管理最终都是通过 cinder-volume 完成的，包括 volume 的 create、extend、attach、snapshot、delete 等。

![图片](img_052.webp)

<strong>volume provider：</strong>数据的存储设备，为 volume 提供物理存储空间。cinder-volume 支持多种 volume provider，每种 volume provider 通过自己的 driver 与 cinder-volume 协调工作。

![img](img_053.webp)

<strong>Message Queue：</strong>cinder 各个子服务通过消息队列实现进程间通信和相互协作。因为有了消息队列，子服务之间实现了解耦，这种松散的结构也是分布式系统的重要特征。

![img](img_054.webp)

### 工作流程

![img](img_055.webp)

1. 用户向 cinder-api 发送创建 volume 的请求
2. cinder-api 对请求做一些必要处理后，通过 Messaging 将创建消息发送给 cinder-scheduler
3. cinder-scheduler 从 Messaging 获取到 cinder-api 发给它的消息，然后执行调度算法，从若干计存储点中选出节点 A
4. cinder-scheduler 通过 Messaging 将创建消息发送给存储节点 A
5. 存储节点 A 的 cinder-volume 从 Messaging 中获取到 cinder-scheduler 发给它的消息，然后通过 driver 在 volume provider 上创建 volume。

### 常用操作

<strong>Volume、类型、快照、备份管理</strong>

![img](img_056.webp)

<strong>限速、转移、服务、一致性组、加密管理</strong>

![img](img_057.webp)

## 对象存储服务【Swift】

### 简介

<strong>背景</strong>

1. Swift 最初是由 RackSpace 公司开发的高可用分布式对象存储服务（Object Storage Service），并于 2010 年贡献给 OpenStack 开源社区作为其最初的核心子项目之一，为其 Nova 子项目提供虚拟机镜像存储服务。Swift 构筑在比较便宜的标准硬件存储基础设施之上，无需采用 RAID（磁盘冗余阵列），通过在软件层面引入一致性散列技术和数据冗余性，牺牲一定程度的数据一致性来达到高可用和可伸缩性，支持多租户模式、容器和对象读写操作，适合解决互联网的应用场景下非结构化数据存储问题。
2. Swift 包括 2 个组成部分，一个是代理服务（Proxy），一个是存储服务（Storage）。
  - 代理服务是 Swift 内部存储的拓扑逻辑，即一个具体文件位于哪个存储节点的哪个区上。它同时是一个 Web 服务器，通过 HTTP 或 HTTPS 对外提供 REST API 服务。
  - 存储服务是负责文件存储的服务，由 3 个组件组成：account-server、container-server、object-server。其中 object-server 负责具体的文件存储，container-server 包含到每个 object 的索引，account-server 包含到每个 container 的索引。

<strong>原理</strong>

1. 一致性散列（Consistent Hashing）：Swift 是基于一致性散列技术，通过计算可将对象均匀分布到虚拟空间的虚拟节点上，在增加或删除节点时可大大减少需移动的数据量；虚拟空间大小通常采用 2^n 次幂，便于进行高效的移位操作；然后通过独特的数据结构 Ring（环）再将虚拟节点映射到实际的物理存储设备上，完成寻址过程。
  - 平衡性：平衡性是指哈希的结果能够尽可能的分不到所有的缓冲中去，这样可以使得所有缓冲空间能够得到利用。为了更好的满足平衡性，引入了虚拟节点概念，虚拟节点是实际节点在 hash 空间的复制品，一个实际节点对应若干个虚拟节点，这个对应的个数也称为复制个数，虚拟节点在 hash 空间以 hash 值排列。
  - 单调性：单调性是指如果已经有些内容通过 Hash 分派到相应的缓冲中，又有新的缓冲加入到系统中，哈希的结果应能够保证原有已分配的内容可以被映射到原有或者新的缓冲中区，而不会被映射到旧的或者其他缓冲区。
  - 分散性：在分布式环境中，客户端可能看不到所有的缓冲，而只能看到其中一部分。当终端希望通过哈希过程将内容映射到缓冲上时，由于不同的客户端所看到的缓冲范围可能不同，从而导致得到的 Hash 结果不一致，导致结果相同的内容被映射到不同的缓冲区中。这种情况应该被避免，因为这将会导致相同的内容将会被映射到不同缓冲区中，降低了系统的存储效率。
  - 负载均衡：负载时对分散性要求的另一个维度。既然相同的内容可能被映射到不同的缓冲区中，那么对于同一个缓冲而言，就有可能被不同的用户映射不同的内容。与分散性一样，这种情况应该被避免。
  - 如图所示，以逆时针方向递增的散列空间有 4 个字节长共 32 位，整数范围是[0~2^32-1]；将散列结果右移 m 位，可产生 2^32-m 个虚拟节点，例如 m=29 时可产生 8 个虚拟节点。在实际部署的时候需要经过仔细计算得到合适的虚拟节点数，以达到存储空间和工作负载之间的平衡。
   ![img](img_058.webp)
2. 数据一致性模型（Consistency Model）
  - 按照 Eric Brewer 的 CAP（Consistency，Availability，Partition Tolerance）理论，无法同时满足 3 个方面，Swift 放弃严格一致性（满足 ACID 事务级别），而采用最终一致性模型（Eventual Consistency），来达到高可用性和无限水平扩展能力。为了实现这一目标，Swift 采用 Quorum 仲裁协议（Quorum 有法定投票人数的含义）：
    1. 定义 → N：数据的副本总数；W：写操作被确认接受的副本数量；R：读操作的副本数量
    2. 强一致性：R+W > N，以保证对副本的读写操作会产生交集，从而保证可以读取到最新版本；如果 W=N，R=1，则需要全部更新，适合大量读少量写操作场景下的强一致性；如果 R=N，W=1，则只更新一个副本，通过读取全部副本来获得最新的版本，适合大量写少量读场景下的强一致性。
    3. 弱一致性：R+W <= N，如果读写操作的副本集合不产生交集，就可能会读到脏数据；适合对一致性要求比较低的场景。
  - Swift 针对的是读写都比较频繁的场景，所以采用了比较折中的策略，即写操作需要满足至少一半以上成功 W>N/2，再保证读操作与写操作的副本集合至少产生一个交集，即 R+W>N。Swift 默认配置是 N=3，W=2>N/2，R=1 或 2，即每个对象会存在 3 个副本，这些副本会尽量被存储在不同区域的节点上；W=2 表示至少需要更新 2 个副本才算写成功；当 R=1 时意味着某一个读操作成功便立刻返回，此种情况下可能会读取到旧版本（弱一致性模型）；当 R=2 时，需要通过在读操作请求头中增加 x-newest=true 参数来同时读取 2 个副本的元数据信息，然后比较时间戳来确定哪个是最新版本（强一致性模型）；如果数据出现了不一致，后台服务进程会在一定时间窗口内通过检测和复制协议来完成数据同步，从而保证达到最终一致性。如图 2 所示：
   ![img](img_059.webp)
3. 环的数据结构
  - 环是为了将虚拟节点（分区）映射到一组物理存储设备上，并提供一定的冗余度而设计的，其数据结构由以下信息组成：
    1. 存储设备列表、设备信息包括唯一标识号（id）、区域号（zone）、权重（weight）、IP 地址（ip）、端口（port）、设备名称（device）、元数据（meta）。
    2. 分区到设备映射关系（replica2part2dev_id，数组）。
    3. 计算分区号的偏移（part_shift，即上面图中的 m）。
  - 使用对象的层次结构 account/container/object 作为键，使用 MD5 散列算法得到一个散列值，对该散列值的前 4 个字节进行右移操作得到分区索引号，移动位数由上面的 part_shift 设置指定；按照分区索引号再分区到设备映射表（replica2part2dev_id）里查找该对象所在分区的对应的所有设备编号，这些设备会被尽量选择部署在不同区域（Zone）内，区域只是个抽象概念，它可以是某台机器，某个机架，甚至某个建筑内的机群，以提供最高级别的冗余性，建议至少部署 5 个区域；权重参数是个相对值，可以根据磁盘的大小来调节，权重越大表示可分配的空间越多，可部署更多的分区。
4. 数据模型
  - Swift 采用层次数据模型，共设三层逻辑结构：Account/Container/Object（即账户/容器/对象），每层节点数均没有限制，可以任意扩展。
  - 账户和个人账户不是一个概念，可以理解为租户，用来做顶层的隔离机制，可以被多个个人账户所共同使用。
  - 容器代表封装一组对象，类似文件夹或目录；叶子节点代表对象，由元数据和内容两部分组成，如图所示：
   ![img](img_060.webp)

### 特性

1. 大量对象的存储（Storage of large number of objects）。
2. 大对象的存储（Storage of large sized objects）。
3. 数据冗余（Data Redundancy）。
4. 档案能力——存储大数据集（Archival capabilities - Work with large datasets）。
5. 虚拟机和云应用的数据容器（Data container for virtual machines and cloud apps）。
6. 流媒体的能力（Media Streaming capabilities）。
7. 对象存储安全（Secure storage of objects）。
8. 备份和档案（Backup and archival）。
9. 极高的扩展性（Extreme scalability）

### 架构

![img](img_061.webp)

### 核心组件

<strong>代理服务（Proxy Server）：</strong>对外提供对象服务 API，会根据环的信息来查找服务地址并转发用户请求至相应的账户、容器或者对象服务；由于采用无状态的 REST 请求协议，可以进行横向扩展来均衡负载。

<strong>认证服务（Authentication Server）：</strong>验证访问用户的身份信息，并获得一个对象访问令牌（Token），在一定的时间内会一直有效；验证访问令牌的有效性并缓存下来直至过期时间。

<strong>缓存服务（Cache Server）：</strong>缓存的内容包括对象服务令牌，账户和容器的存在信息，但不会缓存对象本身的数据；缓存服务可采用 Memcached 集群，Swift 会使用一致性散列算法来分配缓存地址。

<strong>账户服务（Account Server）：</strong>提供账户元数据和统计信息，并维护所含容器列表的服务，每个账户的信息被存储在一个 SQLite 数据库中。

<strong>容器服务（Container Server）：</strong>提供容器元数据和统计信息，并维护所含对象列表的服务，每个容器的信息也存储在一个 SQLite 数据库中。

<strong>对象服务（Object Server）：</strong>提供对象元数据和内容服务，每个对象的内容会以文件的形式存储在文件系统中，元数据会作为文件属性来存储，建议采用支持扩展属性的 XFS 文件系统。

<strong>复制服务（Replicator）：</strong>会检测本地分区副本和远程副本是否一致，具体是通过对比散列文件和高级水印来完成，发现不一致时会采用推式（Push）更新远程副本，例如对象复制服务会使用远程文件拷贝工具 rsync 来同步；另外一个任务是确保被标记删除的对象从文件系统中移除。

<strong>更新服务（Updater）：</strong>当对象由于高负载的原因而无法立即更新时，任务将会被序列化到在本地文件系统中进行排队，以便服务恢复后进行异步更新；例如成功创建对象后容器服务器没有及时更新对象列表，这个时候容器的更新操作就会进入排队中，更新服务会在系统恢复正常后扫描队列并进行相应的更新处理。

<strong>审计服务（Auditor）：</strong>检查对象，容器和账户的完整性，如果发现比特级的错误，文件将被隔离，并复制其他的副本以覆盖本地损坏的副本；其他类型的错误会被记录到日志中。

<strong>账户清理服务（Account Reaper）：</strong>移除被标记为删除的账户，删除其所包含的所有容器和对象。

### Swift 对 CAP 的支持程度

CAP 概述：美国著名科学家，Berkerly 大学 Brewer 教授提出的一个分布式系统不能同时满足一致性，可用性和分区容错性这三个需求，最多只能同时满足两个。重要属性：

- 一致性(Consistency)：任何一个读操作总是能读取到之前完成的写操作结果，也就是在分布式环境中，多点的数据是一致的。
- 可用性(Availability)：每一个操作总是能够在确定的时间内返回，也就是系统随时都是可用的。
- 分区可容忍性(Tolerance of network Partition)：在出现网络分区（比如断网）的情况下，分离的系统也能正常运行。

Swift 对 CAP 的支持：

![img](img_062.webp)

Consistency：Swift 的一致性归为弱一致性模型。Swift 由 updater 保证最终一致性，auditor 保证存储对象的完整性。Swift 只能保证数据的最终一致性，即，如果 upload(update 也是一种 upload)一个 object，从其他客户端 GET 这个 object，不一定是最新的。

Availability：基于 python 对 hash 的 原生支持，swift 中广泛使用了 hash 算法。比如均衡 ring 中 partition 的分布，object update 备份策略。sqlite 控制 account/container/object 的相关信息，简化了维护成本。

### 常用操作

![img](img_063.webp)

## 编排服务【Heat】

### 简介

<strong>什么是 Heat？</strong>

1. Heat 是一套业务流程平台，旨在帮助用户更轻松地配置以 OpenStack 为基础的云体系。利用 Heat 应用程序，开发人员能够在程序中使用模板以实现资源的自动化部署。Heat 能够启动应用、创建虚拟机并自动处理整个流程。它还拥有出色的跨平台兼容性，能够与 Amazon Web Services 业务流程平台 CloudFormation 相对接——这意味着用户完全可以将 AWS 模板引入 OpenStack 环境当中。
2. Heat 是 OpenStack 提供的自动编排功能的组件，基于描述性的模板，来编排复合云应用程序。

<strong>为什么需要 Heat？</strong>

1. 更快更有效的管理 OpenStack 的资源：云平台系统在相对比较稳定的情况下，管理成本逐渐变成首要的解决问题。云上自动化能力是一个云平台的刚需，可以有效降低维护难度。Heat 采用了模板方式来设计或者定义编排，为方便用户使用，Heat 还提供了大量的模板例子，使用户能够方便地得到想要的编排。
2. 更小的研发成本：引入 Heat，对于不了解 OpenStack 的研发者来说，可以更快的接入现有的业务系统。开发者更关心的是授权认证和对虚拟资源的增删改，而对于底层的状态并不用太多了解。

<strong>相关概念</strong>

1. 堆栈（stack）：管理资源的集合。单个模板中定义的实例化资源的集合，是 Heat 管理应用程序的逻辑单元，往往对应一个应用程序。
2. 模板（template）：如何使用代码定义和描述堆栈。描述了所有组件资源以及组件资源之间的关系，是 Heat 的核心。
3. 资源（resource）：将在编排期间创建或修改的对象。资源可以是网络、路由器、子网、实例、卷、浮动 IP、安全组等。
4. 参数（parameters）：heat 模板中的顶级 key，定义在创建或更新 stack 时可以传递哪些数据来定制模板。
5. 参数组（parameter_groups）：用于指定如何对输入参数进行分组，以及提供参数的顺序。
6. 输出（outputs）：heat 模板中的顶级 key，定义实例化后 stack 将返回的数据。

### 核心架构

![img](img_064.webp)

<strong>heat command-line client：</strong>CLI 通过与 heat-api 通信，来调用 API 实现相关功能。终端开发者可以直接使用编排 REST API。

<strong>heat-api：</strong>实现 OpenStack 原生支持的 REST API。该组件通过把 API 请求经由 AMQP 传送给 Heat engine 来处理 API 请求。

<strong>heat-api-cfn：</strong>提供与 AWS CloudFormation 兼容的、AWS 风格的查询 API，处理请求并通过 AMQP 将它们发送到 heat-engine。

<strong>heat-engine：</strong>执行模板内容，最终完成应用系统的创建和部署，并把执行结果返回给 API 调用者。

<strong>heat-cfntools：</strong>完成虚拟机实例内部的操作配置任务，需要单独下载。

### 工作流程

1. 用户在 Horizon 中或者命令行中提交包含模板和参数输入的请求
2. Horizon 或者命令行工具会将接收到的请求转化为 REST 格式的 API 调用 Heat-api 或者是 Heat-api-cfn。
3. Heat-api 和 Heat-api-cfn 会验证模板的正确性，然后通过 AMQP 异步传递给 Heat Engine 来处理请求。
4. Heat Engine 接收到请求后，会把请求解析为各种类型的资源，每种资源都对应 OpenStack 其它的服务客户端，然后通过发送 REST 的请求给其它服务。
5. Heat Engine 在这里的作用分为三层： 第一层处理 Heat 层面的请求，就是根据模板和输入参数来创建 Stack，这里的 Stack 是由各种资源组合而成。 第二层解析 Stack 里各种资源的依赖关系，Stack 和嵌套 Stack 的关系。第三层就是根据解析出来的关系，依次调用各种服务客户段来创建各种资源。

![img](img_065.webp)

### 常用操作

<strong>栈、资源、模板管理</strong>

![img](img_066.webp)

<strong>软件、快照管理</strong>

![img](img_067.webp)

## 数据库服务【Trove】

### 简介

<strong>背景</strong>

1. 对于公有云计算平台来说，只有计算、网络与存储这三大服务往往是不太够的，在目前互联网应用百花齐放的背景下，几乎所有应用都使用到数据库，而数据库承载的往往是应用最核心的数据。此外，在大数据分析越来越盛行的背景下，对数据库的可靠便捷管理也变得更为重要。因此，DBase as a Service（DBaaS，数据库服务）也就顺理成章地成为了云计算平台为用户创造价值的一个重要服务。
2. 对比 Amazon AWS 中各种关于数据的服务，其中最著名的是 RDS（SQL-base）和 DynamoDB（NoSQL），除了实现了基本的数据管理能力，还具备良好的伸缩能力、容灾能力和不同规格的性能表现。因此，对于最炙手可热的开源云计算平台 Openstack 来说，也从 Icehouse 版加入了 DBaaS 服务，代号 Trove。直到去年底发布的 Openstack Liberty 版本，Trove 已经经过了 4 个版本的迭代发布，目前已经成为 Openstack 官方可选的核心服务之一。本文将深入介绍 Trove 的原理、架构与功能，并通过实践来展示 Trove 的应用。

<strong>设计目标</strong>

1. Trove is Database as a Service for OpenStack. It’s designed to run entirely on OpenStack, with the goal of allowing users to quickly and easily utilize the features of a relational or non-relational database without the burden of handling complex administrative tasks. ”这是 Trove 在官方首页上对这个项目的说明，有两个关键点。一个是从产品设计上说，它定位不仅仅是关系型数据库，而且还涵盖非关系数据库的服务。另一个是从产品实现上说，它是完全基于 Openstack 的。
2. 从第一点可以看出 Trove 解决问题的高度已经超越了同类产品。因为我们从其他云计算平台对比去看，关系型和非关系型数据库都是由不同的服务去提供（比如 AWS 的 RDS 和 DynamoDB），而且实现上也往往互相独立的系统，不仅 UI 不同，API 也不一样。而 Trove 的目标是抽象尽可能多的东西，对外提供统一的 UI 和 API，尽量减少冗余实现，提升平台内聚。只要具备了实例、数据库、用户、配置、备份、集群、主从复制这些概念，不管是关系型还是非关系型数据库，都能统一管理起来。从最新的 Liberty 版本发布的情况下，目前开源的主流关系型和非关系型数据库也得到了支持，比如 Mysql（包括 Percona 和 MariaDB 分支）、Postgresql、Redis、MongoDB、CouchDB、Cassandra 等等。不过根据官方的介绍，目前只有 Mysql 是得到了充分的生产性测试，其他的还处于实验性阶段。
3. 而第二点完全基于 Openstack 的，可以说是一个较大的创新。试想，假设你是一个云计算服务商，如果现在要提供数据库服务，只需要在原有平台软件上升级与配置一下就行，其他什么都不需要，不需要采购数据库服务器硬件，不需要规划网络，不需要规划 IDC，这是一种什么样的感觉？Trove 完全构建于 Openstack 原有的几大基础服务之上。打个比喻类似于 Google 著名的 Bigtable 服务是构建于 GFS、Borg、Chubby 等几个基础服务之上。所以，Trove 实际上拥有了云平台的一些基础特性，比如容灾隔离、动态调度、快速响应等能力，而且从研发的角度看，也大大减少了重复造轮子的现象。

<strong>基本概念</strong>

1. 数据库实例（Instance）：包含数据库程序的 openstack 虚拟机，如果用户创建了一个数据库实例，那么他其实就创建了一台 openstack 虚拟机，并在该虚拟机上启动了数据库服务。
2. Datastore：用来表示和存储数据库的类型、版本、虚拟机镜像等信息。当用户创建一个数据库实例时需要指定 Datastore.
3. 配置组(Configuration Group)：数据库参数组成的集合。用户可以将配置组应用到一个或多个数据库实例上，因而避免了大量的重复操作。

### 核心架构

![img](img_068.webp)

### 组件详解

![img](img_069.webp)

<strong>trove-api：</strong>用于操作请求的接收和分发操作提供 REST 风格的 API，同时与 trove-conductor 和 trove-taskmanager 通信，一些轻量级的请求，比如获取实例状态，实例数量等操作都是自身直接处理或访问 trove。trove-conductor 和 trove-taskmanager 处理比较重量级的操作。比如创建数据库，创建备份等操作都是通过 rpc 传递给 trove-taskmanager，然后通过调用 nova、swift、neutron、cinder 等组件来完成操作。

<strong>trove-conductor：</strong>将 vm 内 trove-guestagent 发送的状态信息保存到数据库，与 trove-guestagent 的通信是通过 rpc 来实现的，trove-conductor 这个组件的目的是为了避免创建的数据库的实例直接访问数据库，它是做为一个 trove-guestagent 将昨天写入数据库的中间件。

<strong>trove-taskmanager：</strong>执行 trove 中大部分复杂的操作，请求者发送消息到 trove-taskmanager，trove-taskmanager 在请求者的上下文中调用相应的程序执行这些请求。taskmanager 处理一些操作，包括实例的创建、删除，与其他服务如 Nova、Cinder、Swift 等的交互，一些更复杂的 Trove 操作如复制和集群，以及对实例的整个生命周期的管理。trov-taskmanager 就像是其他 openstak 服务的客户端，如 nova，swift，cinder 等，当要创建数据库实例时就将请求发送给 nova，让 nova 去创建个实例，要备份的话就调用 swift 接口上传备份。

<strong>trove-guestagent：</strong>集成在 vm 镜像里面，通过监听 rpc 里面 task manager 发过来的指令，并在本地执行代码完成数据库任务，taskmanager 将消息发送到 guest agent，guest agent 通过调用相应的程序执行这些请求。

### 功能

![img](img_070.webp)

1. 动态 resize 能力：分为 instance-resize 和 volume-resize，前者主要是实例运行的内存大小和 cpu 核数，后者主要是指数据库分区对应的硬盘卷的大小。由于实例是跑在 vm 上的，而 vm 的 cpu 和 memory 的规格可以通过 Nova 来进行动态调整，所以调整是非常方便快捷的。另外硬盘卷也是由 Cinder 提供的动态扩展功能来实现 resize。resize 过程中服务会有短暂的中断，是由于 mysqld 重启导致的。
2. 全量与增量备份：目前 mysql 的实现中，备份是由实例 vm 上的 guestagent 运行 xtrabackup 工具进行备份，且备份后的文件会存储在 Swift 对象存储中。从备份创建实例的过程则相反。由于 xtrabackup 强大的备份功能，所以 Trove 要做的只是做一些粘胶水的工作。
3. 动态配置更新：目前支持实例的自定义配置，可以创建配置组应该到一组实例上，且动态 attach 到运行中的实例中生效。
4. 一主多从的一键创建：在创建数据库实例的 API 中，支持批量创建多个从实例，并以指定的实例做主进行同步复制。这样就方便了从一个已有实例创建多个从实例的操作。而且 mysql5.6 版本之后的同步复制支持 GTID 二进制日志，使得主从实例之间关系的建立更加可靠和灵活，在 failover 处理上也更加快速。
5. 集群创建与管理（percona/mariadb 支持）：Cluster 功能目前在 mysql 原生版本暂时不支持，但是其两个分支版本 percona 和 mariadb 基于 Galera 库实现的集群复制技术是支持的。另外 Liberty 版本的 Trove 也提供了对 mongodb 的集群支持。

### 常用操作

<strong>实例、数据库、数据库用户管理</strong>

![img](img_071.webp)

<strong>备份和集群管理</strong>

![img](img_072.webp)

## 参考链接

- [OpenStack - 维基百科，自由的百科全书 (wikipedia.org)](https://zh.wikipedia.org/wiki/OpenStack)
- [什么是 OpenStack？OpenStack 网络原理和实现“一网打尽” (baidu.com)](https://baijiahao.baidu.com/s?id=1728522745061080039&wfr=spider&for=pc)
- [OpenStack Docs: 概况](https://docs.openstack.org/mitaka/zh_CN/install-guide-rdo/overview.html)
- [带你深入了解 OpenStack 架构图_繁星若渺的博客-CSDN 博客_openstack 架构](https://blog.csdn.net/weixin_50344814/article/details/113207878)
- [openstack 中的通信机制 - 爱码网 (likecs.com)](https://www.likecs.com/show-204227458.html)
- [RESTful API 是什么？ - 简书 (jianshu.com)](https://www.jianshu.com/p/dbee5199cf23)
- [AMQP 协议详解_骑个小蜗牛的博客-CSDN 博客_amqp](https://blog.csdn.net/JokerLJG/article/details/123007557)
- [OpenStack - 标签 - 萌萌哥的春天 - 博客园 (cnblogs.com)](https://www.cnblogs.com/mh20131118/tag/OpenStack/)
- [从 0 到 1：全面理解 RPC 远程调用 - 灰信网（软件开发博客聚合） (freesion.com)](https://www.freesion.com/article/9563416143/)
- [OpenStack —— 网络进阶 Linux Bridge(七)_运维点滴记录的技术博客_51CTO 博客](https://blog.51cto.com/wzlinux/1963447)

<strong>备注：</strong>本文档中的 OpenStack 版本为 Mitaka（M 版）
