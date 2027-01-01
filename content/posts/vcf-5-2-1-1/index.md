---
title: "【VMware VCF】VMware Cloud Foundation 5.2.1.1"
date: 2025-03-21T14:59:00+08:00
lastmod: 2025-03-21T15:00:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC Manager", "虚拟化"]
---

如果你尝试访问 [KB 52520](https://knowledge.broadcom.com/external/article?legacyId=52520) 并跟踪 VMware Cloud Foundation 发行版本，可能会发现当前最新版本是 VMware Cloud Foundation 5.2.1。如果登录 SDDC Manager UI，导航到生命周期管理->发行版本，从这里查看 VCF 的版本也是同样如此（如下图所示）。但是，如果查看 VMware Cloud Foundation 的[发行说明](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/vcf-release-notes/vmware-cloud-foundation-521-release-notes.html)，你可能会发现其中发布了最新的版本是 VMware Cloud Foundation 5.2.1.1，不过却不是按标准的 Bill of Materials (BOM) 进行发布的，而仅仅更新了 SDDC Manager 组件的版本。

![图片](img_001.webp)

VMware Cloud Foundation 5.2.1.1 主要包含对 Bug 的修复以及发布了新的 SDDC Manager 版本（见下表），该版本已解决以下问题：

- VMware Cloud Foundation 5.2 不支持基于每 TiB 容量的 vSAN 附加许可证的“立即许可证”选项。
- 当 SDDC Manager 证书没有使用者备用名称时，移除无响应的 ESXi 主机将失败。

| <strong>组件</strong> | <strong>版本</strong> | <strong>日期</strong> | <strong>Build Number</strong> |
| --- | --- | --- | --- |
| SDDC Manager | 5.2.1.1 | 2024年12月5日 | 24397777 |

注意，VCF Import Tool 工具最新版本为 VCF Import Tool 5.2.1.2，该版本增加了对更广泛的 vSphere 环境和拓扑的支持，并放宽了以前版本中的一些限制（详见：使用 VCF Import Tool 将现有 vSphere 环境[转换为管理域](/posts/vcf-import-tool-management-domain/)和[导入为 VI 域](/posts/vcf-import-tool-vi-workload-domain/)。），具体改进如下：

- 支持导入具有共享 vSphere Distributed Switch （VDS） 的 vSphere 集群。
- 支持导入启用了 LACP 的集群。
- 支持导入混合了 vLCM 映像和基准的 vSphere 环境。
- 放宽 vSphere 标准交换机和独立主机的防护机制。

可以从 VMware Cloud Foundation 5.2 或更高版本升级到 VMware Cloud Foundation 5.2.1.1，从 VCF 5.2 开始，SDDC Manager 就具有独立的更新视图并且支持[独立更新](/posts/vcf-update-sddc-manager/)。导航到生命周期管理->SDDC Manager，这里可以显示 SDDC Manager 最新可用的更新。

![图片](img_002.webp)

如果提示“此版本存在兼容性”警报，原因可能是 VMware Cloud Foundation 兼容性数据不是最新的，参考[这篇](/posts/vcf-import-tool-vi-workload-domain/)文章中的方法，使用 Offline Bundle Transfer Utility（OBTU）工具下载并更新 Compatibility Matrix 兼容性数据即可。

![图片](img_003.webp)

点击“下载”。

![图片](img_004.webp)

可能会发现实际下载的包名称为 VMware Cloud Foundation Update 5.2.1.0，但是包的描述确实是 5.2.1.1 的升级包，这个只是一个表面问题，不会影响升级。

![图片](img_005.webp)

点击“运行预检查”，确定所有检查都已通过。

![图片](img_006.webp)

![图片](img_007.webp)

点击“立即更新”，确认开始 SDDC Manager 更新。

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

跳转到 SDDC Manager 独立更新视图。

![图片](img_011.webp)

VMware Cloud Foundation 更新已完成。

![图片](img_012.webp)

检查 VMware Cloud Foundation 版本。

![图片](img_013.webp)
