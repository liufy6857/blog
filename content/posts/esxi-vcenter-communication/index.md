---
title: "ESXi 与 VC 的通信"
date: 2024-08-29T16:20:46
categories:
  - "virtualization"
tags: ["虚拟化", "esxi", "vCenter", "vpxa", "vpxd"]
params:
  original_url: "https://omom.cc:4433/?p=3932"
aliases:
  - "/posts/esxi-与-vc-的通信/"
---
ESXi 主机上运行有一个 hostd 进程，这个进程我们叫 ESXi 主机守护进程，这个进程会对 ESXi 主机的信息进行采集。VMware Host Client 就是通过这个守护进程与 ESXi 进行通信。

在将 ESXi 加入 VC 时，会在 ESXi 上面运行一个 vpxa 进程（VC 的代理进程），这个进程与 hostd 进行通信，这样，vpxa 进程就可以把 hostd 给它的 ESXi 主机的信息发送给 VC 的 vpxd 进程（VC 的守护进程）。
