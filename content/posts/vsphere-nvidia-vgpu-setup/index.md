---
title: "VMware vSphere 下 NVIDIA vGPU 驱动的安装和配置"
date: 2021-02-01T14:20:02
lastmod: 2021-03-20T16:26:07
categories:
  - "virtualization"
tags: ["虚拟化", "esxi"]
params:
aliases:
  - "/posts/vmware-vsphere-下-nvidia-vgpu-驱动的安装和配置/"
---
## 安装前准备

在 vSphere 平台下安装 vGPU 驱动之前需要打开 ESXi 的 SSH 服务，方便来传输 vib 驱动安装包以及后面一些命令行的操作。
ESXi 需要加入 vCenter，vGPU 相关的一些配置都需要在 vCenter 下来修改。
![](/blog/images/2021/03/20/2131086977.webp)
## 上传 vGPU 驱动包

使用 WinSCP 把驱动 vib 传到 ESXi 的 `/tmp` 目录下
![](/blog/images/2021/03/20/1250825920.webp)
## 检查并安装驱动

安装驱动之前先检查一下 GPU 是否被正常识别到，SSH 到 ESXi，使用命令：`lspci | grep NVIDIA` 来检查。
![](/blog/images/2021/03/20/1809989337.webp)
到 `/tmp` 目录下，赋予 vib 驱动包可执行权限，然后使用 `esxcli` 命令进行安装，注意 ESXi 主机需要处于维护模式，可以在 web client 上修改，也可以在安装时加上 `--maintenance-mode` 参数。
```shell
cd /tmp
chmod +x NVIDIA*
esxcli software vib install -v /tmp/NVIDIA*.vib --maintenance-mode
```
![](/blog/images/2021/03/20/149448893.webp)
等待几分钟，安装成功以后会有提示信息，可能在安装信息中提示不需要重启，但是强烈建议重启一下主机来验证驱动是否正常，有碰到过重启以后驱动报错的情况。
![](/blog/images/2021/03/20/1328377712.webp)
## 重启并验证驱动

重启完主机以后使用 `nvidia-smi` 命令来验证驱动是否正常，正常情况下能看到类似如下信息：
![](/blog/images/2021/03/20/2217482415.webp)
特别注意 2 点：1、ECC 模式是否显示 off  2、默认情况下 vSphere 会使用 vsga 模式，而不是 vGPU 模式，所以能看到最下面 xorg 条目，这个我们后面改。

## 关闭 ECC（可选）

在部分时候，特别是使用全新的 GPU，可能会看到 `nvidia-smi` 信息里面 ECC 区域不是 off 状态，而是 0，这说明你现在的 ECC 是启用的状态，并不是所有 vgpu 都可以使用 ECC，如果你不能确认你的环境是否需要启用 ECC，那建议先关闭 ECC。
![](/blog/images/2021/03/20/2654749240.webp)
使用命令来关闭 ECC，注意，启用或者关闭 ECC 都需要重启主机。
`nvidia-smi -e 0`
![](/blog/images/2021/03/20/1378805658.webp)
更多关于 ECC 的信息，请参考：
https://docs.nvidia.com/grid/latest/grid-software-quick-start-guide/index.html#disabling-enabling-ecc-memory
## 切换为 vGPU 模式

在确认驱动状态没问题以后，我们登陆 vCenter，定位到主机-配置-图形，编辑主机图形设置，可以看到默认是共享模式，也就是 vsga，我们需要切换到“直接共享“才能使用 vGPU。

## GPU 分配策略

2 种 GPU 分配策略，在有多个 GPU 的时候生效。

默认最佳性能模式，会在所有可能的 GPU 上去运行虚拟机，即 VM1 运行在 GPU1、VM2 运行在 GPU2，以此类推，尽可能平均的分布虚拟机，不会让 GPU 闲着。

GPU 整合模式，会在一个 GPU 核心上运行先启动的虚拟机，直到当前 GPU 没有资源才会去使用下一个 GPU 核心，这个模式多用在同一台服务器上运行多个 vGPU profile 的情况下。
![](/blog/images/2021/03/20/696802411.webp)
## 设置单个 GPU 的共享模式

除了主机的图形选项，针对每个 GPU 也都可以单独设置共享模式，第一次使用需要在这里再切换一下，主要是需要重启 xorg 服务来改变配置，不同 vSphere 版本界面可能不能，部分 vSphere 6.5 早期版本需要手动重启 xorg 服务
![](/blog/images/2021/03/20/682515054.webp)
更改成功以后就没有 xorg 条目了，可以开始使用 vGPU 了！
![](/blog/images/2021/03/20/51672901.webp)
