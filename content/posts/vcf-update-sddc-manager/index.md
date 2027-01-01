---
title: "【VMware VCF】独立更新 SDDC Manager 组件的版本。"
date: 2024-10-18T10:05:00+08:00
lastmod: 2024-10-18T10:05:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC Manager", "虚拟化", "升级"]
---

SDDC Manager 5.2 开始，允许独立升级 SDDC Manager 组件而无需升级整个 VMware Cloud Foundation 物料清单（BOM），此新功能在管理组件的生命周期时能提供更大的灵活性，最大限度地减少停机时间并保持系统稳定性，同时，这种分离方式也可确保能及时修复产品中存在的问题以及应用最新产品所发布的功能。

![图片](img_001.webp)

最近，VMware 发布了 [VMware Cloud Foundation 5.2.1](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.2.1/rn/vmware-cloud-foundation-521-release-notes/index.html) 版本，因此，我想尝试一下独立更新 SDDC Manager 组件的版本。但是在开始之前，先简单说一下 VCF 5.2.1 发行说明中的弃用通知，以下功能将在未来的主要版本（大概率是 [VCF 9](https://blogs.vmware.com/cloud-foundation/2024/08/27/vmware-cloud-foundation-9/)）中弃用并删除：

- Cloud Builder Appliance
- Cloud Builder Deployment Parameter Workbooks
- Cloud Builder APIs
- NSX Edge Management Workflow

重点说一下前面两个，VMware Cloud Builder 设备和 Excel 部署参数表将在未来的主要版本中弃用，取而代之的是一个叫 VMware Cloud Foundation Installer 的部署程序，这个新的工具除了能部署 VCF 解决方案以外，还能将现有 vSphere/vSAN/NSX 环境转换为 VCF 环境，之前是 [VCF Import Tool](/posts/vcf-import-tool-management-domain/) 工具的功能。最终，部署完的 VCF 管理界面如下图所示，移弃了现在的 SDDC Manager UI，全新界面叫 VMware Cloud Foundation Operations，集成了 Aria Operations 解决方案并简化统一了管理界面。可以访问“3 Transformations for the Smarter Way to Cloud [[VCFB1948LV](https://www.vmware.com/explore/video-library/video/6360759075112)]”观看视频并了解有关新部署工具和新管理界面的使用展示。

![图片](img_002.webp)

VCF 9 版本的变化应该挺大的，不过现在 VCF 5.x 版本的生命周期还很长，应该要到 2027 年以后才结束。OK，回归本文的主题，登录 SDDC Manager UI 并导航到生命周期管理->发行版本，可以看到最新的 VCF 5.2.1 版本现已可用。

![图片](img_003.webp)

更新 SDDC Manager 组件版本之前需要先下载 VCF 5.2.1 版本的更新包，如下图所示。

![图片](img_004.webp)

VCF 5.2 版本中 SDDC Manager 现在具有独立的生命周期管理视图，在“可用更新”中点击“运行预检查”，检查环境确保满足升级条件。

![图片](img_005.webp)

跳转到预检查视图，所有检查结果均已通过。

![图片](img_006.webp)

点击“可用更新”中的“立即更新”，开始 SDDC Manager 组件的更新工作流。

![图片](img_007.webp)

![图片](img_008.webp)

等待片刻后，将跳转到独立的更新视图。

![图片](img_009.webp)

更新完成。

![图片](img_010.webp)

查看 SDDC Manager 当前版本。

![图片](img_011.webp)

查看 SDDC Manager 更新历史记录。

![图片](img_012.webp)

管理域中查看 SDDC Manager 当前版本。

![图片](img_013.webp)

VCF 5.2.1 版本开始允许直接在 vCenter Server（vSphere Client）中执行 VMware Private AI Foundation with NVIDIA（PAIF-N）解决方案的部署工作流。

![图片](img_014.webp)

vCenter Server（vSphere Client）部署了远程插件以集成 SDDC Manager 中的相关功能。

![图片](img_015.webp)

新的 SDDC Manager 版本中简化了组件的密码管理功能。

![图片](img_016.webp)

vCenter Server（vSphere Client）集成了 SDDC Manager 中的密码管理功能。

![图片](img_017.webp)

SDDC Manager 中的配置证书颁发机构功能。

![图片](img_018.webp)

vCenter Server（vSphere Client）集成了 SDDC Manager 中的配置证书颁发机构功能。

![图片](img_019.webp)
