---
title: "跨vSphere区域为v1beta1 Tanzu集群创建和应用YAML部署文件"
date: 2025-04-28T15:11:40
categories:
  - "cloud-native"
tags: ["未分类"]
params:
  original_url: "https://omom.cc:4433/?p=4175"
aliases:
  - "/posts/跨vsphere区域为v1beta1-tanzu集群创建和应用yaml部署文件/"
---
```yaml
apiVersion: cluster.x-k8s.io/v1beta1
kind: Cluster
metadata:
  name: v1beta1-zoned-cluster
  namespace: pindakaas
spec:
  clusterNetwork:
    services:
      cidrBlocks: [&quot;198.52.100.0/12&quot;]
    pods:
      cidrBlocks: [&quot;192.101.2.0/16&quot;]
    serviceDomain: &quot;cluster.local&quot;
  topology:
    class: tanzukubernetescluster
    version: v1.23.8+vmware.2-tkg.2-zshippable
    controlPlane:
      replicas: 3
    workers:
      machineDeployments:
        - class: node-pool
          name: worker-pool-1
          replicas: 3
          failureDomain: tonychocoloney
        - class: node-pool
          name: worker-pool-2
          replicas: 3
          failureDomain: stroopwaffels
        - class: node-pool
          name: worker-pool-3
          replicas: 3
          failureDomain: pindas
    variables:
      - name: vmClass
        value: best-effort-medium
      - name: storageClass
        value: pindakaas-storagepolicy
```
