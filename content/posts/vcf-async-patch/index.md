---
title: "【VMware VCF】管理 VCF 环境中组件的异步补丁。"
date: 2024-12-02T10:01:00+08:00
lastmod: 2024-12-04T13:33:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC Manager", "虚拟化", "补丁", "升级"]
---

[VMware Cloud Foundation 5.2](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.2/rn/vmware-cloud-foundation-52-release-notes/index.html) 版本增强了对于组件生命周期的管理功能，从该版本开始能够直接通过 SDDC Manager UI 管理组件的异步补丁程序，而在这之前需要使用 [Async Patch Tool](https://docs.vmware.com/en/VMware-Cloud-Foundation/services/ap-tool/GUID-49818DF1-94EA-4C85-8CB6-6EFFCE5F8060.html) 命令行工具来完成。什么是异步补丁？默认情况下，VCF 版本都是以标准的 [BOM 物料清单](https://knowledge.broadcom.com/external/article?legacyId=52520)进行发布的，但是随着时间的推移，VCF 产品中的某一组件可能会因为安全性和错误修复而发布新的修补补丁，此时，这些新的补丁版本相对于 VCF BOM 清单中组件的版本就属于异步补丁。

VCF 5.2 环境中的异步补丁管理主要有两种方式，第一种是当执行版本更新升级（Upgrade）时（比如 5.2->5.2.1），我们可以在选择目标版本时，在组件清单列表中单独选择某一组件不同于目标版本 BOM 清单的异步补丁版本，比如说，我需要升级目标 VCF 版本的默认 BOM 物料清单中的 NSX 组件版本是 4.2.1.0，但是此时该组件出了新的版本为 4.2.1.1，现在我在升级的时候就可以直接将 NSX 组件的版本选择为 4.2.1.1，而不是 4.2.1.0，这样一来就不用先升级到目标 VCF 版本的 BOM 清单版本后，再更新组件的异步补丁，因此这种也被称为 [Flexible Bill of Materials (BOM)](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.2/vcf-lifecycle/GUID-2EC8B303-00F9-4960-9BB5-0FBCF4E19F34.html)灵活物料清单； 第二种是在当前 VCF 版本中执行组件的异步补丁修补（Patching），比如说，当前 VCF 版本的默认 BOM 物料清单中的 NSX 组件版本是 4.2.1.0，此时该组件因为安全性问题出了新的补丁版本为 4.2.1.1，现在我可以直接从 SDDC Manager UI 中对 NSX 组件进行异步补丁修补，将版本更新为已经修复问题的版本。使用异步补丁的前提是，这些异步补丁在被选择的时候需要满足产品互兼容性要求，也就是说，这些异步补丁必须由系统自动去检测可用性和兼容性要求后才能使用。

![图片](img_001.webp)

比如第二种方式，当对现有 VCF 版本中的某一组件执行异步补丁修补时，我们可以在“可用的更新”中选择“Plan Patching”选项，然后从计划的组件更新列表中，选择需要进行组件更新的目标版本，然后点击确认后即可开始针对该组件的独立修补工作流。如果在 VCF 5.2 版本之前，这个过程就需要使用 Async Patch Tool 工具来完成，现在 UI 界面就可以很轻松的完成这个工作。

![图片](img_002.webp)

除了以上所说的两种使用方式以外，还有一种异步补丁的使用方式，那就是在部署新的“工作负载域”的时候。VCF 5.2 版本之前，如果需要部署新的工作负载域，这个时候组件只能部署与管理工作负载域相同的 BOM 清单版本，即使管理域已经更新了异步补丁，部署的新工作负载域也还需要再次应用异步补丁；VCF 5.2 版本及之后，管理员在部署新的工作负载域时，通过在工作负载域部署期间整合异步补丁安装，组件可以直接部署为管理域应用的最新补丁版本，从而消除需要再次为组件打补丁的工作，这大大节省了管理员的时间以及管理的复杂度。

![图片](img_003.webp)

最近，[VMSA-2024-0019](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/24968) 安全通告中更新并解决了 vCenter Server 产品的安全漏洞，所以下面尝试一下如何将 VCF 环境中的 vCenter Server 组件异步更新到通告中所解决的补丁版本。由于当前 VMware Cloud Foundation 版本为 5.2.1，所以 vCenter Server 异步补丁版本为 8.0 U3d。

登录 SDDC Manager UI，导航到生命周期管理->包管理，找到清单中为 VMware vCenter Server 8.0 U3d 的修补包并点击立即下载。

![图片](img_004.webp)

![图片](img_005.webp)

导航到清单->工作负载域，点击进入管理工作负载域（vcf-mgmt01），在“可用更新”栏可以看到两种选项，由于当前 VCF 版本已经是最新版本，所以不能选择“计划升级”选项，此时，我们需要点击“计划修补”选项。

![图片](img_006.webp)

进入计划修补的组件清单列表，选中需要进行异步补丁更新的 vCenter Server 组件，然后在目标版本中选择需要更新的补丁版本，最后点击“验证选择内容”。

![图片](img_007.webp)

验证成功，可以进行异步补丁修补，点击确认。

![图片](img_008.webp)

查看修补计划摘要，点击完成。

![图片](img_009.webp)

点击“查看详细信息”，可以看到更新工作流中只有 SDDC Manager 和 vCenter Server 组件，而 SDDC Manager 已经是最新版本了，所以下面只需要更新 vCenter Server 组件即可。

![图片](img_010.webp)

![图片](img_011.webp)

点击“配置更新”。

![图片](img_012.webp)

选择常规或者 [RDU 升级方式](/posts/vcf-rdu-update-vcenter/)，点击下一步。

![图片](img_013.webp)

勾选我已完成备份，点击下一步。

![图片](img_014.webp)

勾选立即升级，点击下一步。

![图片](img_015.webp)

检查更新设置，点击完成。

![图片](img_016.webp)

vCenter Server 开始更新。

![图片](img_017.webp)

![图片](img_018.webp)

访问 VAMI 后台查看更新情况。

![图片](img_019.webp)

vCenter Server 更新完成。

![图片](img_020.webp)

验证 vCenter Server 版本。

![图片](img_021.webp)
