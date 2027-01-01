---
title: "Deploy an Instant-Clone Desktop Pool"
date: 2022-11-20
source_url: "https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

In the last post, I configured the Horizon Connection Server and it is ready to publish and deploy new desktops. In this post, I’ll walk through deploying a windows 11 desktop pool.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- <strong>[Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)</strong>
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

When we talk about a virtual desktop infrastructure, there are usually two ways to provide a desktop to a user: either you provide a single virtual machine to a user so that each user can connect to their own virtual desktop, or you provide only one session to a user instead of an entire virtual machine, which allows multiple users to access the same resources (servers) simultaneously.

In this post, I’ll show you how to configure the desktop-based pool, and in a later post I’ll set up a session-based pool. Dekstop pools are also divided into automated and manual pools. <strong>Automated pools</strong> automatically create copies of a special VM which is called master or golden VM image with a unique identity using instance cloning technology (vmFork). Instant clones require less storage and management overhead because the desktop is rebuilt from the golden VM image after the user logs off. <strong>Manual pools</strong> create a desktop pool based on existing machines, which can be virtual or non-virtual:

- Existing virtual machine
- Physical computer

## Create Automated Desktop Pool

To create an automated desktop pool, you need the following prerequisites:

- A Golden Image: It is a VM with an operating system with the required agents and applications. For now, I’ll skip the steps to create a golden image, follow [these instructions](https://techzone.vmware.com/creating-optimized-windows-image-vmware-horizon-virtual-desktop) to create a golden VM. In a nutshell, this process involves the following steps.
  - Create a new virtual machine
  - Install an operating system
  - Optimize the operating system
  - Install required applications
  - Install necessary VMware agents
  - Power off the virtual machine
  - Create a snapshot
- [Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Instant Clone Domain Administrator](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Active Directory OU](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- VM Folder – A specific VM folder in the vCenter Server inventory helps you locate and manage the virtual desktops. Follow[this guide to create a folder](https://docs.vmware.com/en/VMware-vSphere/6.0/com.vmware.vsphere.vcenterhost.doc/GUID-031BDB12-D3B2-4E2D-80E6-604F304B4D0C.html).

1- Log in to the Horizon console and navigate to <strong>Inventory</strong>, <strong>Desktops</strong>, and click the <strong>Add</strong> button.

![图片](img_001.webp)

2- Select <strong>Automated Desktop Pool</strong>, and click <strong>Next</strong>.

![图片](img_002.webp)

3- On the <strong>vCenter Server</strong> page, select <strong>Instant Clone</strong>, and click <strong>Next</strong>.

![图片](img_003.webp)

4- On the <strong>User Assignment</strong> page, select <strong>Dedicated</strong>, and click Next.

![图片](img_004.webp)

> What is the difference between a <strong>dedicated</strong>and a <strong>floating</strong>assignment?
> In the dedicated assignment, each desktop is assigned to a specific user and they use the same virtual desktop for subsequent logins, and that desktop is not available to any other user.
>
> In contrast, with floating assignments, users get a random desktop every time they log in, so users do not use the same virtual desktop for subsequent logins.
>
> For example, floating assignments work well for shift work. Instead of provisioning a virtual desktop for each user, you can provision desktops only for the employees on the shift. And after a shift ends (when users log off), the desktop is recreated for the next shift and they are provided with a clean desktop.
> Fewer virtual machines, fewer resources, less management overhead.

5- On the <strong>Storage Optimization</strong> page, select <strong>Use separate datastores for replica and OS disks</strong>, and click <strong>Next</strong>.

> In this way you place replicas and clones on separate datastores with different performance characteristics to speed up disk-intensive operations.

![图片](img_005.webp)

6- On the <strong>Desktop Pool Identification</strong> page, enter pool ID and a suitable display name and click <strong>Next</strong>:

![图片](img_006.webp)

7- On the <strong>Provisioning Settings</strong> page, complete the settings, as follows, before clicking <strong>Next</strong>:

- In <strong>Virtual Machine Naming</strong>, you can name machines by manually specifying a list of machine names or by creating a naming pattern. I prefer to use a naming pattern, so I just write my pattern and it automatically generates a number in front of the name, so the naming of virtual machines would look like this
  - WIN11-IC1
  - WIN11-IC2

> - However, you can also generate a fixed-length token by using this structure in the pattern naming: WIN11-IC-{n:2}, <strong>n</strong> is the number of digits that can be placed in front of the name, so that the naming of virtual machines would look like this
>   - WIN11-IC-01
>   - WIN11-IC-02

- In <strong>Provision Machines</strong>, specify whether to deploy all desktops (virtual machines) when the pool is created or to deploy desktops on demand.
  - <strong>Machines on demand</strong>: provision the number of VMs you specify on the value for <strong>Min Number of Machines</strong> or the value for <strong>Spare (Powered On) Machines</strong>, whichever is higher.
  - <strong>All machines up front</strong>: provisions the number of VMs you specify in <strong>Max number of machines</strong>now.

![图片](img_007.webp)

8- On the <strong>vCenter Settings page</strong>, complete the following settings and then click <strong>Next</strong>:

- For the <strong>Golden Image M in vCenter</strong> setting, click <strong>Browse</strong> to select the golden windows 11 VM you created according to the instructions in [Creating an Optimized Windows Image for a VMware Horizon Virtual Desktop](https://techzone.vmware.com/creating-optimized-windows-image-vmware-horizon-virtual-desktop) and click <strong>Submit</strong>.
- For the <strong>Snapshot</strong> setting, click <strong>Browse</strong> to select the snapshot you created from the golden image as part of the prerequisites for this exercise, and click <strong>Submit</strong>.
- In the <strong>VM Folder Location</strong> section, click <strong>Browse</strong> to select a VM folder if you created one as described in the prerequisites for this exercise.
- In the <strong>Resource Settings</strong> section, click <strong>Browse</strong> to select the appropriate vCenter resource for each setting.
- Due to the limitation of my lab environment, I use one data store, but it is recommended to choose two data stores, one for <strong>Instance Clone Datastores</strong> and one for <strong>Replica Disk Datastores</strong> to speed up the performance.
- For the <strong>Network</strong> setting, leave the default, which means it uses the network configurations from the golden VM image.

![图片](img_008.webp)

9- On the <strong>Desktop Pool Settings</strong> page, leave the defaults and click <strong>Next</strong>.

10- On the <strong>Remote Display Settings</strong> page, leave the defaults and click <strong>Next</strong>.

11- On the <strong>Guest Customization</strong> page, adjust the settings to your environment:

1. Verify that the correct domain and domain admin account is selected.
2. For the<strong>AD container</strong>, click <strong>Browse</strong> and select the OU that you created in the last post.
  - https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/

![图片](img_009.webp)

12 – On the <strong>Ready to Complete</strong> page, review the configuration and then click <strong>Submit</strong>. In order to monitor pool creation, click the name of the desktop pool in the list.

![图片](img_010.webp)

On the <strong>Summary</strong> tab page, scroll down to the <strong>vCenter Server</strong> section, and notice the <strong>State</strong> field. When the creation of the pool is complete, the <strong>State</strong> field will display “<strong>Published</strong>“.

![图片](img_011.webp)

> You can access to more detials by clicking the <strong>Machines</strong> under Inventory.

![图片](img_012.webp)

As you can see, these virtual machines are automatically created in Center.

![图片](img_013.webp)

13 – Now It is time to configure entitlements to control which users can access these desktops. Select the desktop and click the <strong>Entitlements</strong> button and select <strong>Add Entitlements</strong>.

![图片](img_014.webp)

14 – In the Add Entitlements dialog box, click <strong>Add</strong>. Use the <strong>Find</strong> to search for users or groups and then select the users or groups to entitle, and click <strong>OK</strong>.

![图片](img_015.webp)

15 – In the Add Entitlements dialog box, verify that the desired users or groups now appear in the list, and click <strong>OK</strong>. To verify that the entitlements have been added, click the name of the desktop or application pool in the list of pools, and select the <strong>Entitlements</strong> tab.

![图片](img_016.webp)

## Setup Horizon Client

Now I’ve completed virtual desktop provisioning and user entitlement, it’s time to explore end-user connection options. End users can connect to desktops and applications through a variety of Horizon clients, including desktop and mobile clients. VMware offers native Horizon clients for a variety of operating systems, including iOS, Android, Chrome, macOS, Windows, and Linux. Alternatively, from a supported browser on a client device, end users can connect to remote desktops and applications without needing to install any applications.

1- Enter the URL of your<strong>Connection Server</strong> in a browser:

`Https://<FQDN or IP address of Horizon connection>`

![图片](img_017.webp)

2- On this page, you can either download the <strong>VMware Horizon Client</strong> or access to HTML version of the Horizon client. Click install <strong>VMware Horizon Client</strong> to go to the [Download VMware Horizon Clients](http://vmware.com/go/viewclients)page, and download and install the free Horizon Client software.

3- Open VMware Horizon Client and click the <strong>Add Server</strong> button.

![图片](img_018.webp)

4- When prompted, enter the FQDN of the Connection Server (in my case hc01.vmware.local ), and click <strong>Connect</strong>.

![图片](img_019.webp)

> If you receive a security warning, click <strong>Continue</strong> to bypass the certiﬁcate warning. If you have a valid certificate for horizon connection, this warning does not appear.

5- In the Login dialog box, enter the user name and password of a user who is entitled to the desktop or published applications, and click <strong>Login</strong>.

![图片](img_020.webp)

6- To launch the desktop, double-click on <strong>Windows 11 Desktops</strong> icon to log into windows.

![图片](img_021.webp)

7- As you can see, I have successfully logged into Windows.

![图片](img_022.webp)

I hope this is informative for you. If you have any questions, please do not hesitate to contact me.
