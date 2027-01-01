---
title: "在 OSX 10.7.3 上运行 Qemu/Junos"
date: 2013-01-29T15:33:00.001-05:00
lastmod: 2013-01-29T15:33:54.196-05:00
categories:
  - "network"
tags: ["Juniper", "Junos", "QEMU", "Mac", "实验环境"]
---

这是一篇旧文章，我想与大家分享。内容涉及在 OSX 10.7.3 上使用 GNS3 v0.8.2 Beta2 运行 Qemu/Junos。
近期更新：它同样适用于 Qemu1.2.0

![图片](img_001.webp)

我使用的是带有补丁的 Qemu-0.11.0 的 GNS3 v0.8.2。很遗憾，在启动 Junos OS 时我的 Qemu 崩溃了。也许是因为 OSX 的 64 位实现……于是我决定深入探究这个问题，弄清楚它为什么无法在 Mac OSX Lion 上运行。任何人都可以做这件事。我并不是一名开发者。

现在，它已经可以运行了，我想把一切都与大家分享。你可以花一天时间来完成这些操作。

首先，在 OSX 10.7.3 上有一些前提要求：

- Xcode 4.1
- MacPorts 2.0.3
- GNS3 v0.8.2 Beta2
- GNS3 v0.8.2 Beta2 zip 压缩包中的 Qemuwrapper

你需要一个非 LLVM（Low Level Virtual Machine）版本的 GCC，而 Xcode 4 中已不再提供。因此你必须自己编译这个著名的"非 LLVM" GCC。
请访问以下网站：http://read.seas.harvard.edu/cs261/2011/tools.html，并完成 "Building your own Toolchain" 部分中的所有步骤。不要安装建议的 Qemu 模拟器 0.15.0-jos（我在以下文件中遇到了一些问题：slirp.c 和 pcap.h）
然后，从此页面下载 Qemu 0.14.1：http://download.savannah.gnu.org/releases/qemu/，并使用此链接中的 0.14.1 补丁对其进行打补丁：http://forum.gns3.net/download/file.php?id=859

<em>`sudo tar xjf qemu-0.14.1.tar.gz`</em>

<em>`sudo rm xjf qemu-0.14.1-gns3_patches.tgz`</em>

<em>`sudo mv qemu-0.14.1_* qemu-0.14.1 cd qemu-0.14.1`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_hw_e1000_c.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_block_raw-win32_c.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_Makefile_objs.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_net_c.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_net_h.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_net_udp_c.patch`</em>

<em>`sudo patch -p1 -i qemu-0.14.1_net_udp_h.patch`</em>

你还必须将 "gnutls" 文件夹复制到你的 Qemu 文件夹中：

`cp /opt/local/include/gnutls .`

现在，使用以下选项配置 Qemu：

`sudo ./configure --prefix=/usr/local --disable-sdl --enable-cocoa --disable-docs --target-list="i386-softmmu x86_64-softmmu" --cc=/usr/bin/gcc-4.2 --host-cc=/usr/bin/gcc-4.2`

编译并安装：

<em>`sudo make`</em>

<em>`sudo make install`</em>

之后，你可以检查 Qemu 是否能正常工作并加载 Junos 镜像：

<em>`sudo qemu -L . -m 512 -hda junos.img -serial \ telnet:127.0.0.1:1001,server,nowait,nodelay -localtime`</em>

打开你的 GNS3 并加载 Junos 镜像。在我的案例中，Qemu 窗口保持打开（没有崩溃，好消息！）。但我在启动过程中收到了一条错误信息：<strong>dog: ERROR - reset of uninitialized watchdog</strong>

Qemu 高于 12.0 的版本在 bios 中存在一个 bug，会在启动 Junos 镜像时造成一些问题。你需要添加一个自己修改过的 bios.bin 版本，将 CONFIG_SMBIOS 参数设为 0。

请访问以下网站了解详情：

http://www.internetworkpro.org/wiki/Using_QEMU_with_Olive_to_emulate_Juniper_Routers

你也可以直接从这个网站下载编译好的 bios.bin：http://brezular.wordpress.com/2012/02/12/installation-solaris-sparc-2-6-sunos-5-6-on-qemu-part-1-qemu-installation/

因此，要解决这个问题，请将修改过的 "bios.bin" 镜像复制到 /usr/local/share/qemu/ 目录。

`sudo cp bios.bin /usr/local/share/qemu`

现在，你可以在 GNS3 中运行 Juniper 路由器了 :)

玩得开心！
