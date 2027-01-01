---
title: "vSAN Storage Policy – Part 2"
date: 2023-08-14
source_url: "https://blog.yahyazahedi.com/2023/08/14/vsan-storage-policy-part-2/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. By using the following link, you can access and explore more objectives from the VMware vSAN study guide.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

In the previous post, I provided an explanation about the first tab of the [VM Storage policy](https://blog.yahyazahedi.com/2023/08/06/vsan-storage-policy-part-1/), now I want to explain the rest of the <strong>VM Storage Policy</strong> and explore the different options it offers.

![图片](img_001.webp)

In the<strong>Storage Rules</strong> tab, you have the opportunity to establish rules for encryption, space efficiency, and storage tier preferences.

### Encryption Services

vSAN doesn’t just about performance and scalability; it also offers a set of security features to protect your data from both internal and external threats. vSAN Encryption is designed to provide <strong>data-at-rest</strong> and <strong>data-in-transit</strong> encryption for the data stored on the vSAN datastore.

- <strong>Data-at-rest encryption</strong> is a feature designed to protect your data in situations where data might compromise for example disks are stolen or when disks or hosts are being decommissioned. This encryption process involves using encryption keys to encrypt data before it is written to disk and decrypting it when read. This ensures that even if someone gains access to the underlying storage, the data remains unreadable without the proper decryption keys.

![图片](img_002.webp)

- <strong>Data-in-transit encryption</strong> is a feature designed to protect data as it moves around the vSAN cluster. All data and metadata traffic between hosts are encrypted. This encryption ensures that the data remains unreadable even if intercepted without the decryption keys.

![图片](img_003.webp)

You have three encryption options to choose from in order to define the desired data store for this virtual storage policy.

- <strong>Data-At-Rest encryption</strong>: To apply encryption to your data.
- <strong>No encryption</strong>: To apply no kind of encryption to your data.
- <strong>No preference</strong>: It makes policy to be compatible with both options

![图片](img_004.webp)

You cannot enable or disable data-at-rest or data-in-transit encryption here. These options can be enabled within the vSAN Cluster settings. However, if you’ve been following my blog series, you may know that I’ve already enabled data-at-rest encryption during the cluster creation.

![图片](img_005.webp)

### Space Efficiency

The following settings will include various storage efficiency settings to define the desired data store for this virtual storage policy.

- <strong>Deduplication and compression:</strong> Apply both deduplication and compression to your data.
- <strong>Compression only:</strong>Apply only compression to your data.
- <strong>No space efficiency:</strong> Apply no kind of space efficiency to your objects.
- <strong>No preference:</strong> It makes policy to be compatible with all options

![图片](img_006.webp)

<strong>Data deduplication</strong> is a method that identifies duplicate blocks within data and employs a hash table to point to a single instance of that data block, avoiding the need to store identical blocks multiple times.

![图片](img_007.webp)

On the other hand, <strong>data compression</strong> focuses on optimizing data storage by employing encoding methods to represent the information more efficiently within a given amount of data.

![图片](img_008.webp)

These two techniques are unrelated but attempt to achieve a similar goal:<strong>aim to enhance space efficiency.</strong>

> Deduplication is not supported yet on vSAN ESA, but it is on the roadmap!

### Storage Tier

The next step involves specifying the storage tier for this storage policy. In<strong>vSAN ESA</strong>, the hybrid mode is no longer available. Therefore, you should choose the all-flash option.

- <strong>All Flash:</strong>If you want to make policy compatible with an all-flash vSAN.
- <strong>Hybrid</strong>: If you want to make policy compatible with only a hybrid environment.
- <strong>No preference:</strong> It makes policy to be compatible with both hybrid and all-flash environments.

![图片](img_009.webp)

### Advanced Policy Rules

The next tab is <strong>Advanced Policy Rules</strong>, in which you can define some advanced configurations for VM storage policy.

![图片](img_010.webp)

- <strong>Number of disk stripes per object</strong> split the objects into chunks of data across more capacity devices. Allows you to specify how many stripes each object should be divided (maximum value is 12) into when it’s stored on the vSAN cluster. By distributing an object’s data across multiple disk stripes on different physical disks, vSAN can take advantage of parallelism in read and write operations, resulting in improved I/O performance. For instance, as demonstrated in the following GIF, I implemented a vSAN policy with 4 disk stripes and divided each object into 4 components.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="464" role="img" aria-label="图片"><source src="img_011.mp4" type="video/mp4"></video>

As demonstrated in the screenshot below and the GIF above, only the <strong>performance leg</strong> creates four components for each object. In the <strong>capacity leg</strong> I am utilizing of RAID-5 erasure code which remains unchanged. This behavior arises due to modification in the stripe width policy, a change implemented since vSAN 7 Update 1. But if I employ RAID 1 in a similar situation, resulting in the creation of four components for each object within the capacity leg. For more information, I would recommend you to read the following blog post.

https://core.vmware.com/blog/stripe-width-improvements-vsan-7-u1

![图片](img_012.webp)

> When using the vSAN OSA, a value higher than 1 might result in better performance, but when using the vSAN ESA, leave it to the <strong>default value of 1</strong>.

- <strong>IOPS limit for object</strong> number of I/O operations for an object such as VMDK. vSAN allows the object to double the rate of the IOPS limit during the first second of operation or after a period of inactivity.
- <strong>Object space reservation</strong> defines the percentage of the size of the object that must be reserved when deploying virtual machines. The following options are available:
  - Thin provisioning (default)
  - 25% reservation
  - 50% reservation
  - 75% reservation
  - (100%) Thick provisioning

- <strong>Flash read cache reservation (%)</strong> is a percentage of the logical size of the virtual machine disk (vmdk) object on the SSD as read cache. This policy supported only hybrid storage in vSAN OSA, and for all-flash and <strong>vSAN ESA, do not use this option</strong>.

- <strong>Disable Object checksum</strong> by default the checksum is always on and if you enable it, it will not calculate checksum information to ensure the integrity of data by confirming that each copy of a file is exactly the same as the source file.
- <strong>Force provisioning</strong> If you enable this option, the object is provisioned even if the storage policy cannot be fulfilled by the datastore.

### Tags

You can leverage tags to establish personalized storage capabilities, using them as references while formulating storage policies for virtual machines. Consider a scenario where your data center encompasses two vSAN clusters. When you construct a storage policy, it might match both vSAN clusters. However, if your intention is to create distinct policies for each vSAN datastore, you can adopt a tag-based approach.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="544" role="img" aria-label="图片"><source src="img_013.mp4" type="video/mp4"></video>

In this context, you can assign a unique tag to each vSAN datastore and associate it accordingly. Subsequently, you have the option to incorporate this specific tag within the VM Storage Policy, ensuring that the policy aligns precisely with the intended vSAN datastore. This strategic utilization of tags enables more control over storage policy assignment, thereby optimizing your virtual machine storage management.

### Conclusion

vSAN storage policy feature empowers organizations to achieve the perfect balance between performance, availability, and capacity utilization. By customizing storage settings to meet the exact demands of their workloads, administrators can optimize resource usage, reduce storage costs, and ensure data resiliency. As virtualized environments become increasingly complex, vSAN storage policies emerge as a valuable tool for building agile, efficient, and future-ready infrastructures.

In the upcoming post, I will explain how to create, apply and modify vSAN storage policies. Stay tuned!

<strong>References:</strong>

[https://core.vmware.com/resource/vsan-encryption-services](https://core.vmware.com/resource/vsan-encryption-services#section2)

https://core.vmware.com/blog/cluster-level-encryption-vsan-express-storage-architecture

https://core.vmware.com/blog/vsan-8-compression-express-storage-architecture

https://core.vmware.com/blog/stripe-width-storage-policy-rule-vsan-esa

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-C8E919D0-9D80-4AE1-826B-D180632775F3.html

https://core.vmware.com/blog/stripe-width-improvements-vsan-7-u1
