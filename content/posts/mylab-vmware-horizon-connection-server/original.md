---
title: "MyLab: VMware Horizon Connection Server"
date: 2023-05-30
source_url: "https://www.aaronrombaut.com/mylab-vmware-horizon-connection-server/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

I am going to install VMware Horizon Connection Server 2303 (current at the time of writing) on Windows Server 2022. <strong>The only modification to the hardware is to</strong> <strong>increase the Memory to 12 GB</strong>. This will provide the connection server with ample memory for the operating system as well as the VMware Horizon Connection Server application.

## Install a Transport Layer Security (TLS) Certificate

This can be done before or after the installation, but I prefer to do it first so that it is one less thing to configure, later. Be sure the installed certificate has the friendly name, <strong>vdm</strong>, in all lowercase.

![图片](img_001.webp)

## Federal Information Processing Standard (FIPS) 140-2 Considerations

I am not going to install with FIPS enabled in my lab, but wanted to include this for future reference. If using FIPS, <em>every component</em> will need to be enabled for FIPS. If you are installing the VMware Horizon Connection Server and do not have the FIPS option, check to ensure that FIPS is enabled on the Windows Server, the server is rebooted, and then try the installation again.

The below image shows an installation with FIPS disabled.

![图片](img_002.webp)

To enable FIPS, open the <strong>Local Security Policy</strong> (secpol.msc) and enable the policy called <strong>System cryptography: Use FIPS compliant algorithms for encryption, hashing, and signing</strong> under Local Policies > Security Options.

![图片](img_003.webp)

![图片](img_004.webp)

Restart the server to have the policy take effect and try the installation again. This time, the installer will display a section for FIPS.

![图片](img_005.webp)

## Install VMware Horizon Connection Server

Double-click the installer file.

![图片](img_006.webp)

Accept the license agreement.

![图片](img_007.webp)

Leave the default installation location.

![图片](img_008.webp)

I am leaving the defaults configured, here. I do plan on configuring Smart Card log on in my domain, so HTML Access will be useless at that time, but for testing, I will leave it.

![图片](img_009.webp)

By default, the configuration will be backed up periodically. Set a password that will be used to recover the data should that be required in the future.

![图片](img_010.webp)

Leave the defaults for the firewall configuration.

![图片](img_011.webp)

I will leave the default here and configure a Security Group after the Connection Server is installed.

![图片](img_012.webp)

For my lab, I do not want to send any information to VMware, so I uncheck the box.

![图片](img_013.webp)

Click Next.

![图片](img_014.webp)

I leave the default of General selected as I am installing in an on-premises lab and not using any cloud providers. Click <strong>Install</strong> to begin the installation.

![图片](img_015.webp)

When the installer completes, uncheck the <strong>Show the documentation</strong> checkbox and click <strong>Finish</strong>.

![图片](img_016.webp)

The web interface for users to connect with HTML Access will be the fully qualified domain name. The web interface for administrators will be the same with `/admin` appended.

Users: `https://hcs-92-16.aaronrombaut.com`

Administrators: `https://hcs-92-16.aaronrombaut.com/admin`

## Configure VMware Horizon Connection Server for the First Time

Navigate to the admin interface to log on. You will want to use the same account that was designated during the initial install.

### Configure the Horizon License

The very first thing that will show up on initial log on will be the license. Click <strong>Edit License</strong>. If you navigate away, click Settings > <strong>Product Licensing and Usage</strong>.

![图片](img_017.webp)

Add the appropriate license information and click <strong>OK</strong>.

![图片](img_018.webp)

The <strong>Licensing and Usage</strong> page will now reflect your license details.

![图片](img_019.webp)

### Configure Administrators

If you have been following along, there is only one account that can access the Horizon Admin Console right now. Click Settings > <strong>Administrators</strong> and lets configure this with a Security Group. Be sure the account you are logging in with is a member of this security group.

![图片](img_020.webp)

Click <strong>Add</strong>.

Click <strong>Add</strong> and type in the name of the security group in the <strong>Name/User Name</strong> text box. Click <strong>Find</strong>. Add a check mark next to the group you are setting up. Click <strong>OK</strong>.

![图片](img_021.webp)

Click <strong>Next</strong>.

![图片](img_022.webp)

Select the <strong>Administrators</strong> role and click <strong>Next</strong>.

![图片](img_023.webp)

Check the <strong>Root(/)</strong> access group and click <strong>Finish</strong>.

![图片](img_024.webp)

We can verify the security group has been added and see that it is a member of the Administrators Role. I suggest removing the user account and relying on only the security group.

![图片](img_025.webp)

If you remove the user account and you did not yet it to the security group, you will be logged out immediately and when you try to log back in, will receive the <strong>Incorrect credentials were entered</strong> message as seen below.

![图片](img_026.webp)

Add your account and other necessary admins to the security group and try to log on again.

### Configure the Event Database

Ensure that you have already configured a database and local SQL user for VMware Horizon Events. VMware Horizon does not use integrated Windows authentication.

Click Settings > Event Configuration.

![图片](img_027.webp)

Click <strong>Edit</strong> and configure the details according to your settings.

![图片](img_028.webp)

The Event Database configuration will display.

![图片](img_029.webp)

### Configure an Active Directory Domain

To configure an Active Directory domain, a service account is needed and permissions need to be delegated to a specific Organizational Unit (OU).

1. In Active Directory, create a user account in the same domain as the Connection Server or in a trusted domain.
2. Add the Create Computer Objects, Delete Computer Objects, and Write All Properties permissions to the account on the container for the instant-clone computer accounts. The following list shows the required permissions for the user account, including permissions that are assigned by default:
  - List Contents
  - Read All Properties
  - Write All Properties
  - Read Permissions
  - Reset Password
  - Create Computer Objects
  - Delete Computer Objects
   Make sure that the permissions apply to the correct container and to all child objects of the container.

![图片](img_030.webp)

Click Settings > <strong>Domains</strong> and click <strong>Add</strong>.

![图片](img_031.webp)

I configured an Instant Clone account as a service account in Active Directory and then added, here.

![图片](img_032.webp)

The Domain Accounts table is populated.

![图片](img_033.webp)

### Configuring Registered Machines

Click Settings > <strong>Registered machines</strong>.

If you do not see any Registered Machines listed, be sure the Remote Desktop Session Host (RDSH) was configured and the VMware Horizon Agent was installed. See my post, MyLab: Microsoft Remote Desktop Session Host (RDSH) and look for how to Install the VMware Horizon Agent. Make sure to pay attention to the step where the address for the VMware Horizon Connection Server is specified.

If the VMware Horizon Agent was already installed and you were expecting to see it here, then check the registry on the RDSH for the server address to ensure accuracy.

`Computer > HKLM > SOFTWARE > VMware, Inc. > VMware VDM > Agent > Configuration > Broker`

![图片](img_034.webp)

## Minimum vCenter Server Privileges Required for the Horizon Administrator Role with Instant Clones

| Privilege Group on vCenter Server | Privileges to Enable |
| --- | --- |
| Alarms | Disable or enable alarm on entity |
| Cryptographic operations | The following privileges are required if you use instant clones VMs with a Trusted Platform Module (vTPM) device.<br>Clone<br>Decrypt<br>Direct Access<br>Encrypt<br>Manage KMS<br>Migrate<br>Register Host |
| Datastore | Allocate space<br>Browse datastore |
| Folder | Create folder<br>Delete folder |
| Global | Act as vCenter Server<br>Disable methods<br>Enable methods<br>Manage custom attributes<br>Set custom attribute |
| Host | In Configuration<br>Advanced Settings<br>In Inventory<br>Modify Cluster |
| Network | Assign network |
| Profile Driven Storage | (all–If you are using vSAN datastores or Virtual Volumes) |
| Resource | Assign virtual machine to resource pool |
| Storage views | Not required |
| Virtual machine | <strong>In Change Configuration:</strong>(all)<br>Acquire disk lease<br>Add existing disk<br>Add new disk<br>Add or remove device<br>Advanced configuration<br>Change CPU count<br>Change memory<br>Change resource<br>Change settings<br>Change swapfile placement<br>Configure Host USB device<br>Configure managedBy<br>Configure Raw device<br>Display connection settings<br>Extend virtual disk<br>Modify device settings<br>Query Fault Tolerance compatibility<br>Query unowned files<br>Reload from path<br>Remove disk<br>Rename<br>Reset guest information<br>Set annotation<br>Toggle disk change tracking<br>Toggle fork parent<br>Upgrade virtual machine compatibility<br><strong>In Edit Inventory:</strong><br>Create from existing<br>Create new<br>Move<br>Register<br>Remove<br>Unregister<br><strong>In Interaction:</strong><br>Connect devices<br>Perform wipe or shrink operations<br>Power off<br>Power on<br>Reset<br>Suspend<br><strong>In Provisioning:</strong><br>Allow disk access<br>Clone template<br>Clone Virtual Machine<br>Customize<br>Deploy template<br>Read customization specifications<br><strong>In Snapshot management</strong>:<br>Create snapshot<br>Remove snapshot<br>Rename snapshot<br>Revert snapshot |

---
