---
title: "在 Secure Ingress 上配置 NSX ALB Web 应用程序防火墙 (WAF) 策略"
date: 2023-09-18T08:47:16Z
lastmod: 2023-09-18T08:47:16Z
categories:
  - "network"
tags: ["VMware", "NSX", "NSX ALB", "Avi", "负载均衡", "WAF"]
---

## 概述

NSX Advanced Load Balancer（又称 Avi）提供了各种高级负载均衡和应用安全功能，其中之一就是 WAF（Web 应用程序防火墙），它允许安全管理员控制流向和来自 NSX ALB 后端 Web 服务器的流量。该功能还扩展到保护容器中托管的 Web 服务器，这是通过将 NSX ALB WAF 功能扩展到由 Kubernetes 集群中 AKO 创建的 Ingress 对象来实现的。

可以通过定义 AKO HostRule 将 Web 应用程序防火墙应用于 Ingress 对象，HostRule 本质上是一个 Kubernetes CRD（自定义资源定义），它为 NSX ALB 中的特定虚拟服务（VS）定义了额外的安全规则。如果使用 AKO，那么我们所说的虚拟服务会映射到一个 Ingress 对象，该对象控制流向托管在容器中的 Web 服务的流量路由。<em>如果您对前一句话感到陌生，请暂停阅读本文，并在继续之前先熟悉 Ingress、Kubernetes 负载均衡和 AKO 的概念。</em>

NSX ALB AKO（Avi Kubernetes Operator）在 Kubernetes 中支持以下额外的 CRD：

- <strong>第 7 层（Layer 7）</strong>：这些 CRD 对象用于表达第 7 层流量路由规则。
  - 第 7 层规则分为 <strong>HostRule</strong> 和 <strong>HTTPRule</strong>。
    - <em>HostRule</em> CRD 用于表达额外的虚拟主机属性。虚拟主机 FQDN 与 Kubernetes Ingress 资源进行匹配。
    - <em>HTTPRule</em> CRD 可用作补充对象，以控制额外的第 7 层属性，例如算法、哈希以及 TLS 重新加密用例。
- <strong>第 4 层（Layer 4）</strong>：这些 CRD 对象用于表达第 4 层流量路由规则。
- <strong>基础架构（Infrastructure）</strong>：这些 CRD 对象用于控制 Avi 的基础架构组件，例如 Ingress class、SE 组属性等。

在本文中，我将使用 HostRule CRD 定义一些安全选项，以控制对 Tanzu 集群中托管的 Web 应用程序的访问。

## 实验环境清单

对于软件版本，我使用了以下配置：

-
  - VMware ESXi 8.0U1
  - vCenter Server 版本 8.0U1
  - VMware NSX ALB (Avi) 22.1.3
  - TrueNAS 12.0-U7，用于为 ESXi 主机配置 NFS 数据存储。
  - VyOS 1.3，用作实验室骨干路由器和 DHCP 服务器。
  - Windows Server 2019，作为 DNS 服务器。
  - Windows 10 专业版，作为 UI 访问的管理主机。

对于虚拟主机和一体机规格，我使用了以下配置：

-
  - 6 台 ESXi 主机，每台配置 12 个 vCPU、2 个网卡和 128 GB 内存。
  - vCenter Server Appliance，配置 2 个 vCPU 和 24 GB 内存。

## 部署工作流程

- 创建一个映射到容器化 Web 服务的 Ingress 对象。
- 创建 NSX ALB WAF 配置文件与策略（Profile & Policy）。
- 创建并向 Ingress 应用 AKO HostRule。
- 验证 HostRule 运行情况。

## 创建映射到容器化 Web 服务的安全 Ingress 对象

在我的实验设置中，有如下应用程序，其 Web 服务器运行在名为 frontend 的 Pod 中，并且我预先配置了一个名为 onlineshop-ingress 的安全 Ingress 对象

![图片](img_001.webp)

详细的 Ingress YAML 配置如下所示

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  annotations:
    # add an annotation indicating the issuer to use.
    cert-manager.io/issuer: vault-issuer
  name: onlineshop-ingress
  namespace: microservices
spec:
  rules:
  - host: onlineshop.zonal.nsxbaas.homelab
    http:
      paths:
      - pathType: Prefix
        path: /
        backend:
          service:
            name: frontend
            port:
              number: 80
  tls:
  - hosts:
    - onlineshop.zonal.nsxbaas.homelab
    secretName: onlineshop-ingress-secret
```

在上述 YAML 中，我使用 certmanager 申请了用于对前端容器进行 HTTPS 访问的证书，有关我如何设置 certmanager 和 CA 颁发机构的详细信息，请参阅此[之前的文章。](https://nsxbaas.blog/2023/07/17/configuring-secure-ingress-on-tkgs-using-cert-manager-and-hashicorp-vault/)

在 Web 浏览器中，我将导航到 URL <em>https://onlineshop.zonal.nsxbaas.homelab</em> 除非另有指示，否则 Chrome 和大多数 Web 浏览器（包括来自 Linux 的 cURL 命令）默认发送 HTTP/1.1，在下面的屏幕截图中，正如您所见，通过 HTTP/1.1 访问我的 Web 应用程序完全正常

![图片](img_002.webp)

我的 Web 服务器运行在名为 frontend 的 Pod/容器中，仅支持 HTTP/1.1 请求，因此为了演示 NSX ALB WAF 如何保护/限制对 Web 应用程序的访问，我将创建一个仅允许 HTTP/2.0 的 WAF 策略。

## 创建 NSX ALB WAF 配置文件与策略

在继续执行此步骤之前，请注意一条重要说明：在生产环境中，您可能需要按以下顺序执行以下步骤：

- <em>从您的 CA 颁发机构生成证书，并将其作为 SSL 模板导入到 Avi Controller 中。</em>
- <em>从 Avi CLI 创建 httppolicyset（目前尚无 GUI 选项）。</em>
- <em>创建不包含 TLS 定义的 Ingress 对象。</em>
- <em>创建引用了 Ingress 以及 TLS 和 policyset 部分的 AKO HostRule CRD。</em>

我提示上述顺序的原因是，在我的实验环境设置中，我使用了<strong>不同的方法</strong>（未遵循上述工作流）来创建安全的 Ingress 对象。如果您参考上方我提供的 Ingress YAML 示例，您会发现我直接在 YAML 中添加了 TLS 部分，该部分引用了由 certmanager 直接分配给我的 Ingress 的证书，即 NSX ALB (Avi) 将从映射到此 Ingress 的虚拟服务中继承 TLS 和 httppolicyset 配置，因此我在定义 AKO HostRule 时需要忽略这两者。

### 步骤 1：从 NSX ALB UI 创建 WAF Profile

在 NSX ALB UI 中，导航至 <strong>Templates</strong> > <strong>WAF</strong> > <strong>WAF Profile</strong>，然后点击 <strong>CREATE</strong>

![图片](img_003.webp)

在上面的屏幕截图中，我仅将 HTTP/2.0 设置为允许的协议。如果您浏览 Profile 中可定义的其他可用控件，可在[此处](https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/WAF_Guide.pdf)找到更多说明。点击 SAVE，然后导航至 WAF Policy。

### 步骤 2：创建 WAF Policy

下一步是创建将挂载到我们的 HostRule 并应用于我们 Ingress 对象的 WAF 策略。在 NSX ALB UI 中，导航至 <strong>Templates</strong> > <strong>WAF</strong> > <strong>WAF Policy</strong>，然后点击 <strong>CREATE</strong>

![图片](img_004.webp)

我在上面所做的更改包括：为该策略指定一个名称，将步骤 1 中创建的 Profile 分配给该策略，并且我选择了 Enforcement（强制执行）模式，以确保 NSX ALB WAF 能够实际阻止任何非 HTTP/2.0 请求，而不仅仅是检测并记录它。同样，WAF 策略中可定义的内容非常广泛，我无法在这篇博文中涵盖所有内容，但如果您想了解有关 WAF 策略中可定义内容的更多详细信息，可以参考此[文档](https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/WAF_Guide/GUID-FF66C10D-80ED-4608-A00E-AF3B4B33321A.html)。

## 创建并将 AKO HostRule 应用于 Ingress

### 步骤 1：使用 Avi CLI 创建 HTTPPolicyset

我们可以在 HostRule 中使用的高级功能之一是定义 httppolicyset 的能力。HTTP 策略集为 HTTP(S) 流量定义了一些高级自定义参数，例如速率限制、重定向、控制属性等。然而，httppolicyset 需要通过 Avi Controller 上的命令行或 API 创建，目前尚无用于创建策略集的 UI 选项。在我的环境中，我通过 SSH 登录到我的 NSX ALB (Avi) Controller，并依次应用了以下突出显示的命令，以在名为 waf_post_nsxbaas 的 httppolicyset 中创建一个简单的重定向策略

![图片](img_005.webp)

您可以通过切换到 shell 模式（使用 shell 命令）并执行命令 <strong>show httppolicyset</strong> <em><policyset_name></em>，在 Avi CLI 中验证 policyset 的创建情况及内容

![图片](img_006.webp)

### 步骤 2：为安全 Ingress 创建并应用 HostRule CRD

登录到已安装 AKO 的 Tanzu/Kubernetes 集群，并应用以下 YAML 文件

```yaml
apiVersion: ako.vmware.com/v1alpha1
kind: HostRule
metadata:
   name: secure-onlineshop-hostrule
   namespace: microservices
spec:
  virtualhost:
    fqdn: onlineshop.zonal.nsxbaas.homelab # mandatory
    # tls:
    #sslKeyCertificate:
    #  name: "zonal-cluster01--onlineshop.zonal.nsxbaas.homelab"
    #  type: ref
    #  termination: edge
    httpPolicy:
      policySets:
      - "waf_post_nsxbaas"
      overwrite: false
    wafPolicy: "waf_policy01"
    applicationProfile: "System-Secure-HTTP"
```

上述 YAML 的详细解析如下：

- <strong>name</strong>：指定给此 HostRule CRD 的名称
- <strong>namespace</strong>：应用此 HostRule 的 Kubernetes 命名空间
- <strong>virtualhost</strong>：可以定义多个虚拟主机 FQDN，其中每个虚拟主机都代表一个预先创建的 Ingress 对象。
- <strong>FQDN</strong>：是 virtualhost 下的子属性且为必填项，因为它定义了哪个 Ingress 将继承此 Host Rule 中定义的配置。
- <strong>tls</strong>：如果 Ingress 对象基于 HTTPS，则这是一个可选部分。如前所述，在我的环境中，我预先创建了一个 HTTPS Ingress 对象，该对象在前面展示的 Ingress YAML 定义文件中已经定义了 TLS 规范，因此我省略了上面 HostRule YAML 中的 TLS 部分。
- <strong>httpPolicy</strong>：预先创建的 HTTP 策略集（HTTP Policy Set）的名称（可选部分）。在步骤 1 中，我们创建了一个名为 waf_post_nsxbaas 的 httppolicyset，并在该部分中进行了引用。
- <strong>wafPolicy</strong>：我们之前在 NSX ALB UI 中配置的 WAF 策略的名称。
- <strong>applicationProfile</strong>：应用程序配置文件（Application Profile）为 HTTP 流量定义了一些额外选项和安全设置，例如保留客户端 IP、NT:M 应用检测、XFF、速率限制等。在我的环境中，我使用的是 HTTPS Ingress，因此我在上面的 HostRule 定义中分配了一个默认的 HTTPS 应用程序配置文件。我使用的应用程序配置文件是 Avi 中用于 HTTPS 流量的默认配置文件![图片](img_007.webp)

保存上述 HostRule YAML 文件并应用到您的 Tanzu/Kubernetes 集群中。

## 验证 HostRule 运行状况

### 步骤 1：验证 HostRule 分配情况

在将上述 HostRule CRD 应用到我们的 Tanzu 集群之后（kubectl apply -f <em>hostrule_crd_yaml.yaml</em>），我们可以验证 HostRule 是否已成功应用到 Ingress 对象，参见下方截图

![图片](img_008.webp)

您还可以使用 kubectl describe 命令获取有关 HostRule 的更多详细信息

![图片](img_009.webp)

在 NSX ALB UI（Avi Controller）中，您还可以看到 Ingress 虚拟服务旁边有一个小盾牌图标，表示该虚拟服务已挂载 WAF 策略

![图片](img_010.webp)

### 步骤 2：验证对 Ingress URL 的 HTTPS 访问

最后一步，我们需要验证是否仍能访问我们的在线商店页面（通过 HTTPS Ingress 暴露）。请记住，我们的 WAF 策略仅允许 HTTP/2.0 协议版本，但我的后端 Web 服务器仅支持 HTTP/1.1，因此让我们看看是否可以像本文前面那样访问 https://onlineshop.zonal.nsxbaas.homelab。打开 Web 浏览器并输入受保护 Ingress 的 URL

![图片](img_011.webp)

如您所见，上述响应是由 NSX ALB (Avi) 本身生成的，因为请求已被仅允许 HTTP/2 的 WAF 策略拦截，并且返回的响应代码为 403，这意味着您没有足够的权限访问所请求的 URL。

希望本篇博文对您有所帮助！
