---
title: "Kubernetes PV/PVC 性能比较"
date: 2020-10-31T00:21:43+08:00
lastmod: 2020-10-31T10:02:43+08:00
categories:
  - "cloud-native"
tags: ["VMware", "Kubernetes", "存储", "PV", "PVC", "StorageClass", "性能"]
---

*（原文此处配图已在源站失效）*

如果正在运行Kubernetes，则可能会使用或想要使用卷进行块[存储](https://kubernetes.io/docs/concepts/storage/#types-of-volumes)通过动态配置。最大的难题是为的集群选择正确的存储技术。没有简单的答案或单一测试，它可以告诉什么是市场上最好的技术。实际上，这很大程度上取决于要运行的工作负载的类型。对于裸机集群，与公共云托管的k8s集群相比，需要选择正确的选项，并将其集成在自己的硬件上。由AKS，EKS或GKE提供的由公有云管理的k8s带有块存储开箱即用，但这并不意味着它是最佳选择。在许多情况下，默认公共云存储类的故障转移时间花费的时间太长。例如，在附加了Pod的Pod的AWS EBS中测试失败的VM超过[5分钟](https://blog.rook.io/run-your-own-high-performance-ebs-wherever-kubernetes-runs-798a136bd808)在另一个节点上重新联机。因此，像Portworx或OpenEBS这样的云原生存储正在尝试解决此类问题。

我的目标是采用Kubernetes可用的最常见的存储解决方案，并准备基本的性能比较。使用以下后端在Azure AKS上执行所有测试：

- AKS 原生存储类 (native) - Azure native premium
- AWS 云硬盘 (pass through)—带有附加的Azure托管磁盘的Azure hostPath
- cStore 管理的 OpenEBS
- Portworx
- Heketi 管理的 Gluster
- Rook 管理的 Cook
- OpenEBS MayaStor
- Longhorn

现在，让我们介绍每个存储后端及其安装说明，然后我们将介绍所使用的AKS测试群集环境，并在最后显示结果。

## 存储部署

本节介绍测试中使用的存储解决方案。它描述了安装过程以及每种解决方案的优点/缺点。

截至2019年1月，CNCF的存储格局和解决方案已更改。在存储的旗帜下，它已从30个解决方案增长到45个解决方案，同时还对公共云集成（如AWS EBS，Google永久磁盘或Azure磁盘存储）进行了治理扩展。一些新解决方案像Alluxio一样，更侧重于分布式文件系统或对象存储。我最初的目标，并且仍然是相同的，是评估块存储选项。让我们重新查看原始列表。

GlusterFS Heketi在性能结果上排名倒数第二，它的改进为零，并且大多数情况下是一个沉寂的项目（Heketi作为REST协调器而不是GlusterFS本身）。如果查看他们的官方GitHub，您会发现他们将其置于接近维护模式，并且云本地存储功能没有任何更新。

根据GIGAOM 2020[报告，](https://gigaom.com/report/gigaom-radar-for-data-storage-for-kubernetes/) PortWorx仍然是Kubernetes的顶级商业存储解决方案。但是，从性能的角度来看，2.0版和2.5版之间的发行说明中并未对技术或体系结构进行重大更改。

最好的开源存储，通过Rook精心策划的CEPH，发布了2个新版本，并推出了一个新的CEPH版本，称为Octopus。Octopus对缓存机制进行了一些优化，并使用了更现代的内核接口（请参阅官方[页面上的更多内容](https://docs.ceph.com/docs/master/releases/octopus/#rbd-block-storage)）。

唯一的主要体系结构更改发生在OpenEBS中，它引入了一个称为MayaStor的新后端。这个后端看起来非常有前途。

我还从社区收到了很多关于为什么我不测试Rancher的Longhorn的反馈。因此，我决定增加我的范围。

我评估了Longhorn和OpenEBS MayaStor，并将其结果与PortWorx，CEPH，GlusterFS和本机Azure PVC的先前结果进行了比较。以下小节介绍了添加到现有测试套件中的存储解决方案。它还描述了安装过程以及每种解决方案的优点/缺点。

### Azure 原生存储类

之所以选择该存储类，是为了获得所有测试的基准。此存储类<strong>应</strong>提供最佳性能。Azure动态创建托管磁盘，并将其映射到具有k8s作为Pod卷的VM。

无需使用任何特殊功能。设置新的AKS群集时，将自动预定义2个存储类，分别称为“默认”和“托管-高级”。高级存储类（managed-premium SC）使用基于SSD的高性能和低延迟磁盘。

```bash
$ kubectl get storageclasses
NAME                PROVISIONER                AGE
default (default)   kubernetes.io/azure-disk   8m
managed-premium     kubernetes.io/azure-disk   8m

$ kubectl get pvc
NAME              STATUS    VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS      AGE
dbench-pv-claim   Bound     pvc-e7bd34a4-1dbd-11e9-8726-ae508476e8ad   1000Gi     RWO            managed-premium   10s

$ kubectl get po
NAME           READY     STATUS              RESTARTS   AGE
dbench-w7nqf   0/1       ContainerCreating   0          29s
```

<strong>好处</strong>

- 傻瓜式开箱即用

<strong>缺点</strong>

- 故障转移情况下非常慢-有时需要将近10分钟才能将卷重新连接到其他节点上的Pod。

### OpenEBS

OpenEBS 是一个全新的概念。它代表了新的[容器附加存储](https://docs.openebs.io/docs/next/conceptscas.html#advantages-of-cas)（CAS）概念，其中是单个基于微服务的存储控制器和多个基于微服务的存储副本。它与Portworx一起属于云本机存储类别。

它是完全开源的，目前提供2个后端-Jiva和cStor。我从Jiva开始，然后切换到cStor。cStor进行了一些改进，因为控制器及其副本部署在单个名称空间（安装openebs的名称空间）中，或者它使用原始磁盘而不是格式化分区。每个k8s卷都有其自己的存储控制器，该存储可以在节点上可用存储容量的允许范围内扩展。

<strong><em>如何在AKS上获取它？</em></strong>

在AKS上安装非常容易。

1. 我必须连接到所有k8s节点的控制台并安装iSCSI，因为它使用iSCSI协议在Pod和存储控制器与k8s节点之间进行连接。

> <em>apt-get update</em>
> <em>apt install -y open-iscsi</em>

2.然后，我将单个YAML定义应用于我的k8s集群

> <em>kubectl apply -f</em> https://openebs.github.io/charts/openebs-operator-0.8.0.yaml

3.下一步，OpenEBS控制器在底层节点发现了我所有的磁盘。但是我必须手动确定附加的附加AWS托管磁盘。

```bash
kubectl get disk
NAME                                      AGE
disk-184d99015253054c48c4aa3f17d137b1     5m
disk-2f6bced7ba9b2be230ca5138fd0b07f1     5m
disk-806d3e77dd2e38f188fdaf9c46020bdc     5m
```

4.然后，我将这些磁盘添加到标准StorageClass引用的自定义k8s资源StoragePoolClaim中。

---

```bash
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: openebs-custom
  annotations:
    openebs.io/cas-type: cstor
    cas.openebs.io/config: |
      - name: StoragePoolClaim
        value: "cstor-disk"

provisioner: openebs.io/provisioner-iscsi
---

apiVersion: openebs.io/v1alpha1
kind: StoragePoolClaim
metadata:
  name: cstor-disk
spec:
  name: cstor-disk
  type: disk
  maxPools: 3
  poolSpec:
    poolType: striped
  disks:
    diskList:
    - disk-2f6bced7ba9b2be230ca5138fd0b07f1
    - disk-806d3e77dd2e38f188fdaf9c46020bdc
    - disk-184d99015253054c48c4aa3f17d137b1
```

完成这些步骤后，我便能够通过k8s PVC动态地配置新卷。

<strong>好处</strong>

- 开源的
- Maya在资源使用可视化方面做得很好。可以轻松地在k8s集群中部署多个服务，并轻松设置监视和日志记录以收集集群的所有重要方面。这是调试的理想工具。
- CAS概念 – 我真的很喜欢容器存储背后的想法，应该是未来趋势。
- OpenEBS的社区—非常活跃

<strong>缺点</strong>

- 不成熟 - OpenEBS是一个相当新的项目，尚未达到稳定版本。核心团队仍在进行后端优化，这将在接下来的几个月中显着提高性能。
- Kubelet和存储控制器之间的iSCSI连接由k8s服务实现，这在某些覆盖网络CNI插件（例如Tungsten Fabric）中可能是一个问题。
- 需要在Kubernetes节点上安装其他软件（iSCSI），这使其在托管Kubernetes集群的情况下不切实际。

注意：OpenEBS团队在那里调整了我的测试用例场景https://github.com/kmova/openebs/tree/fio-perf-tests/k8s/demo/dbench

### Portworx

Portworx是为kubernetes设计的另一种容器本机存储，专注于高度分布式的环境。它是主机可寻址的存储，其中每个卷都直接映射到其连接的主机。它提供基于应用程序I / O类型的自动调整。[那里有](https://portworx.com/makes-portworx-unique/)更多信息。不幸的是，它是此博客中唯一的存储解决方案，它不是开源的。但是，它免费提供3个节点试用版。

<strong>如何在AKS上安装它？</strong>

在AKS上安装也非常容易。我使用了可在其[网站上](https://docs.portworx.com/portworx-install-with-kubernetes/cloud/azure/aks/2-deploy-px/#generate-the-specs)找到的Kubernetes spec生成器。

1. 我选择了Portworx托管的etcd来简化设置，并填充了k8s 1.11.4版本。
2. 我必须将数据网络接口修改为azure0，因为我使用的是具有高级联网功能的Azure cni。否则，Portworx将使用来自docker bridge的IP地址而不是VM接口。
3. 最后一步，网站生成器向我提供了渲染的k8s YAML清单以应用于我的集群。
4. 引导后，我在每个k8s节点上运行了Portworx Pod

```bash
root@aks-agentpool-20273348-0:~# kubectl get pods -o wide -n kube-system -l name=portworx
NAME             READY     STATUS    RESTARTS   AGE       IP          NODE                       NOMINATED NODE
portworx-g9csq   1/1       Running   0          14m       10.0.1.66   aks-agentpool-20273348-2   <none>
portworx-nt2lq   1/1       Running   0          14m       10.0.1.4    aks-agentpool-20273348-0   <none>
portworx-wcjnx   1/1       Running   0          14m       10.0.1.35   aks-agentpool-20273348-1   <none>
```

我创建了具有高优先级和3个副本的存储类，然后可以配置k8s pvc。

```bash
root@aks-agentpool-20273348-0:~# kubectl get storageclass -o yaml portworx-sc
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  creationTimestamp: 2019-01-28T21:10:28Z
  name: portworx-sc
  resourceVersion: "55332"
  selfLink: /apis/storage.k8s.io/v1/storageclasses/portworx-sc
  uid: 23455e40-2341-11e9-bfcb-a23b1ec87092
parameters:
  priority_io: high
  repl: "3"
provisioner: kubernetes.io/portworx-volume
reclaimPolicy: Delete
volumeBindingMode: Immediate
```

<strong>好处</strong>

- 易于部署-具有详细配置的网站配置器。
- AKS集群的配置器，不需要任何其他步骤，如ceph或glusterfs。
- 云原生存储-它可以在硬件集群和公共云上运行。
- 存储感知的服务等级（COS）和应用感知的I / O调整

<strong>缺点</strong>

- 封闭源—专有供应商解决方案。

### GlusterFS Heketi

GlusterFS是众所周知的开源存储解决方案。它沿用Ceph，这是RedHat支持的传统开源存储之一。[Heketi](https://github.com/gluster/gluster-kubernetes#glusterfs-native-storage-service-for-kubernetes)是用于GlusterFS的RESTful卷管理接口。它提供了一种方便的方法来释放动态预配置的GlusterFS卷的功能。如果没有此访问权限，则必须手动创建GlusterFS卷并将其映射到k8s pv。可以在[此处](https://docs.gluster.org/en/latest/Install-Guide/Overview/)了解有关GlusterFS的更多信息。

<strong>如何在AKS上安装它？</strong>

我使用了默认的Heketi[快速入门指南](https://github.com/gluster/gluster-kubernetes/blob/master/docs/setup-guide.md#deployment)。

1. 首先，我基于示例[一](https://github.com/gluster/gluster-kubernetes/blob/master/deploy/topology.json.sample)创建了一个拓扑文件，其中包含磁盘和主机名。
2. 由于Heketi主要是在基于RHEL的操作系统上开发和测试的，因此我在使用Ubuntu主机的AKS上遇到了一个问题，该内核路径错误。这是解决此问题的[PR](https://github.com/gluster/gluster-kubernetes/pull/557)。

```bash
+++ b/deploy/kube-templates/glusterfs-daemonset.yaml
@@ -67,7 +67,7 @@ spec:
           mountPath: "/etc/ssl"
           readOnly: true
         - name: kernel-modules

-          mountPath: "/usr/lib/modules"

+          mountPath: "/lib/modules"
           readOnly: true
           securityContext:
             capabilities: {}
           @@ -131,4 +131,4 @@ spec:
             path: "/etc/ssl"
           - name: kernel-modules
             hostPath:

-          path: "/usr/lib/modules"

+          path: "/lib/modules"
```

3.我遇到的AKS的另一个问题是非空磁盘，因此我使用了擦拭来清理glusterfs的磁盘。该磁盘以前没有用于其他任何用途。

> <em>wipefs -a /dev/sdc</em>
> /dev/sdc: 8 bytes were erased at offset 0x00000218 (LVM2_member): 4c 56 4d 32 20 30 30 31

4.最后一步，我运行命令<em>gk-deploy -g -t topology.json</em>，该命令在由heketi控制器控制的每个节点上部署了glusterfs pod。

```bash
root@aks-agentpool-20273348-0:~# kubectl get po -o wide
NAME                     READY   STATUS    RESTARTS IP        NODE                       NOMINATED NODE
glusterfs-fgc8f          1/1     Running   0       10.0.1.35  aks-agentpool-20273348-1
glusterfs-g8ht6          1/1     Running   0       10.0.1.4   aks-agentpool-20273348-0
glusterfs-wpzzp          1/1     Running   0       10.0.1.66  aks-agentpool-20273348-2
heketi-86f98754c-n8qfb   1/1     Running   0       10.0.1.69  aks-agentpool-20273348-2
```

然后，我面临着动态配置的问题。Heketi restURL对于k8s控制平面不可用。我尝试了kube dns记录，pod IP和svc IP。两者都不起作用。因此，我不得不通过Heketi CLI手动创建卷。

```bash
root@aks-agentpool-20273348-0:~# export HEKETI_CLI_SERVER=http://10.0.1.69:8080
root@aks-agentpool-20273348-0:~# heketi-cli volume create --size=10 --persistent-volume --persistent-volume-endpoint=heketi-storage-endpoints | kubectl create -f -
persistentvolume/glusterfs-efb3b155 created

root@aks-agentpool-20273348-0:~# kubectl get pv
NAME                 CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS      CLAIM     STORAGECLASS   REASON    AGE
glusterfs-efb3b155   10Gi       RWX            Retain           Available                                      19s
```

然后，必须为我的dbench工具将现有的PV映射到PVC。

```bash
kind: PersistentVolumeClaim
apiVersion: v1
metadata:
  name: glusterfs-efb3b155
spec:
  accessModes:
    - ReadWriteMany
  storageClassName: ""
  resources:
    requests:
      storage: 10Gi
  volumeName: glusterfs-efb3b155

kubectl get pvc
NAME                 STATUS    VOLUME               CAPACITY   ACCESS MODES   STORAGECLASS   AGE
glusterfs-efb3b155   Bound     glusterfs-efb3b155   10Gi       RWX                           36m
```

从k8s上的Heketi Gluster安装获得更多输出。

```bash
gluster volume info vol_efb3b15529aa9aba889d7900f0ce9849

Volume Name: vol_efb3b15529aa9aba889d7900f0ce9849
Type: Replicate
Volume ID: 96fde36b-e389-4dbe-887b-baae32789436
Status: Started
Snapshot Count: 0
Number of Bricks: 1 x 3 = 3
Transport-type: tcp
Bricks:
Brick1: 10.0.1.66:/var/lib/heketi/mounts/vg_5413895eade683e1ca035760c1e0ffd0/brick_cd7c419bc4f4ff38bbc100c6d7b93605/brick
Brick2: 10.0.1.35:/var/lib/heketi/mounts/vg_3277c6764dbce56b5a01426088901f6d/brick_6cbd74e9bed4758110c67cfe4d4edb53/brick
Brick3: 10.0.1.4:/var/lib/heketi/mounts/vg_29d6152eeafc57a707bef56f091afe44/brick_4856d63b721d794e7a4cbb4a6f048d96/brick
Options Reconfigured:
transport.address-family: inet
nfs.disable: on
performance.client-io-threads: off

kubectl get svc
NAME                       TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)    AGE
heketi                     ClusterIP   192.168.101.75   <none>        8080/TCP   5h
heketi-storage-endpoints   ClusterIP   192.168.103.66   <none>        1/TCP      5h

root@aks-agentpool-20273348-0:~# kubectl get endpoints
NAME                       ENDPOINTS                            AGE
heketi                     10.0.1.69:8080                       5h
heketi-storage-endpoints   10.0.1.35:1,10.0.1.4:1,10.0.1.66:1   5h
kubernetes                 172.31.22.152:443                    1d
root@aks-agentpool-20273348-0:~# kubectl get endpoints heketi-storage-endpoints -o yaml
apiVersion: v1
kind: Endpoints
metadata:
  creationTimestamp: 2019-01-29T15:14:28Z
  name: heketi-storage-endpoints
  namespace: default
  resourceVersion: "142212"
  selfLink: /api/v1/namespaces/default/endpoints/heketi-storage-endpoints
  uid: 91f802eb-23d8-11e9-bfcb-a23b1ec87092
subsets:
- addresses:
  - ip: 10.0.1.35
  - ip: 10.0.1.4
  - ip: 10.0.1.66
  ports:
  - port: 1
    protocol: TCP
```

​

<strong>好处</strong>

- 成熟的存储解决方案
- 比Ceph更轻

<strong>缺点</strong>

- Heketi不是为公共管理的k8设计的。它与HW群集配合使用，安装更容易。
- 并非真正为“结构化数据”设计的，如SQL数据库。但是，可以使用Gluster备份和还原数据库。

### Ceph Rook

我有与OpenStack私有云一起安装和运行Ceph的经验。它始终需要设计特定的硬件配置，根据数据类型生成pg组，配置日志SSD分区（在bluestore之前）并定义美眉贴图。因此，当我第一次听说在3节点k8s集群中使用Ceph时，我不敢相信它实际上可以工作。但是，Rook编排工具给我留下了深刻的印象，该工具为我完成了所有痛苦的步骤，并且与k8s编排一起提供了一种非常简单的方法来处理整个存储集群的安装。

<strong>如何在AKS上安装它？</strong>

在默认安装中，Rook不需要任何特殊步骤，并且如果不希望使用高级配置，它会非常平滑。

1. 我使用了https://github.com/rook/rook/blob/master/Documentation/ceph-quickstart.md#ceph-storage-quickstartCeph快速入门指南
2. 我必须配置特定于AKS的FLEXVOLUME_DIR_PATH，因为它们使用 /etc/kubernetes/volumeplugins/而不是默认的Ubuntu /usr/libexec。没有此更改，kubelet无法[安装](https://github.com/rook/rook/issues/1790#issuecomment-402574647)pvc 。
   ```bash
   diff --git a/cluster/examples/kubernetes/ceph/operator.yaml b/cluster/examples/kubernetes/ceph/operator.yaml
   index 73cde2e..33f45c8 100755
   --- a/cluster/examples/kubernetes/ceph/operator.yaml
   +++ b/cluster/examples/kubernetes/ceph/operator.yaml
   @@ -431,8 +431,8 @@ spec:
            # - name: AGENT_MOUNT_SECURITY_MODE
            #   value: "Any"
            # Set the path where the Rook agent can find the flex volumes
   -        # - name: FLEXVOLUME_DIR_PATH
   -        #  value: "<PathToFlexVolumes>"
   +        - name: FLEXVOLUME_DIR_PATH
   +          value: "/etc/kubernetes/volumeplugins"
            # Set the path where kernel modules can be found
            # - name: LIB_MODULES_DIR_PATH
            #  value: "<PathToLibModules>"
   ```

1. 然后，我必须指定要在deviceFilter中使用的设备。我的附加磁盘始终位于/ dev / sdc上
   ```bash
   diff --git a/cluster/examples/kubernetes/ceph/cluster.yaml b/cluster/examples/kubernetes/ceph/cluster.yaml
   index 48cfeeb..0c91c48 100755
   --- a/cluster/examples/kubernetes/ceph/cluster.yaml
   +++ b/cluster/examples/kubernetes/ceph/cluster.yaml
   @@ -227,7 +227,7 @@ spec:
      storage: # cluster level storage configuration and selection
        useAllNodes: true
        useAllDevices: false
   -    deviceFilter:
   +    deviceFilter: "^sdc"
        location:
        config:
   ```
2. 安装后，我使用以下配置创建了Ceph块池和存储类
   ```bash
   apiVersion: ceph.rook.io/v1
   kind: CephBlockPool
   metadata:
     name: replicapool
     namespace: rook-ceph
   spec:
     failureDomain: host
     replicated:
       size: 3
   ---
   apiVersion: storage.k8s.io/v1
   kind: StorageClass
   metadata:
      name: rook-ceph-block
   provisioner: ceph.rook.io/block
   parameters:
     blockPool: replicapool
     clusterNamespace: rook-ceph
     fstype: xfs
   reclaimPolicy: Retain
   ```

1. 最后，我通过以下部署工具箱 https://github.com/rook/rook/blob/master/Documentation/ceph-toolbox.md 检查了状态

```bash
ceph status
  cluster:
    id:     bee70a10-dce1-4725-9285-b9ec5d0c3a5e
    health: HEALTH_OK

  services:
    mon: 3 daemons, quorum c,b,a
    mgr: a(active)
    osd: 3 osds: 3 up, 3 in

  data:
    pools:   0 pools, 0 pgs
    objects: 0  objects, 0 B
    usage:   3.0 GiB used, 3.0 TiB / 3.0 TiB avail
    pgs:

[root@aks-agentpool-27654233-0 /]#
[root@aks-agentpool-27654233-0 /]#
[root@aks-agentpool-27654233-0 /]# ceph osd status
+----+--------------------------+-------+-------+--------+---------+--------+---------+-----------+
| id |           host           |  used | avail | wr ops | wr data | rd ops | rd data |   state   |
+----+--------------------------+-------+-------+--------+---------+--------+---------+-----------+
| 0  | aks-agentpool-27654233-0 | 1025M | 1021G |    0   |     0   |    0   |     0   | exists,up |
| 1  | aks-agentpool-27654233-1 | 1025M | 1021G |    0   |     0   |    0   |     0   | exists,up |
| 2  | aks-agentpool-27654233-2 | 1025M | 1021G |    0   |     0   |    0   |     0   | exists,up |
+----+--------------------------+-------+-------+--------+---------+--------+---------+-----------+
```

<strong>好处</strong>

- 在大型生产环境中运行的强大存储
- Rook使生命周期管理变得更加简单。

<strong>缺点</strong>

- 复杂-更重，甚至不适合在公共云中运行。最好只在配置正确的硬件群集上运行。

### Longhorn

Longhorn是Rancher开发的用于Kubernetes的云原生分布式块存储。它主要是为微服务用例设计的。它为每个块设备卷创建一个专用的存储控制器，并跨存储在多个节点上的多个副本同步复制该卷。Longhorn在附加了卷的节点上创建了Longhorn Engine，并在复制了卷的节点上创建了副本。与其他类似，整个控制平面运行，而数据平面由Kubernetes编排。它是完全开源的。有趣的是，[OpenEBS Jiva后端](https://blog.openebs.io/openebs-building-blocks-rancher-longhorn-b8928b5921fa)实际上基于Longhorn，或者至少最初是基于Longhorn的。主要区别在于Longhorn使用TCMU Linux驱动程序，而OpenEBS Jiva使用[gotgt](https://github.com/gostor/gotgt)。

<strong>如何在AKS上获取它？</strong>

轻松安装到AKS

1. 运行一个命令，它将所有组件安装到我的AKS集群中

```bash
$ kubectl apply -f https://raw.githubusercontent.com/longhorn/longhorn/master/deploy/longhorn.yaml

$ kubectl -n longhorn-system get po
NAME                                        READY   STATUS    RESTARTS   AGE
csi-attacher-7965bb8b59-c4g2c               1/1     Running   0          116s
csi-attacher-7965bb8b59-jqk9t               1/1     Running   0          116s
csi-attacher-7965bb8b59-qrxl6               1/1     Running   0          116s
csi-provisioner-5896666d9b-9lss2            1/1     Running   0          115s
csi-provisioner-5896666d9b-v7wwd            1/1     Running   0          115s
csi-provisioner-5896666d9b-vsq6v            1/1     Running   0          115s
csi-resizer-98674fffd-27wgb                 1/1     Running   0          115s
csi-resizer-98674fffd-q6scx                 1/1     Running   0          115s
csi-resizer-98674fffd-rr7qc                 1/1     Running   0          115s
engine-image-ei-ee18f965-5npvk              1/1     Running   0          2m44s
engine-image-ei-ee18f965-9lp7w              1/1     Running   0          2m44s
engine-image-ei-ee18f965-h7b4x              1/1     Running   0          2m44s
instance-manager-e-27146777                 1/1     Running   0          2m42s
instance-manager-e-58362831                 1/1     Running   0          2m40s
instance-manager-e-6043871c                 1/1     Running   0          2m43s
instance-manager-r-5cdb90bf                 1/1     Running   0          2m40s
instance-manager-r-cb47162a                 1/1     Running   0          2m41s
instance-manager-r-edd5778b                 1/1     Running   0          2m42s
longhorn-csi-plugin-7xzw9                   2/2     Running   0          115s
longhorn-csi-plugin-m8cp4                   2/2     Running   0          115s
longhorn-csi-plugin-wzgp8                   2/2     Running   0          115s
longhorn-driver-deployer-699db744fd-8j6q6   1/1     Running   0          3m8s
longhorn-manager-c5647                      1/1     Running   1          3m10s
longhorn-manager-dlsmc                      1/1     Running   0          3m10s
longhorn-manager-jrnfx                      1/1     Running   1          3m10s
longhorn-ui-64bd57fb9d-qjmsl                1/1     Running   0          3m9s
```

2.将带有ext4文件系统的/dev/sdc1挂载到/var/lib/longhorn，这是卷存储的默认路径。最好在Longhorn安装之前将磁盘安装到那里。

![图片发布](img_002.webp)

Longhorn中节点磁盘配置的屏幕截图

3.最后一步是创建一个具有3个副本定义的默认存储类。

```bash
# kubectl create -f https://raw.githubusercontent.com/longhorn/longhorn/master/examples/storageclass.yaml

kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
  name: longhorn
provisioner: driver.longhorn.io
allowVolumeExpansion: true
parameters:
  numberOfReplicas: "3"
  staleReplicaTimeout: "2880" # 48 hours in minutes
  fromBackup: ""
```

<strong>好处</strong>

- 开源的
- 云原生存储-它可以在硬件集群和公共云上运行。
- 易于部署-它只需要一个命令，并且“开箱即用”。
- 自动卷备份/还原到S3

<strong>缺点</strong>

- 它使用带有标准文件系统（ext4或xfs）的 /var/lib/longhorn 挂载点。每个卷就像一个磁盘文件。它可以随着许多控制器副本进行扩展，这会带来额外的网络开销。类似于我为OpenEBS Jiva描述的内容。
- 卷的挂载有时会花费很长时间（几分钟），并且显示错误并最终从中恢复。

### OpenEBS MayaStor

OpenEBS表示[容器附加存储](https://docs.openebs.io/docs/next/conceptscas.html#advantages-of-cas)（CAS）的概念，其中有一个基于微服务的存储控制器和多个基于微服务的存储副本。如果您阅读了2019年以来的上一篇博客文章，您会知道我在玩2个后端-Jiva和cStor。我最终使用了cStor，其性能结果确实很差。但是1.5年是很长的时间，OpenEBS团队引入了一个名为MayStor的新后端。

这是用Rust编写的云原生声明性数据平面，由2个组件组成：

- 以CSI概念和数据平面实现的控制平面。与以前的后端相比，主要区别在于利用[NVMe而](https://nvmexpress.org/)不是光纤网络（NVMe-oF），这有望为存储敏感型工作负载提供更好的IOPS和延迟。
- 这种存储设计的另一个优点是，它在主机用户空间中完全用尽了内核，并消除了由不同Linux发行版中可用的各种内核引起的差异。它根本不依赖于内核进行访问。在此[博客中，](https://blog.mayadata.io/openebs/mayastor-crossing-the-chasm-to-nvmf-infinity-and-beyond)我找到了一个很好的MayStor设计说明。

<strong>如何在AKS上获取它？</strong>

在AKS上进行安装非常简单，我遵循了他们的快速[入门指南](https://github.com/openebs/Mayastor/blob/master/deploy/README.md)。

1. 我必须在AKS群集中的每个节点上用512个数字配置2MB的大页面。
   ```bash
   echo 512 | sudo tee /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages
   ```

但是我决定通过下面的k8s daemonset强制执行它们，而不是通过ssh进入我的每个实例。

```bash
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: hugepages-ensure
  namespace: mayastor
  labels:
    app: hugepages-ensure
spec:
  selector:
    matchLabels:
      name: hugepages-ensure
  updateStrategy:
    type: OnDelete
  template:
    metadata:
      name: hugepages-ensure
      labels:
        name: hugepages-ensure
        app: hugepages-ensure
    spec:
      containers:
      - name: shell
        image: busybox:latest
        imagePullPolicy: IfNotPresent
        command:
          - /bin/sh
        args:
          - -c
          - "while true; do echo 512 | tee /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages;grep HugePages /proc/meminfo; sleep 6000; done"
        volumeMounts:
          - mountPath: /host-root
            name: host-root
        securityContext:
          privileged: true
      dnsPolicy: ClusterFirstWithHostNet
      hostNetwork: true
      volumes:
        - name: host-root
          hostPath:
            path: /
```

2.我必须标记我的存储节点VM。

```bash
kubectl label node aks-agentpool-13651304-0 openebs.io/engine=mayastor
node/aks-agentpool-13651304-0 labeled
kubectl label node aks-agentpool-13651304-1 openebs.io/engine=mayastor
node/aks-agentpool-13651304-1 labeled
kubectl label node aks-agentpool-13651304-2 openebs.io/engine=mayastor
node/aks-agentpool-13651304-2 labeled
```

3.然后，我应用了MayaStor[存储库中](https://github.com/openebs/Mayastor/tree/develop/deploy)指定的所有清单。

```bash
kubectl create -f nats-deployment.yaml
kubectl create -f csi-daemonset.yaml
kubectl create -f mayastorpoolcrd.yaml
kubectl create -f moac-rbac.yaml
kubectl create -f moac-deployment.yaml
kubectl create -f mayastor-daemonset.yaml

kubectl get po -n mayastor
NAME                     READY   STATUS    RESTARTS   AGE
hugepages-ensure-5dr26   1/1     Running   0          47h
hugepages-ensure-tpth6   1/1     Running   0          47h
hugepages-ensure-z9mmh   1/1     Running   0          47h
mayastor-csi-7rf2l       2/2     Running   0          47h
mayastor-csi-hbqlb       2/2     Running   0          47h
mayastor-csi-jdw7k       2/2     Running   0          47h
mayastor-g9gnl           1/1     Running   7          47h
mayastor-j7j4q           1/1     Running   4          47h
mayastor-kws9r           1/1     Running   4          47h
moac-7d487fd5b5-hfvhq    3/3     Running   0          41h
nats-b4cbb6c96-8drv4     1/1     Running   0          47h
```

4.当所有内容都在运行时，您可以开始创建用于卷置备的存储池。在我的情况下，我创建了3个存储池，每个节点有一个磁盘。

```bash
cat <<EOF | kubectl create -f -
apiVersion: openebs.io/v1alpha1
kind: MayastorPool
metadata:
  name: pool-on-node-1
  namespace: mayastor
spec:
  disks:
  - /dev/sdc
  node: aks-agentpool-13651304-1
EOF

kubectl -n mayastor get MayastorPool
NAME             NODE                       STATE    AGE
pool-on-node-0   aks-agentpool-13651304-0   online   40h
pool-on-node-1   aks-agentpool-13651304-1   online   46h
pool-on-node-2   aks-agentpool-13651304-2   online   46h
```

5.在继续进行StorageClass定义之前，检查每个存储池的状态很重要。状态必须是在线状态。

```bash
kubectl -n mayastor describe msp pool-on-node-1
Name:         pool-on-node-1
Namespace:    mayastor
Labels:       <none>
API Version:  openebs.io/v1alpha1
Kind:         MayastorPool
Metadata:
  Creation Timestamp:  2020-08-19T08:18:52Z
  Generation:          1
  Resource Version:    45513
  Self Link:           /apis/openebs.io/v1alpha1/namespaces/mayastor/mayastorpools/pool-on-node-1
  UID:                 5330a0be-bebe-445a-9285-856511e318dc
Spec:
  Disks:
    /dev/sdc
  Node:  aks-agentpool-13651304-1
Status:
  Capacity:  1098433691648
  Disks:
    aio:///dev/sdc
  Reason:
  State:   online
  Used:    1073741824
Events:    <none>
```

6.该过程的最后一步是StorageClass定义，在其中，我配置了3个副本以具有与之前的存储解决方案相同的测试环境。

```bash
cat <<EOF | kubectl create -f -
kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
  name: mayastor
parameters:
  repl: '3'
  protocol: 'iscsi'
provisioner: io.openebs.csi-mayastor
EOF
```

完成这些步骤后，我便能够通过K8s PVC动态预配新卷。

<strong>好处</strong>

- 具有强大社区支持的开源
- 云原生存储-它可以在硬件集群和公共云上运行。
- 与仅具有一个队列的SCSI相比，NVMe的使用旨在实现高度并行性，并且可以具有64K队列。
- 它使用NVMe-oF作为传输方式，可以在各种传输方式（nvmf，uring，pcie）上工作，并且完全在用户空间（目标用户和发起者）中完成。在用户空间中运行可以避免进行大量的系统调用，避免后期崩溃/崩溃等。而且它与内核无关，因此跨云或物理环境的linux类型之间没有区别。

<strong>缺点</strong>

- 早期版本-OpenEBS MayaStor的版本为0.3，因此它仍然存在一些限制和稳定性问题。但是，它们走在正确的轨道上，并且在几个月后，它可能是在K8中存储的首选。
- 需要在Kubernetes节点上支持2MB的大页面。但是，与1GB的大页面相比，几乎在所有物理或虚拟环境中都可用。

## AKS测试环境

我预配置了带有<strong>3个VM的</strong>基本Azure AKS群集。为了能够连接托管的Premium SSD，我必须至少使用VM大小类型E。因此，我选择了[Standard_E2s_v3](https://docs.microsoft.com/en-us/azure/virtual-machines/windows/sizes-memory#esv3-series)（仅具有2个vCPU和16GB RAM）。

![图片发布](img_003.webp)

每个AKS群集都会自动配置第二个资源组（RG）<em>MC_</em>，可以在其中找到所有VM，NIC等。在此RG中，我创建了<strong>3个1TB</strong>高级SSD托管磁盘，并将它们手动附加到每个VM。

![图片发布](img_004.webp)

这样，我可以在每个专用于测试的实例中获得1TB的空磁盘。根据Azure，根据VM和磁盘大小，估计性能应约为5000 IOPS和200 MB / s吞吐量。实数在最后一部分中可见。

![图片发布](img_005.webp)

## 测试结果

<strong>重要说明：单个存储性能测试的结果无法单独评估，但必须将测量结果相互比较。如何执行比较测试有多种方法，这是最简单的方法之一。</strong>

为了运行测试，我决定使用称为[Dbench的](https://github.com/logdna/dbench)现有负载测试器。它是pod的k8s部署清单，它在其中运行[FIO，这是](https://github.com/axboe/fio)带有8个测试用例[的Flexible IO Tester](https://github.com/axboe/fio)。在Docker映像的[入口点](https://github.com/logdna/dbench/blob/master/docker-entrypoint.sh)中指定了测试：

- 随机读写带宽
- 随机读写IOPS
- 读写延迟
- 顺序读/写
- 混合读/写IOPS

所有测试的完整测试输出可在https://gist.github.com/pupapaik/76c5b7f124dbb69080840f01bf71f924

### 随机读写带宽

随机读取测试表明，GlusterFS，Ceph和Portworx的读取性能比Azure本地磁盘上的主机路径好几倍。OpenEBS和Longhorn的性能几乎是本地磁盘的两倍。原因是读取缓存。对于OpenEBS，写入速度最快，但是Longhorn和GlusterFS的值也几乎与本地磁盘相同。

![图片发布](img_006.webp)

![图片发布](img_007.webp)

### 随机读写IOPS

随机IOPS对于Portworx和OpenEBS表现出最好的结果。这次，OpenEBS在写入方面的IOPS比本地Azure PVC更好，这在技术上几乎是不可能的。它很可能与在测试用例运行的不同时间处的Azure存储负载有关。

![图片发布](img_008.webp)

![图片发布](img_009.webp)

### 读写延迟

延迟读取获胜者与上次相同。LongHorn和OpenEBS几乎拥有PortWorx的两倍。这仍然不错，因为本机Azure pvc比大多数其他经过测试的存储要慢。但是，在OpenEBS和Longhorn上写入期间的延迟更好。GlusterFS仍然比其他存储更好。

![图片发布](img_010.webp)

![图片发布](img_011.webp)

### 顺序读/写

顺序读/写测试显示的结果与随机测试相似，但是Ceph的读性能比GlusterFS高2倍。写入结果几乎都处于同一级别，OpenEBS和Longhorn达到了相同的水平。

![图片发布](img_012.webp)

![图片发布](img_013.webp)

### 混合读/写IOPS

最后一个测试用例验证了混合读写IOPS，在读写方面，OpenEBS交付的速度几乎是PortWorx或Longhorn的两倍。

![图片发布](img_014.webp)

![图片发布](img_015.webp)

## 结论

该博客显示了一个开放源代码项目在一年内可以有多大的变化！作为演示，让我们看一下在完全相同的环境下，OpenEBS cStor和OpenEBS MayaStor的IOPS的比较。

![图片发布](img_016.webp)

OpenEBS cStor和MayaStor之间的混合读写IOPS比较

在选择存储空间时，请仅将结果作为标准之一，不要仅根据我的博客数据做出最终判断。为了扩展我对2019年的总结，我们可以从测试中得出以下结论：

- Portworx和OpenEBS是AKS最快的容器存储。
- 围绕NVMe的稳健设计，OpenEBS似乎已成为最好的开源容器存储选项之一。
- 对于简单的块存储用例，Longhorn绝对是有效的选择，它与OpenEBS Jiva后端非常相似。

当然，这只是查看容器存储选择的一种方法。有趣的部分还包括缩放和稳定性。我将密切关注CNCF存储领域中其他正在发展的项目，并从性能测试和扩展中带来新的有趣更新。

## Reference

本文转自, 可直接浏览英文原文

V2: https://medium.com/volterra-io/kubernetes-storage-performance-comparison-v2-2020-updated-1c0b69f0dcf4

V1: https://medium.com/volterra-io/kubernetes-storage-performance-comparison-9e993cb27271
