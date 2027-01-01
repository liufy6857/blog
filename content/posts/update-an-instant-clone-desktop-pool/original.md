---
title: "Update an Instant-Clone Desktop Pool"
date: 2022-11-30
source_url: "https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

To manage OS patches and software updates with instant clones, you can use the push-image operation for the patching process with zero downtime. You start by preparing a new virtual machine and snapshot and then scheduling a push-image. Horizon deletes old desktops that are unused and quickly create new desktops, for other desktops, it waits until the user logs off and then recreates those desktops. This approach eliminates boot storms, reduces storage IOPS, and creates less of a load on the vCenter Server.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- <strong>[Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)</strong>
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

As I mentioned, to perform this exercise, you must have a new golden image and snapshot or a new snapshot from the current golden image. One option is to power on the current golden virtual machine and install the operating system and software updates and then power it off and create a new snapshot for this virtual machine. Another option is to clone the current golden virtual machine, make changes to the cloned virtual machine and then create a snapshot of it.

## Scenario

I currently have a desktop pool “WIN11-Instance” that includes Windows 11 desktops with the following configurations:

- <strong>2 CPU</strong> cores
- <strong>4 GB</strong> of memory

I plann to <strong>update the operating system</strong>, install the <strong>latest patches</strong> for the softwares and increase the memory for the desktops to <strong>8 GB</strong> and the CPU to <strong>4 cores</strong>. So I power on the golden VM and install the latest updates and patches on it, then shut it down and create a new <strong>snapshot</strong>.

## Push a new image to a desktop pool

1- In the Horizon console, navigate to <strong>Inventory</strong>, <strong>Desktops</strong> and click on the name of the desktop pool.

![图片](img_001.webp)

2- On the <strong>Summary</strong> tab, click the <strong>Maintain</strong> button, and select <strong>Schedule</strong> from the drop-down list.

![图片](img_002.webp)

3- On the <strong>Image</strong>page, select the new snapshot. It is also possible to select a different golden image, but for now I made the changes in the current golden virtual machine, so I choose only the new <strong>snapshot</strong>.

![图片](img_003.webp)

3- On the same page, scroll down and in the <strong>VM Compute Profile Settings</strong> section, change the CPU to <strong>4</strong> and RAM to <strong>8</strong>. If you look at the hardware configuration of the golden virtual machine, you will notice that the virtual machine has 2 CPU cores and 4 GB RAM. You have the option to change these settings in the golden image or here. I prefer to change these settings here.

![图片](img_004.webp)

4- On the <strong>Schedule</strong>page, leave the defaults, and click <strong>Next</strong>. The default behavior is set to<strong>Wait for users to log oﬀ</strong> (recommended), but you can <strong>Force users to log oﬀ</strong>, maybe the changes that you made are critical and you can’t wait for the user to log off.

![图片](img_005.webp)

5- On the <strong>Ready to Complete</strong> page, review the settings and click <strong>Finish</strong>.

![图片](img_006.webp)

6- You can monitor the progress of a push image operation on the <strong>Summary</strong>tab, which displays the current image and pending image information, including any error messages. In the <strong>vCenter Server</strong> section, under <strong>Secondary Image,</strong> the progress bar shows the percentage of completion and the <strong>State</strong> shows current status and changes from <strong>Publishing</strong> to <strong>Published</strong> after the successful completion of the operation.

![图片](img_007.webp)

7- If you set <strong>Force users to log oﬀ</strong> in the scheduling section, users who are currently using desktops will be confronted with the following warning, which indicates that they have only 5 minutes to save their unsaved work, and then the operating system will shut down automatically.

![图片](img_008.webp)

8- To edit this message, navigate to <strong>Settings</strong>, <strong>Global Settings</strong>, and click <strong>Edit</strong>.

![图片](img_009.webp)

9- Scroll down and change the message according to your needs.

![图片](img_010.webp)

I hope this is informative for you. If you have any questions, please do not hesitate to contact me.
