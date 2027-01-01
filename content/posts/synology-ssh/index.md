---
title: "用于 NAS 连接的 Synology SSH 配置"
date: 2020-05-21T10:00:32Z
lastmod: 2020-05-21T10:00:32Z
categories:
  - "storage"
tags: ["存储", "Synology", "NAS", "SSH"]
---

通过命令行管理设备有时比登录 GUI 查找特定实用工具要快得多。NAS 设备也不例外，群晖（Synology）NAS 毫无疑问也是如此。本文将介绍如何启用终端，以便允许使用 PuTTY 等常用 SSH 客户端建立 Synology SSH 连接。在很多场景下，使用命令行都会非常方便。它不仅可用于故障排除，还可用于快速添加或更改配置、直接在设备上深入查看性能表现、重启服务等等。

## Synology SSH 连接设置

在 Synology 桌面中依次进入 Control Panel（控制面板）> Terminal & SNMP（终端机和 SNMP）实用工具，即可看到控制和启用 Synology SSH 服务器的选项。

![domalab.com Synology SSH](img_001.webp)

接下来是启用 SSH 服务，并确定该 SSH 服务监听的端口。端口 22 是默认端口，出于安全考虑，最好选择其他端口。在高级设置中，可以选择支持的加密算法。这些算法分为 High（高）、Medium（中）、Low（低）和 Custom（自定义）。默认情况下，Medium 级别就已经支持最常用和最新的算法，例如 AES、Diffie-Hellman 等众多算法。完成后，单击 Apply（应用）即可启动 SSH 服务。

![domalab.com Synology SSH](img_002.webp)

下一步是使用 SSH 客户端，例如广受欢迎的 [PuTTY for Windows](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html)。Linux 和 Mac 则已在其终端中内置了 SSH 客户端。只需指定正确的 IP 地址或主机名以及所选的网络端口即可。

![domalab.com Synology SSH](img_003.webp)

如果连接成功，它会显示有关 Synology SSH 主机密钥未缓存在注册表中（Windows 机器）的信息。由于无法识别来源，向导会弹出警告，询问是否接受/信任该连接。这仅在首次连接或缓存中不存在该 SSH 主机密钥时出现。

![图片](img_004.webp)

在接受并保存主机密钥之后，只需输入 Synology NAS 的凭据即可。现在就可以像在 Linux 机器上一样在 Shell 中运行命令了。事实上，一条简单的“uname -a”命令即可显示有关 Synology DSM 操作系统版本的详细信息。

![domalab.com Synology SSH](img_005.webp)

在此处，常用的 Linux 命令都能完美运行。一条简短的“ifconfig bond0”命令即可显示有关 [Synology 网络配置](https://domalab.com/synology-ds620-network/) 的主要信息。

![图片](img_006.webp)

要直接在 NAS 设备上检查资源使用情况，只需运行“top”命令即可实时显示资源消耗情况。按“q”键可退出“top”命令。

![domalab.com Synology SSH](img_007.webp)
