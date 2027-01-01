---
title: "使用 Cert-Manager 和 HashiCorp Vault 在 TKGS 上配置 Secure Ingress"
date: 2023-07-17T07:22:07Z
lastmod: 2023-07-17T07:22:07Z
categories:
  - "cloud-native"
tags: ["VMware", "NSX", "Kubernetes", "Tanzu", "TKGS", "安全"]
---

## 概述

在这篇博文中，我将向大家演示如何使用 VMware NSX ALB (Avi) Kubernetes Operator (AKO) 为 Tanzu 工作负载配置 HTTPS 第 7 层 Ingress。Ingress 是一种 Kubernetes 资源，允许用户为其基于 HTTP/HTTPS 的后端服务定义第 7 层路由规则和/或负载均衡选项。显然，HTTPS 是生产工作负载的首选方式，因为它通过 HTTP 流量加密提供了 SSL 安全层，同时还通过证书实现了身份验证和信任建立。

HTTPS 提供隐私性、完整性和身份识别，这是通过使用 SSL 证书来实现的，这些证书确保发送方和接收方均为合法实体，并且正在进行的双向通信在传输过程中未被篡改。通信的合法性通过证书进行验证和保证，为此，需要 HTTPS 的 Ingress 端点需要使用证书颁发机构（CA）服务，该服务负责在 Kubernetes 集群内分发和管理 SSL 证书。

Cert-manager 是一个用于在 Kubernetes 中管理 X.509 证书的开源项目，cert-manager 将证书和证书签发者（Issuer）作为资源类型添加到 Kubernetes 集群中，并简化了获取、续订和使用这些证书的过程。除了专用 PKI 之外，它还可以从各种受支持的签发者颁发证书。在我的实验环境中，我将使用 HashiCorp Vault 作为我的 PKI 引擎和证书颁发机构（CA）。证书颁发机构是验证、签署并生成数字世界中被称为证书的身份凭证的实体，探讨 CA 的具体工作原理超出了本博文的范围，但在线上有足够的资源来解释 CA 的工作原理。

## 工作原理

下图非常简略地展示了 cert-manager 如何与请求证书的 Kubernetes 资源（在我的示例中为需要 HTTPS 访问的 Ingress 资源）以及外部签发者（CA，在我的实验环境中是运行在 Tanzu Kubernetes 集群内的 HashiCorp Vault Pod）进行交互。

![图片](img_001.webp)

上述工作流程可总结如下：

1. 某 Kubernetes 资源（Ingress）需要证书。
2. Cert-manager 将证书请求发送给签发者（Vault）。
3. 签发者对请求进行验证和身份核实，然后生成/签署所请求的证书，并将其返回给 cert-manager。
4. Cert-Manager 随后将新签署的证书存储为 Kubernetes Secret。
5. Ingress 资源在 Ingress YAML 中的 TLS 配置下引用上述 Secret。

## 实验环境清单

关于软件版本，我使用了以下环境：

-
  - VMware ESXi 8.0U1
  - vCenter Server 版本 8.0U1
  - VMware NSX ALB (Avi) 22.1.3 以及 AKO 版本 1.10.1
  - TrueNAS 12.0-U7，用于向 ESXi 主机调配 NFS 数据存储。
  - VyOS 1.3，用作实验室骨干路由器和 DHCP 服务器。
  - Windows Server 2019，用作 DNS 服务器。
  - Windows 10 Pro，用作访问 UI 的管理主机。

关于虚拟主机和设备的配置规格，我使用了以下参数：

-
  - 6 台 ESXi 主机，每台配置 12 个 vCPU、2 张网卡和 128 GB 内存。
  - vCenter Server Appliance 配置 2 个 vCPU 和 24 GB 内存。

## 部署工作流

- 将 Vault 部署为本地 CA 和 PKI 引擎。
- 部署并配置 cert-manager。
- 配置并验证安全 Ingress 资源。

## 将 Vault 部署为本地 CA 和 PKI 引擎

### 步骤 1：部署 Vault Helm Chart

以下步骤已根据我的实验环境进行了调整，参考信息可以在 [HashiCorp 网站](https://developer.hashicorp.com/vault/tutorials/kubernetes/kubernetes-cert-manager)上找到。

我将通过 Helm 在 Tanzu 集群中部署 Vault，如果您尚未安装 Helm，请在线查阅如何安装 Helm。安装 Helm 后，您可以按如下方式使用 Vault Helm Chart 部署 Vault：

```
helm repo add hashicorp https://helm.releases.hashicorp.com
helm repo update
helm install vault hashicorp/vault --set "injector.enabled=false"
```

上述命令将在 default 命名空间下创建 Pod vault-0，如果它处于 Pending 状态，可能是因为没有可供 Vault Pod 使用的持久卷（Persistent Volume）。Vault 部署包含一个名为 data-vault-0 的 PV Claim，可能需要对其进行修改以匹配您在 Kubernetes 集群中使用的 CSI。在我的环境中，我使用的是 vSphere 8 上的 Tanzu Kubernetes Services，因此我使用 vSphere CSI 来置备持久卷，所以我需要将默认的 data-vault-0 Claim 替换为以下内容：

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  labels:
    app.kubernetes.io/instance: vault
    app.kubernetes.io/name: vault
    component: server
  name: data-vault-0
  namespace: default
spec:
  accessModes:
  - ReadWriteOnce
  storageClassName: zonal-sp
  resources:
    requests:
      storage: 10Gi
```

当然，您需要根据自己的 CSI 驱动程序和存储策略对上述内容进行修改。

### 步骤 2：初始化并解封 Vault

默认情况下，Vault Pod 会被部署并处于运行状态，但并未处于 Ready 状态。这是因为 Vault 需要先进行初始化并解封（unseal），请按相同顺序运行以下命令来初始化并解封 Vault：

```
kubectl exec vault-0 -- vault operator init -key-shares=1 -key-threshold=1 -format=json > init-keys.json
VAULT_UNSEAL_KEY=$(cat init-keys.json | jq -r ".unseal_keys_b64[]")
kubectl exec vault-0 -- vault operator unseal $VAULT_UNSEAL_KEY
VAULT_ROOT_TOKEN=$(cat init-keys.json | jq -r ".root_token")
kubectl exec vault-0 -- vault login $VAULT_ROOT_TOKEN
```

应用上述命令后，您的 vault-0 Pod 应处于 Ready 且 Running 的状态

![图片](img_002.webp)

Vault 还会创建一个 ClusterIP 服务，其他服务（例如 cert-manager）可以使用该服务与其交互以请求证书，可通过以下方式验证该 ClusterIP 服务：

![图片](img_003.webp)

### 步骤 3：配置 PKI 机密引擎

在此步骤中，我们将在 Vault 中配置公钥基础结构（PKI）引擎，该引擎负责动态生成 X.509 证书。这样，各项服务无需经过生成私钥和 CSR、提交给 CA 并等待验证和签名过程完成这一常见的繁琐手动流程，即可直接获取证书。

在 vault-0 Pod 上启动交互式 Shell 会话

```
kubectl exec --stdin=true --tty=true vault-0 -- /bin/sh
```

进入 vault-0 Pod 的 Shell 后，根据您的环境修改以下命令，然后复制并粘贴运行

```
vault secrets enable pki
vault secrets tune -max-lease-ttl=8760h pki
vault write pki/root/generate/internal \
    common_name=nsxbaas.homelab \
    ttl=8760h

vault write pki/config/urls \
    issuing_certificates="http://vault.default:8200/v1/pki/ca" \
    crl_distribution_points="http://vault.default:8200/v1/pki/crl"

vault write pki/roles/nsxbaas-dot-homelab \
    allowed_domains=nsxbaas.homelab \
    allow_subdomains=true \
    max_ttl=72h

vault policy write pki - <<EOF
path "pki*"                        { capabilities = ["read", "list"] }
path "pki/sign/nsxbaas-dot-homelab"    { capabilities = ["create", "update"] }
path "pki/issue/nsxbaas-dot-homelab"   { capabilities = ["create"] }
EOF

vault write auth/kubernetes/role/issuer \
    bound_service_account_names=issuer \
    bound_service_account_namespaces="*" \
    policies=pki \
    ttl=20m

vault auth enable kubernetes
vault write auth/kubernetes/config \
    kubernetes_host="https://$KUBERNETES_PORT_443_TCP_ADDR:443"
```

使用 exit 命令退出 vault-0 交互式 Shell。至此，我们已将 Vault 配置为本地 CA 和 PKI 引擎，用以处理 cert-manager 发送给 Vault API 的证书请求。

## 部署和配置 cert-manager

### 步骤 1：部署 Cert Manager

由于我使用的是 VMware Tanzu Kubernetes Grid Services (TKGS)，因此我需要从 VMware 软件包存储库部署 cert-manager，而不是从 cert-manager 开源项目或 GitHub 部署。要在 Tanzu 集群中部署 cert-manager，我们需要登录到 Tanzu 集群：

```
kubectl vsphere login --vsphere-username administrator@vsphere.local --server=https://192.168.26.51 --insecure-skip-tls-verify --tanzu-kubernetes-cluster-namespace stretched-homelab --tanzu-kubernetes-cluster-name zonal-cluster01
```

登录后，创建一个包含以下内容的 YAML 文件，然后将其应用到集群

```yaml
apiVersion: packaging.carvel.dev/v1alpha1
kind: PackageRepository
metadata:
  name: tanzu-standard
  namespace: tkg-system
spec:
  fetch:
    imgpkgBundle:
      image: projects.registry.vmware.com/tkg/packages/standard/repo:v1.6.0
```

这会将 VMware 软件包存储库添加到您的集群中，我们可以从该存储库向集群部署服务（例如 cert-manager）。如果存储库添加成功，其状态应为 Reconcile Succeeded

![图片](img_004.webp)

此时，创建一个 YAML 文件，将以下内容粘贴进去并应用到您的集群

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: cert-manager-sa
  namespace: tkg-system
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: admin
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: cluster-admin
subjects:
  - kind: ServiceAccount
    name: cert-manager-sa
    namespace: tkg-system
---
apiVersion: packaging.carvel.dev/v1alpha1
kind: PackageInstall
metadata:
  name: cert-manager
  namespace: tkg-system
spec:
  serviceAccountName: cert-manager-sa
  packageRef:
    refName: cert-manager.tanzu.vmware.com
    versionSelection:
      constraints: 1.7.2+vmware.1-tkg.1
  values:
  - secretRef:
      name: cert-manager-data-values
---
apiVersion: v1
kind: Secret
metadata:
  name: cert-manager-data-values
  namespace: tkg-system
stringData:
  values.yml: |
    ---
    namespace: cert-manager
```

以上是 cert-manager 的部署 YAML，如果一切正常，cert-manager 命名空间内的所有 Pod 都应处于 Running 状态

![图片](img_005.webp)

### 步骤 2：配置签发机构并生成证书

签发机构（Issuer）是一种代表证书颁发机构（CA）的资源，能够响应证书签名请求（CSR）对证书进行签名。Cert-manager 支持不同类型的 Issuer，但在我的环境中，我将使用 Vault 作为 cert-manager 的 Issuer。Issuer 将与 Vault 证书生成端点交互，并在创建证书时被调用。在上述章节的步骤 3 中，我们配[置](https://developer.hashicorp.com/vault/tutorials/kubernetes/kubernetes-cert-manager#configure-kubernetes-authentication)了 Vault 的 Kubernetes 身份验证，其中名为 issuer 的 Kubernetes 服务账户被授予了访问证书生成端点的名为 pki 的策略。

在将要请求证书的资源所在的命名空间中创建一个名为 issuer 的 ServiceAccount。在我的实验环境中，我将在名为 microservices 的命名空间下部署 Ingress 资源

```
kubectl create serviceaccount issuer -n microservices
```

在 Kubernetes 1.23 中，该 ServiceAccount 会自动生成 Issuer 所需的 Secret，使用以下命令获取该 Secret：

![图片](img_006.webp)

记下上面高亮显示的 Secret 名称，并创建以下 YAML 以便为我们的 cert-manager 定义 Vault Issuer

```yaml
apiVersion: cert-manager.io/v1
kind: Issuer
metadata:
  name: vault-issuer
  namespace: microservices
spec:
  vault:
    server: http://vault.default:8200
    path: pki/sign/nsxbaas-dot-homelab
    auth:
      kubernetes:
        mountPath: /v1/auth/kubernetes
        role: issuer
        secretRef:
          name: issuer-token-wxgr5
          key: token
```

可以通过如下所示验证 Issuer

![图片](img_007.webp)

接下来，我们需要创建一个 Kubernetes Certificate 资源，该资源将通过配置好的 Issuer 实际向 Vault 请求证书。该证书的名称也将被定义并在稍后创建的 Ingress 中引用，以便我们的 Ingress 可以使用 Vault 返回给 cert-manager 的生成证书。如前所述，返回的证书也将存储在一个 Secret 中。

为了定义 Certificate 资源，我使用了以下 YAML

```yaml
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: onlineshop-ingress-secret
  namespace: microservices
spec:
  secretName: onlineshop-ingress-secret
  issuerRef:
    name: vault-issuer
  commonName: onlineshop.zonal.nsxbaas.homelab
  dnsNames:
  - onlineshop.zonal.nsxbaas.homelab
```

通用名称（Common Name）和 DNS 名称属于配置的 Vault 端点允许域内的名称，我们在前面的 <em><strong>configure</strong></em> <em><strong>pki secret engine</strong></em> 章节中对其进行了配置。

应用上述 YAML，如果一切顺利，你应该会看到证书已成功签发

![图片](img_008.webp)

![图片](img_009.webp)

## 配置并验证安全 Ingress 资源

在本篇博文的最后一部分中，我将为已部署的演示微服务应用程序配置一个 Ingress 资源（基于 NSX ALB AKO 1.10.1）。该 Ingress 资源将公开托管在 microservices 命名空间下一个 Pod 内的网页，并通过名为 frontend 的 ClusterIP 服务进行暴露

![图片](img_010.webp)

这是我的 Ingress 资源 YAML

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
    # the secret name below must match the certificate we created earlier in which cert-manager stored the issued certificate from Vault issuer. 
    secretName: onlineshop-ingress-secret
```

随后我应用了上述 YAML，我的 Ingress 已成功置备，请注意端口列表中添加了端口 443，表明该 Ingress 接受 SSL 连接

![图片](img_011.webp)

要验证 Ingress HTTPS 访问，请在 Web 浏览器中导航至 https://onlineshop.zonal.nsxbaas.homelabe

![图片](img_012.webp)

虽然显示的是荷兰语，但这条消息对你来说应该很眼熟，因为当你尝试访问安全的 HTTPS 网站但浏览器无法验证证书颁发者时，就会收到这种标准提示。这符合预期，因为我尚未将 Vault 的根 CA 证书添加到 Web 浏览器中。不过，该消息表明我们的 Ingress 已向 Web 浏览器提供了一个证书，让我们导出此证书并进一步检查。对于 Chrome，点击 URL 左上角的消息，检查证书详细信息并点击“导出（Export）”

![图片](img_013.webp)

随后我将该证书上传到一台 Linux 机器上，并运行了以下命令

```
openssl x509 -in onlineshop.zonal.nsxbaas.homelab.crt -text -noout
```

![图片](img_014.webp)

高亮显示的部分展示了与证书通用名称、DNS 名称以及我们 Vault Issuer 相关的详细信息。

![图片](img_015.webp)

希望你觉得这篇博文对你有所帮助！
