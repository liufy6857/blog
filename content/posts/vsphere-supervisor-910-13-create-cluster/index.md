---
title: "VMware vSphere Supervisor 9.1.0 部署_13_创建Supervisor集群"
date: 2026-10-25T20:29:13+08:00
categories:
  - "cloud-native"
tags: ["VMware", "Supervisor", "Kubernetes", "集群"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 13
---
## 1.安装vcf工具

### 1.1. 安装VCF-CLI

![图片](img_001.webp)

### 1.2. 安装VCF-CLI-plugins

> 离线安装VCF-CLI-plugins

![图片](img_002.webp)

### 1.3. VCF-CLI使用语法

```bash
# vcf context create --help,可查看全部信息
vcf context create --help

# vcf context create --endpoint=<Supervisor IP_or_hostname>
vcf context create --endpoint https://10.22.41.130 --insecure-skip-tls-verify --username administrator@vsphere.local
```

![图片](img_003.webp)

### 1.4. Kubernetes安装

```bash
curl -LO https://dl.k8s.io/release/v1.37.1/bin/linux/amd64/kubectl
chmod +x kubectl
mv kubectl /usr/bin/

# 校验安装
root@tanzu:/home/linux/Supervisor# kubectl version
Client Version: v1.37.1
Kustomize Version: v5.8.1
root@tanzu:/home/linux/Supervisor#
```

## 2.workload部署前的信息校验

### 2.1.查看可部署的virtualmachineclass

```bash
root@tanzu:/home/linux/Supervisor# kubectl get vmclass -n svc-tkg-vks
NAME                 CPU   MEMORY
best-effort-small    2     4Gi
best-effort-xsmall   2     2Gi
root@tanzu:/home/linux/Supervisor# 
```

### 2.2.查看存储策略

```bash
root@tanzu:/home/linux/Supervisor# kubectl get storageclass
NAME                               PROVISIONER              RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
tanzu-storage-policy               csi.vsphere.vmware.com   Delete          Immediate              true                   9h
tanzu-storage-policy-latebinding   csi.vsphere.vmware.com   Delete          WaitForFirstConsumer   true                   9h
vm-encryption-policy               csi.vsphere.vmware.com   Delete          Immediate              true                   9h
vm-encryption-policy-latebinding   csi.vsphere.vmware.com   Delete          WaitForFirstConsumer   true                   9h
root@tanzu:/home/linux/Supervisor# 
```

### 2.3.查看可部署的vkr版本

```bash
root@tanzu:/home/linux/Supervisor# vcf kubernetes-release get
  NAME                            VERSION                       TYPE  COMPATIBLE  ACTIVE
  v1.32.0---vmware.6-fips-vkr.2   v1.32.0+vmware.6-fips-vkr.2         True        True
  v1.32.10---vmware.1-fips-vkr.2  v1.32.10+vmware.1-fips-vkr.2        True        True
  v1.32.3---vmware.1-fips-vkr.2   v1.32.3+vmware.1-fips-vkr.2         True        True
  v1.32.7---vmware.3-fips-vkr.1   v1.32.7+vmware.3-fips-vkr.1         True        True
  v1.33.1---vmware.1-fips-vkr.2   v1.33.1+vmware.1-fips-vkr.2         True        True
  v1.33.3---vmware.1-fips-vkr.1   v1.33.3+vmware.1-fips-vkr.1         True        True
  v1.33.6---vmware.1-fips-vkr.2   v1.33.6+vmware.1-fips-vkr.2         True        True
  v1.34.1---vmware.1-vkr.4        v1.34.1+vmware.1-vkr.4              True        True
  v1.34.2---vmware.2-vkr.2        v1.34.2+vmware.2-vkr.2              True        True
  v1.34.8---vmware.1-vkr.1        v1.34.8+vmware.1-vkr.1              True        True
  v1.35.2---vmware.1-vkr.3        v1.35.2+vmware.1-vkr.3              True        True
  v1.35.5---vmware.1-vkr.1        v1.35.5+vmware.1-vkr.1              True        True
root@tanzu:/home/linux/Supervisor#
```

### 2.4. context list

```bash
root@tanzu:/home/linux/Supervisor# vcf context list
  NAME                   CURRENT  TYPE
  vcf9                   false    kubernetes
  vcf9:svc-cci-ns-9o1aa  false    kubernetes
  vcf9:svc-tkg-52qf0     false    kubernetes
  vcf9:svc-tkg-vks       true     kubernetes
  vcf9:svc-velero-1ux08  false    kubernetes

[i] Use '--wide' to view additional columns.
root@tanzu:/home/linux/Supervisor# 
root@tanzu:/home/linux/Supervisor# vcf context list --wide
  NAME                   CURRENT  TYPE        ENDPOINT                  KUBECONFIGPATH      KUBECONTEXT
  vcf9                   false    kubernetes  https://10.22.41.130:443  /root/.kube/config  vcf9
  vcf9:svc-cci-ns-9o1aa  false    kubernetes  https://10.22.41.130:443  /root/.kube/config  vcf9:svc-cci-ns-9o1aa
  vcf9:svc-tkg-52qf0     false    kubernetes  https://10.22.41.130:443  /root/.kube/config  vcf9:svc-tkg-52qf0
  vcf9:svc-tkg-vks       true     kubernetes  https://10.22.41.130:443  /root/.kube/config  vcf9:svc-tkg-vks
  vcf9:svc-velero-1ux08  false    kubernetes  https://10.22.41.130:443  /root/.kube/config  vcf9:svc-velero-1ux08
root@tanzu:/home/linux/Supervisor#
```

### 2.5. clusterclass查看

```bash
root@tanzu:/home/linux/Supervisor# kubectl get clusterclass
NAME                     VARIABLES READY   AGE
builtin-generic-v3.1.0   True              7h
builtin-generic-v3.2.0   True              7h
builtin-generic-v3.3.0   True              7h
root@tanzu:/home/linux/Supervisor# 

root@tanzu:/home/linux/Supervisor# kubectl get clusterclass -A
NAMESPACE                  NAME                     VARIABLES READY   AGE
svc-tkg-vks                builtin-generic-v3.1.0   True              7h2m
svc-tkg-vks                builtin-generic-v3.2.0   True              7h2m
svc-tkg-vks                builtin-generic-v3.3.0   True              7h2m
vmware-system-vks-public   builtin-generic-v3.1.0   True              9h
vmware-system-vks-public   builtin-generic-v3.2.0   True              9h
vmware-system-vks-public   builtin-generic-v3.3.0   True              9h
vmware-system-vks-public   builtin-generic-v3.4.0   True              9h
vmware-system-vks-public   builtin-generic-v3.5.0   True              9h
vmware-system-vks-public   builtin-generic-v3.6.0   True              9h
root@tanzu:/home/linux/Supervisor#
```

## 3.部署vkr集群

### 3.1. vkr集群yaml文件

- vks-1355-small.yaml

```yaml
# 声明使用的 Cluster API (CAPI) 的 API 版本
apiVersion: cluster.x-k8s.io/v1beta2
# 声明要创建的 Kubernetes 资源类型是一个“集群 (Cluster)”
kind: Cluster
# 包含该资源的元数据（基本信息）
metadata:
# 这是您要创建的工作负载集群的名称
  name: vks1355-lab
# 该集群将被部署在 vSphere Supervisor 上的哪个命名空间下
  namespace: svc-tkg-vks
# 详细的集群规格配置 (Specification)
spec:
# 定义集群内部的网络配置
  clusterNetwork:
# 配置 Pod 所在的网络段
    pods:
# 分配给集群内所有 Pod 内部通信使用的 IP 地址段
      cidrBlocks: ["192.168.0.0/16"]
# 配置 Kubernetes 服务 (Service) 所在的网络
    services:
# 分配给集群内部 Service 负载均衡使用的 IP 地址段
      cidrBlocks: ["10.96.0.0/12"]
# 集群内部 DNS 服务的本地域名后缀
    serviceDomain: cluster.local
# 集群的拓扑结构配置（即节点如何分布和生成）
  topology:
# 引用一个已有的集群模板 (ClusterClass)
    classRef:
# 使用 Tanzu 内置的通用 v3.6.0 模板
      name: builtin-generic-v3.6.0
# 该内置模板所在的系统级公共命名空间
      namespace: vmware-system-vks-public
# 要安装的 Kubernetes 的具体发行版本号 (VKR 版本)
    version: v1.35.5---vmware.1-vkr.1
# 控制平面（Master 节点）的配置
    controlPlane:
# 控制平面节点的数量
      replicas: 1
# 工作节点的配置
    workers:
# 节点部署列表（一个集群可以有多个不同规格的节点池）
      machineDeployments:
# 指定该节点组在模板中对应的内部类标识符
        - class: node-pool
# 给这个具体的节点池命名为 workers-node
          name: workers-node
# 该节点池中节点实例的数量
          replicas: 1
# 传递给上述集群模板的自定义环境变量
    variables:
# 虚拟机规格类
      - name: vmClass
# 变量值：使用规格 (small)
        value: best-effort-small
# 虚拟机存储策略
      - name: storageClass
# 变量值：使用名为 tanzu-storage-policy 的存储策略
        value: tanzu-storage-policy
```

### 3.2. 部署vkr集群

```bash
root@tanzu:/home/linux/Supervisor# kubectl apply -f vks-1355-small.yaml
cluster.cluster.x-k8s.io/vks1355-lab created
root@tanzu:/home/linux/Supervisor# 
root@tanzu:/home/linux/Supervisor#  kubectl get machines -n svc-tkg-vks
NAME                                         CLUSTER       NODE NAME                                    READY   AVAILABLE   UP-TO-DATE   PHASE     AGE   VERSION
vks1355-lab-68s8f-rfmcs                      vks1355-lab   vks1355-lab-68s8f-rfmcs                      True    True        True         Running   14d   v1.35.5+vmware.1
vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   vks1355-lab   vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   True    True        True         Running   14d   v1.35.5+vmware.1
root@tanzu:/home/linux/Supervisor#
root@tanzu:/home/linux/Supervisor# kubectl get machines -n svc-tkg-vks -l cluster.x-k8s.io/cluster-name=vks1355-lab -o wide
NAME                                         CLUSTER       NODE NAME                                    PROVIDER ID                                      READY   AVAILABLE   UP-TO-DATE   INTERNAL-IP   EXTERNAL-IP   OS-IMAGE                 PAUSED   PHASE     AGE   VERSION
vks1355-lab-68s8f-rfmcs                      vks1355-lab   vks1355-lab-68s8f-rfmcs                      vsphere://668c806b-0ed1-4c5e-ad0a-bed5314adeb9   True    True        True         10.22.40.15                 VMware Photon OS/Linux   False    Running   14d   v1.35.5+vmware.1
vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   vks1355-lab   vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   vsphere://580b51bf-daf6-47fb-863c-6b84c4186e3b   True    True        True         10.22.40.13                 VMware Photon OS/Linux   False    Running   14d   v1.35.5+vmware.1
root@tanzu:/home/linux/Supervisor#
```

![图片](img_004.webp)

### 3.3. 获取登录vkr的kubeconfig

- 获取vks集群的secret信息

```bash
root@tanzu:/home/linux/Supervisor# kubectl --context vcf9:svc-tkg-vks -n svc-tkg-vks get secret
NAME                                                 TYPE                                  DATA   AGE
cluster-autoscaler-secret                            kubernetes.io/service-account-token   3      16d
vks1355-lab-68s8f-rfmcs                              cluster.x-k8s.io/secret               2      14d
vks1355-lab-antrea-data-values-internal              Opaque                                1      14d
vks1355-lab-auth-svc-cert                            kubernetes.io/tls                     3      14d
vks1355-lab-ca                                       cluster.x-k8s.io/secret               2      14d
vks1355-lab-control-plane-machine-agent-conf         Opaque                                1      14d
vks1355-lab-encryption                               Opaque                                1      14d
vks1355-lab-encryption-config                        Opaque                                1      14d
vks1355-lab-etcd                                     cluster.x-k8s.io/secret               2      14d
vks1355-lab-extensions-ca                            kubernetes.io/tls                     3      14d
vks1355-lab-gateway-api-package                      clusterbootstrap-secret               0      14d
vks1355-lab-guest-cluster-auth-service-data-values   Opaque                                1      14d
vks1355-lab-kapp-controller-data-values              Opaque                                2      14d
vks1355-lab-kubeconfig                               cluster.x-k8s.io/secret               1      14d
vks1355-lab-ma-token                                 Opaque                                2      14d
vks1355-lab-metrics-server-package                   clusterbootstrap-secret               0      14d
vks1355-lab-pinniped-package                         clusterbootstrap-secret               1      14d
vks1355-lab-proxy                                    cluster.x-k8s.io/secret               2      14d
vks1355-lab-sa                                       cluster.x-k8s.io/secret               2      14d
vks1355-lab-secretgen-controller-package             clusterbootstrap-secret               1      14d
vks1355-lab-ssh                                      kubernetes.io/ssh-auth                1      14d
vks1355-lab-ssh-password                             Opaque                                1      14d
vks1355-lab-ssh-password-hashed                      Opaque                                1      14d
vks1355-lab-vblg5-ccm-secret                         kubernetes.io/service-account-token   3      14d
vks1355-lab-vblg5-pvbackupdriver-secret              kubernetes.io/service-account-token   3      14d
vks1355-lab-vblg5-pvcsi-secret                       kubernetes.io/service-account-token   3      14d
vks1355-lab-vsphere-cpi-data-values                  Opaque                                1      14d
vks1355-lab-vsphere-pv-csi-data-values               Opaque                                1      14d
vks1355-lab-workers-node-d7qp9-8klxm-wjzgb           cluster.x-k8s.io/secret               2      14d
vks1355-lab-workers-node-machine-agent-conf          Opaque                                1      14d
root@tanzu:/home/linux/Supervisor#
```

- 获取vks集群的kubeconfig信息

```bash
root@tanzu:/home/linux/Supervisor# kubectl --context vcf9:svc-tkg-vks -n svc-tkg-vks get secret  vks1355-lab-kubeconfig -o jsonpath='{.data.value}' |  base64 -d
apiVersion: v1
clusters:
- cluster:
    certificate-authority-data:   xxxxxxxxxxxxxxxxx
    server: https://10.22.41.135:6443
  name: vks1355-lab
contexts:
- context:
    cluster: vks1355-lab
    user: vks1355-lab-admin
  name: vks1355-lab-admin@vks1355-lab
current-context: vks1355-lab-admin@vks1355-lab
kind: Config
users:
- name: vks1355-lab-admin
  user:
    client-certificate-data:  xxxxxxxxxxxxxxxxx
    client-key-data:  xxxxxxxxxxxxxxxxx
root@tanzu:/home/linux/Supervisor#
```

- 导出vks集群的kubeconfig信息

```
root@tanzu:/home/linux/Supervisor# kubectl --context vcf9:svc-tkg-vks -n svc-tkg-vks get secret  vks1355-lab-kubeconfig -o jsonpath='{.data.value}' |  base64 -d > ./svc-tkg-vks.admin.kubeconfig

root@tanzu:/home/linux/Supervisor# ls -l
total 16
drwxr-xr-x 2 root root 4096 Oct  8 12:40 nginx
-rw-r--r-- 1 root root 5560 Oct 10 13:37 svc-tkg-vks.admin.kubeconfig
-rw-r--r-- 1 root root 2252 Oct  8 13:19 vks-1355-small.yaml
root@tanzu:/home/linux/Supervisor#
```

### 3.4. 查看VKR节点容器运行状态

```bash
root@tanzu:/home/linux/Supervisor# kubectl --kubeconfig ./svc-tkg-vks.admin.kubeconfig get nodes -o wide
NAME                                         STATUS   ROLES           AGE   VERSION            INTERNAL-IP   EXTERNAL-IP   OS-IMAGE                 KERNEL-VERSION   CONTAINER-RUNTIME
vks1355-lab-68s8f-rfmcs                      Ready    control-plane   31m   v1.35.5+vmware.1   10.22.40.15   <none>        VMware Photon OS/Linux   6.1.170-1.ph5    containerd://2.2.3+vmware.2-fips
vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   Ready    <none>          26m   v1.35.5+vmware.1   10.22.40.13   <none>        VMware Photon OS/Linux   6.1.170-1.ph5    containerd://2.2.3+vmware.2-fips
root@tanzu:/home/linux/Supervisor# kubectl --kubeconfig ./svc-tkg-vks.admin.kubeconfig get pods -A
NAMESPACE                      NAME                                              READY   STATUS    RESTARTS      AGE
kube-system                    antrea-agent-pgx6p                                2/2     Running   0             25m
kube-system                    antrea-agent-wt84n                                2/2     Running   0             25m
kube-system                    antrea-controller-5b57c8cd9c-c9lfh                1/1     Running   0             25m
kube-system                    coredns-c54cf9985-ccbl6                           1/1     Running   0             24m
kube-system                    coredns-c54cf9985-hr22c                           1/1     Running   0             29m
kube-system                    etcd-vks1355-lab-68s8f-rfmcs                      1/1     Running   0             31m
kube-system                    kube-apiserver-vks1355-lab-68s8f-rfmcs            1/1     Running   0             31m
kube-system                    kube-controller-manager-vks1355-lab-68s8f-rfmcs   1/1     Running   0             31m
kube-system                    kube-proxy-rq6tw                                  1/1     Running   0             26m
kube-system                    kube-proxy-smwld                                  1/1     Running   0             31m
kube-system                    kube-scheduler-vks1355-lab-68s8f-rfmcs            1/1     Running   0             31m
kube-system                    metrics-server-587fc6c4db-xp445                   1/1     Running   0             26m
kube-system                    snapshot-controller-66bd659df9-fdmj9              1/1     Running   0             26m
secretgen-controller           secretgen-controller-57546f9594-m2m94             1/1     Running   0             26m
tkg-system                     kapp-controller-5b99f8d5cf-fxdws                  2/2     Running   0             28m
vmware-system-auth             guest-cluster-auth-svc-4rh99                      1/1     Running   0             24m
vmware-system-cloud-provider   guest-cluster-cloud-provider-56cc56f69f-x995m     1/1     Running   0             26m
vmware-system-csi              vsphere-csi-controller-8599848655-wxf5h           7/7     Running   0             26m
vmware-system-csi              vsphere-csi-node-255kb                            3/3     Running   1 (26m ago)   26m
vmware-system-csi              vsphere-csi-node-qfxvd                            3/3     Running   5 (24m ago)   26m
root@tanzu:/home/linux/Supervisor#
```

### 3.5. 合并kubeconfig文件

```bash
# 配置合并
root@tanzu:/home/linux/Supervisor# cp ~/.kube/config ~/.kube/config.bak
root@tanzu:/home/linux/Supervisor# ls -lh ./svc-tkg-vks.admin.kubeconfig
-rw-r--r-- 1 root root 5.5K Oct 10 13:37 ./svc-tkg-vks.admin.kubeconfig
root@tanzu:/home/linux/Supervisor# export KUBECONFIG=~/.kube/config:$(pwd)/svc-tkg-vks.admin.kubeconfig
root@tanzu:/home/linux/Supervisor# kubectl config view --flatten > ~/.kube/config.merged

root@tanzu:/home/linux/Supervisor#
root@tanzu:/home/linux/Supervisor# ls ~/.kube/
cache  config  config.bak  config.merged
root@tanzu:/home/linux/Supervisor# ~/.kube/
-bash: /root/.kube/: Is a directory
root@tanzu:/home/linux/Supervisor#
root@tanzu:/home/linux/Supervisor# ls
nginx  svc-tkg-vks.admin.kubeconfig  vks-1355-small.yaml
root@tanzu:/home/linux/Supervisor# cd ~/.kube/
root@tanzu:~/.kube#
root@tanzu:~/.kube# ls
cache  config  config.bak  config.merged
root@tanzu:~/.kube# diff config config.bak
root@tanzu:~/.kube# rm -fr config
root@tanzu:~/.kube# mv config.merged config
root@tanzu:~/.kube# chmod 600 config
root@tanzu:~/.kube# 

# 校验合并后的配置
root@tanzu:~/.kube# kubectl config get-contexts
CURRENT   NAME                            CLUSTER             AUTHINFO                                        NAMESPACE
          vcf9                            vcf9:10.22.41.130   vcf9:administrator@vsphere.local@10.22.41.130
*         vcf9:svc-cci-ns-9o1aa           vcf9:10.22.41.130   vcf9:administrator@vsphere.local@10.22.41.130   svc-cci-ns-9o1aa
          vcf9:svc-tkg-52qf0              vcf9:10.22.41.130   vcf9:administrator@vsphere.local@10.22.41.130   svc-tkg-52qf0
          vcf9:svc-tkg-vks                vcf9:10.22.41.130   vcf9:administrator@vsphere.local@10.22.41.130   svc-tkg-vks
          vcf9:svc-velero-1ux08           vcf9:10.22.41.130   vcf9:administrator@vsphere.local@10.22.41.130   svc-velero-1ux08
          vks1355-lab-admin@vks1355-lab   vks1355-lab         vks1355-lab-admin
root@tanzu:~/.kube#
```
