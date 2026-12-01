---
title: "NBU10.5.0.1Media安装（Liunx）"
date: 2025-08-29T15:27:21
lastmod: 2025-08-29T15:54:26
categories:
  - "storage"
tags: ["备份", "NBU"]
params:
  original_url: "https://omom.cc:4433/?p=4210"
aliases:
  - "/posts/nbu10-5-0-1media安装-liunx/"
---
```bash
[root@siteb-medir01 ~]# 
[root@siteb-medir01 ~]# 
[root@siteb-medir01 ~]# 
[root@siteb-medir01 ~]# cd /
[root@siteb-medir01 /]# ls
bin   dev  home  lib64  mnt      NetBackup_10.5.0.1_LinuxR_x86_64.tar.gz  proc  run   srv  tmp  var
boot  etc  lib   media  nbudata  opt                                      root  sbin  sys  usr
[root@siteb-medir01 /]# tar -zxvf NetBackup_10.5.0.1_LinuxR_x86_64.tar.gz 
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
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# systemctl stop firewalld
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# systemctl stop firewalld
[root@siteb-medir01 /]# systemctl disable firewalld
Removed /etc/systemd/system/multi-user.target.wants/firewalld.service.
Removed /etc/systemd/system/dbus-org.fedoraproject.FirewallD1.service.
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# 
[root@siteb-medir01 /]# sed -i &#039;s/SELINUX=enforcing/SELINUX=disabled/g&#039; /etc/selinux/config
[root@siteb-medir01 /]# cd NetBackup_10.5.0.1_LinuxR_x86_64/
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# ./install 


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
checking dir: /tmp/pdde_pkg_dir_3797
NetBackup Deduplication preinstall check passed
Running install analysis tool.

Is this host the primary server? [y,n] (y) n
File /tmp/NBInstallAnswer.conf does not exist. NB_FIPS_MODE is set to DISABLE.
The private_tmp value is /tmp/par_tmp.3715

Checking for critical system conditions...

ok nbdb_ntfs_dir_symlink: Inapplicable on Linux: skipping
ok primary_server_name: Inapplicable for non-primary install: skipping
ok missing_binaries_critical: binaries [libtirpc.so.3] exist on the system.
ok unsupported_platform: Host is a supported platform: Linux 4.18.0-372.9.1.el8.x86_64.
ok localhost_check_critical: Inapplicable for new NetBackup installation: skipping
ok certmapinfo_check: Inapplicable for new NetBackup installation.: skipping
ok client_name_check: Inapplicable for new NetBackup installation: skipping
ok eca_cert_sha1: Inapplicable for new NetBackup installation: skipping
ok service_user_critical: Inapplicable if nbcheck is run without specifying the installer role or invalid installer role is specified: skipping
ok be_nb_same_host: Inapplicable on Linux: skipping
ok ea_check: Inapplicable for new NetBackup installation: skipping
ok unsupported_robot_types_critical: Inapplicable for new NetBackup installation: skipping
ok critical_services_check: Inapplicable for non-Windows platforms: skipping
ok wsl_account: Inapplicable for non-primary server: skipping
ok smartcard_conf_check: Inapplicable for new NetBackup installation: skipping
ok websvc_user_login_shell: Inapplicable for Linux or Windows, this is Linux: skipping
ok cloudcatalyst_check: Inapplicable for new installs: skipping
ok remote_emm: NetBackup is not installed: skipping
ok nb_license_check_critical: Inapplicable for new NetBackup installation: skipping
ok tomcat_certificates: Inapplicable for new NetBackup installation: skipping
ok nb_version_check: NetBackup is not present on this host: skipping
ok nb_keysize_env_value: Inapplicable for install of non-primary server: skipping
ok db_files_check: Inapplicable for new NetBackup installation: skipping
ok media_server_cluster_upgrade: NetBackup is not installed: skipping
ok db_ping_check: Inapplicable for new NetBackup installation: skipping
ok server_conf_settings_critical: Inapplicable for new NetBackup installation: skipping
ok nbdb_maintenance_space: no NBDB maintenance required on new install: skipping
ok broker_mode_check: Inapplicable for fresh NetBackup installation: skipping
ok java_key_store: Inapplicable for new NetBackup installation: skipping
ok analytics_collector_check_critical: IT Analytics Data Collector will not be installed: skipping
ok defaulttasksmax_check: Inapplicable - this is not a SUSE Linux Enterprise server version 12.3 or higher: skipping
ok idirstruct_check: NetBackup is not present on this host: skipping

Checking for non-critical system conditions...

ok api_keys_check: Inapplicable for new NetBackup installation: skipping
ok look_for_permissions: Inapplicable for non-primary server and non-media server: skipping
ok semaphore_limits: semaphore limits are high enough
ok postgres_check: Inapplicable for non-primary server: skipping
ok fingerprint_map_check: Inapplicable for new NetBackup installation: skipping
ok unsupported_robot_types_noncritical: Inapplicable for new NetBackup installation: skipping
ok os_update_level: Inapplicable on Linux: skipping
ok nb_license_check_noncritical: Inapplicable for new NetBackup installation: skipping
not ok selinux_status_check: SELinux is in enforcing. Enabling this security will interfere with install/upgrade.
  This test checks the state of SELinux configuration (Disabled/Permissive/Enforcing).
  Enforcing state affects NetBackup operation.
  https://www.veritas.com/content/support/en_US/article.100022474
ok server_conf_settings_noncritical: Inapplicable for new NetBackup installation: skipping
ok active_db_template_policy: Inapplicable for new NetBackup installation: skipping
ok ephemeral_port_range: The ephemeral port range does not include ports used by NetBackup services.
ok service_user_noncritical: Inapplicable if nbcheck is run without specifying the installer role or invalid installer role is specified: skipping
ok port_availability_check: Inapplicable if nbcheck is run without including a role in the name of the test. See usage by running nbcheck --test=* --list: skipping
ok missing_binaries_noncritical: binaries [libncurses.so.6] exist on the system.
ok acl_support_check: Filesystem that is mounted on /var supports ACL.
ok nbac_eol_check: Inapplicable for new NetBackup installation: skipping
ok hotfix_auditor: NetBackup is not installed or there is no hotfix or EEB data present. Skipping HF/EEB Auditor check.
ok webserver_tunnel_config: Inapplicable for new NetBackup installation: skipping
ok minimum_memory_check: Inapplicable if nbcheck is run without specifying the installer role: skipping
ok localhost_check_noncritical: Loopback addresses [127.0.0.1, ::1] exist in hosts file.
ok rbac_config_check: Inapplicable for new NetBackup installation: skipping
ok nb_audit_table_size_check: Inapplicable for fresh NetBackup installation: skipping
ok java_path_check: Inapplicable for non-Windows platform: skipping
ok websvc_password_check: Inapplicable if nbcheck is run without specifying the installer role: skipping
ok asset_db_api: Inapplicable for new NetBackup installation: skipping
ok pddei_package_check: Inapplicable for new NetBackup installations: skipping
ok file_max_check: Inapplicable - Not a primary server: skipping
ok win8dot3_check: Inapplicable for non-Windows platforms: skipping
ok k8s_policy_check: Inapplicable for new NetBackup installation: skipping
ok primarykey_check: Inapplicable for new NetBackup installation: skipping
ok ulimit_root: Inapplicable if nbcheck is run without specifying the installer role: skipping
ok wmc_dir_ownership_check: Inapplicable for upgrade to non-primary server: skipping

WARNING: One or more non-critical preinstall checks have failed.



If this machine will be using a different network interface than the
default (siteb-medir01), the name of the preferred interface should be used
as the configured server name.  If this machine will be part of a
cluster, the virtual name should be used as the configured server name.

The domainname of this machine appears to be &quot;scloud.com&quot;.
You may choose to use this domainname as part of your configured NetBackup server
name, or simply use &quot;siteb-medir01&quot; as the configured NetBackup server name.


Would you like to use &quot;siteb-medir01.scloud.com&quot; as the configured
NetBackup server name of this machine? [y,n] (y) y

What is the fully qualified name of the primary server? mastersite-b
The NetBackup and Media Manager software is built for use on LINUX_RH_X86 hardware.
Do you want to install NetBackup and Media Manager files? [y,n] (y) y

NetBackup and Media Manager are normally installed in /usr/openv.
Is it OK to install in /usr/openv? [y,n] (y) y

Successfully unpacked /NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/catalog/anb/certcmdTool_for_UNIX.tar.gz at /tmp/nbcertcmdtool.4075.

Getting CA certificate mode from primary server.
NOTE: Depending on the network, this action may take a few minutes.
      To continue without setting up secure communication, press Ctrl+C.

Primary server mastersite-b is configured to use NBCA.

The primary server is configured to use only NetBackup CA for secure communication.
Checking for local NetBackup CA certificate
Local CA certificate is not found on host. Proceeding with installation.

Getting CA certificate details.
NOTE: Depending on the network, this action may take a few minutes.
      To continue without setting up secure communication, press Ctrl+C.

CA Certificate received successfully from server mastersite-b.

             Subject Name : /CN=nbatd/OU=root@mastersite-b/O=vx
               Start Date : Aug 29 05:07:04 2025 GMT
              Expiry Date : Aug 24 06:22:04 2045 GMT
        SHA-1 Fingerprint : 29:B0:71:64:FA:6B:00:8B:EA:4B:C2:2B:97:A0:A9:75:29:A8:AE:13
      SHA-256 Fingerprint : 38:79:F9:E5:57:86:CF:D0:29:02:95:F0:C3:22:6E:4D:E6:02:91:1C:CC:EF:45:B0:FA:F0:A1:57:E4:CB:3C:E8
     CA Certificate State : Not Trusted
             Key Strength : 2048
   Subject Key Identifier : 11:65:68:AD:05:16:B7:3A:69:E7:0E:0D:1E:E3:9A:40:25:A4:8A:34

Primary server [mastersite-b] reports the following CA Certificate fingerprints:
SHA-256 Fingerprint: [38:79:F9:E5:57:86:CF:D0:29:02:95:F0:C3:22:6E:4D:E6:02:91:1C:CC:EF:45:B0:FA:F0:A1:57:E4:CB:3C:E8],
SHA-1 Fingerprint: [29:B0:71:64:FA:6B:00:8B:EA:4B:C2:2B:97:A0:A9:75:29:A8:AE:13].

Is this correct? [y,n] y

Storing CA certificate.
NOTE: Depending on the network, this action may take a few minutes.
      To continue without setting up secure communication, press Ctrl+C.
The validation of root certificate fingerprint is successful.
NetBackup CA certificate is successfully stored from the primary server mastersite-b.

Checking for local NetBackup host certificate
Getting host certificate for hostname siteb-medir01.scloud.com.
NOTE: Depending on the network, this action may take a few minutes.
      To continue without setting up secure communication, press Ctrl+C.

An authorization token is required in order to get the host certificate for this
host.  At the prompt, enter the authorization token or q to skip the question.
NOTE: The answer entered will not be displayed to the terminal.

Enter the authorization token for mastersite-b or q to skip: 

Getting host certificate with token for hostname siteb-medir01.scloud.com.
NOTE: Depending on the network, this action may take a few minutes.
      To continue without setting up secure communication, press Ctrl+C.
Host certificate and certificate revocation list received successfully from server mastersite-b.

The Java GUI and JRE packages are currently not installed on this host.
The Java GUI and JRE can be optionally included with NetBackup.
The Java GUI and JRE enable the NetBackup Administration Console
and the Backup, Archive, and Restore (BAR) GUI.

Choose an option from the list below.
    1) Include the Java GUI and JRE.
    2) Exclude the Java GUI and JRE.
    

Java GUI and JRE option: [1,2] (2) :2
Excluding the installation of Java GUI and JRE packages.

No existing NetBackup server files to save.
Client folder [/usr/openv/netbackup/client] does not exist.  No work to do.
Reading NetBackup files from /NetBackup_10.5.0.1_LinuxR_x86_64/linuxR_x86/anb

Checking for pre-existing SYMCnetbp package.
package SYMCnetbp is not installed
Successfully copied VRTSpddes.rpm into staging area.
Installing VRTSnbpck ...
Installation of VRTSnbpck was successful. Check /tmp/install_VRTSnbpck.rpm_trace.4367 for details.
Installing VRTSpbx ...
Installation of VRTSpbx was successful. Check /tmp/install_VRTSpbx.rpm_trace.4367 for details.
Installing VRTSnbclt ...
Installation of VRTSnbclt was successful. Check /tmp/install_VRTSnbclt.rpm_trace.4367 for details.
Installing VRTSnbclibs ...
Installation of VRTSnbclibs was successful. Check /tmp/install_VRTSnbclibs.rpm_trace.4367 for details.

Terminating NetBackup and/or Media Manager processes.


Migrating log files in /usr/openv/logs
Migration of log files complete.

No [x]inetd process found.
Installing VRTSpddes.rpm ...
Installation of VRTSpddes.rpm was successful. Check /tmp/install_VRTSpddes.rpm_trace.4367 for details.
Installing VRTSpddeu.rpm ...
Installation of VRTSpddeu.rpm was successful. Check /tmp/install_VRTSpddeu.rpm_trace.4367 for details.
Installing VRTSpddea.rpm ...
Installation of VRTSpddea.rpm was successful. Check /tmp/install_VRTSpddea.rpm_trace.4367 for details.
Installing VRTSnbcfg.rpm ...
Installation of VRTSnbcfg.rpm was successful. Check /tmp/install_VRTSnbcfg.rpm_trace.4367 for details.
Checking for pre-existing VRTSnetbp package.
Installing VRTSnetbp package.
Installation of VRTSnetbp was successful.
More details regarding VRTSnetbp can be found in file
/tmp/install_netbppkg_trace.4075 on siteb-medir01.
Checking for pre-existing VRTSnbslibs package.
Installing VRTSnbslibs package.
Installation of VRTSnbslibs was successful.
More details regarding VRTSnbslibs can be found in file
/tmp/install_nbslibspkg_trace.4075 on siteb-medir01.
Done executing NB.inst.

If you ran NB.inst instead of &lt;media kit&gt;/install, you must
run /usr/openv/netbackup/bin/install_bp to initiate NetBackup.
Running /usr/openv/netbackup/bin/install_bp
Value of TMPDIR set to : [/tmp]

Resolved primary server name [mastersite-b] from /tmp/nb_servers_tmp.


The /tmp/NBInstallAnswer.conf file does not exist. NB_FIPS_MODE is set to DISABLE.


Checking network connections.
DNS Lookup failed for host siteb-medir01.scloud.com error:Name or service not known!
bp.conf: IP_ADDRESS_FAMILY = AF_INET: default value, no update needed

Resolved service user with [root] from /usr/openv/tmp/service_user_tmp.
Successfully cleared host cache
Successfully repaired or initialized peer validation cache
DNS Lookup failed for host siteb-medir01.scloud.com error: GETHOST_FAILED!
1 fatal networking error encountered.

ERROR:   One or more networking issues have been found when executing
         the command: /usr/openv/netbackup/bin/bptestnetconn -n.
         If you are certain your network is set up correctly,
         add BYPASS_NETWORKING_TESTS=TRUE to bp.conf to avoid
         running the network test; otherwise, correct the
         reported problem.  In either case, rerun
         /usr/openv/netbackup/bin/install_bp when the problem
         has been resolved.



NetBackup server installation complete.
Running install analysis tool.



File /usr/openv/tmp/install_trace.3715 contains a trace of this install.
That file can be deleted after you are sure the install was successful.
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# 
[root@siteb-medir01 NetBackup_10.5.0.1_LinuxR_x86_64]# 

```
