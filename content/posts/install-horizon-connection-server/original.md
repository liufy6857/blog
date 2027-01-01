---
title: "Install Horizon Connection Server"
date: 2022-11-14
source_url: "https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

In this step, you have to fulfill some requirements to be able to install the Connection Server. If you already have an Active Directory or a SQL Server, you can skip installing a new one. One design principle is to eliminate a single point of failure, however, since this is a lab environment, we are not considering this at the moment because we lack the resources to set up a Horizon environment.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [<strong>Install Horizon Connection Server</strong>](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Requirements

- At least one VMware ESXi host and one VMware vCenter Server instance
- Active Directory, DNS, and DHCP
- SQL Server: acts as an event database for Horizon servers
- Horizon Connection Server

For the above infrastructure, you need at least three virtual machines and a Vmware environment. I assume that you already have a vCenter server and a cluster of ESXi hosts (at least one ESXi host in the cluster), so the three virtual machines are responsible for the following:

- One VM for Active Directory, DNS, and DHCP together (if you have one, skip it)
- One VM for SQL Server (if you have one, skip it)
- One VM for Horizon Connection Server

Create these virtual machines using the following specifications, and then perform the following tasks to make a virtual machine ready for its role

1. Hardware specification:
  - <strong>Guest OS</strong> – Microsoft Windows Server 2019
  - <strong>CPU</strong> – 4
  - <strong>Memory</strong> – 4 GB
  - <strong>New Hard Disk</strong> – 40 GB
  - <strong>New SCSI Controller</strong> – LSI Logic SAS
  - <strong>Network Adapter Type</strong> – VMXNET3
2. Install Windows Server 2019
3. Install the VMware Tools section
4. Install .NET Framework 3.5 section
5. Update Windows section
6. Configure IP-Settings
7. Join to Domain

## Installation

1- Download the installer from the [Download VMware Horizon](https://customerconnect.vmware.com/de/downloads/info/slug/desktop_end_user_computing/vmware_horizon/2209) page and copy it to the server acting as the Horizon Connection Server.

2- Login to the Horizon Connection Server with an account that has administrative privileges and runs the installer to start the installation wizard.

3- Follow the prompts to the <strong>Installation Options</strong> page, leave the values at the default and click <strong>Next</strong>.

> You can select other types of connection servers after you first install a <strong>Horizon Standard Server</strong>. By default, <strong>HTML access</strong> is enabled, which allows users to access virtual desktops and applications through the browser without having to install an application.

![图片](img_001.webp)

4- Now you are prompted to enter a password for data recovery, enter the complex password and click <strong>Next</strong>.

> The password is required when you restore the Horizon LDAP configuration from a backup.

5- Accept the default setting to configure the windows firewall automatically, and click <strong>Next</strong>.

6- Specify a domain group or domain user that is responsible for managing Horizon and click <strong>Next</strong>.

![图片](img_002.webp)

7- Accept the default setting and click <strong>Next</strong>.

8- Leave the default setting, and click <strong>Install</strong>.

> <strong>General</strong>indicates that you are installing the Connection Server on-premise,

9- Once the installation is complete, open a browser and enter the following URL:

https://Connection Server FQDN/admin/

a security warning is displayed because the default self-signed security certificate is used; accept it and continue.

![图片](img_003.webp)

> Horizon servers include a self-signed certiﬁcate that can be used for testing purposes. For a production environment, you should replace the self-signed certiﬁcate with an approved certiﬁcate signed by a certiﬁcate authority.

9- Log in to Horizon Web Console with the user account you specified earlier in step 6 of the installation.

![图片](img_004.webp)

When you log in, you will notice some issues in the Dashboard that should be configured in order for the Horizon connection to work properly, in the next post, we will go through the initial configuration.

Please share this article if you think it’s worth sharing. If you have any questions please do not hesitate to contact me on Linkedin, by Email, or by commenting here.
