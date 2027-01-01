---
title: "Install and Configure Horizon 8 Connection Server"
date: 2021-04-07
source_url: "https://www.vjonathan.com/post/install-and-configure-horizon-8-connection-server/"
source_name: "vJonathan"
source_lang: "en"
---

## Overview

I will be going over how to install and configure horizon 8 connection server. This includes installing the connection server, licensing horizon view, configure event database, and replacing self signed certificate.

Demo is running Horizon 8 2103, Windows Server 2019, and SQL Server 2019.

Lets begin!

## System requirements

Click [here](https://docs.vmware.com/en/VMware-Horizon/2103/horizon-installation/GUID-858D1E0E-C566-4813-9D53-975AF4432195.html) for system requirements and sizing.

## Install connection server

1. On your Connection Server run “VMware-Horizon-Connection-Server-x86_64-X.X.X.exe” as administrator.

![图片](img_001.webp)

1. At the welcome screen press next and accept the license agreement.

![图片](img_002.webp)

![图片](img_003.webp)

3.Specify installation location

![图片](img_004.webp)

1. At the installation options screen select Horizon 7 Standard Server and your IP protocol.

> Note: Leave Install HTML Access checked if you plan using HTML access function. Otherwise, uncheck to disable this feature.

![图片](img_005.webp)

1. At the Data Recovery screen create a password. This password is required when restoring from a backup. Make sure you remember this password!

![图片](img_006.webp)

1. At the firewall configuration screen choose Configure Windows Firewall automatically.

![图片](img_007.webp)

1. At the Initial Horizon 7 Administrators page chose either Authorize the local Administrators group or Authorize a specific domain user or domain group. This configures administrator permissions to admin console.

![图片](img_008.webp)

1. At the user experience improvement program screen you can choose to participate in CEIP program from VMware.

![图片](img_009.webp)

1. Press Next on the “Operatoinal Data Collection” screen.

![图片](img_010.webp)

1. Before pressing install verify the platform you’re installing on horizon on. If you’re install horizon on premise select “General”. Otherwise select the drop down and choose your platform.

![图片](img_011.webp)

1. Press “Finish” afterthe installation has completed.

![图片](img_012.webp)

1. After installation has completed, verify services on connection server.

- VMware Horizon View Blast Secure Gateway
- VMware Horizon View Connection Server
- VMware Horizon View Framework Component
- VMware Horizon View Message Bus Component
- VMware Horizon View PCoIP Secure Gateway
- VMware Horizon View Script Host (Startup Type should be disabled by default)
- VMware Horizon View Security Gateway Component
- VMware Horizon View Web Component
- VMwareVDMDS

![图片](img_013.webp)

1. Verify web interface is reachable (HTTPS://FQDN of connection server)

![图片](img_014.webp)

## Licensing Horizon View

1. Open a web browser and connect to the admin interface of a connection server. (HTTPS://FQDN of connection server/admin) and log in.

![图片](img_015.webp)

1. Once logged in, Licensing and Usage page will appear

![图片](img_016.webp)

1. Click “Edit License” and add license.

![图片](img_017.webp)

![图片](img_018.webp)

## Configure Event Database

1. Go to Event Configuration under settings

![图片](img_019.webp)

1. Click edit on Event Database

![图片](img_020.webp)

1. Edit Event Database window should appear. Provide the information for the following:

- Database Server
  - Hostname/FQDN of Database Server
- Database Type
  - Microsoft SQL Server/ Orcale / PostgreSQL
- Database
  - Name of Event Database (Example “ViewEvents”
- User Name
  - Name of account be used to create connection between the database server and connection server.
  - Use SQL Server Authentication for this user. Do not use the Integrated Windows Authentication security model method of authentication.
- Password/Confirm Paassword
  - Password of user account used to connect to SQL Server

1. Press OK to configure your event database.

![图片](img_021.webp)

### Add Syslog Server

1. Go to Event Configuration under settings

![图片](img_019.webp)

1. Click add under Syslog

![图片](img_022.webp)

1. Configure syslog server address and port, then press ok.

![图片](img_023.webp)

### Replace Self Signed Certificate

Prerequisites to replacing self signed certificate on connection/replica server you will need to have certificate authority in your environment. If you don’t already have CA in your environment. [Please see my guide on how to Install Active Directory Certificate Services.](https://vjonathan.com/2018/12/22/installing-active-directory-certificate-services/)

## Create Certificate Template

1. Open Certificate Templates management console.

![图片](img_024.webp)

1. Right Click on Web Server and select duplicate template.

![图片](img_025.webp)

Template settings:

- Compatibility
  - Certificate Authority: Windows Server 2008 R2
  - Certificate recipient : Windows 7/ Server 2008 R2

![图片](img_026.webp)

- General (These settings we will based on environment requirements. I will be providing lab settings for now.)
  - Template Display name: Horizon View
  - Validity period: 2 Years
  - Renewal Period: 6 Weeks

![图片](img_027.webp)

- Request Handling
  - Allow Private Key to be exported.

![图片](img_028.webp)

- Extension
  - Edit Applications Policies
    - Click Add and Select “Client Authentication”

![图片](img_029.webp)

![图片](img_030.webp)

![图片](img_031.webp)

- Security
  - Add Computer Object or Security group
  - Select allow for Read and Enroll permissions.

> Note: I recommend creating a security group and nesting your connection server and replica servers inside the security group. Then adding the security group to security tab for read and enroll privileges.

> Side Note: When adding a computer account to security group you might need to reset the whole cache of Kerberos tickets on a computer (local system) in order to update the computer memberships. See more about this at the bottom of the page.

![图片](img_032.webp)

Now that the template has been created we will need to issue the certificate template through Certificate Authority management console.

1. Open Certificate Authority management console again. Right click on Certificate Templates select new and then Certificate Templates to issue.

![图片](img_033.webp)

1. Select “Horizon View” template and click ok.

![图片](img_034.webp)

## Quick Side note…

When adding a computer account to security group you might need to reset the whole cache of Kerberos tickets on a computer (local system) in order to update the computer memberships. If not the enrollment process might fail. You can reset whole cache the Kerberos tickets on a computer by running klist or rebooting the computer. Either way will reset the Kerberos cache on the computer.

To use klist method do the following:

- Run command prompt as administrator
- Type the following command
  - klist -lh 0 -li 0x3e7 purge
- After running klist command run a group policy update
  - gpupdate /force
- After running the klist command, run a gpresult to verify.
  - gpresult /r /scope computer
- Look under “The computer is a part of the following security groups.” to verify the computer is now part of the new security group.

![图片](img_035.webp)

![图片](img_036.webp)

### Replace Connection/Replica Self Signed Certificate

1. On your connection server open Microsoft management console (mmc.exe)
2. Click file and select add/remove snap-in

![图片](img_037.webp)

1. Select certificate snap-in and press add

![图片](img_038.webp)

1. Select computer account and press next.

![图片](img_039.webp)

1. Select local computer and finish

![图片](img_040.webp)

1. Press ok on add or remove Snap-ins

![图片](img_041.webp)

1. In certificates management console navigate to a folder under personal called Certificates.

![图片](img_042.webp)

1. Look for a certificate that contains a friendly name of “vdm”

![图片](img_043.webp)

1. Right click on the “vdm” certificates and select properties

![图片](img_044.webp)

1. At the properties page change the friendly name from “vdm” to “vdm-old” and then press OK.

![图片](img_045.webp)

1. Right click on the certificate folder and select request new certificate under all tasks.

![图片](img_046.webp)

1. Certificate Enrollment wizard will appear. Press next and select Active Directory Enrollment Policy and press next again.

![图片](img_047.webp)

1. Select the Horizon View template and expand details. Once details has been expanded click on properties.

![图片](img_048.webp)

Under the subject tab configure the following:

- Subject Name
  - Type: Common Name
  - FQDN of connection/replica server
- Alternative Name:
  - Type: DNS
    - Hostname
    - FQDN

> NOTE: If you plan on using load balancer or alias make sure to include the CNAME FQDN and hostname in the DNS type under alternative name.

![图片](img_049.webp)

1. Under the general tab add “vdm” in the friendly name section.

![图片](img_050.webp)

1. Once both subject and general tab are done press ok and then enroll. The enrollment should now be completed.
2. Open services and restart VMware Horizon View Connection Server

![图片](img_051.webp)

1. After the VMware Horizon Connection Server services has restarted. Log into the horizon admin console and verify all issues have been cleared.

![图片](img_052.webp)
