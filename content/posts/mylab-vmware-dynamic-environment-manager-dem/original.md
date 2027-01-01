---
title: "MyLab: VMware Dynamic Environment Manager (DEM)"
date: 2023-05-30
source_url: "https://www.aaronrombaut.com/mylab-vmware-dynamic-environment-manager-dem/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

I am choosing to install VMware Dynamic Environment Manager (DEM) to quickly perform tasks on user profiles and save profile data. Using DEM is easier to administer user-based Group Policies than Active Directory and (I think) more predictable.

## Setting up the Shared Folders

At a minimum, Dynamic Environment Manager (DEM) requires two folders. One is used for configuration data and the other is used for user profile data. If you are unsure how to do this or have not done it yet, I created a post titled, MyLab: The Files, that goes over installing the Windows Role and setting up the shares. The rest of this post will go over the share permissions, NTFS permissions, installing the DEM Management Console, and lastly, the DEM agent on the Golden Image.

### Dynamic Environment Manager Configuration Folder

Log into the Windows File Server and navigate to the share set up for storing the configuration files. Right-click and select <strong>Properties</strong>.

![图片](img_001.webp)

Set the Share Permission for Everyone to Allow Change.

![图片](img_002.webp)

Add the <strong>DEM Admins</strong> security group and give them <strong>Full Control</strong> on <strong>This folder, subfolders and files</strong>.

![图片](img_003.webp)

Add the <strong>Domain Users</strong> security group and give them <strong>Read & execute</strong> on <strong>This folder, subfolders and files</strong>.

![图片](img_004.webp)

### Dynamic Environment Manager Profile Archive Folder

Log into the Windows File Server and navigate to the share set up for storing the profile archive files. Right-click and select <strong>Properties</strong>.

![图片](img_005.webp)

Set the Share Permission for Everyone to Allow Change.

![图片](img_006.webp)

Add the <strong>DEM Admins</strong> security group and give them <strong>Full Control</strong> on <strong>This folder, subfolders and files</strong>.

![图片](img_007.webp)

Add the <strong>Domain Users</strong> security group and give them <strong>Create folders / append data</strong> on <strong>This folder only</strong>.

![图片](img_008.webp)

## Installing the Dynamic Environment Manager Management Console

You can install the Management Console on administrator computers, but I like to also install it on the file server itself.

Make sure you download the installer file.

![图片](img_009.webp)

Extract the folder.

![图片](img_010.webp)

Double-click the VMware Dynamic Environment Manager installer package for your architecture.

![图片](img_011.webp)

Check the <strong>I accept the terms in the License Agreement</strong> checkbox.

![图片](img_012.webp)

Accept the default installation location and click Next.

![图片](img_013.webp)

Click <strong>Custom</strong> here.

![图片](img_014.webp)

Disable <strong>VMware DEM FlexEngine</strong> installation and enable <strong>VMware DEM Management Console</strong>.

![图片](img_015.webp)

Click <strong>Install</strong> to begin the installation.

![图片](img_016.webp)

Click <strong>Finish</strong> after the installer completes.

![图片](img_017.webp)

## Initial Configuration of the Management Console

Open the Start Menu and find the Management Console.

![图片](img_018.webp)

I am not using Workspace ONE UEM, so I click <strong>No</strong> here as I do not need the integration.

![图片](img_019.webp)

Provide the fully qualified domain name server name and the name of the share that is intended for the configuration files.

![图片](img_020.webp)

Verify that the Management Console open. This indicates the Share and NTFS permissions were set correct.

![图片](img_021.webp)

---

## Customizations I Like

### Alter the Logoff Experience – Remove and Prevent Access to the Shutdown Button

<strong>Note</strong>: This is a Group Policy Setting, so the ADMX templates for the applicable Windows desktop will need to be added, first.

I like this setting as it requires uses to log off their session and therefore releases the Instant Clone so that others can be built and more sessions will be available. When these buttons go away, the users will have to rely on the Horizon Client power options instead of the Operation System.

```
<?xml version="1.0" encoding="utf-8"?><userEnvironmentSettings><setting type="Gpo" label="Remove and prevent access to the Shutdown, Restart, Sleep, and Hibernate commands" p="CzDUgxZCi8UGNibbzmWCKD5pDSF0GUDEbMZgYmzVbaTkydWa/rExz/J8z/pyeEAlk6TLfSVdfa9ZzB2sKINKB46d+y8x/ShMR0L8/6ya/VjbrBzYjBqbbOBwoaD4iiIKzcL5nMc3k4/Cm/n5M1qeQqiVrQYOVtCVhKjW9LFj0yp05oQaDcLwWbi313zlL6TrKonY9PYMGcS1GBKCjbfELN1YPiURK/gYfzDq7JLtNJeSjcyKg5Hj7uNIawiBul+AdrwxYBWJUXlDr99UHIHKOEurtNaTvw4nRcjDQF4cwKCbar3JtiwYQ73eCq3BjM+ew9rysMbvlXQaIzcvS/pIIk1t+i3nM5Xbzj2xhd8ACfSDHfp1v+vKfg1JPCuFzOJ9rUjKxcOyvfpj5/KMpKPKdaURzK8VvSEqf0LAMxJHnXBJFGn/+eRgOe7n/XuK5uGyUQwmdIYkkdazmwv8QbHPwz/kmFr0Xa8dcC/fiWaAZn9w6BaSaxvNICmtB4Br+BoFAt7q+xSrXtCup5m9QH2AmtNshMgNe1QTSU5QQy37HNQsRSaa59M3IGIUvaM="></setting></userEnvironmentSettings>
```

---

### Toggle the NumLock On for Windows

```
[HKEY_CURRENT_USER\Control Panel\Keyboard]
"InitialKeyboardIndicators"="2"
```

---

### Customize the Windows Desktop Background Image

<strong>Note</strong>: This is a Group Policy Setting, so the ADMX templates for the applicable Windows desktop will need to be added, first.

<stub>

---

### Configure Folder Redirection

<stub>

---

### Import TLS Certificates

This can be done at the Computer level with a Group Policy Object (GPO) or here as a DEM policy.

```
<?xml version="1.0" encoding="utf-8"?><userEnvironmentSettings><setting type="importTask" command="certutil.exe -addstore -user &quot;My&quot; &quot;\\fully-qualified-domain-name\file-share\TLS Certificates\chain.pem&quot;" label="Application X is using a self-signed certificate" async="1" /></userEnvironmentSettings>
```

---

### Toggle Windows Auto Tray

This is the tray near the clock on Windows 10 desktops. I prefer it to be always expanded.

```
[HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer]
"EnableAutoTray"=dword:00000000
```

---

### Configure the Startup Delay in MSec

```
[HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Serialize]
"StartupDelayInMSec"=dword:00000000
```

---

### Configure Firefox Policies

https://support.mozilla.org/en-US/kb/customizing-firefox-using-group-policy-windows

---

### Configuring Google Chrome Policies

https://support.google.com/chrome/a/answer/187202?hl=en#zippy=%2Cwindows
