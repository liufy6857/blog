---
title: "使用 TKGS v1alpha2 API 置备 TKGS"
date: 2023-05-24T17:45:05
categories:
  - "cloud-native"
tags: ["kubernetes", "K8S", "Tanzu", "tkg", "vsphere"]
params:
  original_url: "https://omom.cc:4433/?p=2840"
aliases:
  - "/posts/使用-tkgs-v1alpha2-api-置备-tkgs/"
---
```bash
apiVersion: run.tanzu.vmware.com/v1alpha2
kind: TanzuKubernetesCluster
metadata:
  name: tkg-cluster-1
  namespace: tanzu-kubernetes-grid
spec:
  topology:
    controlPlane:
      replicas: 3
      vmClass: best-effort-large
      storageClass: goldsp
      tkr:  
        reference:
          name: v1.22.9---vmware.1-tkg.1.cc71bc8
    nodePools:
    - name: worker-nodepool-a1
      replicas: 3
      vmClass: best-effort-large
      storageClass: goldsp
      tkr:  
        reference:
          name: v1.22.9---vmware.1-tkg.1.cc71bc8
  settings:
    storage:
      defaultClass: goldsp
    network:
      cni:
        name: antrea
      services:
        cidrBlocks: [&quot;10.95.0.0/23&quot;]
      pods:
        cidrBlocks: [&quot;10.243.0.0/20&quot;]
      serviceDomain: tkg.io
```
