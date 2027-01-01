---
title: "如何将三节点 NSX 群集缩减为单节点"
date: 2024-12-09T12:14:54Z
lastmod: 2024-12-09T12:14:54Z
categories:
  - "network"
tags: ["VMware", "NSX", "网络"]
---

在部署新的 VCF 环境时，我忘记了调整 JSON 文件以指定仅包含单个节点的 NSX 集群。因此，部署完成后，我发现 NSX 环境配置了三个节点而不是一个。由于这是测试环境，我希望删除多余的节点并仅保留一个，以节省资源供其他组件使用。我研究了删除节点的过程，并成功将集群缩减为单节点。下面我将分享实现此目标的操作步骤。

> <strong>注意</strong>：不建议在生产环境中执行此操作。如果必须执行，请在继续之前确保已对 NSX 配置进行了完整备份。

### 删除多余节点的步骤

1- 登录 NSX Manager UI。

2- 导航至 <strong>System > Appliances</strong>，检查三节点集群的运行状况和状态。

![图片](img_001.webp)

3- 使用 vSphere Client 登录管理域 vCenter Server。找到要在集群中保留的 NSX 节点虚拟机，然后点击 <strong>Launch Web Console</strong>。

![图片](img_002.webp)

4- 使用 <strong>admin</strong> 凭据登录，并运行以下命令以获取集群中每个节点的 UUID 和状态。

```text
get cluster status
```

![图片](img_003.webp)

5- 获取到要删除节点的 UUID 后，使用以下命令将节点从集群中分离。

```text
detach node UUID_of_Node
```

![图片](img_004.webp)

6- 如果分离过程成功，您应该会收到以下消息。

![图片](img_005.webp)

7- 再次检查集群，您会发现一个节点已被移除。然后，您可以对另一个节点重复相同的步骤。

![图片](img_006.webp)

8- 移除第二个节点后，集群中应该只剩下一个节点，就像我的一样。

![图片](img_007.webp)

9- 现在，您可以关闭已分离的 NSX 节点虚拟机，并轻松地从 vCenter 中将其删除以释放资源。

参考：

https://docs.vmware.com/en/VMware-Cloud-Foundation/5.1/vcf-admin/GUID-3FA1E29E-50AD-4AF3-B46E-24A623D7B4B1.html
