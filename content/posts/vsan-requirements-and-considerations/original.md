---
title: "vSAN 8: Requirements and considerations"
date: 2023-07-16
source_url: "https://blog.yahyazahedi.com/2023/07/16/vsan-requirements-and-considerations/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. By using the following link, you can access and explore more objectives from the VMware vSAN study guide.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

As mentioned earlier, vSAN is a cluster feature similar to other cluster features such as High Availability (HA) and Distributed Resource Scheduler (DRS) which are implemented and enabled at the cluster level. This means that vSAN operates and manages storage resources collectively across all the hosts within a cluster.

![图片](img_001.webp)

Enabling vSAN at the cluster level facilitates the establishment of a shared storage pool by utilizing the local storage devices of each host within the cluster. However, before enabling the vSAN feature, it is crucial to verify that the cluster and environment fulfill all the necessary requirements. These requirements differ based on the chosen architecture: the Original Storage Architecture (OSA) or the Express Storage Architecture (ESA). Additionally, the type of deployment (Standard, Two-Node, Stretched) determines the specific requirements needed, which may vary in complexity and scale. In this blog post, I will explore the vSAN 8 requirements, focusing on different types of deployments and their respective considerations.

### Hardware Requirements

The following requirements are common to all <strong>three deployment types</strong> (Standard, Two-Node, Stretched), regardless of which one is being used. Therefore, it is essential for the environment to fulfill these requirements. The following table outlines requirements for both hybrid and all-flash clusters in the Original Storage Architecture (OSA).

| <strong>Original Storage Architecture (OSA)</strong> | <strong>Hybrid vSAN Cluster</strong> | <strong>All-Flash Cluster</strong> |
| --- | --- | --- |
| Storage Device Requirements | All capacity devices, drivers, and firmware versions must be certified and compatible according to [VMware Compatibility Guide](https://www.vmware.com/resources/compatibility/search.php). |  |
| A RAID controller that is in <strong>passthrough</strong> mode or <strong>RAID 0</strong> mode. |  |  |
| 1- <strong>One SSD</strong>or PCIe flash device is required for the cache tier<br>(with a capacity of <strong>at least 10 percent</strong>of the storage consumed on the capacity devices, excluding replicas like mirrors).<br>2- <strong>One magnetic</strong> is required for the capacity tier. | 1- <strong>One SSD</strong> or PCIe flash device is required for the cache tier<br>2-<strong>One SSD</strong> or PCIe flash device is required for capacity tier |  |
| Host Memory Requirements | Depending on the number of disk groups and devices – use the sizing tool to estimate memory consumption – see [vsansizer.vmware.com](http://vsansizer.vmware.com/). |  |
| Flash Boot Devices Requirements | For new installations, [VMware strongly recommends](https://kb.vmware.com/s/article/82515) using devices like<strong>M.2, SSDs</strong>instead of USB/SD Cards. |  |
| Networking Requirements | A minimum dedicated bandwidth of<strong>1 Gbps</strong>. | A minimum bandwidth of <strong>10 Gbps</strong>, either dedicated or shared. |
| All hosts in your vSAN cluster must be connected to a vSAN <strong>Layer 2 or Layer 3</strong> network. |  |  |

The following table outlines the requirements for an all-flash cluster in the Express Storage Architecture (ESA). Please note that in this architecture, only an all-flash cluster is available.

| <strong>Express Storage Architecture (OSA)</strong> | <strong>All-Flash Cluster</strong> |
| --- | --- |
| Storage Device Requirements | All capacity devices, drivers, and firmware versions must be certified and compatible according to [VMware Compatibility Guide](https://www.vmware.com/resources/compatibility/search.php). |
| A RAID controller that is in <strong>passthrough</strong>mode or <strong>RAID 0</strong> mode. |  |
| Each storage pool must have at least <strong>four NVMe TLC devices</strong> |  |
| Host Memory Requirements | The host itself requires a minimum of 512 GB of memory. However, for vSAN, the memory requirement depends on the number of devices present in the host’s storage pool- see [vsansizer.vmware.com/](http://vsansizer.vmware.com/) |
| Flash Boot Devices Requirements | For new installations, [VMware strongly recommends](https://kb.vmware.com/s/article/82515) using devices like <strong>M.2, SSDs</strong> instead of USB/SD Cards |
| Networking Requirements | 1- A minimum bandwidth of <strong>25 Gbps</strong>, either dedicated or shared<br>2- All hosts in your vSAN cluster must be connected to a vSAN <strong>Layer 2 or Layer 3</strong> network. |

### Software Requirments

- Consistent ESXi Version: All ESXi hosts within the vSAN cluster must be running the same version. This ensures compatibility and avoids potential issues arising from mixed ESXi versions.
- vCenter Compatibility: The vCenter server managing the vSAN cluster can be of a higher version than ESXi. This allows for flexibility in upgrading vCenter independently while maintaining the stability and functionality of the vSAN environment.

### License Requirments

After meeting all the aforementioned requirements and successfully setting up a vSAN cluster, it is essential to assign the cluster an appropriate vSAN license. There are two main types of vSAN licenses available:

- Subscription Licensing: VMware vSAN can be licensed on a per Core metric and is offered across Standard, Advanced, Enterprise, and vSAN+ editions.

- Perpetual Licensing: VMware vSAN can be licensed per CPU, per concurrent user in 10 or 100 license packs for virtual desktop infrastructure (VDI), and per virtual machine (VM) in 25-VM license packs for remote office/branch office (ROBO) implementations. vSAN Standard, Advanced, and Enterprise editions can be licensed on these three metrics except for vSAN Enterprise Plus, which is only available on a per-CPU license.

Each of these options includes various types, and I highly recommend you refer to this [VMware official document](https://www.vmware.com/content/dam/digitalmarketing/vmware/en/pdf/products/vsan/vmware-vsan-licensing-guide.pdf) for more information. I understand that it can be a bit complicated. If you require assistance with vSAN licensing, it is crucial to consult with experts who can guide you through the process and help you make informed decisions. Our team at [ITQ](https://itq.eu/)consists of VMware-certified professionals who are here to provide you with customized consultation services, ranging from initial consulting to deployment.

Now, I will discuss several considerations regarding the deployment types you choose for your environments.

### Considerations

#### 1- Standard vSAN Cluster

![图片](img_002.webp)

When planning for a standard deployment of vSAN, it is crucial to take into account several fundamental prerequisites in addition to the above requirements:

- vSAN requires a minimum of <strong>three ESXi</strong> hosts in the cluster
- The <strong>network round-trip latency</strong> between the hosts should not exceed <strong>1 millisecond</strong>.
- It is <strong>recommended</strong>to have a <strong>minimum of 10 Gbps dedicated</strong> network connectivity to achieve optimal performance.

#### 2- Two-Node vSAN Cluster

![图片](img_003.webp)

For remote office and branch office (ROBO) deployments with limited resources, vSAN offers a 2-node configuration. The following requirements should be considered for this type of deployment:

- vSAN requires <strong>two ESXi</strong> hosts in the cluster
- A <strong>vSAN Witness</strong> Appliance is utilized to provide the necessary quorum in a 2-node configuration. It can be deployed as a virtual machine or on a hardware appliance. it is recommended to deploy the vSAN Witness Appliance in a <strong>secondary location</strong>, however, it can be deployed on an alternate host within the same site.
- The <strong>network round-trip latency</strong> between the hosts should not exceed <strong>1 millisecond</strong>.
- The <strong>network round-trip latency</strong> between the hosts and the witness host should not exceed <strong>200 milliseconds</strong>.

#### 3- vSAN Stretched Cluster

![图片](img_004.webp)

vSAN stretched cluster allows organizations to achieve high availability across geographically dispersed locations. To implement a Stretched Cluster, the following additional requirements must be met:

- A <strong>vSAN Witness</strong> Appliance is required to provide the necessary quorum in a stretched cluster configuration. It can be deployed as a virtual machine or on a hardware appliance. It should be deployed in a <strong>third location</strong>that is separate from the primary and secondary sites but has connectivity to both sites.
- The <strong>network round-trip latency</strong> between the hosts should not exceed <strong>1 millisecond</strong>.
- The <strong>network round-trip latency</strong> between the sites should not exceed <strong>5 milliseconds</strong>. A low-latency, high-bandwidth network connection is crucial for <strong>maintaining synchronous data replication</strong>.
- The network round-trip latency between sites (primary and secondary) and the witness host should be kept below <strong>200 milliseconds</strong>.

Deploying a successful vSAN environment requires careful planning and consideration of the essential requirements. By ensuring your hardware is compatible, software versions are up to date, networks are properly configured, and storage policies are appropriately defined, you can leverage vSAN’s power to build a resilient, scalable, and cost-effective software-defined storage infrastructure. I think we have discussed enough about the requirements and considerations for each type of deployment, it is time to prepare for the setup phase.

See you soon!
