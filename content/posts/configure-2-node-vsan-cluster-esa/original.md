---
title: "Configure 2-node vSAN Cluster (ESA)"
date: 2023-07-21
source_url: "https://blog.yahyazahedi.com/2023/07/21/configure-2-node-vsan-cluster-esa/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. By using the following link, you can access and explore more objectives from the VMware vSAN study guide.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

A 2-node vSAN cluster is a configuration where you can create a highly available and fault-tolerant storage infrastructure using just two physical hosts. This setup is ideal for small to medium-sized businesses or remote office/branch office (ROBO) environments that may have limited resources but still require the benefits of vSAN.

![图片](img_001.webp)

As I mentioned in [this post](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/), the 2-node vSAN cluster requires <strong>two ESXi</strong> hosts in the cluster and a<strong>vSAN Witness</strong> which can be deployed as a virtual machine or on a hardware appliance. I will utilize the virtual appliance to achieve this goal because the <strong>vSAN Witness Appliance</strong> offers easy maintenance and patching capabilities through <strong>vSphere Lifecycle Manager</strong>, similar to ESXi hosts. It’s crucial to ensure that the environment fulfills all the necessary requirements for this type of vSAN deployment.

> [vSAN 8: Requirements and considerations](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)

For the purpose of this demo, I am utilizing the following configuration to establish a small environment. This setup will allow me to demonstrate the steps involved in setting up and configuring a 2-node vSAN cluster, as depicted in the following diagram.

> This is not officially supported by VMware, as <strong>vSAN ESA</strong> is only officially supported when using<strong>vSAN Ready Nodes</strong>.

1. 2 nested ESXi hosts (VMware ESXi, 8.0.0, 21203435)
  - Each host has a total of 8 network adapters
    - 2 network adapters for the management network
    - 2 network adapters for the production network
    - 2 network adapters for the vMotion network
    - 2 network adapters for the vSAN network
  - Each host has 1 NVMe hard disk with a capacity of 100 GB for the ESXi itself
  - Each host has 1 NVMe hard disk with a capacity of 300 GB for the vSAN datastore
  - Each host is powered by an 8-core CPU
  - Each host has a total of 24 GB of memory
2. A vSAN Witness appliance
  - 1 network adapter for the management network
  - 1 network adapter for the vSAN network

![图片](img_002.webp)

I will begin by deploying the vSAN Witness Appliance, followed by configuring a 2-node vSAN cluster, After that, will simulate host and witness failures to test the resiliency of this configuration.

### Deploying a vSAN Witness Appliance

1- Download the appliance from the VMware website(I want to deploy vSAN ESA, so I select ESA version).

https://customerconnect.vmware.com/de/downloads/info/slug/datacenter_cloud_infrastructure/vmware_vsan/8_0#drivers_tools

![图片](img_003.webp)

2- Right-click on a data center, cluster, or host, and select <strong>Deploy OVF Template</strong>.

3- Specify the <strong>location</strong>of the vSAN Witness Appliance and click <strong>Next</strong>.

4- Enter a <strong>unique name</strong> for the virtual machine, select a deployment location, and click <strong>Next</strong>.

5- Select a <strong>cluster or host</strong> to run the vSAN Witness Appliance and click <strong>Next</strong>.

6- Verify the vSAN Witness Appliance details and click <strong>Next</strong>.

7- Select a <strong>deployment configuration</strong> and click <strong>Next</strong>.

8- Select the <strong>disk format</strong> for the vSAN Witness Appliance and then select a <strong>datastore</strong> and click <strong>Next</strong>.

The following GIF demonstrates all of these steps.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_004.mp4" type="video/mp4"></video>

9- Select destination networks for the <strong>management network</strong> and <strong>Secondary Network</strong> and Click <strong>Next</strong>.

10- Set a <strong>root</strong>password and network properties including vSAN network and management network configuration such as IP address, Gateway, and DNS. and click <strong>Next</strong>.

> By default, the <strong>secondary network</strong>is chosen for <strong>vSAN traffic</strong>, but you have the option to change it.

11- Review the page and click <strong>Finish</strong>. It may take some time for the virtual machine to be deployed.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

12- After the deployment is finished, power on the virtual appliance to initiate the initialization process, which may take a few minutes to complete. As you can see, there are two IPv4 addresses: one for <strong>management</strong>and the other for <strong>vSAN traffic</strong>.

![图片](img_006.webp)

13- Add the appliance to vCenter Server as a witness ESXi host, please use the management address.

![图片](img_007.webp)

Make sure the vSAN Witness appliance has two VMkernel interfaces (<strong>Management</strong>and <strong>vSAN</strong>).

![图片](img_008.webp)

Now vSAN Wintess appliance is ready! let’s configure cluster.

> One vSAN Wintess appliance can be shared across a maximum of 64 2-node clusters, supporting up to 64, 000 components, and requires at least 6 CPUs, and 32GB memory allocation for the Witness.

### Configure a Two-Node Cluster

1- In the vSphere Client home page, right-click the data center and select <strong>New Cluster</strong>.

2- Enter a name for the cluster and enable DRS, vSphere HA, and vSAN cluster features.

3- Select the <strong>Manage all hosts in the cluster with a single image</strong> check box to create a cluster that manages with a single image and Click <strong>Next</strong>.

4- Set up the desired image and click <strong>Next</strong>.

5- Review the cluster details and click <strong>Finish</strong>.

The following GIF demonstrates all of these steps.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_009.mp4" type="video/mp4"></video>

6- The cluster will appear in the vCenter Server inventory and show the <strong>Quickstart</strong> workflow. You can use the <strong>Quickstart</strong>workflow to quickly configure a cluster. Under <strong>Add hosts card</strong> click on <strong>ADD</strong> to open Add hosts wizard.

![图片](img_010.webp)

8- You have two options: <strong>entering information</strong> for new hosts or selecting from the <strong>existing hosts</strong>listed in the inventory. Since I have already added hosts to vCenter, I select the <strong>Existing hosts</strong> option and click <strong>Next</strong>.

9- Verify the host settings and click <strong>Next</strong>and then click <strong>Finish</strong> on the next page.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="518" role="img" aria-label="图片"><source src="img_011.mp4" type="video/mp4"></video>

11- A quick and comprehensive test will be conducted, and if any issues are found, they will be displayed here. I have received some warnings, however, since this is a nested lab environment, these warnings are not a significant concern as they are no errors. On the <strong>Configure cluster</strong>card, click <strong>Configure</strong> to open the cluster configuration wizard.

![图片](img_012.webp)

In the first step, you are required to configure the network settings, which involve setting up distributed switches, port groups, and physical adapters. You have two options: either create new distributed switches or utilize existing ones.

Referring to the diagram I shared previously, I have already created a distributed switch specifically for this purpose, following the provided topology. I didn’t use VLANs in this setup, instead, I have physically separated each port group and uplink to ensure isolation and maintain distinct network segments.

![图片](img_013.webp)

12- I click <strong>Use Existing</strong> to select the existing distributed switch and then select the corresponding distributed port groups for the <strong>vMotion network</strong> and <strong>vSAN network</strong>. It’s important to remember that the quick configuration only allows the configuration of vMotion and vSAN traffic. In order to allocate the network adapters correctly, I decided to leave the first four network adapters untouched and assigned the remaining four network adapters to the distributed switch, as shown in the GIF, and click <strong>Next</strong>.

This mapping to the distributed switches is applied to all hosts in the cluster.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_014.mp4" type="video/mp4"></video>

13- On this page, you configure IP address information for <strong>vMotion traffic</strong>, you can enter the IP address manually for the first host, and then utilize the <strong>AutoFill</strong> feature to automatically populate the information for the second host or type it manually and click <strong>Next</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_015.mp4" type="video/mp4"></video>

14 – On the Storage traffic page, configure IP address information for <strong>Storage traffic</strong>, you can enter the IP address manually for the first host, and then utilize the <strong>AutoFill</strong> feature to automatically populate the information for the second host or type it manually and click <strong>Next</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_016.mp4" type="video/mp4"></video>

15- On the <strong>Advanced Options</strong> page, enter information for cluster settings, including DRS, HA, vSAN, host options, and EVC. I accept the default configuration, except in the <strong>vSAN options</strong> section, where I select <strong>Two node vSAN cluster</strong> as the deployment type and click <strong>Next</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_017.mp4" type="video/mp4"></video>

16- On the Claim disks page, select storage devices to create the vSAN datastore. If you are using verified and compatible disks, you can enable<strong>I want vSAN to manage the disks</strong>. Otherwise, you should select manually. I mentioned in the previous post, that you need at least 4 NVMe disks, but in my lab, I only use one. Although a warning is displayed, I ignore it and select the first NVMe 300 GB disk anc click <strong>Next</strong>. As you can see, the total claimed space is 600 GB.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_018.mp4" type="video/mp4"></video>

17- Choose the host that you have added to the vCenter inventory to act as a<strong>witness host</strong>, and then click <strong>Next</strong>. On the Review page, review the cluster settings, and once you’re satisfied, click <strong>Finish</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="484" role="img" aria-label="图片"><source src="img_019.mp4" type="video/mp4"></video>

<strong>vSAN</strong>has been completely configured, is now <strong>up</strong> and <strong>running</strong>, and is ready to host virtual machines. Consequently, we can proceed to create a new virtual machine and select the <strong>vSAN datastore</strong> as the storage solution. This will allow us to explore the object layout on vSAN for further examination.

After creating a Linux virtual machine with a single hard disk, I navigated to the vSAN cluster and clicked on the <strong>Monitor</strong> tab. Within the vSAN section, I selected <strong>Virtual Objects</strong> to access the corresponding virtual objects within the vSAN cluster. It is important to note that there are a total of three objects associated with this particular virtual machine as shown in the following GIF.

- Hard Disk 1: This virtual machine disk stores the contents of the virtual machine’s hard disk drives.
- Virtual Machine Swap Object 1: This object is created beacuse the virtual machine is powered on and its memory is not reserved.
- VM Home: This object is a directory where all VM small files are stored including .nvram, .vmsd, .vmx, .vmx-*, .vswp, .log, and .hlog files.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_020.mp4" type="video/mp4"></video>

As you can observe in the GIF above, when I click on <strong>View Placement Details</strong> for Hard Disk 1, it displays <strong>RAID 1</strong> in front of Hard Disk 1. This indicates that the hard disk is protected using RAID 1, which means that there are<strong>two data components</strong> associated with this hard disk and <strong>one witness</strong>. One of these components acts as a replica and is hosted on a second host, ensuring tolerance to a single failure. The witness does<strong>not store any data</strong>; it only contains metadata necessary for achieving quorum.

Why is RAID 1 used to achieve this? Beacuse the default vSAN policy is applied, which includes the following settings: <strong>NumberOfFailuresToTolerate=1</strong>, utilizing <strong>RAID 1</strong> technology.

![图片](img_021.webp)

Our 2-node vSAN cluster is working fine! Let me intentionally create some failures to examine the system’s behavior.

### The witness host is not available!!

In the event that the vSAN Witness becomes unavailable or gets partitioned from the cluster, virtual machines will continue to run at both locations. However, since the 2-Node vSAN Cluster has experienced a single site failure, it is crucial to either bring the vSAN Witness Host back online or deploy a new one for the cluster.

As an experiment, I powered down the vSAN appliance to observe the behavior of virtual machines in the cluster. Consequently, the witness status changed to <strong>absent</strong>, but the virtual machines continued to function properly and both data components are healthy.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_022.mp4" type="video/mp4"></video>

### The ESXi host is not available!!

In the event that one host fails or is partitioned, vSAN powers off the virtual machines running on that host. This occurs because the virtual machine’s components become inaccessible due to the loss of quorum. However, the other host will power on the virtual machine, and the virtual machines on this host will regain access to their data and can be powered on.

Now, I will turn off the ESXi host on which the CentOS virtual machine is hosted, and let’s see what happens. As you can see, initially, ESXi01 became <strong>unresponsive</strong>, which resulted in the virtual machine becoming <strong>inaccessible</strong>. However, after a few seconds, the virtual machine powered on successfully on <strong>another host</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="480" role="img" aria-label="图片"><source src="img_023.mp4" type="video/mp4"></video>

In this post, I have made an effort to present a comprehensive, step-by-step guide on how to configure a two-node vSAN cluster and demonstrate its behavior during failures. In the upcoming post, I will walk you through the process of setting up a standard vSAN cluster, which will act as the basis for the subsequent posts in this series.

Hope this is informative for you!
