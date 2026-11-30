---
title: "Kubernetes log Pod"
date: 2023-08-21T15:53:17
tags: ["kubernetes", "K8S", "log", "pod", "容器", "日志"]
aliases:
  - "/3016.html"
params:
  original_url: "https://omom.cc:4433/?p=3016"
---
查看POD的日志
`kubectl logs <POD> -n <NameSpace> -c <Container>`

跟踪POD的日志
`kubectl logs –follow <POD> -n <NameSpace> -c <Container>`
