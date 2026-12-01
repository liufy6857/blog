---
title: "NBU10.5.0.1Master\/Media安装（Liunx）"
date: 2025-08-29T14:35:06
lastmod: 2025-08-29T15:24:01
categories:
  - "storage"
tags: ["备份", "NBU"]
params:
  original_url: "https://omom.cc:4433/?p=4207"
aliases:
  - "/posts/nbu10-5-0-1master-media安装-liunx/"
---
# NBU10.5.0.1Master/Media安装（Liunx）

```bash
[root@mastersite-b ~]# 
[root@mastersite-b ~]# cd /
[root@mastersite-b /]# 
[root@mastersite-b /]# ls
bin  boot  dev  etc  home  lib  lib64  media  mnt  nbudata  NetBackup_10.5.0.1_LinuxR_x86_64.tar.gz  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
[root@mastersite-b /]# tar -zxvf NetBackup_10.5.0.1_LinuxR_x86_64.tar.gz 
NetBackup_10.5.0.1_LinuxR_x86_64/
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/NB.inst
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/pdinstall
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/nbtelemetry
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/nbcheck
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/nbdrpkgcheck
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/certcmdTool_for_UNIX.tar.gz
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/ita_dc.tar.gz
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/nbbsdtar
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/.sizes_media
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/.sizes_primary
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSpddes.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSpostgresql.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbcfg.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbclibs.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbclt.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbjava.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbjre.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbpck.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSpbx.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSpddea.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSpddeu.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/cp_to_client
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/extract_java
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbprimary.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbmqbrkr.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbslibs.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnbweb.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb/VRTSnetbp.rpm
NetBackup_10.5.0.1_LinuxR_x86_64/install
NetBackup_10.5.0.1_LinuxR_x86_64/Doc/
NetBackup_10.5.0.1_LinuxR_x86_64/Doc/NetBackup_Documentation.pdf
NetBackup_10.5.0.1_LinuxR_x86_64/LICENSE
NetBackup_10.5.0.1_LinuxR_x86_64/NBInstallAnswer-client.template
NetBackup_10.5.0.1_LinuxR_x86_64/NBInstallAnswer-media.template
NetBackup_10.5.0.1_LinuxR_x86_64/NBInstallAnswer-primary.template
[root@mastersite-b /]# systemctl stop firewalld
[root@mastersite-b /]# systemctl disable firewalld
Removed /etc/systemd/system/multi-user.target.wants/firewalld.service.
Removed /etc/systemd/system/dbus-org.fedoraproject.FirewallD1.service.
[root@mastersite-b /]# systemctl status firewalld
● firewalld.service - firewalld - dynamic firewall daemon
   Loaded: loaded (/usr/lib/systemd/system/firewalld.service; disabled; vendor preset: enabled)
   Active: inactive (dead) since Fri 2025-08-29 14:11:37 CST; 10s ago
     Docs: man:firewalld(1)
 Main PID: 1197 (code=exited, status=0/SUCCESS)

Aug 29 13:19:26 mastersite-b systemd[1]: Starting firewalld - dynamic firewall daemon...
Aug 29 13:19:27 mastersite-b systemd[1]: Started firewalld - dynamic firewall daemon.
Aug 29 13:19:27 mastersite-b firewalld[1197]: WARNING: AllowZoneDrifting is enabled. This is considered an insecure configuration option. It will be remo&gt;
Aug 29 14:11:36 mastersite-b systemd[1]: Stopping firewalld - dynamic firewall daemon...
Aug 29 14:11:37 mastersite-b systemd[1]: firewalld.service: Succeeded.
Aug 29 14:11:37 mastersite-b systemd[1]: Stopped firewalld - dynamic firewall daemon.
[root@mastersite-b /]# sed -i &#039;s/SELINUX=enforcing/SELINUX=disabled/g&#039; /etc/selinux/config
[root@mastersite-b /]# 
[root@mastersite-b /]# 
[root@mastersite-b /]# 
[root@mastersite-b /]# groupadd netbackupgroup
[root@mastersite-b /]# groupadd nbwebgrp
[root@mastersite-b /]# useradd -g netbackupgroup -c &#039;NetBackup Step 6 Account&#039; -d /usr/openv/ netbackup
[root@mastersite-b /]# usermod -a -G nbwebgrp netbackup
[root@mastersite-b /]# 
[root@mastersite-b /]# useradd -g nbwebgrp -c &#039;NetBackup Web Services account&#039; -d /usr/openv/wmc nbwebsvc
[root@mastersite-b /]# cd /usr/openv/
[root@mastersite-b openv]# cd /NetBackup_10.5.0.1_LinuxR_x86_64/
[root@mastersite-b NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@mastersite-b NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@mastersite-b NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@mastersite-b NetBackup_10.5.0.1_LinuxR_x86_64]# ./install 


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

ATTENTION!  To help ensure a successful upgrade to NetBackup 10.5.0.1,
please visit the NetBackup Upgrade Portal:
https://www.veritas.com/support/en_US/article.100032801.

Do you wish to continue? [y,n] (y) y
Starting NetBackup Deduplication installer
checking dir: /tmp/pdde_pkg_dir_3024
NetBackup Deduplication preinstall check passed
Running install analysis tool.

Is this host the primary server? [y,n] (y) y
Are you currently performing a disaster recovery of a primary server? [y,n] (n) n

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

Do you want to install NetBackup IT Analytics Data Collector? [y,n] (y) n

Excluding the installation of NetBackup IT Analytics Data Collector.

Using port 13787 for NetBackup scale-out database connection pool service.

File /tmp/NBInstallAnswer.conf does not exist. NB_FIPS_MODE is set to DISABLE.
The private_tmp value is /tmp/par_tmp.2942

Checking for critical system conditions...

ok java_key_store: Inapplicable for new NetBackup installation: skipping
ok websvc_user_login_shell: Inapplicable for Linux or Windows, this is Linux: skipping
ok unsupported_robot_types_critical: Inapplicable for new NetBackup installation: skipping
ok nb_version_check: NetBackup is not present on this host: skipping
ok server_conf_settings_critical: Inapplicable for new NetBackup installation: skipping
ok broker_mode_check: Inapplicable for fresh NetBackup installation: skipping
ok nb_license_check_critical: Inapplicable for new NetBackup installation: skipping
ok tomcat_certificates: Inapplicable for new NetBackup installation: skipping
ok certmapinfo_check: Inapplicable for new NetBackup installation.: skipping
ok be_nb_same_host: Inapplicable on Linux: skipping
ok unsupported_platform: Host is a supported platform: Linux 4.18.0-372.9.1.el8.x86_64.
ok ea_check: Inapplicable for new NetBackup installation: skipping
ok client_name_check: Inapplicable for new NetBackup installation: skipping
ok service_user_critical: The user [netbackup] exists and meets all the critical requirements to be a service user.
ok missing_binaries_critical: binaries [libtirpc.so.3] exist on the system.
ok primary_server_name: Inapplicable for non-Windows install: skipping
ok localhost_check_critical: Inapplicable for new NetBackup installation: skipping
ok eca_cert_sha1: Inapplicable for new NetBackup installation: skipping
ok analytics_collector_check_critical: IT Analytics Data Collector will not be installed: skipping
ok nb_keysize_env_value: No issues found in environment variable NB_KEYSIZE value.
ok db_files_check: Inapplicable for new NetBackup installation: skipping
ok media_server_cluster_upgrade: NetBackup is not installed: skipping
ok idirstruct_check: NetBackup is not present on this host: skipping
ok cloudcatalyst_check: Inapplicable for new installs: skipping
ok nbdb_maintenance_space: no NBDB maintenance required on new install: skipping
ok remote_emm: NetBackup is not installed: skipping
ok db_ping_check: Inapplicable for new NetBackup installation: skipping
ok critical_services_check: Inapplicable for non-Windows platforms: skipping
ok smartcard_conf_check: Inapplicable for new NetBackup installation: skipping
ok defaulttasksmax_check: Inapplicable - this is not a SUSE Linux Enterprise server version 12.3 or higher: skipping
ok wsl_account: User [nbwebsvc] belongs to group [nbwebgrp]
ok nbdb_ntfs_dir_symlink: Inapplicable on Linux: skipping

Checking for non-critical system conditions...

ok postgres_check: Preinstall check for PostgreSQL passed
ok rbac_config_check: Inapplicable for new NetBackup installation: skipping
ok unsupported_robot_types_noncritical: Inapplicable for new NetBackup installation: skipping
ok active_db_template_policy: Inapplicable for new NetBackup installation: skipping
ok wmc_dir_ownership_check: Inapplicable for upgrade to non-primary server: skipping
ok api_keys_check: Inapplicable for new NetBackup installation: skipping
ok nb_license_check_noncritical: Inapplicable for new NetBackup installation: skipping
ok fingerprint_map_check: Inapplicable for new NetBackup installation: skipping
ok port_availability_check: Ports (443, 1556, 3652) are available for NetBackup services.
ok localhost_check_noncritical: Loopback addresses [127.0.0.1, ::1] exist in hosts file.
ok service_user_noncritical: The user [netbackup] exists and meets all the noncritical requirements to be a service user.
ok nbac_eol_check: Inapplicable for new NetBackup installation: skipping
ok missing_binaries_noncritical: binaries [libncurses.so.6] exist on the system.
ok ephemeral_port_range: The ephemeral port range does not include ports used by NetBackup services.
ok minimum_memory_check: System meets minimum memory requirement.
ok acl_support_check: Filesystem that is mounted on /var supports ACL.
ok hotfix_auditor: NetBackup is not installed or there is no hotfix or EEB data present. Skipping HF/EEB Auditor check.
ok webserver_tunnel_config: Inapplicable for new NetBackup installation: skipping
ok os_update_level: Inapplicable on Linux: skipping
ok semaphore_limits: semaphore limits are high enough
ok nb_audit_table_size_check: Inapplicable for fresh NetBackup installation: skipping
ok primarykey_check: Inapplicable for new NetBackup installation: skipping
ok k8s_policy_check: Inapplicable for new NetBackup installation: skipping
ok java_path_check: Inapplicable for non-Windows platform: skipping
ok server_conf_settings_noncritical: Inapplicable for new NetBackup installation: skipping
not ok selinux_status_check: SELinux is in enforcing. Enabling this security will interfere with install/upgrade.
  This test checks the state of SELinux configuration (Disabled/Permissive/Enforcing).
  Enforcing state affects NetBackup operation.
  https://www.veritas.com/content/support/en_US/article.100022474
ok file_max_check: fs.file-max 3277387 is high enough.
not ok ulimit_root: open file ulimit 1024 for user root is too low.
  This test checks that ulimit for each user is at least 8192.
  Refer to the following article for more details:
  https://www.veritas.com/support/en_US/article.100022164
ok win8dot3_check: Inapplicable for non-Windows platforms: skipping
ok pddei_package_check: Inapplicable for new NetBackup installations: skipping
ok websvc_password_check: The password for nbwebsvc is set to never expire.
ok asset_db_api: Inapplicable for new NetBackup installation: skipping
ok look_for_permissions: File permissions are appropriate for non-root user.

WARNING: One or more non-critical preinstall checks have failed.
The NetBackup and Media Manager software is built for use on LINUX_RH_X86 hardware.
Do you want to install NetBackup and Media Manager files? [y,n] (y) y

NetBackup and Media Manager are normally installed in /usr/openv.
The existing /usr/openv directory will be used for NetBackup and Media Manager.
No existing NetBackup server files to save.
Client folder [/usr/openv/netbackup/client] does not exist.  No work to do.
Reading NetBackup files from /NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb

Checking for pre-existing SYMCnetbp package.
package SYMCnetbp is not installed
Successfully copied VRTSpddes.rpm into staging area.
Installing VRTSnbpck ...
Installation of VRTSnbpck was successful. Check /tmp/install_VRTSnbpck.rpm_trace.3513 for details.
Installing VRTSpbx ...
Installation of VRTSpbx was successful. Check /tmp/install_VRTSpbx.rpm_trace.3513 for details.
Installing VRTSnbclt ...
Installation of VRTSnbclt was successful. Check /tmp/install_VRTSnbclt.rpm_trace.3513 for details.
Installing VRTSnbclibs ...
Installation of VRTSnbclibs was successful. Check /tmp/install_VRTSnbclibs.rpm_trace.3513 for details.

Terminating NetBackup and/or Media Manager processes.

Installing NB-Java.
Installing VRTSnbjre ...
	
Installation of VRTSnbjre was successful.
	More details regarding VRTSnbjre can be found in file
	/tmp/install_VRTSnbjre.rpm_trace.5555 on mastersite-b.
Installing VRTSnbjava ...
	
Installation of VRTSnbjava was successful.
	More details regarding VRTSnbjava can be found in file
	/tmp/install_VRTSnbjava.rpm_trace.5555 on mastersite-b.

Migrating log files in /usr/openv/logs
Migration of log files complete.

No [x]inetd process found.
Installing VRTSpddes.rpm ...
Installation of VRTSpddes.rpm was successful. Check /tmp/install_VRTSpddes.rpm_trace.3513 for details.
Installing VRTSpddeu.rpm ...
Installation of VRTSpddeu.rpm was successful. Check /tmp/install_VRTSpddeu.rpm_trace.3513 for details.
Installing VRTSpddea.rpm ...
Installation of VRTSpddea.rpm was successful. Check /tmp/install_VRTSpddea.rpm_trace.3513 for details.
Installing VRTSnbcfg.rpm ...
Installation of VRTSnbcfg.rpm was successful. Check /tmp/install_VRTSnbcfg.rpm_trace.3513 for details.
Installing VRTSpostgresql package.
Installation of VRTSpostgresql was successful.
More details regarding VRTSpostgresql can be found in file
/tmp/install_postgrespkg_trace.3395 on mastersite-b.
Checking for pre-existing VRTSnetbp package.
Installing VRTSnetbp package.
Installation of VRTSnetbp was successful.
More details regarding VRTSnetbp can be found in file
/tmp/install_netbppkg_trace.3395 on mastersite-b.
Checking for pre-existing VRTSnbprimary package.
Installing VRTSnbprimary package.
Installation of VRTSnbprimary was successful.
More details regarding VRTSnbprimary can be found in file
/tmp/install_nbprimarypkg_trace.3395 on mastersite-b.
Checking for pre-existing VRTSnbmqbrkr package.
Installing VRTSnbmqbrkr package.
Installation of VRTSnbmqbrkr was successful.
More details regarding VRTSnbmqbrkr can be found in file
/tmp/install_nbmqbrkrpkg_trace.3395 on mastersite-b.
Checking for pre-existing VRTSnbweb package.
Installing VRTSnbweb package.
Installation of VRTSnbweb was successful.
More details regarding VRTSnbweb can be found in file
/tmp/install_nbwebpkg_trace.3395 on mastersite-b.
Checking for pre-existing VRTSnbslibs package.
Installing VRTSnbslibs package.
Installation of VRTSnbslibs was successful.
More details regarding VRTSnbslibs can be found in file
/tmp/install_nbslibspkg_trace.3395 on mastersite-b.
Done executing NB.inst.

If you ran NB.inst instead of &lt;media kit&gt;/install, you must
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

Installing NetBackup Enterprise Server version: 10.5.0.1



If this machine will be using a different network interface than the
default (mastersite-b), the name of the preferred interface should be used
as the configured server name.  If this machine will be part of a
cluster, the virtual name should be used as the configured server name.

Would you like to use &quot;mastersite-b&quot; as the configured
NetBackup server name of this machine? [y,n] (y) y

Resolved service user with [netbackup] from /usr/openv/tmp/service_user_tmp.


Media servers can be added during this installation or
to a NetBackup environment after installation completes.
Refer to the NetBackup Administrator&#039;s Guide, Volume I for
more information.

Do you want to add any media servers now? [y,n] (n) n


The /tmp/NBInstallAnswer.conf file does not exist. NB_FIPS_MODE is set to DISABLE.


Checking network connections.
bp.conf: IP_ADDRESS_FAMILY = AF_INET: default value, no update needed

Successfully cleared host cache
Successfully repaired or initialized peer validation cache


Machine mastersite-b is a primary server, and it is the EMMSERVER.
INFO: Successfully disabled the TLS 1.1 and below protocol for fresh install.
set_value: Key &quot;AZDBPasswordFilePath&quot; successfully updated
set_value: Key &quot;LibPwdCryptFilePath&quot; successfully updated
set_value: Key &quot;AZ_DBMS_TYPE&quot; successfully updated
WEBSVC_USER &#039;nbwebsvc&#039; and WEBSVC_GROUP &#039;nbwebgrp&#039; were saved in bp.conf.
Setting Security Properties for JRE
Removing old webtoken files
DATABASE_USER &#039;netbackup&#039; saved in bp.conf.
SERVICE_USER &#039;netbackup&#039; saved in bp.conf.

Setting the user &quot;netbackup&quot; as the owner of all files in the directory &quot;/usr/openv&quot;.
This operation may take some time.
Not pruning &quot;/usr/openv/netbackup/db/images&quot;. Reason: [Directory &quot;/usr/openv/netbackup/db/images&quot; is owned by &quot;root&quot;].
ServiceUser &#039;netbackup&#039; saved in VRTSatlocal.conf.
ServiceUser &#039;netbackup&#039; saved in VRTSaz.conf.
VXDBMS_NB_PGCONF &#039;/usr/openv/db/data/instance&#039; saved in bp.conf.
Database server is NB_mastersite-b
NetBackup database (NBDB) does not exist in folder (/usr/openv/db/data).
Creating the NetBackup PostgreSQL database [NBDB].
Creating the NetBackup PostgreSQL [NBDB] database tablespaces.
Creating the NetBackup Database roles, schema and tables.
The NetBackup database roles, schema and tables creation complete.
The NetBackup PostgreSQL database [NBDB] creation complete.
Database [NBDB] is alive and well on server [NB_mastersite-b].
Verifying the running version of NBDB ...
Upgrading NBDB (10.5.0.1) to (10.5.0.1). This may take some time...
NBDB version remains the same.
No changes to database were made.
NetBackup database (NBAZDB) does not exist in folder (/usr/openv/db/data).
Creating the NetBackup PostgreSQL database [NBAZDB].
Creating the NetBackup PostgreSQL [NBAZDB] database tablespaces.
Creating the NetBackup Database roles, schema and tables.
The NetBackup database roles, schema and tables creation complete.
The NetBackup PostgreSQL database [NBAZDB] creation complete.
Database [NBAZDB] is alive and well on server [NB_mastersite-b].
Exiting from create_nbdb, status[0].
Resolved pg_bouncer_port with [13787] from /usr/openv/tmp/nb_pgb_port_tmp.
listen_port entry in pgbouncer.ini updated successfully.
VXDBMS_POSTGRESQL_POOLER_ODBC_PORT &#039;13787&#039; was saved in vxdbms.conf.

Starting the NetBackup PostgreSQL Connection Pooler.
Starting the NetBackup Authentication daemon.
Starting the NetBackup Privileged Access Service.
Starting the NetBackup network daemon.
Starting the NetBackup client daemon.
Configuring nbatd.
Gathering configuration information.
Waiting for the security services to start operation.
Generating identity for host &#039;mastersite-b&#039;
Setting up security on target host: mastersite-b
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
x openv/wmc/lib/spring-core-6.1.14.jar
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

Primary server mastersite-b is configured to use NBCA.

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

Using the INSTALL_ITA_DATA_COLLECTOR option [NO] from file /usr/openv/tmp/nb_optional_components_tmp.

Excluding the installation of NetBackup IT Analytics Data Collector.

WARNING: Catalog backups fail if the disaster recovery passphrase is not set.


NetBackup server installation complete.
Running install analysis tool.



File /usr/openv/tmp/install_trace.2942 contains a trace of this install.
That file can be deleted after you are sure the install was successful.
[root@mastersite-b NetBackup_10.5.0.1_LinuxR_x86_64]# 

```
