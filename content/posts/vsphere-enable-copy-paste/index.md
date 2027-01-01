---
title: "在vSphere中启用复制粘贴选项"
date: 2024-03-19T16:22:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "虚拟机", "复制粘贴", "配置"]
---
> 在vSphere中安装图形界面版本，采用VMwareConsole或者VMware workStation后会遇到粘贴和复制功能不能直接使用，此处通过高级配置来实现复制粘贴功能

## 安装vm tools

### Windows系统

- 可以在vSphere中挂在安装VM提供的vmtools工具即可

### Linux系统

- 需要安装开源open-vm-tools即可

> Debian系安装开源open-vm-tools

```bash
sudo apt update
sudo apt install open-vm-tools open-vm-tools-desktop -y
sudo reboot
```

> RHEL系列安装开源open-vm-tools

```bash
sudo yum install open-vm-tools open-vm-tools-desktop -y
sudo reboot
```

## 在vSphere中配置高级参数

```txt
isolation.tools.copy.disable = "FALSE"
isolation.tools.paste.disable = "FALSE"
isolation.tools.dnd.disable = "FALSE"
```

- 右键选择要启用的虚拟机， 选择编辑设置

![图片](img_001.webp)

- 选择高级>>配置参数>>编辑配置

![图片](img_002.webp)

- 配置参数>> 添加配置参数

![图片](img_003.webp)
