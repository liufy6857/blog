---
title: "How to Reduce a Three-Node NSX Cluster to a Single Node"
date: 2024-12-09
source_url: "https://blog.yahyazahedi.com/2024/12/09/how-to-reduce-a-three-node-nsx-cluster-to-a-single-node/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

When deploying my new VCF environment, I forgot to adjust the JSON file to specify only NSX Cluster with only one node. As a result, after deployment, I saw that my NSX environment was set up with three nodes instead of one. Since this is a test environment, I wanted to remove the extra nodes and retain just one to conserve resources for other components. I explored the process of removing the nodes and successfully reduced the cluster to a single node. Below, I’ll share the steps I followed to achieve this.

> <strong>Note</strong>: It is not recommended to perform this process in a production environment. If you must, ensure you have a full backup of your NSX configuration before proceeding.

### Steps to Remove Extra Nodes

1- Log in to the NSX Manager UI.

2- Navigate to <strong>System > Appliances</strong> to check the health and status of the three-node cluster

![图片](img_001.webp)

3- Log in to the management domain vCenter Server by using the vSphere Client. Locate the VM of the NSX node that you want to keep in the cluster and click <strong>Launch Web Console</strong>.

![图片](img_002.webp)

4- Log in using <strong>admin</strong> credentials and run the following command to get UUID and status of each node in the cluster.

```text
get cluster status
```

![图片](img_003.webp)

5- Now you have the UUID of nodes that you want to remove, use the following command to detach a node from the cluster.

```text
detach node UUID_of_Node
```

![图片](img_004.webp)

6- If the the detach process is successful, you should receive the following message.

![图片](img_005.webp)

7- If you check the cluster, will realize that one node has been removed. You can then repeat the same steps for the other node.

![图片](img_006.webp)

8- After removing the second node, you should have only one node in the cluster, just like mine.

![图片](img_007.webp)

9- Now, you can shut down the NSX node VMs that you have detached and easily delete them from vCenter to free up resources.

Reference:

https://docs.vmware.com/en/VMware-Cloud-Foundation/5.1/vcf-admin/GUID-3FA1E29E-50AD-4AF3-B46E-24A623D7B4B1.html
