---
title: "An introduction to how vSAN stores and reads data in OSA and ESA"
date: 2023-02-27
source_url: "https://blog.yahyazahedi.com/2023/02/27/an-introduction-to-how-vsan-stores-and-reads-data-in-osa-and-esa/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

In this post, I will provide an explanation of how vSAN stores and read data in both OSA (<strong>Original Storage Architecture</strong>) and ESA (<strong>Express Storage Architecture</strong>) architecture to enhance understanding of vSAN. The explanation will start with the former OSA and then proceed to the latter and newer ESA, covering the data processing and storage aspects.

The OSA architecture can be configured as either a <strong>hybrid</strong>or <strong>all-flash</strong> configuration. A disk group, which includes a maximum of one flash cache and up to seven capacity devices, offers both performance and capacity to the vSAN cluster. When both the cache and capacity devices are SSD, it becomes an all-flash configuration. It is important to note that each host is limited to five disk groups, meaning that each ESXi can contribute a maximum of 35 capacity disks and 5 flash disks to the vSAN cluster, resulting in a total of 40 disk devices supported. Only hard disks and flash devices that contribute to the capacity tier are those used for vSAN datastore capacity, so please keep this in mind.

The figure below illustrates an ESXi-Host within a vSAN cluster configured in <strong>hybrid</strong>mode, with one SSD in the cache tier and seven magnetic disks in the capacity tier.

![图片](img_001.webp)

And the figure below illustrates an ESXi-Host within a vSAN cluster that has been set up in <strong>all-flash</strong> mode. The configuration includes one SSD in the cache tier and again seven SSD disks in the capacity tier.

![图片](img_002.webp)

The All-flash configuration dedicates the cache tier exclusively to the <strong>write cache</strong> (write buffering), rather than the read cache. This is because both tiers comprise SSD devices, and the capacity tier can handle reads efficiently. However, in Hybrid configurations, the cache tier serves as both the read cache and write buffer. The read cache helps to reduce I/O read latency when a<strong>cache hit</strong> occurs.

<strong>What is a hit cache?</strong>

When a requested disk block is read from the cache tier instead of a magnetic device, a cache hit occurs. However, if the requested block is not present in the cache tier, it takes more time to read it from a magnetic device.

![图片](img_003.webp)

In a <strong>hybrid configuration,</strong> If a disk group receives a read request for a block that is not currently in the cache, the system should search for that block in the capacity tier. Once the block is located, it should be saved in the cache tier for future requests and a response should be sent back to the VM.

![图片](img_004.webp)

Whenever a write request is received by a disk group, it is <strong>first</strong>directed to the cache, which then acknowledges the request, so you get a performance level at the write speed of the cache device. A hybrid configuration designates <strong>70 percent</strong> of its cache for reading and the remaining <strong>30 percent</strong> for buffering write operations.

In an <strong>all-flash configuration</strong>, while write requests follow the same hybrid configuration, the read request does not return to the cache tier because both tiers consist of SSD devices and the capacity tier can handle reads effectively. So the entire cache tier is allocated solely for write-buffering purposes.

The vSAN behavior in the <strong>original architecture</strong> (OSA) differs from the behavior in the <strong>new architecture</strong> (ESA). The question arises, why do we require a new architecture? Essentially, the original architecture was sufficient for several years, but with technological advancements and the emergence of new storage devices, like TLC and QLC flash devices, the bottleneck has shifted from the storage layer to the upper layer, which encompasses vSAN. Consequently, a new architecture is necessary to meet the new requirements, such as efficiency, high performance, scalability, etc. Keep in mind that you require a minimum of<strong>four NVMe TLC</strong> devices for this architecture. <strong>QLC is presently unsupported.</strong>

![图片](img_005.webp)

The new architecture goes beyond traditional concepts such as disk groups, cache, and capacity tiers by using a single-tier pool, which allows users to allocate storage devices to a centralized “<strong>storage pool</strong>” where each device contributes <strong>both capacity and performance</strong> to the vSAN. Consequently, vSAN can enhance drive serviceability, improve data availability management, and ultimately reduce costs by benefiting all disks simultaneously, unlike the previous structure. This architecture moves <strong>the number of supported storage devices</strong> from vSAN to the lower tier (the physical server).

![图片](img_006.webp)

The new architecture is based on the original architecture with a new layer added to it. A new log infrastructured layered (<strong>vSAN Log-Structured File System</strong>) was added to the vSAN stack that ingests new data fast and efficiently while preparing the data for a very efficient full stripe write. The vSAN LFS also allows vSAN to store metadata in a highly efficient and scalable manner. vSAN LFS can write data in a resilient, space-efficient way without any performance compromise, and a new optimized log structured object manager (<strong>vSAN Log-Structured Object Manager</strong>) and data structure to sore write payloads while minimizing overhead needed for metadata. it is highly parallel and built efficiently to send data to the devices without connection.

![图片](img_007.webp)

The vSAN LFS processes incoming writes by performing several actions, such as <strong>ingestion</strong>, <strong>coalescence</strong>, <strong>packaging</strong> with metadata, and writing to a durable log associated with the object. This durable log is located on a new branch of the data structure within an object called the “<strong>performance leg</strong>“. Upon receiving the packaged data, the durable log promptly sends a write acknowledgment to the guest VM to minimize latency. For optimal write performance, the performance leg is stored as components in a <strong>mirrored</strong>across multiple hosts.

Once a <strong>full stripe</strong> (512KB) is formed, the data is transferred to the<strong>capacity leg</strong>, and the metadata is efficiently reorganized and stored in the metadata log. The capacity leg, which is either RAID-5 or RAID-6, provides optimal space efficiency but is not a<strong>different flash device</strong> class from the performance leg. Both the performance leg and the capacity leg belong to the same pool.

<strong>Links</strong>

https://blogs.vmware.com/virtualblocks/2019/04/18/vsan-disk-groups/

https://core.vmware.com/blog/introduction-vsan-express-storage-architecture

https://core.vmware.com/blog/raid-56-performance-raid-1-using-vsan-express-storage-architecture

https://www.yellow-bricks.com/2022/11/29/vsan-8-0-esa-dude-where-my-vsan-disk-group/
