---
title: "VMware vSphere Supervisor 9.1.0 部署_05_VCF9.1许可配置"
date: 2026-10-25T20:20:04+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "Supervisor", "许可"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 5
---
> 在一台Linux机器上进行操作<br> vCenter和ESXI都需要开启SSH服务

## 1.安装工具

### 1.1. 安装必要的软件

```bash
sudo su -

sudo apt-get install -y default-jdk python3-pip sshpass unzip

curl -sS https://bootstrap.pypa.io/get-pip.py | python3

pip3 install --break-system-packages cryptography paramiko zstandard

mkdir -p ~/jdk && curl -L -o /tmp/jdk.tgz https://download.oracle.com/java/21/latest/jdk-21_linux-x64_bin.tar.gz

curl -L -o ~/asm-9.6.jar      https://repo1.maven.org/maven2/org/ow2/asm/asm/9.6/asm-9.6.jar
curl -L -o ~/asm-tree-9.6.jar https://repo1.maven.org/maven2/org/ow2/asm/asm-tree/9.6/asm-tree-9.6.jar

python3 -c "import paramiko, cryptography, requests, zstandard; print('py ok')"

~/jdk/bin/javac -version

ls ~/asm-9.6.jar ~/asm-tree-9.6.jar
```

### 1.2. 解压工具

```bash
sudo apt install unrar -y

cd /home/linux/vm

unrar x VC-Patch-9-x.rar

mv 'VC Patch 9.x'/ VC-Patch-9.x
```

## 2.授权

### 2.1.场景一：同时授权VC 9.1 && ESXI 9.1

- pre-reboot(执行后手动重启VC+ESXI)

```powershell
python3 scripts/standalone_91.py --phase pre-reboot --vc-host 10.22.1.100 --esx-host 10.22.1.99 --sso-user administrator@vsphere.local --vc-root-pw 'password' --esx-root-pw 'password' --sso-password 'password'  --no-esx-reboot
```

- post-reboot(VC和ESXI完成重启)

```bash
python3 scripts/standalone_91.py --phase post-reboot --vc-host 10.22.1.100 --esx-host 10.22.1.99 --sso-user administrator@vsphere.local --vc-root-pw 'password' --esx-root-pw 'password' --sso-password 'password'
```

### 2.2.场景二：仅授权VC9.1 (本次实验仅授权VC9.1)

- 本次实验仅授权vCenter9.1

```bash
python3 scripts/standalone_91.py --no-esxi --phase all --vc-host 10.22.7.10 --sso-user administrator@vsphere.local --vc-root-pw 'password'  --sso-password 'password' --esx-host 10.22.7.9
```

## 3.授权后的验证

> 激活完成后可以在按钮中看到授权日期和授权的功能

![图片](img_001.webp)<br> ![图片](img_002.webp)<br> ![图片](img_003.webp)
