---
title: "Ansible 自动化运维② - 工具与模块"
date: 2021-10-09T21:22:00+08:00
lastmod: 2021-10-28T16:26:00+08:00
categories:
  - "linux"
tags: ["Ansible", "自动化运维", "Linux", "模块"]
series: ["Ansible 自动化运维"]
series_order: 2
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/15387809.html"
---
<strong>参考：</strong>

- [Ansible Documentation](https://docs.ansible.com/)
- [Ansible 中文权威指南 — 国内最专业的 Ansible 中文官方学习手册 (ansible-tran.readthedocs.io)](https://ansible-tran.readthedocs.io/en/latest/index.html#)

## 一、Ansible 的工具

### 1.1 Ansible 的工作前提

![image-20211008225502092](img_001.webp)

<strong>Ansible 正常工作需要满足两个前提：</strong>

1. 主控机与被控机都要开启 SSH 服务
2. 主控机与被控即都要装有 Python

### 1.2 Ansible 的安装文件

```bash
[root@localhost /]# rpm -ql ansible | more
/etc/ansible
/etc/ansible/ansible.cfg
/etc/ansible/hosts
/etc/ansible/roles
/usr/bin/ansible
/usr/bin/ansible-config
/usr/bin/ansible-connection
/usr/bin/ansible-console
/usr/bin/ansible-doc
/usr/bin/ansible-galaxy
/usr/bin/ansible-inventory
/usr/bin/ansible-playbook
/usr/bin/ansible-pull
/usr/bin/ansible-vault
--More--
```

<strong>通过 `rpm -ql ansible | more` 命令可查看 Ansible 的相关文件：</strong>

`/etc/ansible/ansible.cfg`：默认 ansible 的默认配置文件位置

`/etc/ansible/hosts` ：默认 inventory 主机清单位置

`/etc/ansible/roles`：默认 inventory 角色位置

`/usr/bin/ansible`：ansible 命令的文件

`/usr/lib/python3.6/site-packages/ansible`：提供 Python 模块

`/usr/share/man/man1/` ：帮助文档

<strong>备注：</strong>RPM（红帽软件包管理器）。RPM 有点像 Windows 系统中的控制面板，会建立统一的数据库文件，详细记录软件信息并能够自动分析依赖关系。

### 1.3 Ansible 的配置文件

```bash
[root@localhost /]# grep "^\[" /etc/ansible/ansible.cfg
[defaults]
[inventory]
[privilege_escalation]
[paramiko_connection]
[ssh_connection]
[persistent_connection]
[accelerate]
[selinux]
[colors]
[diff]
```

以下是`/etc/ansible/ansible.cfg`中配置块的含义：

`[defaults]`：默认常用配置

`[inventory]`：主机清单插件

`[privilege_escalation]`：用于提权

`[paramiko_connection]`：Python paramiko 模块的连接设备（默认 SSH）

`[ssh_connection]`：SSH 连接设置

`[persistent_connection]`：长连接设置

`[accelerate]`：加速模式的配置

`[selinux]`：selinux 设置

`[colors]`：输出结果颜色的设置

`[diff]`：输出不同的设置

### 1.4 Ansible 的相关工具

```bash
[root@localhost /]# ansible
ansible             ansible-doc         ansible-pull
ansible-config      ansible-galaxy      ansible-vault
ansible-connection  ansible-inventory   
ansible-console     ansible-playbook 
```

<strong>输入 `ansible` 然后双击 Tab 键</strong>

`ansible`：主程序，临时命令执行工具

`ansible-doc`：用于查看配置文档，模块功能

`ansible-galaxy`：用于上传、下载 Roles 模块，需要网络

`ansible-playbook`：用于定制自动化任务，编排剧本的工具

`ansible-pull`：用于远程执行命令的工具

`ansible-vault`：文件加密工具

`ansible-console`：基于 Console 界面与用户交互的执行工具

<strong>利用 ansible 实现管理的主要方式：</strong>

1. 临时命令使用场景 —> Ad-hoc
2. 大型项目场景，有规划过程 —> Ansible-playbook

#### 1.4.1 【帮助工具】Ansible-doc

```bash
[root@localhost /]# ansible-doc -l | wc -l
3387
```

`ansible-doc -l | wc -l` ：可以查看 ansible 有多少个模块

`ansible-doc -l | grep <模块>` ：可以查看相关的模块

`ansible-doc <模块>` ：可以查看对应模块的详细功能

#### 1.4.2 【角色共享】Ansible-galaxy

- Ansible-galaxy 官网：[Ansible Galaxy](https://galaxy.ansible.com/)
  Galaxy 中可以下载到写好的 Roles（Roles 可以理解为 Playbook 的集合）

<strong>Galaxy 安装一个 Nginx Rols 的示例：</strong>

1. 以 Web 类为例

![image-20211009201055552](img_002.webp)

1. 下载一个 Nginx

![image-20211009201158736](img_003.webp)

![image-20211009201251326](img_004.webp)

1. 通过命令`ansible-galaxy install <模块>`安装

```bash
[root@localhost /]# ansible-galaxy install geerlingguy.nginx

- downloading role 'nginx', owned by geerlingguy

- downloading role from https://github.com/geerlingguy/ansible-role-nginx/archive/3.1.0.tar.gz
- extracting geerlingguy.nginx to /root/.ansible/roles/geerlingguy.nginx
- geerlingguy.nginx (3.1.0) was installed successfully
```

1. 安装完之后，默认会放在用户家目录下的.ansible 目录中

默认放在：`/root/.ansible/roles/<角色>`

```bash
[root@localhost geerlingguy.nginx]# pwd
/root/.ansible/roles/geerlingguy.nginx
```

1. 会有以下的目录及文件 
    ![图片](img_005.webp)

各个文件夹下文件的作用后面补充

#### 1.4.3 【剧本工具】Ansible-playbook

`ansible-playbook <剧本>` ：用于执行写好的剧本

#### 1.4.4 【加密工具】Ansible-vault

`ansible-vault encrypt <剧本>`：加密 Playbook

`ansible-vault decrypt <剧本>`：解密 Playbook

`ansible-vault view <剧本>`：查看加密的 Playbook

`ansible-vault edit <剧本>`：编辑加密的 Playbook

`ansible-vault create <剧本>`：创建新的加密的 Playbook

<strong>加解密的示例：</strong>

1. 一个未加密的 test.yml 文件
   ![image-20211009203813324](img_006.webp)
2. 将 test.yml 加密
   ![image-20211009204011619](img_007.webp)

#### 1.4.5 【交互工具】Ansible-console

```bash
[root@localhost /]# ansible-console
Welcome to the ansible console.
Type help or ? to list commands.

root@all (2)[f:5]$ cd vm_group
root@vm_group (2)[f:5]$ ping
vm2 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": false,
    "ping": "pong"
}
vm1 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": false,
    "ping": "pong"
}
root@vm_group (2)[f:5]$ 
```

<strong>通过 `ansible-console` 工具，可以实现交互输入命令</strong>

`forks n`：设置并发数

`cd <主机组>`：切换主机组

`list`：列出主机组列表

`help`&`?`：列出内置命令

`ping`：ping 测试（当前主机组）

## 二、Ansible 的模块

<strong>参考：</strong>

- [简介 — 国内最专业的 Ansible 中文官方学习手册](http://www.ansible.com.cn/docs/modules_intro.html)

### 2.1 Ansible 模块简介

我们可以通过 `ansible-doc -l` 查看所有的模块。

通过 `ansible-doc <模块>` 查看指定模块的帮助信息。

模块有两种调用方式，一种通过 ad-hoc 命令行，另一种通过 playbook 调用。

<strong>第一种：ad-hoc 命令行</strong>

格式：`ansible <主机组> -m <模块> -a "key=value"`

通过 -m 指定模块，通过 -a 指定参数（key=value 的形式）

例如：

```bash
ansible webservers -m service -a "name=httpd state=started"
ansible webservers -m ping
ansible webservers -m command -a "/sbin/reboot -t now"
```

<strong>第二种：playbook 剧本</strong>

例如：

1. 以简单 key:value 的形式传递参数

```yaml
- name: reboot the servers
  action: command /sbin/reboot -t now
```

​ 或者简写成：

```yaml
- name: reboot the servers
  command: /sbin/reboot -t now
```

1. 以 yaml 语法中的"complex args"传递参数

```yaml
- name: restart webserver
  service:
    name: httpd
    state: restarted
```

### 2.2 Ansible 模块速查

Ansible 中的模块种类有很多，如云计算类模块、集群类模块、命令类模块、数据库类模块、文件类模块、消息类模块、监控类模块等等。根据需求可以到网站中查找模块的详细说明。

至于一些常见的模块，后面专门整理一篇博文(✿◡‿◡)！

- [All modules — Ansible Documentation](https://docs.ansible.com/ansible/2.8/modules/list_of_all_modules.html)

所有内置的模块都可以到上面的文档中查找👆

![image-20211009210718193](img_008.webp)

### 2.3 共同的返回值

![image-20211009212111619](img_009.webp)

#### 2.3.1 Facts

一些模块返回"facts"（例如：setup 模块），这些是通过一个"ansible_facts"作为 key 和内部一些自动收集的值直接作为当前主机的变量并且他们不需要注册这些数据。

#### 2.3.2 Status

每一个模块都必须返回一个 status，来表示这个模块是成功的，是否有任何改变或者没有发生改变。当检查模式下发现模块不支持或者不满足某些条件，Ansible 自己会返回一个 status 并跳过这个模块。

#### 2.3.3 其他的共同返回值

如 msg，会被用来解释执行失败的原因或者是关于执行过程的一些说明。
