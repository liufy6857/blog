---
title: "ipmitool 命令入门：不依赖 OS 的服务器带外管理"
date: 2026-12-10T08:00:00
categories:
  - "tools"
  - "linux"
tags: ["ipmitool", "IPMI", "BMC", "带外管理", "服务器运维"]
params:
aliases:
  - "/posts/ipmitool命令入门-不依赖OS的服务器带外管理/"
---
服务器宕机了，SSH 连不上，操作系统没有任何响应。这时候能把你从机房或电话线那头“救”回来的，往往不是 shell，而是 **BMC** 和 **ipmitool**。

ipmitool 是管理 IPMI 设备最主流的命令行工具。它不依赖服务器的 CPU、BIOS 或操作系统，只要 BMC 还活着，你就能查硬件、看日志、开关机、甚至重装系统。这篇文章从基础概念讲到常用命令和实战场景，帮你把 ipmitool 真正用起来。

## 先搞清三个东西：IPMI、BMC、ipmitool

**IPMI**（Intelligent Platform Management Interface）是一个开放标准的硬件管理接口规范，定义了嵌入式管理子系统之间如何通信。它的信息交换通过 **BMC**（Baseboard Management Controller，基板管理控制器）完成。

**BMC** 是服务器主板上的一颗独立芯片，不依赖主 CPU、BIOS 或操作系统运行。它负责传感器监控、事件日志、远程电源控制和硬件资产管理，是服务器“带外管理”的大脑。普通 PC 通常没有 BMC，而服务器产品几乎必配。

不同厂商给自家 BMC 起了不同的名字，但底层都兼容 IPMI：

| 厂商 | BMC 管理接口叫法 |
| --- | --- |
| Dell | iDRAC |
| HPE | iLO |
| 华为 | iBMC |
| 浪潮 | IPMI |
| 联想 | XCC |
| H3C | HDM |
| IBM | IMM |

而 **ipmitool** 就是向 BMC 发送 IPMI 命令的命令行客户端。它支持 Linux、Windows 和 macOS，通常包含在服务器硬件管理包或系统仓库中。

**带外管理的核心价值：** 操作系统挂了、网络断了、SSH 进不去，只要 BMC 的网络和电源还在，你就仍然能对服务器做电源控制、硬件诊断和远程 KVM/串口操作。

## 安装与连接：一条命令的结构

### 安装

```bash
# CentOS / RHEL
yum install -y ipmitool

# Debian / Ubuntu
apt install -y ipmitool

# Arch Linux
pacman -Sy ipmitool
```

Windows 用户可下载对应版本，解压后将目录加入 `PATH`，在 cmd 中使用。

### 连接语法

远程操作的标准命令骨架如下：

```bash
ipmitool -I lanplus -H <BMC_IP> -U <用户名> -P <密码> <子命令>
```

- `-I lanplus`：使用 IPMI 2.0 的 RMCP+ 协议，加密和兼容性更好，建议优先使用。
- `-H`：BMC 的 IP 地址。
- `-U` / `-P`：BMC 用户名和密码。
- 若在服务器本机通过系统接口操作，可省略 `-H/-U/-P`，直接 `ipmitool <子命令>`。

先跑一条最简单的命令验证连通性：

```bash
ipmitool -I lanplus -H 192.168.1.100 -U ADMIN -P yourpass bmc info
```

如果输出中能看到 `Device ID`，说明与 BMC 的通信正常。

## 常用子命令速查

ipmitool 的子命令很多，但日常运维高频使用的集中在以下几类。先记住“**看状态、管电源、读硬件、配网络**”四条主线，就能覆盖大部分场景。

> 文中的 `ipmitool ...` 里的 `...` 不是 ipmitool 的语法，也不是必须输入的字符，它只是一个**省略占位符**，代表前面已经介绍过的远程连接参数：
>
> `-I lanplus -H <BMC_IP> -U <用户名> -P <密码>`

### 1. chassis / power：机箱与电源控制

```bash
# 查看机箱整体状态
ipmitool ... chassis status

# 查看电源状态
ipmitool ... chassis power status

# 开机 / 关机 / 重启 / 强制下电
ipmitool ... chassis power on
ipmitool ... chassis power off
ipmitool ... chassis power reset
ipmitool ... chassis power cycle
```

`chassis status` 会返回电源是否开启、过载、故障、前面板锁定等关键信息。`power reset` 是强制重启，`power cycle` 是先下电再上电，两者在硬件卡死场景下行为不同，操作前需确认。

### 2. sensor / sdr：传感器与硬件健康

```bash
# 列出所有传感器的当前读数
ipmitool ... sdr list

# 查看某个传感器的详细信息和阈值
ipmitool ... sensor list
ipmitool ... sensor get "CPU Temp"
```

`sdr list` 是最常用的“一眼看健康”命令，输出涵盖 CPU 温度、电压、风扇转速、电源模块状态等。当服务器风扇狂转或温度告警时，先跑这条命令定位异常传感器。

### 3. sel：系统事件日志

```bash
# 查看 SEL 日志
ipmitool ... sel list

# 查看 SEL 信息概览
ipmitool ... sel info

# 清空 SEL（谨慎）
ipmitool ... sel clear
```

SEL 记录的是 BMC 捕获的硬件事件，包括温度越界、电源故障、内存 ECC 错误、风扇失效等。服务器重启原因不明时，`sel list` 往往是最快接近真相的入口。

### 4. fru：资产与硬件信息

```bash
ipmitool ... fru print
```

FRU（Field Replaceable Unit）信息包含主板、机箱、电源、背板等可替换单元的制造商、型号、序列号和生产日期。资产盘点和报修时，`fru print` 能一次性拿到硬件“身份证”信息。

### 5. lan：BMC 网络配置

```bash
# 查看当前 LAN 通道配置
ipmitool ... lan print 1

# 设置静态 IP / 掩码 / 网关
ipmitool ... lan set 1 ipsrc static
ipmitool ... lan set 1 ipaddr 192.168.1.100
ipmitool ... lan set 1 netmask 255.255.255.0
ipmitool ... lan set 1 defgw ipaddr 192.168.1.1

# 使配置生效（部分机型需要 cold reset）
ipmitool ... mc reset cold
```

BMC 的 IP 配置是带外管理的前提。如果换了网段后 ipmitool 连不上，先确认 BMC 的 LAN 通道和 IP 设置是否正确。

### 6. user：BMC 用户管理

```bash
# 列出用户槽位
ipmitool ... user list 1

# 设置用户名和密码
ipmitool ... user set name 4 monitor
ipmitool ... user set password 4 yourpass

# 启用用户
ipmitool ... user enable 4
```

建议为监控系统和运维人员分配独立账号，避免多人共用 ADMIN 账号导致审计困难。

### 7. sol：Serial over LAN

```bash
ipmitool ... sol activate
ipmitool ... sol deactivate
```

SOL 把服务器的串口重定向到网络，在操作系统没有网络、但需要看启动日志或进入单用户模式时非常有用。退出 SOL 的常用转义序列是 `~.`。

## 四个真实运维场景

### 场景一：服务器失联，需要强制重启

```bash
# 先看电源和机箱状态
ipmitool -I lanplus -H 10.0.0.50 -U ops -P **** chassis power status

# 确认后强制下电再上电
ipmitool -I lanplus -H 10.0.0.50 -U ops -P **** chassis power cycle
```

当 OS 完全无响应、SSH 超时，`power cycle` 比 `reset` 更彻底。如果 BMC 还能响应，这套动作不需要到机房。

### 场景二：温度告警，快速定位异常传感器

```bash
ipmitool ... sdr list | grep -i -E "temp|fan|volt"
```

过滤温度、风扇和电压项，结合 `sensor get` 查看阈值，判断是散热问题、风扇故障还是环境温度过高。

### 场景三：服务器意外重启，查原因

```bash
ipmitool ... sel list
ipmitool ... sel elist
```

重点看重启时间点附近的事件：电源丢失、温度临界、内存错误、看门狗触发等。SEL 是硬件层面的“黑匣子”。

### 场景四：批量盘点服务器硬件资产

```bash
for ip in 10.0.0.51 10.0.0.52 10.0.0.53; do
  echo "===== $ip ====="
  ipmitool -I lanplus -H $ip -U monitor -P **** fru print | \
    grep -E "Product Name|Serial|Manufacturer"
done
```

把 `fru print` 的输出管道给 grep，可以快速抽取型号和序列号，比逐台登录 BMC Web 界面高效得多。

生产环境中执行 `power off`、`power cycle`、`sel clear`、`mc reset cold` 前务必确认影响范围。BMC 操作绕过了操作系统，没有二次确认，一条命令就可能让业务中断。

## 几个容易踩的坑

- **`-I lanplus` 不是可选装饰。** 老旧的 `lan` 接口只支持 IPMI 1.5，在较新 BMC 上可能被禁用或存在兼容性问题，远程操作优先用 `lanplus`。
- **BMC 的 IP 不一定能 ping 通。** 部分 BMC 的带外地址不响应 ICMP，连通性以 `bmc info` 或 `chassis status` 的结果为准，不要只靠 ping 判断。
- **`lan set` 之后可能需要 cold reset。** 部分机型修改 IP 后不会立即生效，执行 `mc reset cold` 会短暂中断 BMC 管理通道，但通常不影响业务系统。
- **不同厂商的 OEM 命令差异很大。** 标准 IPMI 命令跨厂商通用，但风扇调速、高级日志、RAID 状态等往往依赖 `raw` 或 OEM 子命令，换机型时需要重新查文档。

ipmitool 不是一个需要“背下来”的工具，而是一个需要建立肌肉记忆的应急入口。先把 `chassis power`、`sdr list`、`sel list`、`fru print`、`lan print/set` 这五组命令用熟，就已经能覆盖带外管理 80% 的日常场景。剩下的，遇到具体问题时再查子命令即可。
