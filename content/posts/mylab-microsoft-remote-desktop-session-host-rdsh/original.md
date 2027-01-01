---
title: "MyLab: Microsoft Remote Desktop Session Host (RDSH)"
date: 2023-06-01
source_url: "https://www.aaronrombaut.com/mylab-microsoft-remote-desktop-session-host-rdsh/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

I am choosing to install Microsoft Remote Desktop Session Host servers to host published applications. I am going to use an automated farm which means there will be a virtual machine that will act as a single “golden image” and will be replicated to more than one. This eases management when installing new applications and updating previously installed applications.

## Install the Remote Desktop Services Role

When prompted to select a role, select the <strong>Remote Desktop Services</strong> role. Since this is Windows Server 2022, it will not be necessary to install a separate Desktop Experience. When I initially installed the operating system, I chose <strong>Server with Desktop Experience</strong>, so this was integrated in this version. In Windows Server 2012, this was an additional feature that had to be installed.

![图片](img_001.webp)

Choose the <strong>Remote Desktop Licensing</strong> and <strong>Remote Desktop Session Host</strong> role services.

![图片](img_002.webp)

Restart the server when prompted.

![图片](img_003.webp)

## Configure the Remote Desktop Services License

Open the <strong>Remote Desktop Licensing Manager</strong>.

![图片](img_004.webp)

Expand the servers tree on the left, right-click on the server to activate, and choose <strong>Activate Server</strong>.

![图片](img_005.webp)

The <strong>Activate Server Wizard</strong>opens.

![图片](img_006.webp)

Leave the default option and click <strong>Next</strong>.

![图片](img_007.webp)

Fill out the <strong>Company Information</strong>.

![图片](img_008.webp)

![图片](img_009.webp)

Leave the checkbox checked to <strong>Start Install Licenses Wizard now</strong>.

![图片](img_010.webp)

### The Install Licenses Wizard

The <strong>Install Licenses Wizard</strong> opens. Click <strong>Next</strong>.

![图片](img_011.webp)

I leave the defaults selected, here, but choose the License program most appropriate for your situation.

![图片](img_012.webp)

Add the license code here.

![图片](img_013.webp)

The license server reaches out to Microsoft and installs the licenses. Once complete, the Wizard shows a success window. Click <strong>Finish</strong>.

![图片](img_014.webp)

I added User Cals, but I did not move the RDSH server into the correct Security Group, yet. That is why there is a yellow icon.

![图片](img_015.webp)

Right-click the server and choose Review Configuration.

![图片](img_016.webp)

The configuration opens up with more information. Click <strong>Add to Group</strong>.

![图片](img_017.webp)

Click <strong>Continue</strong> on the pop-up.

![图片](img_018.webp)

Click <strong>OK</strong> on the pop-up notifying that the computer account was added to the Terminal Server License Servers (notice the misspelling in the dialog :-)) group.

![图片](img_019.webp)

Notice the configuration is now showing green checkmarks.

![图片](img_020.webp)

## Configuring the License Mode

https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-license-session-hosts

![图片](img_021.webp)

Since this server only contains a Remote Desktop Session Role and Remote Desktop Licensing Role, this will have to be configured with Group Policy. I am going to change the Local Group Policy, but the central Group Policy can also apply.

Computer Configuration > Administrative Templates > Windows Components > Remote Desktop Services > Remote Desktop Session Host > Licensing

![图片](img_022.webp)

The <strong>Use the specified Remote Desktop license servers</strong> policy. Specify this host as it is also the license server.

![图片](img_023.webp)

The <strong>Set the Remote Desktop licensing mode</strong> policy. Choose Per Device for VMware Horizon applications.

![图片](img_024.webp)

You can check that all licensing and Group Policies are set correct by opening the <strong>Remote Desktop Licensing Diagnoser</strong>.

![图片](img_025.webp)

## Restrict Users to a Single Session

Open the <strong>Local Group Policy Editor</strong> (gpedit.msc) and navigate to the following:

Computer Configuration > Administrative Templates > Windows Components > Remote Desktop Services > Remote Desktop Session Host > Connections

Enable the <strong>Restrict Remote Desktop Services users to a Single Remote Desktop Services session</strong>.

![图片](img_026.webp)

## Install the VMware Horizon Agent

<strong>Prerequisite</strong>: Ensure the Horizon Connection Server has been installed prior to installing the Horizon Agent. The Horizon Connection Server address will be needed.

Double-click the installer file.

![图片](img_027.webp)

Accept the license.

![图片](img_028.webp)

I am using IPv4 primarily, so I am leaving the default, here.

![图片](img_029.webp)

Choose custom options, if necessary, and click <strong>Next</strong>.

![图片](img_030.webp)

Add the fully qualified domain name of the VMware Horizon Connection Server and choose the type of authentication. If you are logged on as the same user, then the default should work. Click <strong>Next</strong>.

![图片](img_031.webp)

When you see this screen, click <strong>Install</strong>.

![图片](img_032.webp)

When the installer completes, click <strong>Finish</strong>.

![图片](img_033.webp)

Restart the server when prompted.

## Install Applications

Install applications on this server like you would for any Windows Server or Windows 10/11 guest. This server is the “Golden Image” that will be used to make a pool so the applications only need to be installed once and will be available on all the servers in the pool.

For demonstration purposes. I am going to install Visual Studio Code. The following screenshot shows that the software is installed.

![图片](img_034.webp)

## Add a Farm

Log in to VMware Horizon Admin Console and navigate to <strong>Inventory > Farms</strong>.

![图片](img_035.webp)

Click <strong>Add</strong>.
