---
title: "Deploying Published Desktops and Applications"
date: 2022-11-29
source_url: "https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

In the last post, I configured the desktop-based pool and now I will show you how to set up a session-based pool to provide desktop sessions and deliver applications to many users. Horizon uses Microsoft Remote Desktop Services (RDS) to provide desktop and application sessions to users.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [<strong>Deploying Published Desktops and Applications</strong>](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Create RDS Farm

To deploy published applications and desktops, the following requirements are necessary:

- You need to create an optimized <strong>virtual machine</strong>, including windows, and the installation of the required VMware agents and applications. This virtual machine must also have an RDS role and the appropriate role services installed. Follow this topic [Prepare an RDS Host Golden Image Virtual Machine](https://docs.vmware.com/en/VMware-Horizon/2006/published-desktops-applications/GUID-2179AA0D-0D16-4A0C-9D4C-EB9D06471924.html#GUID-2179AA0D-0D16-4A0C-9D4C-EB9D06471924) and [Prepare Windows Server Operating Systems for Remote Desktop Services (RDS) Host Use](https://docs.vmware.com/en/VMware-Horizon/2006/published-desktops-applications/GUID-BE8D8285-9FEF-405F-84BA-6DB5EEAA71B8.html). (I will post later step by step to create such a VM)
- Create a snapshot of this VM
- [Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Instant Clone Domain Administrator](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Active Directory OU](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- VM Folder (Optional) – A specific VM folder in the vCenter Server inventory helps you locate and manage the virtual desktops. Follow[this guide to create a folder](https://docs.vmware.com/en/VMware-vSphere/6.0/com.vmware.vsphere.vcenterhost.doc/GUID-031BDB12-D3B2-4E2D-80E6-604F304B4D0C.html).

1- Log in to the Horizon console and navigate to <strong>Inventory</strong>, <strong>Farms</strong>, and click the <strong>Add</strong> button.

![图片](img_001.webp)

2- On the <strong>Type</strong>page, select <strong>Automated Farm</strong> and click <strong>Next</strong>.

> An <strong>Automated Farm</strong> uses golden virtual machines to automatically create or resize the farm.
>
> A <strong>Manual Farm</strong> uses remote desktop session host (RDSH) servers hosted on physical or virtual machines that are manually added to the farm.

![图片](img_002.webp)

3- On the <strong>vCenter Server</strong> page, select <strong>Instant Clone</strong>, and click <strong>Next</strong>.

4- On the <strong>Storage Optimization</strong> page, click <strong>Next</strong>.

5- On the <strong>Identification and Settings</strong> page, complete the necessary fields and click <strong>Next</strong>:

- <strong>ID</strong> – This is the unique name that identifies the pool. For this exercise, I use the <strong>RDSH-SRV16</strong>.
- <strong>Access Group</strong> – If you do not specify an access group, the pool is placed in the root access group. For more information about access groups, see the product documentation topic [Manage and Review Access Groups](https://docs.vmware.com/en/VMware-Horizon/2006/horizon-console-administration/GUID-BC619A6E-6990-4F6F-93D6-30E6DB5B6078.html) in the <em>Horizon Administration</em> guide.
- Leave the other settings as default.

![图片](img_003.webp)

6- On the<strong>Load Balancing and Settings</strong>page, don’t change any things and click <strong>Next</strong>.

7- On the <strong>Provisioning Settings page</strong>, complete the fields and click <strong>Next</strong>:

- <strong>Naming Pattern</strong> – For this exercise, I use <strong>“WIN16-</strong>” and it automatically generates a number in front of the name, so the naming of virtual machines would look like this
  - WIN16-1
  - WIN16-2

> - However, you can also generate a fixed-length token by using this structure in the pattern naming: WIN16-{n:2}, <strong>n</strong> is the number of digits that can be placed in front of the name, so that the naming of virtual machines would look like this
>   - WIN16-01
>   - WIN16-02

- <strong>Farm Sizing</strong> – Set the <strong>Maximum Machines</strong> to the number you require (for this exercise, I set the value to 10), and set the <strong>Minimum Number of Ready (Provisioned) Machines</strong> to <strong>1</strong>.

![图片](img_004.webp)

8- On the vCenter Settings page, complete the <strong>Default Image</strong> settings, as follows:

- For the <strong>Golden Image in vCenter</strong> setting, click <strong>Browse</strong> to select the Windows server you created for this purpose and click <strong>Submit</strong>.
- For the <strong>Snapshot</strong> setting, click <strong>Browse</strong> to select the snapshot and click <strong>Submit</strong>.
- In the <strong>VM Folder Location</strong> section, click <strong>Browse</strong> to select a VM folder.
- In the <strong>Cluster</strong>section, select the appropriate Cluster for this farm. VM will be deployed in this cluster.
- In the <strong>Resource Pool</strong> section, select the resource pool if you have created one, or use the default one.
- Due to the limitation of my lab environment, I use one data store, but it is recommended to choose two data stores, one for <strong>Instance Clone Datastores</strong> and one for <strong>Replica Disk Datastores</strong> to speed up the performance.
- For the <strong>Network</strong> setting, leave the default, which means it uses the network configurations from the golden VM image. If you want to assign a different network to the new virtual machine, click Browse to select the network port group.

![图片](img_005.webp)

9- On the <strong>Complete the Guest Customization</strong> page, verify that the correct domain and domain admin account is selected.

- This is the account I created earlier and added to the horizon in [this](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/) post.
- For the<strong>AD container</strong>, click <strong>Browse</strong> and select the OU that was created earlier in [this](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/) post.
- Leave the other settings as default, and click <strong>Next</strong>.

![图片](img_006.webp)

10- On the <strong>Ready to Complete</strong> page, click <strong>Submit</strong>.

11- To monitor farm creation process, click one the name of the farm.

![图片](img_007.webp)

Under the <strong>Summary</strong> tab, scroll down to the <strong>vCenter Server</strong> section, and note the <strong>State</strong> field and the <strong>Secondary Image</strong> field. The <strong>Secondary Image</strong> field shows the percentage of progress and <strong>State</strong> field show the current state of Farm. When the farm is successfully created, the <strong>State</strong> field will be changed from <strong>Publishing</strong> to <strong>Published</strong>.

![图片](img_008.webp)

## Deploy Published Applications

1- Published applications are application pools that run on a farm of RDS hosts. They provide seamless application access to many users by running these applications on servers rather than on their personal computers. To publish the applications, navigate to <strong>Inventory</strong>, <strong>Applications</strong>, click <strong>Add</strong> and then select <strong>Add from Installed Applications</strong>.

![图片](img_009.webp)

2- On the <strong>Select Application</strong> page, complete the following fields, and then click <strong>Next</strong>.

- <strong>Application Pool Type</strong>, leave the default, which is RDS Farm.

> The server farm created in the previous exercise should appear in the drop-down list.

- In the <strong>Select installed applications</strong> list, select the checkboxes for the desired applications. In this example, I selected <strong>Calculator</strong> and <strong>Paint,</strong> and <strong>Google Chrome</strong>.

> A separate application pool will be created for each application you select.

- Leave the other settings as default, and click <strong>Next</strong>.

![图片](img_010.webp)

3- On the <strong>Edit Applications</strong> page, add <strong>RDSH-</strong> to the beginning of the display name. This way, you can distinguish between the locally installed application and the published application and click <strong>Submit</strong>.

![图片](img_011.webp)

4- A new window will be opened and click <strong>Add</strong> to select a group that can access these applications.

![图片](img_012.webp)

5- Use the <strong>Find</strong> to search for users or groups and then select the users or groups to entitled, and click <strong>OK</strong>.

![图片](img_013.webp)

6- Now you can see the published applications in application pools.

![图片](img_014.webp)

## Deploy RDS Desktop Pool

1- Published desktops are desktop pools, which provide users with desktop sessions on RDS hosts. Multiple users can have simultaneous desktop sessions on an RDS host. To publish the desktops, navigate to <strong>Inventory</strong>, <strong><strong>Desktops</strong></strong>, and click <strong>Add</strong>.

![图片](img_015.webp)

2- Select <strong>RDS Desktop Pool</strong>, and click <strong>Next</strong>.

![图片](img_016.webp)

3- On the <strong>Desktop Pool Identification</strong> page, enter pool ID and a suitable display name and click <strong>Next</strong>.

![图片](img_017.webp)

4- On the <strong>Desktop Pool Settings</strong> page, leave the defaults and click <strong>Next</strong>.

![图片](img_018.webp)

5- On the <strong>Select RDS Farms</strong> page, I select the previously created RDS farm from the list, but there is an option to create a new RDS farm; Click <strong>Next</strong>.

![图片](img_019.webp)

5- On the <strong>Ready to Complete</strong> page, review the configurations and then click <strong>Submit</strong>.

6- When you click on the name of the desktop pool in the list, a warning is displayed that indicates there are no entitlements for this desktop pool.

![图片](img_020.webp)

7- Click the <strong>Entitlements</strong> and then <strong>Add</strong> <strong>Entitlements</strong>.

![图片](img_021.webp)

8- Click <strong>Add</strong> to select a group that can access these desktops.

![图片](img_012.webp)

5- Use the <strong>Find</strong> to search for users or groups and then select the users or groups to entitled, and click <strong>OK</strong>.

![图片](img_013.webp)

## Validating Desktops and Applications

1- On a client computer where VMware Horizon Client is already installed, launch the program and connect to Horizon Connection Server or use a browser in order to access the HTML version of Horizon Client.

> I have explained this procedure step by step in [this post](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)

2- Enter the user name and password of a user who is entitled to the desktop or published applications, and click <strong>Login</strong>.

3- You will see a list of published desktops and applications. To launch an application or desktop, double-click on it.

![图片](img_022.webp)

I hope this is informative for you. If you have any questions, please do not hesitate to contact me.
