---
title: "Configure a Standard vSAN Cluster (ESA)"
date: 2023-07-28
source_url: "https://blog.yahyazahedi.com/2023/07/28/configure-a-standard-vsan-cluster-esa/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. By using the following link, you can access and explore more objectives from the VMware vSAN study guide.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

The standard vSAN cluster, also known as a single-site cluster, serves as the primary deployment type for most organizations. It comprises a minimum of <strong>three hosts</strong> situated at the same site. This deployment is ideal for general-purpose workloads due to its scalability, high performance, and fault tolerance within a <strong>single site</strong>. However, it is crucial to consider that since all hosts are located in the same geographical location, the standard vSAN cluster<strong>lacks geographical redundancy</strong>, leaving it susceptible to<strong>potential failures at the site level</strong>.

![图片](img_001.webp)

In this post, I will guide you through the process of setting up and configuring a vSAN Standard cluster. For the purpose of this demonstration, I will utilize the following configuration to establish a small environment. This setup will enable me to illustrate the step-by-step procedures involved in creating and configuring a standard vSAN cluster. Additionally, this configuration will serve as a solid foundation for conducting further tests throughout the rest of the post-series.

> This is not officially supported by VMware, as <strong>vSAN ESA</strong> is only officially supported when using<strong>vSAN Ready Nodes</strong>.

1. 4 nested ESXi hosts (VMware ESXi, 8.0.0, 21203435)
  - Each host has a total of 8 network adapters
    - 2 network adapters for the management network
    - 2 network adapters for the production network
    - 2 network adapters for the vMotion network
    - 2 network adapters for the vSAN network
  - Each host has one NVMe hard disk with a capacity of 100 GB for the ESXi itself
  - Each host has four NVMe hard disks with a capacity of 300 GB for the vSAN datastore
  - Each host is powered by an 8-core CPU
  - Each host has a total of 24 GB of memory

I will utilize three of these ESXi hosts initially to establish a new vSAN cluster, with the fourth host intended for subsequent integration to showcase the cluster’s scalability. This approach will provide a practical demonstration of how the vSAN cluster expands over time, demonstrating its dynamic capabilities in accommodating additional hosts as needed.

![图片](img_002.webp)

In order to configure vSAN standard cluster, your environment must meet all requirements. See the following link for more information.

> [vSAN 8: Requirements and considerations](https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/)

### Configure Standard vSAN Cluster

The procedure closely follows our previous approach for the two-node vSAN cluster, with a few modifications in the network configurations. These changes were implemented to explore alternative methods of setting up a more efficient and robust vSAN cluster network.

> [Configure 2-node vSAN Cluster (ESA)](https://blog.yahyazahedi.com/2023/07/21/configure-2-node-vsan-cluster-esa/)

1- In the vSphere Client home page, right-click the data center and select <strong>New Cluster</strong>.

2- Enter a name for the cluster and enable <strong>DRS</strong>, <strong>vSphere HA</strong>, and <strong>vSAN</strong> cluster features.

3- Select the <strong>Manage all hosts in the cluster with a single image</strong> check box to create a cluster that is managed with a single image and Click <strong>Next</strong>.

4- Select the desired image and click <strong>Next</strong>.

5- Review the cluster details and click <strong>Finish</strong>.

The following GIF demonstrates all of these steps.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="424" role="img" aria-label="图片"><source src="img_003.mp4" type="video/mp4"></video>

6- After creating the cluster, the <strong>Quickstart</strong>workflow will be displayed, allowing you to quickly configure a cluster. Simply click on <strong>ADD</strong> in the <strong>Add hosts card</strong> to open the Add Hosts wizard.

![图片](img_004.webp)

7- You have two options: either <strong>entering information</strong> for new hosts or selecting from the <strong>existing hosts</strong>listed in the inventory. As I did not join them to the vCenter, I enter the names and credentials of the hosts manually. Since all hosts share the same root credentials, I choose to <strong>Use the same credentials for all of hosts</strong>. Verify the host information and click <strong>Next</strong>.

8- There is no need to select or import images as this step was completed during the cluster creation process and click <strong>Next</strong>. Verify the host settings and then click <strong>Finish</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="424" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

9- Now that we have successfully added hosts to the cluster, it is time to configure them. Click on <strong>Configure</strong> to initiate the configuration wizard, which will guide you through the necessary setup steps.

![图片](img_006.webp)

10- In the first step, you will be tasked with configuring the network settings, which includes setting up distributed switches, port groups, and physical adapters. You have two options: you can either<strong>establish new distributed switches</strong> or <strong>utilize existing ones</strong>. I decided to create <strong>two distributed switches</strong>, one for the <strong>vMotion Network</strong> and the other for <strong>the vSAN Network</strong>. Within each of these distributed switches, I created one port group.

For the physical adapter, I assigned vmnic 4 and 5 to the <strong>vMotion Distributed Switch</strong>, and vmnic 6 and 7 to the <strong>vSAN Distributed Switch</strong>, as clearly demonstrated in the GIF. Once the configurations are in place, click <strong>Next</strong>. This mapping to the distributed switches is applied to all hosts in the cluster.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="450" role="img" aria-label="图片"><source src="img_007.mp4" type="video/mp4"></video>

11- Configure IP address information for <strong>vMotion traffic</strong>, you can enter the IP address manually for the first host, and then utilize the <strong>AutoFill</strong> feature to automatically populate the information for the second host or type it manually and click <strong>Next</strong>.

12 – Configure IP address information for <strong>Storage traffic</strong>, you can enter the IP address manually for the first host, and then utilize the <strong>AutoFill</strong> feature to automatically populate the information for the second host or type it manually and click <strong>Next</strong>.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="498" role="img" aria-label="图片"><source src="img_008.mp4" type="video/mp4"></video>

13- On the <strong>Advanced Options</strong> page, you can enter information for cluster settings, including DRS, HA, vSAN, host options, and EVC. Some of these features are active because you enabled them when creating the vSAN cluster. I maintained the default settings, except in the vSAN options section, where I selected <strong>Single Site Cluster</strong> as the deployment type and enabled <strong>Data-at-Rest encryption</strong> before proceeding to the next step.

> Data-at-rest encryption is a security features which protects data on the storage devices in case a storage device is removed from the cluster, I will expain it later in upcomming posts.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="486" role="img" aria-label="图片"><source src="img_009.mp4" type="video/mp4"></video>

14- On the Claim disks page, select storage devices to create the vSAN datastore. If you are using verified and compatible disks, you can enable<strong>I want vSAN to manage the disks</strong>. Otherwise, you should select manually. Each of my hosts is equipped with 4 NVMe disks, with a capacity of 300 GB, resulting in a total storage size of approximately 3.5 TB.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="486" role="img" aria-label="图片"><source src="img_010.mp4" type="video/mp4"></video>

15- If you take a look at the network configuration, you will notice that two distributed switches have been created, along with their corresponding VMKernel automatically. To proceed, you simply need to move the <strong>production</strong>and <strong>management</strong>networks to the virtual switch.

![图片](img_011.webp)

This is what my network configuration looks like for hosts inside the vSAN cluster.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="380" role="img" aria-label="图片"><source src="img_012.mp4" type="video/mp4"></video>

As I’m using a nested lab, it’s normal to encounter some warnings, such as my NVMe devices not being certified. However, for the purposes of the lab, I can ignore (<strong>Sielence Alerts</strong>) these warnings. In a real production environment, everything should ideally be green, without any errors or warnings. Once you’ve ensured a clean environment, you can proceed with confidence to host virtual machines in vSAN datastores

![图片](img_013.webp)

Now, after rerunning the test and checking the vSAN service, everything appears to be in order. This indicates that we are now ready to host virtual machines and perform various tasks related to vSAN ESA. When examining the <strong>virtual objects</strong>, all of them should be <strong>healthy</strong>and displayed in <strong>green</strong>. Additionally, under the <strong>Configure</strong>tab, and then <strong>vSAN –> Services</strong>, you can find the current settings and their respective statuses.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="504" role="img" aria-label="图片"><source src="img_014.mp4" type="video/mp4"></video>

### Conclusion

In this post, I aimed to guide you through the configuration process of a standard or single-site vSAN cluster. In upcoming posts, I will explain the features and capabilities in much greater depth. Stay tuned for more exciting content, and I look forward to sharing them with you soon!
