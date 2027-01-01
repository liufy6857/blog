---
title: "Update vSAN Cluster"
date: 2024-04-22
source_url: "https://blog.yahyazahedi.com/2024/04/22/updating-the-vsan-cluster/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. You can access and explore more objectives from the VMware vSAN study guide using the following link.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

In this post, I want to update my vSAN Cluster from version 8 to version 8 Update 2. Updating vSAN is a multistage process. You must update vCenter first, then ESXi, and finally update the vSAN disk format. I will go through a complete update of the entire stack with the following sequence:

1. Update the vCenter Server
2. Update the ESXi hosts.
3. Update the vSAN disk format

> Before going through the update procedure, as with any update, you should check hardware compatibility for ESXi and vSAN, including hardware components, drivers, firmware, and so on.

### Update the vCenter Server

I considered that vCenter does not have access to the Internet or the VMware update repository, and I want to perform an offline update.

1- Download the patch ISO image from [this link](https://customerconnect.vmware.com/group/vmware/patch), you need to download the file ending in “-FP.iso.”

2- Upload ISO image to a datastore accessible by vCenter VM, and then mount the ISO in vCenter VM.

![图片](img_001.webp)

3- Log in to the vCenter Server Appliance Management (https://appliance-IP-address-or-FQDN:5480), then navigate to the left panel and click on <strong>Update</strong>, and then from the right side, click <strong>CHECK UPDATES</strong>, and select <strong>Check CD-ROM</strong>.

![图片](img_002.webp)

5- Available update will show up. Select it and Click <strong>Stage and Install</strong>.

![图片](img_003.webp)

6- Accept the End user license Agreement and click <strong>Next</strong>. A system pre-check will verify the patches.

![图片](img_004.webp)

7- Confirm that you have backed up from vCenter and then click <strong>Finish</strong>.

> If you don’t have any backup from vCenter, make sure to take one before proceeding.

![图片](img_005.webp)

8- When update is installed successfully, verify vCenter and its functionality.

![图片](img_006.webp)

9- If everything is good, now it’s time to update ESXi hosts.

### Update the ESXi Hosts

1- Before start updating ESXi-Hosts, verify the vSAN <strong>Skyline Health</strong> to ensure the cluster’s health and that everything is OK. (Warnings in my case are because of nested ESXi)

![图片](img_007.webp)

2- Download the offline bundle of desired ESXi version for <strong>[VMware Download](https://customerconnect.vmware.com/downloads/details?downloadGroup=ESXI80U2B&productId=1345&rPId=117983)</strong>.

3- Upload ISO image to a Lifecycle Manager Image Depot by navigate to the vSphere Lifecycle Manager view and then from <strong>Action</strong>tab, select <strong>Import Updates</strong>. Select offline bundle that you downloaded and click <strong>Next</strong>.

> If vCenter has Internet access, it will automatically updates catalogs from VMware Repository.

![图片](img_008.webp)

4- Navigate to the vSAN cluster and from the <strong>Updates</strong> tab, click the <strong>Edit</strong>button to select the new Image that you have already uploaded.

![图片](img_009.webp)

5- Select the ESXI version and customize <strong>Firmware</strong>and <strong>Vendor Addon</strong> if you want and then click <strong>Save</strong>.

![图片](img_010.webp)

6- If the image is valid, it will be saved and then vCenter runs a compliance check against the new image. Click the <strong>Stage All</strong> to start staging hosts.

> You should see no warnings, and as I mentioned before, I’ve got this warnings since I set up my home lab nested.

![图片](img_011.webp)

Staging is the process of downloading depot components from the vSphere Lifecycle Manager to the ESXi hosts without applying them.

![图片](img_012.webp)

7- After staging is completed, click the <strong>Remediate All</strong> to initiate update.

![图片](img_013.webp)

8- The <strong>Review Remediation Impact</strong> box will appear, review the information and then accept EULA and click the <strong>Start remediation</strong>.

![图片](img_014.webp)

9- Updates will place ESXi hosts into maintenance mode, perform the upgrade, verify its completion, exit maintenance mode, and proceed with the the next host.

![图片](img_015.webp)

You can monitor the state of update in the <strong>Image Compliance</strong>.

![图片](img_016.webp)

When update is completed, you will see that all hosts in the cluster are compliant with the new image.

![图片](img_017.webp)

10- I finished updating vSAN hosts, so now I can perform disk format upgrade. Click <strong>Pre-check Upgrade</strong>, it will analyse the cluster to check any issues that might prevent a successful upgrade.

![图片](img_018.webp)

11- If you receive <strong>Ready to Upgrade</strong>, click <strong>Upgrade</strong> to initiate upgrade to new the version of vSAN disk format.

![图片](img_019.webp)

As you can see, all my 6 disks successfully upgrades the new version.

![图片](img_020.webp)

12- If you check Skyline health, you will see the new version of this feature. You can monitor the status of cluster components, diagnose issues, and troubleshoot problems. I really like the new design because it makes troubleshooting and health checks much easier.

![图片](img_021.webp)

You successfully update your vSAN cluster to the new version!
