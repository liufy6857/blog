---
title: "Kubernetes log Pod"
date: 2023-08-21T15:53:17
categories:
  - "cloud-native"
tags: ["kubernetes", "K8S", "log", "pod", "容器", "日志"]

---
查看POD的日志
`kubectl logs <POD> -n <NameSpace> -c <Container>`

跟踪POD的日志
`kubectl logs –follow <POD> -n <NameSpace> -c <Container>`
