---
title: "RHEL9.4 搭建 NetBackup 10.5（单节点）"
date: 2024-11-13T11:11:39+08:00
lastmod: 2024-11-15T12:08:44+08:00
categories:
  - "storage"
tags: ["备份", "NBU", "RHEL 9"]
---

## 零、前言

> 尝试搭建全新的Netbackup 10.5
>
> ！！注意：目前没有10.5的破解版或序列号，因此本文档仅用于试用60天！！

## 一、环境信息

- 文章更新时间：2024年11月13日 11:13:04
- 操作系统：
  - Red Hat Enterprise Linux release 9.4 (Plow)
  - Master Server 最小 16G内存，https://sort.veritas.com/checklist/install
  - Media Server 最小 4G内存，https://sort.veritas.com/checklist/install

  - <strong>！！！不能是btrfs分区！！！</strong>
  - <strong>！！！必须是ext4 或 xfs 分区！！！</strong>
- 软件版本：
  - NetBackup_10.5_LinuxR_x86_64.tar.gz
- 参考链接：
  ```text
  以下内容大部分摘自官方文档：《在 Linux 上安装 NetBackup 主服务器软件》
  https://www.veritas.com/support/zh_CN/doc/32192901-162341990-0/v13834345-162341990
  ```

## 二、安装 NetBackup 主服务器软件

### 0、准备环境

##### [RHEL 9] 配置yum源

先为RHEL 配置yum源，可以参考：[RHEL9 搭建网页版Redhat光盘源](https://wiki.imoke.org/RedHat/RHEL9%20%E6%90%AD%E5%BB%BA%E7%BD%91%E9%A1%B5%E7%89%88Redhat%E5%85%89%E7%9B%98%E6%BA%90.html)

##### 安装镜像

```bash
yum install -y wget tar
yum install -y libnsl # 第2步需要
yum install -y chkconfig # 第6步需要
# 安装图形界面，启动用
yum groupinstall "Server with GUI" -y
systemctl set-default graphical.target
```

```bash
# 切换英文语言（不必须）
export LANG="en_US.UTF-8"
```

```bash
# 禁用SELINUX
setenforce 0
sed -i 's/SELINUX=enforcing/SELINUX=disabled/' /etc/selinux/config
sestatus
# 重启
```

###### 配置域名解析

在DNS上完成的，可以忽略下面

```bash
echo "10.50.100.71 xyznbumaster01.xyz.art xyznbumaster01" >>/etc/hosts
echo "10.50.100.73 xyznbumedia03.xyz.art xyznbumedia03" >>/etc/hosts
```

```bash
# 切换至root
sudo -i

# Download
cd $HOME
wget "http://d.imoke.local/Server/NetBackup%28NBU%29/NetBackup_10.5/NetBackup_10.5_LinuxR_x86_64.tar.gz"

# Unzip
tar zxvf NetBackup_10.5_LinuxR_x86_64.tar.gz
rm -rf $HOME/NetBackup_10.5_LinuxR_x86_64.tar.gz
```

##### 测试许可

```text
KJX6-ICPO-23VC-R343-4O4O-4O4O-7777-7777-77EN-PP
```

```bash
wget -O /root/veritas_customer_registration_key.json "http://d.imoke.local/Server/NetBackup%28NBU%29/NetBackup_10.2_crack/veritas_customer_registration_key.json"
```

##### 创建服务用户账户（第6步需要）

```bash
# 组名：netbackupgroup
# 账户名：netbackup

groupadd netbackupgroup
groupadd nbwebgrp
useradd -g netbackupgroup -c 'NetBackup Step 6 Account' -d /usr/openv/ netbackup
usermod -a -G nbwebgrp netbackup

useradd -g nbwebgrp -c 'NetBackup Web Services account' -d /usr/openv/wmc nbwebsvc
```

##### 操作系统调整（RHEL部分已满足，略过）

```bash
# RHEL 9
# cat /proc/sys/kernel/sem
# 32000	1024000000	500	32000
# RHEL已满足，略过
```

###### `ulimit -n`

```bash
# vi /etc/security/limits.conf

*               soft    core           unlimited
*               hard    core           unlimited
*               soft    nofile         16384
*               hard    nofile         63535
```

```bash
sysctl -a | grep keepalive_time
# net.ipv4.tcp_keepalive_time = 7200
# RHEL已满足，略过
```

###### DefaultTasksMax 值

```text
https://www.veritas.com/support/en_US/article.100042987
```

```bash
# RHEL 9 不需要执行下面的命令，默认 23162 已大于 512
systemctl show --property DefaultTasksMax
# DefaultTasksMax=101985

# RHEL已满足，略过
```

### 1、以 root 身份登录到服务器。

```bash
cd NetBackup_10.5_LinuxR_x86_64/
./install
ERROR:   ./install must be run while logged in as root.
```

### 2、导航到 ESD 映像（下载的文件）所在的位置并输入以下所示命令：

```bash
cd NetBackup_10.5_LinuxR_x86_64/
./install
```

### 3、当显示以下消息时，请按 Enter 继续：

![image-20241113175342013](img_001.webp)

### 4、primary server 确认

```bash
Starting NetBackup Deduplication installer
checking dir: /tmp/pdde_pkg_dir_1932
NetBackup Deduplication preinstall check passed
Running install analysis tool.

Is this host the primary server? [y,n] (y)
# ------------------------------------
# y
# ------------------------------------
```

### 5、如果需要对主服务器执行灾难恢复

```bash
Are you currently performing a disaster recovery of a primary server? [y/n] (n)
# ------------------------------------
# n
# ------------------------------------
```

灾难恢复过程还需要额外的步骤和信息，本手册不会对这些步骤和信息进行说明。有更多信息可供查看。
[NetBackup 故障排除指南](http://www.veritas.com/docs/DOC5332)

### 6、出现此消息时，请提供要用于启动大多数后台驻留程序的服务用户帐户的名称。

```bash
Using nbwebsvc and nbwebgrp for the
NetBackup web service user and group.

nbwebsvc user exists.
ATTENTION! Provide the name of the service user account to be used to start
most of the daemons.
- It is not recommended to use the root user as the service user.
- The length of the service user name must be less than 32 characters.
- The service user name must contain only English characters.
- The nbwebsvc user should not be used as the service user.
- nbwebgrp must be a secondary group of the service user.
For more details, see the article: https://www.veritas.com/docs/100048220.

Enter the name of the service user account to be used to start most of the daemons:

# ------------------------------------
# 输入"netbackup"
# ------------------------------------
```

请注意下列事项：

- 不能将 root 用户用作服务用户。
- nbwebsvc 用户不应用作服务用户。
- nbwebgrp 必须是服务用户的辅助组。
- /usr/openv 目录的所有权将更改至安装期间在此处指定的新服务用户帐户。
- 如果要在安装后更改服务用户帐户，请使用 nbserviceusercmd –changeUser 命令。
- 所有群集节点上的服务用户和服务用户 ID 必须相同。

有关服务用户帐户的更多详细信息，请参见以下链接：https://www.veritas.com/docs/100048220

如果输入 root 作为服务用户，则会看到以下所示的消息：

```bash
ATTENTION! The NetBackup services currently use a root system account, which is not recommended.
NetBackup is unable to use this account for the new scale-out database server process.
Provide an alternative account name that meets the following criteria:
- Root accounts are not allowed.
- The username must be 1-31 characters.
- The username must contain only English characters.
- The nbwebsvc user should not be used as the scale-out database user.

For more details, see the article:
  https://www.veritas.com/docs/100053091.

Enter the name of the system account which will own the scale-out database server process:
```

### 7、安装 IT Analytics Data Collector（代替OpsCenter）

```bash
NetBackup IT Analytics Data Collector can be optionally installed with NetBackup.
The data collector enables NetBackup reporting and analytics.
Be aware NetBackup IT Analytics Data Collector is currently not supported for
clustered primary servers. It is excluded if this is a clustered install no
matter the response to the install Analytics Data Collector question.

Do you want to install NetBackup IT Analytics Data Collector? [y,n] (y)
# ------------------------------------
# y
# ------------------------------------
```

###### 执行安装前检查

```bash
Checking for critical system conditions...

ok analytics_collector_check_critical: Packages required to install the Analytics Data Collector are present on this host
ok nbdb_maintenance_space: no NBDB maintenance required on new install: skipping
ok idirstruct_check: NetBackup is not present on this host: skipping
ok nb_license_check_critical: Inapplicable for new NetBackup installation: skipping
ok db_ping_check: Inapplicable for new NetBackup installation: skipping
ok media_server_cluster_upgrade: NetBackup is not installed: skipping
ok wsl_account: User [nbwebsvc] belongs to group [nbwebgrp]
ok broker_mode_check: Inapplicable for fresh NetBackup installation: skipping
ok tomcat_certificates: Inapplicable for new NetBackup installation: skipping
ok nb_keysize_env_value: No issues found in environment variable NB_KEYSIZE value.
ok client_name_primary_check: Inapplicable for new NetBackup installation: skipping
ok eca_cert_sha1: Inapplicable for new NetBackup installation: skipping
ok remote_emm: NetBackup is not installed: skipping
ok unsupported_robot_types_critical: Inapplicable for new NetBackup installation: skipping
ok nbdb_ntfs_dir_symlink: Inapplicable on Linux: skipping
ok db_files_check: Inapplicable for new NetBackup installation: skipping
ok smartcard_conf_check: Inapplicable for new NetBackup installation: skipping
ok server_conf_settings_critical: Inapplicable for new NetBackup installation: skipping
ok critical_services_check: Inapplicable for non-Windows platforms: skipping
ok nb_version_check: NetBackup is not present on this host: skipping
ok defaulttasksmax_check: Inapplicable - this is not a SUSE Linux Enterprise server version 12.3 or higher: skipping
ok websvc_user_login_shell: Inapplicable for Linux or Windows, this is Linux: skipping
ok service_user_critical: The user [netbackup] exists and meets all the critical requirements to be a service user.
ok certmapinfo_check: Inapplicable for new NetBackup installation.: skipping
ok primary_server_name: Inapplicable for non-Windows install: skipping
ok missing_binaries_critical: binaries [libtirpc.so.3] exist on the system.
ok unsupported_platform: Host is a supported platform: Linux 5.14.0-427.13.1.el9_4.x86_64.
ok localhost_check_critical: Inapplicable for new NetBackup installation: skipping
ok be_nb_same_host: Inapplicable on Linux: skipping
ok ea_check: Inapplicable for new NetBackup installation: skipping
ok java_key_store: Inapplicable for new NetBackup installation: skipping
ok cloudcatalyst_check: Inapplicable for new installs: skipping

Checking for non-critical system conditions...

ok active_db_template_policy: Inapplicable for new NetBackup installation: skipping
ok nb_license_check_noncritical: Inapplicable for new NetBackup installation: skipping
ok semaphore_limits: semaphore limits are high enough
ok look_for_permissions: File permissions are appropriate for non-root user.
ok server_conf_settings_noncritical: Inapplicable for new NetBackup installation: skipping
ok fingerprint_map_check: Inapplicable for new NetBackup installation: skipping
ok win8dot3_check: Inapplicable for non-Windows platforms: skipping
ok unsupported_robot_types_noncritical: Inapplicable for new NetBackup installation: skipping
ok os_update_level: Inapplicable on Linux: skipping
ok pddei_package_check: Inapplicable for new NetBackup installations: skipping
ok webserver_tunnel_config: Inapplicable for new NetBackup installation: skipping
ok acl_support_check: Filesystem that is mounted on /var supports ACL.
ok minimum_memory_check: System meets minimum memory requirement.
ok nbac_eol_check: Inapplicable for new NetBackup installation: skipping
ok localhost_check_noncritical: Loopback addresses [127.0.0.1, ::1] exist in hosts file.
ok service_user_noncritical: The user [netbackup] exists and meets all the noncritical requirements to be a service user.
ok missing_binaries_noncritical: binaries [libncurses.so.6] exist on the system.
ok ephemeral_port_range: The ephemeral port range does not include ports used by NetBackup services.
ok port_availability_check: Ports (443, 1556, 3652) are available for NetBackup services.
ok hotfix_auditor: NetBackup is not installed or there is no hotfix or EEB data present. Skipping HF/EEB Auditor check.
ok file_max_check: fs.file-max 9223372036854775807 is high enough.
ok primarykey_check: Inapplicable for new NetBackup installation: skipping
ok wmc_dir_ownership_check: Inapplicable for upgrade to non-primary server: skipping
ok websvc_password_check: The password for nbwebsvc is set to never expire.
ok rbac_config_check: Inapplicable for new NetBackup installation: skipping
ok nb_audit_table_size_check: Inapplicable for fresh NetBackup installation: skipping
ok java_path_check: Inapplicable for non-Windows platform: skipping
ok asset_db_api: Inapplicable for new NetBackup installation: skipping
ok k8s_policy_check: Inapplicable for new NetBackup installation: skipping
ok postgres_check: Preinstall check for PostgreSQL passed
ok ulimit_root: open file ulimit 16384 is high enough.
ok api_keys_check: Inapplicable for new NetBackup installation: skipping
ok selinux_status_check: SELinux is in disabled.
```

### 8、确认 NetBackup 安装位置

显示以下问题时，请按 Enter 接受默认的回答 (y)。

```bash
The NetBackup and Media Manager software is built for use on LINUX_RH_X86 hardware.
Do you want to install NetBackup and Media Manager files? [y,n] (y)
# ------------------------------------
# y
# ------------------------------------
```

如果首次安装，会默认安装到 `/usr/openv` ，不会出现下面的提示。

> 显示以下问题时，请选择安装 NetBackup 和介质管理器软件的位置：
>
> ```bash
> NetBackup and Media Manager are normally installed in /usr/openv.
> Is it OK to install in /usr/openv? [y,n] (y)
> # ------------------------------------
> # y
> # ------------------------------------
> ```
>
> 要接受默认的回答 (y)，请按 Enter。
> 要更改安装位置，请键入 n 并按 Enter。然后输入相应的目标。
> 您可找到有关安装文件夹限制的附加信息。
> 请参见第 15 页的“对 NetBackup 安装目录的限制”。

### 9、开始安装

安装过程，见最下面的《P.S.整个安装记录》

需要等待较长时间

### 10、NetBackup license

```bash
How to download a NetBackup license?
For the detailed steps on downloading NetBackup licenses, refer to the article: https://www.veritas.com/support/en_US/article.100058779

Are the license files downloaded from the Veritas licensing portal? (y/n):
# ------------------------------------
# n
# ------------------------------------
```

- 如果回复 <strong>y</strong>，系统将提示您提供许可证文件的文件路径。
- <strong>Enter the license file name including the path (for example - /usr/openv/slic.slf):</strong>
  - 提供许可证文件路径后，回复 <strong>y</strong> 添加此许可证文件：
  - <strong>Do you want to add this license? (y/n):</strong>
- 如果回复 <strong>n</strong>，系统将提示您是否使用评估许可证。
  - 如果回答 <strong>y</strong>，将安装有效期为 60 天的评估许可证。有关更多信息，请访问 [https://www.veritas.com/support/en_US/article.100058779。](https://www.veritas.com/support/en_US/article.100058779%E3%80%82)
  - 如果回答 <strong>n</strong>，安装程序将无法在没有许可证的情况下继续，它会正常退出。

```bash
The NetBackup evaluation license enables entire feature set and is valid for
60 days only. NetBackup will stop working once evaluation period has expired.
You can download production license from Veritas licensing portal and add that
license to NetBackup. All the configuration information and catalog data from
your evaluation version is retained.

Do you want to use a NetBackup evaluation license (y/n):
# ------------------------------------
# y
# ------------------------------------
```

### 11、设置主机名

```bash
If this machine will be using a different network interface than the
default (xyznbumaster01), the name of the preferred interface should be used
as the configured server name.  If this machine will be part of a
cluster, the virtual name should be used as the configured server name.

The domainname of this machine appears to be "xyz.art".
You may choose to use this domainname as part of your configured NetBackup server
name, or simply use "xyznbumaster01" as the configured NetBackup server name.


Would you like to use "xyznbumaster01.xyz.art" as the configured
NetBackup server name of this machine? [y,n] (y)
# ------------------------------------
# y
# ------------------------------------
```

### 12、添加Media Server

```bash
Media servers can be added during this installation or
to a NetBackup environment after installation completes.
Refer to the NetBackup Administrator's Guide, Volume I for
more information.

Do you want to add any media servers now? [y,n] (n)
# ------------------------------------
# n
# ------------------------------------
```

- 如果此主服务器不存在任何介质服务器，请按 Enter 并继续下一步。
- 如果此主服务器存在介质服务器，请键入y并输入每个介质服务器的名称。 
  输入介质服务器名称时，必须输入计算机名称和域名。例如：alpha.domain.com 
  其中 alpha 是计算机名称，domain.com 是域名。
- 您在此处输入的介质服务器名称会自动添加到主服务器上的 bp.conf 文件 
  中。稍后安装介质服务器软件之后，主服务器即可与介质服务器通信。
- 要将介质服务器添加到现有的和正常运行的 NetBackup 环境中，您不能使 
  用本指南中的过程。有关如何将介质服务器添加到现有和正常运行的
- NetBackup 环境的完整详细信息，请参见 NetBackup 管理指南，第 I 卷。

###### 会在这里卡很久。

```bash
Picked up JAVA_TOOL_OPTIONS: -Duser.language=en -Duser.country=US
Generated 256-bit AES secret key
Starting the NetBackup Web Management Console.
Configuring Message Queue Broker Service.
```

### 13、当显示以下问题时，回答该问题：

```text
Do you want to start the job-related NetBackup daemons
so backups and restores can be initiated? [y,n] (y)
```

- 如果有（或希望有）群集 NetBackup 服务器，请键入 n。
- 如果采用非群集模式安装，请按 Enter 接受默认的回答 (y)，然后启动NetBackup 进程和 EMM 服务器。

### 14、开通防火墙

```bash
# PBX port
firewall-cmd --zone=public --add-port=1556/tcp --permanent
firewall-cmd --zone=public --add-port=1557/tcp --permanent
# VNETD
firewall-cmd --zone=public --add-port=13724/tcp --permanent

firewall-cmd --reload
```

## 三、测试效果

### 登录

```bash
# 这里有两个问题：
1）如果你用root账户启动管理界面"NetBackup Administration Console"，需要配置DISPLAY，否则无法启动；
2）如果你用普通用户启动，则注意需要登陆账号的位置用root用户登录。

本文选择第2种方式。
```

```bash
# 切换至普通用户，并且在图形界面下
cd /usr/openv/netbackup/bin/
./jnbSA

# ！！ 注意，用户名写root  ！！
```

### 登陆界面

![image-20231010100958516](img_002.webp)

##### 首次登陆会提示证书信任

![image-20231010105503024](img_003.webp)

##### 这是root用户登录后的界面

![image-20231010101034994](img_004.webp)

##### 这是普通用户登录后的界面

![image-20231010100254462](img_005.webp)

## 补充说明

查询硬件兼容性：https://sort.veritas.com/checklist/install

## P.S.故障排查

#### 1、libnsl.so.1

```text
ERROR:   The library libnsl.so.1 is not present on the target host.
         Aborting ...
```

```text
yum install -y libnsl
```

#### 2、not ok analytics_collector_check_critical: Package(s) [chkconfig] are not installed.

```bash
yum install -y chkconfig
```

#### 3、not ok selinux_status_check: SELinux is in enforcing.

```bash
# 关闭SELINUX
setenforce 0
sed -i 's/SELINUX=enforcing/SELINUX=disabled/' /etc/selinux/config
sestatus
```

### P.S.整个安装记录

```bash
[root@xyznbumaster01 ~]# cd NetBackup_10.5_LinuxR_x86_64/
./install


Veritas Installation Script
Copyright (c) 2024 Veritas Technologies LLC. All rights reserved.


	Installing NetBackup Server Software


Please review the VERITAS SOFTWARE LICENSE AGREEMENT located on
the installation media before proceeding. The agreement includes
details on the NetBackup Product Improvement Program.

For NetBackup installation and upgrade information specific to your
platform and to find out if your installed EEBs or hot fixes are
contained in this release, check the Installation and Upgrade checklists
and the Hot Fix and EEB Release Auditor, both available on the Veritas
Services and Operations Readiness Tools (SORT) page:
https://sort.veritas.com/netbackup.

ATTENTION! NetBackup IT Analytics replaces OpsCenter as the
reporting tool for NetBackup. Any OpsCenter configuration
settings will be removed after a successful upgrade.
For more information, please see:
https://www.veritas.com/support/en_US/article.100052742

ATTENTION!  To help ensure a successful upgrade to NetBackup 10.5,
please visit the NetBackup Upgrade Portal:
https://www.veritas.com/support/en_US/article.100032801.

Do you wish to continue? [y,n] (y)
Starting NetBackup Deduplication installer
checking dir: /tmp/pdde_pkg_dir_1932
NetBackup Deduplication preinstall check passed
Running install analysis tool.

Is this host the primary server? [y,n] (y) y
Are you currently performing a disaster recovery of a primary server? [y,n] (n)

Using nbwebsvc and nbwebgrp for the
NetBackup web service user and group.

nbwebsvc user exists.
ATTENTION! Provide the name of the service user account to be used to start
most of the daemons.
- It is not recommended to use the root user as the service user.
- Accounts with sudo privileges are not allowed.
- The length of the service user name must be less than 32 characters.
- The service user name must contain only English characters.
- The nbwebsvc user should not be used as the service user.
- nbwebgrp must be a secondary group of the service user.
For more details, see the article: https://www.veritas.com/docs/100048220.

Enter the name of the service user account to be used to start most of the daemons: netbackup

NetBackup IT Analytics Data Collector can be optionally installed with NetBackup.
The data collector enables NetBackup reporting and analytics.
Be aware NetBackup IT Analytics Data Collector is currently not supported for
clustered primary servers. It is excluded if this is a clustered install no
matter the response to the install Analytics Data Collector question.

Do you want to install NetBackup IT Analytics Data Collector? [y,n] (y) y

Including the installation of NetBackup IT Analytics Data Collector if this
is not a clustered primary server install.

Using port 13787 for NetBackup scale-out database connection pool service.

File /tmp/NBInstallAnswer.conf does not exist. NB_FIPS_MODE is set to DISABLE.
The private_tmp value is /tmp/par_tmp.1851

Checking for critical system conditions...

ok analytics_collector_check_critical: Packages required to install the Analytics Data Collector are present on this host
ok nbdb_maintenance_space: no NBDB maintenance required on new install: skipping
ok idirstruct_check: NetBackup is not present on this host: skipping
ok nb_license_check_critical: Inapplicable for new NetBackup installation: skipping
ok db_ping_check: Inapplicable for new NetBackup installation: skipping
ok media_server_cluster_upgrade: NetBackup is not installed: skipping
ok wsl_account: User [nbwebsvc] belongs to group [nbwebgrp]
ok broker_mode_check: Inapplicable for fresh NetBackup installation: skipping
ok tomcat_certificates: Inapplicable for new NetBackup installation: skipping
ok nb_keysize_env_value: No issues found in environment variable NB_KEYSIZE value.
ok client_name_primary_check: Inapplicable for new NetBackup installation: skipping
ok eca_cert_sha1: Inapplicable for new NetBackup installation: skipping
ok remote_emm: NetBackup is not installed: skipping
ok unsupported_robot_types_critical: Inapplicable for new NetBackup installation: skipping
ok nbdb_ntfs_dir_symlink: Inapplicable on Linux: skipping
ok db_files_check: Inapplicable for new NetBackup installation: skipping
ok smartcard_conf_check: Inapplicable for new NetBackup installation: skipping
ok server_conf_settings_critical: Inapplicable for new NetBackup installation: skipping
ok critical_services_check: Inapplicable for non-Windows platforms: skipping
ok nb_version_check: NetBackup is not present on this host: skipping
ok defaulttasksmax_check: Inapplicable - this is not a SUSE Linux Enterprise server version 12.3 or higher: skipping
ok websvc_user_login_shell: Inapplicable for Linux or Windows, this is Linux: skipping
ok service_user_critical: The user [netbackup] exists and meets all the critical requirements to be a service user.
ok certmapinfo_check: Inapplicable for new NetBackup installation.: skipping
ok primary_server_name: Inapplicable for non-Windows install: skipping
ok missing_binaries_critical: binaries [libtirpc.so.3] exist on the system.
ok unsupported_platform: Host is a supported platform: Linux 5.14.0-427.13.1.el9_4.x86_64.
ok localhost_check_critical: Inapplicable for new NetBackup installation: skipping
ok be_nb_same_host: Inapplicable on Linux: skipping
ok ea_check: Inapplicable for new NetBackup installation: skipping
ok java_key_store: Inapplicable for new NetBackup installation: skipping
ok cloudcatalyst_check: Inapplicable for new installs: skipping

Checking for non-critical system conditions...

ok active_db_template_policy: Inapplicable for new NetBackup installation: skipping
ok nb_license_check_noncritical: Inapplicable for new NetBackup installation: skipping
ok semaphore_limits: semaphore limits are high enough
ok look_for_permissions: File permissions are appropriate for non-root user.
ok server_conf_settings_noncritical: Inapplicable for new NetBackup installation: skipping
ok fingerprint_map_check: Inapplicable for new NetBackup installation: skipping
ok win8dot3_check: Inapplicable for non-Windows platforms: skipping
ok unsupported_robot_types_noncritical: Inapplicable for new NetBackup installation: skipping
ok os_update_level: Inapplicable on Linux: skipping
ok pddei_package_check: Inapplicable for new NetBackup installations: skipping
ok webserver_tunnel_config: Inapplicable for new NetBackup installation: skipping
ok acl_support_check: Filesystem that is mounted on /var supports ACL.
ok minimum_memory_check: System meets minimum memory requirement.
ok nbac_eol_check: Inapplicable for new NetBackup installation: skipping
ok localhost_check_noncritical: Loopback addresses [127.0.0.1, ::1] exist in hosts file.
ok service_user_noncritical: The user [netbackup] exists and meets all the noncritical requirements to be a service user.
ok missing_binaries_noncritical: binaries [libncurses.so.6] exist on the system.
ok ephemeral_port_range: The ephemeral port range does not include ports used by NetBackup services.
ok port_availability_check: Ports (443, 1556, 3652) are available for NetBackup services.
ok hotfix_auditor: NetBackup is not installed or there is no hotfix or EEB data present. Skipping HF/EEB Auditor check.
ok file_max_check: fs.file-max 9223372036854775807 is high enough.
ok primarykey_check: Inapplicable for new NetBackup installation: skipping
ok wmc_dir_ownership_check: Inapplicable for upgrade to non-primary server: skipping
ok websvc_password_check: The password for nbwebsvc is set to never expire.
ok rbac_config_check: Inapplicable for new NetBackup installation: skipping
ok nb_audit_table_size_check: Inapplicable for fresh NetBackup installation: skipping
ok java_path_check: Inapplicable for non-Windows platform: skipping
ok asset_db_api: Inapplicable for new NetBackup installation: skipping
ok k8s_policy_check: Inapplicable for new NetBackup installation: skipping
ok postgres_check: Preinstall check for PostgreSQL passed
ok ulimit_root: open file ulimit 16384 is high enough.
ok api_keys_check: Inapplicable for new NetBackup installation: skipping
ok selinux_status_check: SELinux is in disabled.
The NetBackup and Media Manager software is built for use on LINUX_RH_X86 hardware.
Do you want to install NetBackup and Media Manager files? [y,n] (y) y

NetBackup and Media Manager are normally installed in /usr/openv.
The existing /usr/openv directory will be used for NetBackup and Media Manager.
No existing NetBackup server files to save.
Client folder [/usr/openv/netbackup/client] does not exist.  No work to do.
Reading NetBackup files from /root/NetBackup_10.5_LinuxR_x86_64/linuxR_x86/anb

Checking for pre-existing SYMCnetbp package.
package SYMCnetbp is not installed
Successfully copied VRTSpddes.rpm into staging area.
Installing VRTSnbpck ...
Installation of VRTSnbpck was successful. Check /tmp/install_VRTSnbpck.rpm_trace.2373 for details.
Installing VRTSpbx ...
Installation of VRTSpbx was successful. Check /tmp/install_VRTSpbx.rpm_trace.2373 for details.
Installing VRTSnbclt ...
Installation of VRTSnbclt was successful. Check /tmp/install_VRTSnbclt.rpm_trace.2373 for details.
Installing VRTSnbclibs ...
Installation of VRTSnbclibs was successful. Check /tmp/install_VRTSnbclibs.rpm_trace.2373 for details.

Terminating NetBackup and/or Media Manager processes.

Installing NB-Java.
Installing VRTSnbjre ...

Installation of VRTSnbjre was successful.
	More details regarding VRTSnbjre can be found in file
	/tmp/install_VRTSnbjre.rpm_trace.4407 on xyznbumaster01.xyz.art.
Installing VRTSnbjava ...

Installation of VRTSnbjava was successful.
	More details regarding VRTSnbjava can be found in file
	/tmp/install_VRTSnbjava.rpm_trace.4407 on xyznbumaster01.xyz.art.

Migrating log files in /usr/openv/logs
Migration of log files complete.

No [x]inetd process found.
Installing VRTSpddes.rpm ...
Installation of VRTSpddes.rpm was successful. Check /tmp/install_VRTSpddes.rpm_trace.2373 for details.
Installing VRTSpddeu.rpm ...
Installation of VRTSpddeu.rpm was successful. Check /tmp/install_VRTSpddeu.rpm_trace.2373 for details.
Installing VRTSpddea.rpm ...
Installation of VRTSpddea.rpm was successful. Check /tmp/install_VRTSpddea.rpm_trace.2373 for details.
Installing VRTSnbcfg.rpm ...
Installation of VRTSnbcfg.rpm was successful. Check /tmp/install_VRTSnbcfg.rpm_trace.2373 for details.
Installing VRTSpostgresql package.
Installation of VRTSpostgresql was successful.
More details regarding VRTSpostgresql can be found in file
/tmp/install_postgrespkg_trace.2271 on xyznbumaster01.xyz.art.
Checking for pre-existing VRTSnetbp package.
Installing VRTSnetbp package.
Installation of VRTSnetbp was successful.
More details regarding VRTSnetbp can be found in file
/tmp/install_netbppkg_trace.2271 on xyznbumaster01.xyz.art.
Checking for pre-existing VRTSnbprimary package.
Installing VRTSnbprimary package.
Installation of VRTSnbprimary was successful.
More details regarding VRTSnbprimary can be found in file
/tmp/install_nbprimarypkg_trace.2271 on xyznbumaster01.xyz.art.
Checking for pre-existing VRTSnbmqbrkr package.
Installing VRTSnbmqbrkr package.
Installation of VRTSnbmqbrkr was successful.
More details regarding VRTSnbmqbrkr can be found in file
/tmp/install_nbmqbrkrpkg_trace.2271 on xyznbumaster01.xyz.art.
Checking for pre-existing VRTSnbweb package.
Installing VRTSnbweb package.
Installation of VRTSnbweb was successful.
More details regarding VRTSnbweb can be found in file
/tmp/install_nbwebpkg_trace.2271 on xyznbumaster01.xyz.art.
Checking for pre-existing VRTSnbslibs package.
Installing VRTSnbslibs package.
Installation of VRTSnbslibs was successful.
More details regarding VRTSnbslibs can be found in file
/tmp/install_nbslibspkg_trace.2271 on xyznbumaster01.xyz.art.
Done executing NB.inst.

If you ran NB.inst instead of <media kit>/install, you must
run /usr/openv/netbackup/bin/install_bp to initiate NetBackup.
Running /usr/openv/netbackup/bin/install_bp
Value of TMPDIR set to : [/tmp]

How to download a NetBackup license?
For the detailed steps on downloading NetBackup licenses, refer to the article: https://www.veritas.com/support/en_US/article.100058779

Are the license files downloaded from the Veritas licensing portal? (y/n): n

The NetBackup evaluation license enables entire feature set and is valid for
60 days only. NetBackup will stop working once evaluation period has expired.
You can download production license from Veritas licensing portal and add that
license to NetBackup. All the configuration information and catalog data from
your evaluation version is retained.

Do you want to use a NetBackup evaluation license (y/n): y

Using evaluation license.

Installing NetBackup Enterprise Server version: 10.5



If this machine will be using a different network interface than the
default (xyznbumaster01), the name of the preferred interface should be used
as the configured server name.  If this machine will be part of a
cluster, the virtual name should be used as the configured server name.

The domainname of this machine appears to be "xyz.art".
You may choose to use this domainname as part of your configured NetBackup server
name, or simply use "xyznbumaster01" as the configured NetBackup server name.


Would you like to use "xyznbumaster01.xyz.art" as the configured
NetBackup server name of this machine? [y,n] (y) y

Resolved service user with [netbackup] from /usr/openv/tmp/service_user_tmp.


Media servers can be added during this installation or
to a NetBackup environment after installation completes.
Refer to the NetBackup Administrator's Guide, Volume I for
more information.

Do you want to add any media servers now? [y,n] (n) n


The /tmp/NBInstallAnswer.conf file does not exist. NB_FIPS_MODE is set to DISABLE.


Checking network connections.
bp.conf: IP_ADDRESS_FAMILY = AF_INET: default value, no update needed

Successfully cleared host cache
Successfully repaired or initialized peer validation cache


Machine xyznbumaster01.xyz.art is a primary server, and it is the EMMSERVER.
INFO: Successfully disabled the TLS 1.1 and below protocol for fresh install.
set_value: Key "AZDBPasswordFilePath" successfully updated
set_value: Key "LibPwdCryptFilePath" successfully updated
set_value: Key "AZ_DBMS_TYPE" successfully updated
WEBSVC_USER 'nbwebsvc' and WEBSVC_GROUP 'nbwebgrp' were saved in bp.conf.
Setting Security Properties for JRE
Removing old webtoken files
DATABASE_USER 'netbackup' saved in bp.conf.
SERVICE_USER 'netbackup' saved in bp.conf.

Setting the user "netbackup" as the owner of all files in the directory "/usr/openv".
This operation may take some time.
Not pruning "/usr/openv/netbackup/db/images". Reason: [Directory "/usr/openv/netbackup/db/images" is owned by "root"].
ServiceUser 'netbackup' saved in VRTSatlocal.conf.
ServiceUser 'netbackup' saved in VRTSaz.conf.
VXDBMS_NB_PGCONF '/usr/openv/db/data/instance' saved in bp.conf.
Database server is NB_xyznbumaster01
NetBackup database (NBDB) does not exist in folder (/usr/openv/db/data).
Creating the NetBackup PostgreSQL database [NBDB].
Creating the NetBackup PostgreSQL [NBDB] database tablespaces.
Creating the NetBackup Database roles, schema and tables.
The NetBackup database roles, schema and tables creation complete.
The NetBackup PostgreSQL database [NBDB] creation complete.
Database [NBDB] is alive and well on server [NB_xyznbumaster01].
Verifying the running version of NBDB ...
Upgrading NBDB (10.5.0.0) to (10.5.0.0). This may take some time...
NBDB version remains the same.
No changes to database were made.
NetBackup database (NBAZDB) does not exist in folder (/usr/openv/db/data).
Creating the NetBackup PostgreSQL database [NBAZDB].
Creating the NetBackup PostgreSQL [NBAZDB] database tablespaces.
Creating the NetBackup Database roles, schema and tables.
The NetBackup database roles, schema and tables creation complete.
The NetBackup PostgreSQL database [NBAZDB] creation complete.
Database [NBAZDB] is alive and well on server [NB_xyznbumaster01].
Exiting from create_nbdb, status[0].
Resolved pg_bouncer_port with [13787] from /usr/openv/tmp/nb_pgb_port_tmp.
listen_port entry in pgbouncer.ini updated successfully.
VXDBMS_POSTGRESQL_POOLER_ODBC_PORT '13787' was saved in vxdbms.conf.

Starting the NetBackup PostgreSQL Connection Pooler.
Starting the NetBackup Authentication daemon.
Starting the NetBackup Privileged Access Service.
Starting the NetBackup network daemon.
Starting the NetBackup client daemon.
Configuring nbatd.
Gathering configuration information.
Waiting for the security services to start operation.
Generating identity for host 'xyznbumaster01.xyz.art'
Setting up security on target host: xyznbumaster01.xyz.art
nbatd is successfully configured on NetBackup Primary Server.
Operation completed successfully.
The NetBackup CA key strength is 2048 bits. Generating NetBackup web server certificates without renewing key pair.
Deploying AT certificate for web user.
Deploying AT certificate for web services.
Generating AT certificate for Tomcat.

Starting the NetBackup Audit Manager.


x openv/wmc/
x openv/wmc/config/
x openv/wmc/config/log4j2.properties
x openv/wmc/config/tomcat.logging.properties
x openv/wmc/lib/
x openv/wmc/lib/bctls.jar
x openv/wmc/lib/ccj.jar
x openv/wmc/lib/commons-collections.jar
x openv/wmc/lib/commons-configuration.jar
x openv/wmc/lib/commons-lang.jar
x openv/wmc/lib/commons-logging.jar
x openv/wmc/lib/goodies.jar
x openv/wmc/lib/log4j-api-2.23.1.jar
x openv/wmc/lib/log4j-core-2.23.1.jar
x openv/wmc/lib/log4j-web-2.23.1.jar
x openv/wmc/lib/nb_loggingcore.jar
x openv/wmc/lib/nb_paths.jar
x openv/wmc/lib/nbu_common.jar
x openv/wmc/lib/spring-core-6.1.12.jar
x openv/wmc/bin/
x openv/wmc/bin/install/
x openv/wmc/bin/install/configureEnv
x openv/wmc/bin/install/configurePorts
x openv/wmc/bin/install/configureSAMLECACert
x openv/wmc/bin/install/configureTPCerts
x openv/wmc/bin/install/configureWebServerCerts
x openv/wmc/bin/install/configureWmc
x openv/wmc/bin/install/configureWsDefaults
x openv/wmc/bin/install/createCredStore
x openv/wmc/bin/install/createSslStore
x openv/wmc/bin/install/setupWmc
x openv/wmc/bin/install/wmcUtils
x openv/wmc/bin/install/configureCerts
x openv/wmc/webserver/
x openv/wmc/webserver/BUILDING.txt
x openv/wmc/webserver/CONTRIBUTING.md
x openv/wmc/webserver/LICENSE
x openv/wmc/webserver/NOTICE
x openv/wmc/webserver/README.md
x openv/wmc/webserver/RELEASE-NOTES
x openv/wmc/webserver/RUNNING.txt
x openv/wmc/webserver/bin/
x openv/wmc/webserver/bin/bootstrap.jar
x openv/wmc/webserver/bin/catalina-tasks.xml
x openv/wmc/webserver/bin/catalina.sh
x openv/wmc/webserver/bin/ciphers.sh
x openv/wmc/webserver/bin/commons-daemon-native.tar.gz
x openv/wmc/webserver/bin/commons-daemon.jar
x openv/wmc/webserver/bin/configtest.sh
x openv/wmc/webserver/bin/daemon.sh
x openv/wmc/webserver/bin/digest.sh
x openv/wmc/webserver/bin/makebase.sh
x openv/wmc/webserver/bin/migrate.sh
x openv/wmc/webserver/bin/setclasspath.sh
x openv/wmc/webserver/bin/shutdown.sh
x openv/wmc/webserver/bin/startup.sh
x openv/wmc/webserver/bin/tomcat-juli.jar
x openv/wmc/webserver/bin/tomcat-native.tar.gz
x openv/wmc/webserver/bin/tool-wrapper.sh
x openv/wmc/webserver/bin/version.sh
x openv/wmc/webserver/conf/
x openv/wmc/webserver/conf/catalina.policy
x openv/wmc/webserver/conf/catalina.properties
x openv/wmc/webserver/conf/context.xml.template
x openv/wmc/webserver/conf/jaspic-providers.xml
x openv/wmc/webserver/conf/jaspic-providers.xsd
x openv/wmc/webserver/conf/server.xml.template
x openv/wmc/webserver/conf/tomcat-users.xml
x openv/wmc/webserver/conf/tomcat-users.xsd
x openv/wmc/webserver/conf/web.xml.template
x openv/wmc/webserver/lib/
x openv/wmc/webserver/lib/annotations-api.jar
x openv/wmc/webserver/lib/catalina-ant.jar
x openv/wmc/webserver/lib/catalina-ha.jar
x openv/wmc/webserver/lib/catalina-ssi.jar
x openv/wmc/webserver/lib/catalina-storeconfig.jar
x openv/wmc/webserver/lib/catalina-tribes.jar
x openv/wmc/webserver/lib/catalina.jar
x openv/wmc/webserver/lib/ecj-4.27.jar
x openv/wmc/webserver/lib/el-api.jar
x openv/wmc/webserver/lib/jakartaee-migration-1.0.8-shaded.jar
x openv/wmc/webserver/lib/jasper-el.jar
x openv/wmc/webserver/lib/jasper.jar
x openv/wmc/webserver/lib/jaspic-api.jar
x openv/wmc/webserver/lib/jsp-api.jar
x openv/wmc/webserver/lib/servlet-api.jar
x openv/wmc/webserver/lib/tomcat-api.jar
x openv/wmc/webserver/lib/tomcat-coyote-ffm.jar
x openv/wmc/webserver/lib/tomcat-coyote.jar
x openv/wmc/webserver/lib/tomcat-dbcp.jar
x openv/wmc/webserver/lib/tomcat-i18n-cs.jar
x openv/wmc/webserver/lib/tomcat-i18n-de.jar
x openv/wmc/webserver/lib/tomcat-i18n-es.jar
x openv/wmc/webserver/lib/tomcat-i18n-fr.jar
x openv/wmc/webserver/lib/tomcat-i18n-ja.jar
x openv/wmc/webserver/lib/tomcat-i18n-ko.jar
x openv/wmc/webserver/lib/tomcat-i18n-pt-BR.jar
x openv/wmc/webserver/lib/tomcat-i18n-ru.jar
x openv/wmc/webserver/lib/tomcat-i18n-zh-CN.jar
x openv/wmc/webserver/lib/tomcat-jdbc.jar
x openv/wmc/webserver/lib/tomcat-jni.jar
x openv/wmc/webserver/lib/tomcat-util-scan.jar
x openv/wmc/webserver/lib/tomcat-util.jar
x openv/wmc/webserver/lib/tomcat-websocket.jar
x openv/wmc/webserver/lib/websocket-api.jar
x openv/wmc/webserver/lib/websocket-client-api.jar
x openv/wmc/webserver/temp/
x openv/wmc/webserver/temp/safeToDelete.tmp
x openv/wmc/webserver/webapps/

Picked up JAVA_TOOL_OPTIONS: -Duser.language=en -Duser.country=US
Generated 256-bit AES secret key
Starting the NetBackup Web Management Console.
Configuring Message Queue Broker Service.
Starting the NetBackup Messaging Broker Service.
Creating appconf folder under /usr/openv/var/global/
Getting CA certificate mode from primary server.
NOTE: Depending on the network, this action may take a few minutes.

Primary server xyznbumaster01.xyz.art is configured to use NBCA.

Deploying Server Certificate. This may take a few minutes.
The NetBackup CA key strength is 2048 bits. Not initiating NetBackup CA migration.
Starting the NetBackup Discovery Framework.

Starting the NetBackup Event Manager.

Starting the NetBackup Deduplication processes.
Starting the NetBackup Cloud Object Store Protection daemon.
Starting the NetBackup compatibility daemon.
Starting the NetBackup Enterprise Media Manager.
Starting the NetBackup Resource Broker.

Populating the database tables.  This will take some time.

Starting the Media Manager device daemon processes.

Do you want to start the job-related NetBackup daemons
so backups and restores can be initiated? [y,n] (y) y
Starting the NetBackup request daemon proxy (bprdproxy).
Starting the NetBackup request daemon process (bprd).
Starting the NetBackup Job Manager.
Starting the NetBackup Policy Execution Manager.
Starting the NetBackup Storage Lifecycle Manager.

Starting the NetBackup Remote Monitoring Management System.
Starting the NetBackup Service Layer.
Starting the NetBackup Key Management daemon.
Starting the NetBackup Indexing Manager.
Starting the NetBackup Agent Request Server.
Starting the NetBackup Bare Metal Restore daemon.
Starting the NetBackup Vault daemon.
Starting the NetBackup Continuous Data Protection daemon.
Starting the NetBackup Anomaly Management daemon.
Starting the NetBackup Service Monitor.
Starting the NetBackup Bare Metal Restore Boot Server daemon.

Checking the current NetBackup KMS configuration.

Using the INSTALL_ITA_DATA_COLLECTOR option [YES] from file /usr/openv/tmp/nb_optional_components_tmp.

Including the installation of NetBackup IT Analytics Data Collector.
The NetBackup IT Analytics Data Collector is not installed.
Extracting NetBackup IT Analytics Data Collector into /usr/openv/tmp/ita_dc.
Installing the NetBackup IT Analytics Data Collector.

WARNING: Catalog backups fail if the disaster recovery passphrase is not set.


NetBackup server installation complete.
Running install analysis tool.



File /usr/openv/tmp/install_trace.1851 contains a trace of this install.
That file can be deleted after you are sure the install was successful.
[root@xyznbumaster01 NetBackup_10.5_LinuxR_x86_64]#
```
