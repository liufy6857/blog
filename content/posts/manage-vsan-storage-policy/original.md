---
title: "Manage vSAN storage policy"
date: 2023-08-23
source_url: "https://blog.yahyazahedi.com/2023/08/23/manage-vsan-storage-policy/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. By using the following link, you can access and explore more objectives from the VMware vSAN study guide.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

In my previous two posts, I discussed vSAN policies and the various customization options offered by vSAN for configuring policies for your virtual machine objects. In this blog post, I will begin by guiding you through the process of creating a new vSAN policy with specific requirements. Following that, I’ll show you how to update that policy by adding new options, allowing you to observe its behavior and functionality in action.

### Create and Assign a new vSAN policy

I want to create a new vSAN policy with the following requirements:

- <strong>Site disaster tolerance:</strong> None (standard cluster)
- <strong>Failures to tolerate:</strong> 1 failure – RAID-1 (Mirroring)
- <strong>Encryption Services:</strong>Data-At-Rest encryption
- <strong>Space Efficiency:</strong>Compression only
- <strong>Storage Tier:</strong>All Flash
- <strong>Number of disk stripes per object:</strong> 2
- <strong>Object space reservation:</strong>Thin provisioning

1- Navigate to the <strong>Policies and Profiles</strong> section, and select <strong>VM Storage Policies</strong>. Here, you can create and manage your vSAN storage policies. Click the <strong>Create a new VM storage policy</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="574" role="img" aria-label="图片"><source src="img_001.mp4" type="video/mp4"></video>

2- Enter a name and a description for this storage policy and click <strong>Next</strong>.

![图片](img_002.webp)

3- Select <strong>Enable rules for “vSAN” storage</strong>, and click <strong>Next</strong>.

![图片](img_003.webp)

4- In my previous posts, I have explained all of these options. Now, in accordance with the specified vSAN policy requirements, I will proceed to select them as demonstrated in the GIF, and then click Next.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="614" role="img" aria-label="图片"><source src="img_004.mp4" type="video/mp4"></video>

5- You see the list of datastores that match this policy and click <strong>Next</strong>.

![图片](img_005.webp)

6- Review the policy settings, and click <strong>Finish</strong>.

![图片](img_006.webp)

7- Now that you’ve successfully created your custom policy, it’s time to assign it to the virtual machines that need to use it. Select the virtual machine you want to apply the policy to and from the <strong>Configure</strong>tab, under the <strong>VM Storage Policies</strong> section, click on <strong>Edit VM Storage Policies</strong>.

8- From the list of available policies, select the custom policy you’ve just created, and click <strong>OK</strong>. You will notice that the VM Storage policy will be changed to the new one after a few seconds.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="466" role="img" aria-label="图片"><source src="img_007.mp4" type="video/mp4"></video>

9- After that, If you examine the virtual object placements in the<strong>vSAN monitor</strong> tab, you will notice that the performance leg employs RAID 1, and the capacity leg also uses RAID 1. As mentioned in the earlier posts, the Performance leg always uses RAID 1, while the capacity leg depends on the vSAN policy in use.

![图片](img_008.webp)

### Modify and Reapply the vSAN policy

1- Let’s now make some configuration changes to this policy and apply it once more to the virtual machine. Navigate back to the <strong>Policies and Profiles</strong> section, and select <strong>VM Storage Policies</strong>. I select the vSAN policy I created previously and click <strong>Edit</strong> to modify the settings based on new requirements.

![图片](img_009.webp)

New requirements:

- <strong>Name:</strong>vSAN ESA- RAID5
- <strong>Description:</strong>vSAN ESA Policy – RAID 5 – No Compression
- <strong>Failures to tolerate:</strong>1 failure – RAID-5 (Erasure Coding)
- <strong>Space Efficiency:</strong>Compression disabled.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="610" role="img" aria-label="图片"><source src="img_010.mp4" type="video/mp4"></video>

2- You can either apply the new vSAN policy settings immediately after editing or choose to do so at a later time. In this scenario, I reapplied it to the VMs (which, in this case, refers to a single virtual machine) immediately. Once you’ve done that, you’ll be able to see the new vSAN policy under the Storage Policies card.

![图片](img_011.webp)

3- Now, when examining the placement of virtual objects, you will observe that the Performance leg still employs RAID 1 as before, while the capacity leg utilizes RAID 5 (the new RAID 5 settings).

![图片](img_012.webp)

I have attempted to cover various aspects of vSAN policies to provide you with a comprehensive understanding of this topic. I hope you find this information informative.
