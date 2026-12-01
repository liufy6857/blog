---
title: "ESXi恢复之前版本或者升级失败进行回滚动作"
date: 2021-11-23T10:59:10
categories:
  - "storage"
tags: ["虚拟化", "esxi", "回滚", "恢复", "版本"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2164"
aliases:
  - "/posts/esxi恢复之前版本或者升级失败进行回滚动作/"
---
- 恢复到早期的小版本不会恢复 ESXi 主机上安装的 tools-light vib 的版本。
- 只有在使用如下方法更新的 ESXi 主机才能进行有效恢复：
 -  安装或删除VIB
 - 安装或删除Profile
 - 使用 VMware Update Manager 更新 ESXi 主机
 - 从 ISO 进行更新
- 由于引导设备的分区有所更改，因此在升级到 ESXi 7.0 的情况下，将无法恢复到早期版本。
>注意：要在升级到 7.0 版之后使用 ESXi 的早期版本，必须在升级之前创建引导设备的备份，或者重新安装所需的版本。
 
1. 在 ESXi 主机的控制台屏幕中，按 Ctrl+Alt+F2 以查看直接控制台用户界面 (DCUI) 屏幕。
2. 按 F12 可查看 ESXi 主机的关机选项。
3. 按 F11 可重新引导。
4. Hypervisor 进度条开始加载时，按 Shift+R。您将看到一个包含以下警告的弹出窗口：

当前管理程序将永久替换为
内部版本: X.X.X-XXXXXX。是否确定?[Y/n]
(Current hypervisor will permanently be replaced
with build: X.X.X-XXXXXX. Are you sure? [Y/n])
 
5. 按 Y 可回滚至该内部版本。
6. 按 Enter 引导。
