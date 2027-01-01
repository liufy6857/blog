---
title: "MyLab: Automated Instant-Clone Farm (VMware Horizon)"
date: 2023-11-02
source_url: "https://www.aaronrombaut.com/mylab-automated-instant-clone-farm-vmware-horizon/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Introduction

This post will discuss the initial setup and configuration for an Automated Instant-Clone Farm for use with VMware Horizon. I am going to use this farm to publish applications and connect them into Workspace ONE Access (WS1 Access). Workspace ONE Access <em>is not</em> required for this technology, but can be leveraged. In this example, I am also going to leverage VMware App Volumes instead of installing the applications directly on the server.

Basically, after installing the Remote Desktop Services Role, we will restrict users to a single session through a local group policy, install the VMware Horizon Agent, install the VMware App Volumes Agent, and finally run the VMware Operating System Optimization Tool (OSOT). Once complete, the virtual machine can be shut down, a snapshot can be taken, and then a Farm can be established in the VMware Horizon Console.

## Getting Started

First things, first, this technology uses a Windows Server and the Remote Desktop Session Host (RDSH) role. I <em>am not</em> going to go over the deployment of Windows Server in vSphere Client. I am going to assume that a Windows Server is already deployed and added to the domain and all licensing is in order. If you need a reference on how to configure RDSH, please view this [post](https://www.aaronrombaut.com/mylab-microsoft-remote-desktop-session-host-rdsh/).

---

## Deactivate Windows Hibernation in the Golden Image

Open an <em>elevated</em> <strong>Command Prompt</strong> (cmd.exe) window and type the following to deactivate Windows Hibernation.

```
powercfg.exe /hibernate off
```

![图片](img_001.webp)

Close the Command Prompt.

---

## Install the Remote Desktop Services Role (Brief)

This is not a fully documented how-to install the RDS role, but a brief overview. For a more in-depth post, please view the [post](https://www.aaronrombaut.com/mylab-microsoft-remote-desktop-session-host-rdsh/).

<strong>Server Manager</strong> > <strong>Add roles and features</strong>

![图片](img_002.webp)

Select <strong>Remote Desktop Services</strong>.

![图片](img_003.webp)

Select <strong>Remote Desktop Session Host</strong>.

![图片](img_004.webp)

After the installation completes, <strong>restart</strong> the server.

---

## Restrict Users to a Single Session

Open the Local Group Policy Editor (gpedit.msc) and navigate to:

<strong>Computer Configuration > Administrative Templates > Windows Components > Remote Desktop Services > Remote Desktop Session Host > Connections</strong> > Restrict Remote Desktop Services users to a single Remote Desktop Services session (Enabled)

![图片](img_005.webp)

---

## Install Horizon Agent

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

Enable <strong>3D RDSH</strong>, <strong>VMware Horizon Instant Clone Agent</strong>, and <strong>Horizon Performance Tracker</strong>.

![图片](img_009.webp)

Select <strong>Automatically restart system on successful completion</strong>.

![图片](img_010.webp)

Wait for the installation to complete and the server to automatically restart. Apps & features will show the VMware Horizon Agent installed.

![图片](img_011.webp)

---

## Install App Volumes Agent

Mount the App Volumes ISO.

![图片](img_012.webp)

Open <strong>Installation</strong> folder and double-click <strong>setup.exe</strong>.

![图片](img_013.webp)

Select <strong>I accept the terms in the License Agreement</strong>.

![图片](img_014.webp)

Select <strong>Install App Volumes Agent</strong>.

![图片](img_015.webp)

The App Volumes Agent installer opens (it may be a flashing icon on the taskbar).

![图片](img_016.webp)

Enter the <strong>App Volumes Manager Address</strong>, either a single server and then modify the registry to add the additional App Volumes Managers or the load balanced address.

Ensure the <strong>Disable certificate validation with App Volumes Manager</strong> is <em>de-selected!</em>

![图片](img_017.webp)

Click <strong>Install</strong>.

![图片](img_018.webp)

Click <strong>Finish</strong> the the installer completes.

![图片](img_019.webp)

Click <strong>Yes</strong> to restart the server.

![图片](img_020.webp)

---

## Reduce Log In Time If There is a Connection Failure to App Volumes Manager

Open the <strong>Registry Editor</strong> (regedit.msc) and navigate to HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\svservice\Parameters.

Add the the following new DWORD (32-bit) Value:

<strong>Value</strong> <strong>name</strong>: RetryStartupRequestFrequency
<strong>Value data</strong>: 0

![图片](img_021.webp)

![图片](img_022.webp)

---

## Run VMware Horizon OS Optimization Tool (OSOT)

Before running the VMware Operating System Optimization Tool (OSOT), be sure to add <strong>sdelete64.exe</strong> from [Sysinternals Suite](https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite) to the same directory as the executable.

![图片](img_023.webp)

Double-click the <strong>VMwareHorizon…exe</strong>application icon.

Select <strong>I accept the terms of the agreement</strong>.

![图片](img_024.webp)

On initial load, you should land on the <strong>Optimize</strong> tab. Click <strong>Analyze</strong> to get started.

![图片](img_025.webp)

Click <strong>Common Options</strong>.

On this machine, since it will be used for an Automated Instant-Clone Farm to host published applications, I want to keep the Windows Store Applications. On the <strong>Store Apps</strong> menu item, select <strong>Keep all Windows Store Applications</strong>.

![图片](img_026.webp)

Since this is not a golden image that will be hosting desktops for users, I am not changing <em>any other</em>configurationitems. Click <strong>OK</strong> on the <strong>Common Options</strong> window.

Back on the main window, click <strong>Optimize</strong>.

![图片](img_027.webp)

When the optimization completes, you will land on the <strong>Result</strong> tab.

![图片](img_028.webp)

Click the <strong>Finalize</strong> tab and click <strong>Finalize</strong>. For the first run, this process is lengthy. Subsequent runs should be much shorter.

![图片](img_029.webp)

An <strong>Information</strong> pop-up will display when the process is complete.

![图片](img_030.webp)

---

## Shut Down and Snapshot the Golden Image

Shut Down the virtual machine and take a snap shot. This is going to be the Golden Image for the Automated Instant-Clone Farm in VMware Horizon Console.

![图片](img_031.webp)

---

## Add the Automated Farm

Open the <strong>VMware Horizon Console</strong>. Navigate to <strong>Settings</strong> > <strong>Farms</strong>.

![图片](img_032.webp)

Click <strong>Add</strong>.

Select <strong>Automated Farm</strong>.

![图片](img_033.webp)

Select <strong>Instant Clone</strong> the <strong>vCenter Server</strong>.

![图片](img_034.webp)

Based on your environment, choose the <strong>Storage Policy Management</strong>.

![图片](img_035.webp)

Provide an <strong>ID</strong> and an optional <strong>Description</strong> for the pool. Modify the other settings as necessary. A few settings I change or verify include:

<strong>Default Display Protocol</strong>: VMware Blast
<strong>Allow Users to Choose Protocol</strong>: No
<strong>Logoff Disconnected Sessions</strong>: After 15 minutes

![图片](img_036.webp)

![图片](img_037.webp)

I do not typically change any settings on the <strong>Load Balancing Settings</strong> tab.

![图片](img_038.webp)

Provide a <strong>Naming Pattern</strong> and set the <strong>Farm Sizing</strong> appropriately.

![图片](img_039.webp)

Choose the <strong>Golden Image in vCenter</strong> that was created. Be sure a snapshot was taken!

![图片](img_040.webp)

Browse for the <strong>Snapshot</strong>.

![图片](img_041.webp)

Provide a <strong>VM Folder Location</strong>. This is where the machines in the Farm will be stored in vCenter.

![图片](img_042.webp)

Provide a <strong>Cluster</strong> resource that will be used for the Farm.

![图片](img_043.webp)

Provide a <strong>Resource Pool</strong> that will be used.

![图片](img_044.webp)

Choose a <strong>Datastore</strong> that will be used.

![图片](img_045.webp)

For the rest of the settings, I leave the default <strong>Network</strong> and <strong>VM Compute Profile Settings</strong>.

![图片](img_046.webp)

Select the appropriate <strong>Domain</strong> user account from the <strong>Domain</strong> drop-down.

![图片](img_047.webp)

Select the appropriate <strong>AD Container</strong> where the Instant-Clone Domain Administrator account (the account selected, above) is able to add and remove computer objects in Active Directory.

![图片](img_048.webp)

If the site is labeled, you can also choose the <strong>Site Name</strong> from the drop-down. No other settings need to be configured.

![图片](img_049.webp)

Review the <strong>Ready to Complete</strong> page and click <strong>Submit</strong>.

![图片](img_050.webp)

You can monitor the progress of the Instant Clone by clicking on the Farm ID.

![图片](img_051.webp)

When the page opens, there will be a refresh button on the right side.

![图片](img_052.webp)

When you scroll down the page, you will see a progress bar. The page <em>does <strong>not</strong> automatically refresh</em>. Click the refresh icon I mentioned, above.

![图片](img_053.webp)

When the process completes, the page will show <strong>Published</strong>.

![图片](img_054.webp)

---

## Add a VMware App Volumes Manager to Horizon Console

In Horizon Console, select <strong>Settings</strong> > <strong>Servers</strong>.

Click the <strong>App Volumes Managers</strong> tab.

![图片](img_055.webp)

Click <strong>Add</strong>.

Add the App Volumes Manager FQDN or IP address, port, and user name and password. You can specify a load balancer IP address.

![图片](img_056.webp)

Click <strong>OK</strong>. The App Volumes Manager certificate validation occurs. I am using a trusted certificate from my Enterprise CA so I will not get a validation prompt.

![图片](img_057.webp)

---

## Associate an App Volumes Manager to a Farm

<strong>Note</strong>: This step <em>cannot be completed</em> until a Farm is added and completed to 100% and an App Volumes Manager added! Please review the previous two sections if you need to add or configure either.

In the <strong>Horizon Console</strong>, navigate to <strong>Inventory</strong> > <strong>Farms</strong>. Select the Farm to associate.

![图片](img_058.webp)

Expand <strong>More Commands</strong> and select <strong>Associate App Volumes Manager</strong>.

![图片](img_059.webp)

Select the <strong>App Volumes Manager</strong> to associate.

![图片](img_060.webp)

---
