---
title: "NSX-T 系列：第 08 部分 - 添加 Edge 节点和配置 Edge 集群"
date: 2021-08-14T14:34:43+08:00
categories:
  - "network"
tags: ["VMware", "NSX-T", "NSX", "网络", "Edge"]
series: ["NSX-T 系列"]
series_order: 8
---

## 1、添加Edge节点

1、点击<strong>系统>>Fabric>>节点>>Edge传输节点>>添加EDGE节点</strong>

![图片](img_001.webp)

2、输入第一台Edge节点的名称和主机或者FQDN，规格类型

![图片](img_002.webp)

3、在凭据页面，输入第一台Edge节点的各角色凭据信息

![图片](img_003.webp)

4、配置部署页面，选择该Edge虚拟机存放的资源池信息

![图片](img_004.webp)

5、在配置节点设置页面，选择该Edge虚拟机的IP分配方式和连接的网络端口组

![图片](img_005.webp)

6、在配置NSX页面，选择两个传输区域和对应的edge上行链路配置文件和IP池信息，点击完成。

![图片](img_006.webp)

7、第一台Edge节点虚拟机创建完成，如下图所示

![图片](img_007.webp)

8、按照同样步骤，创建第2台Edge节点

![图片](img_008.webp)

9、在凭据页面，输入第二台Edge节点的各角色凭据信息

![图片](img_009.webp)

10、配置部署页面，选择该Edge虚拟机存放的资源池信息

![图片](img_010.webp)

11、在配置节点设置页面，选择该Edge虚拟机的IP分配方式和连接的网络端口组

![图片](img_011.webp)

12、在配置NSX页面，选择两个传输区域和对应的edge上行链路配置文件和IP池信息，点击完成。

![图片](img_012.webp)

13、两台Edge配置完成，如下图所示

![图片](img_013.webp)

## 2、添加 Edge 集群

1、点击<strong>系统>>Fabric>>节点>>Edge 集群>>添加EDGE集群</strong>

![图片](img_014.webp)

2、输入Edge名称： Edge-Cluster，将两个Edge节点设置为选定，点击完成

![图片](img_015.webp)

3、Edge 集群创建完成，如下图所示

![图片](img_016.webp)

## 3、配置Edge账户密码过期

①Edge虚拟机的admin和root账户，默认密码90天过期，需要通过ssh登录到edge虚拟机进行配置。

②配置admin用户密码过期：

get user admin password-expiration

set user admin password-expiration 9999

![图片](img_017.webp)

③配置 root 用户密码过期：

get user root password-expiration

set user root password-expiration 9999

![图片](img_018.webp)
