---
title: "Shut Down and Power On vSAN Cluster"
date: 2024-04-04
source_url: "https://blog.yahyazahedi.com/2024/04/04/shutting-down-and-power-on-vsan-cluster/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. You can access and explore more objectives from the VMware vSAN study guide using the following link.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

One of the cool features of vSAN is the Shutdown Cluster Wizard, which assists you in shutting down the vSAN cluster for maintenance or troubleshooting. Previously, these steps had to be performed manually in versions prior to vSAN 7.0 Update 3. However, starting from this version onwards, you can use the Shutdown Cluster Wizard to gracefully shut down the vSAN cluster.

> If you are using VCF and plan to shut down a vSAN cluster, you should follow specified order which mentioned here. [Shutdown and Startup of VMware Cloud Foundation](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.1/vcf-operations/GUID-65F5FE47-5831-4C72-B0DB-9D0C537446E2.html)

### Shut Down vSAN Cluster

1- Verify the vSAN Skyline Health to ensure the cluster’s health and that everything is green! (However, achieving this in the lab environment can be challenging, as you see in my lab.)

![图片](img_001.webp)

2- Power off all virtual machines in the vSAN cluster, excluding the vCenter, vCLS , and VM services (such as DNS and Active Directory) utilized by the vCenter Server. (In my lab, the vCenter and VM Services are located in another cluster).

3- Right-click the vSAN cluster, and select <strong>vSAN</strong>and then can click <strong>Shutdown Cluster</strong>.

![图片](img_002.webp)

4- Verify that the Shutdown pre-checks are green. In case of any issues, resolve them before clicking Next. (In my lab, as it is a nested lab, I receive warnings for physical disks.)

![图片](img_003.webp)

5- Enter a reason for performing the shutdown, and click <strong>Shutdown</strong>.

> Note the IP address of the vCenter host if it is deployed on the vSAN cluster, in case you need it during the cluster restart.

![图片](img_004.webp)

5- Monitor the shutdown process.

![图片](img_005.webp)

6- As you can see cluster powered off successfully.

![图片](img_006.webp)

### Power On vSAN Cluster

Now I want to restart the vSAN cluster that I shut down.

![图片](img_007.webp)

1- Power on the cluster hosts.

> If the vCenter Server is hosted on the vSAN cluster, wait for vCenter Server to completely boot, in case of any failure you noted the IP address of vCenter host

2- Wait until all hosts have completely booted, then right-click the vSAN cluster, and select menu <strong>vSAN</strong> and then <strong>Restart Cluster</strong>.

![图片](img_008.webp)

3- If it shows vSAN is ready to restart, click <strong>Restart</strong>.

![图片](img_009.webp)

4- Monitor the power-on process. After the cluster has restarted, check the vSAN health service to ensure the state of your vSAN cluster is healthy.

![图片](img_010.webp)
