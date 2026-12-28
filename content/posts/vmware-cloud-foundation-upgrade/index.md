---
title: "VMware Cloud Foundation —— 升级"
date: 2024-08-29T14:43:00
lastmod: 2024-12-30T14:37:22
categories:
  - "virtualization"
tags: ["VCF", "升级", "VMware", "虚拟化"]
params:
aliases:
  - "/posts/VMwareCloudFoundation——升级/"
---
欢迎阅读新一篇博客。在这篇博客中，我们将讨论 VCF 升级需要遵循的流程。我以 4.5 升级到 5.0 版本为例，不过该流程对其他版本同样适用。（别忘了查阅兼容性与升级指南），以确保不会遗漏任何中间版本的升级（如果有的话）。

你可以从 VMware Cloud Foundation 4.3 或更高版本执行顺序升级或跳级升级到 VMware Cloud Foundation 5.0。如果你的环境版本低于 4.3，则必须先将管理域和所有 VI 工作负载域升级到 VMware Cloud Foundation 4.3 或更高版本，然后才能升级到 VMware Cloud Foundation 5.0。

最新更新和流程请参考升级指南文档：[https://docs.vmware.com/en/VMware-Cloud-Foundation/5.0/vcf-lifecycle/GUID-C82BB0D4-FD52-4CC9-A6BB-3A6CF35E380E.html](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.0/vcf-lifecycle/GUID-C82BB0D4-FD52-4CC9-A6BB-3A6CF35E380E.html)

在本文档中，我尽可能用截图逐步记录了升级过程以及遇到的一些报错，供你参考。

升级流程有两种执行方式。建议使用在线方式；如果在隔离网络（air gap）环境中连接 VMware depot 出现问题，我们可以使用 Bundle Transfer Utility 走离线方式。

下载 VMware Cloud Foundation 升级包：

- 在线方式：使用 Partner 账号连接 VMware depot
- 离线方式：使用 Bundle Transfer Utility 下载升级包，并移动到 SDDC Manager

[https://docs.vmware.com/en/VMware-Cloud-Foundation/5.0/vcf-lifecycle/GUID-1670629D-ABAC-4349-9C8F-CECCF370DB5E.html#GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0__GUID-FB0AE639-2862-4A0C-BBBF-072D03267D49](https://docs.vmware.com/en/VMware-Cloud-Foundation/5.0/vcf-lifecycle/GUID-1670629D-ABAC-4349-9C8F-CECCF370DB5E.html#GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0__GUID-FB0AE639-2862-4A0C-BBBF-072D03267D49)

下面的截图展示了升级计划（Upgrade Plan）、目标版本 BOM，以及各组件逐步更新的路径。

![](img_001.webp)

![](img_002.webp)

**管理域升级准备**：对 SDDC Manager、vCenter、NSX Manager 等所有组件进行基于文件的备份。除此之外，你也可以对这些组件制作冷快照。

**升级计划步骤**：登录 SDDC Manager UI，确保 SDDC Manager 已连接到 VMware Online Depot，这样 SDDC Manager 才能下载所有需要的升级包。

![](img_003.webp)

成功连接在线 depot 后，在 Life Cycle Manager 下就能看到可供下载的升级包。

![](img_004.webp)

在 SDDC Manager UI 中，导航到 Workload Domain 并选择 Management Domain。在 Update/Patches 下执行 Prechecks。这会针对升级执行一次整体环境健康/要求检查，并报告任何偏差或错误。

![](img_005.webp)

![](img_006.webp)

对失败的组件应用所有必要的修复措施，并确保在开始升级前环境无错误。一切就绪后，就可以开始第一步：升级 SDDC Manager。
**SDDC Manager UI > Workload Domain > Update/Patches > 向下滚动到 Available Updates。**
SDDC Manager 会显示当前版本（此例中为 4.5.0）所有可能的更新选项，展开列表并选择 5.0.0.0。

![](img_007.webp)

点击 UPDATE NOW 选项以启动 SDDC Manager 升级，启动后可能需要 3-5 分钟才开始处理，随后会在同一界面中看到如下状态页。

![](img_008.webp)

在同一界面的右上角点击 Update Activity，查看 SDDC Manager 升级的详细进度。

![](img_009.webp)

SDDC Manager 升级可能需要 30-40 分钟完成，进度状态也可以在 SDDC Manager 的近期任务（recent tasks）中跟踪。

![](img_010.webp)

![](img_011.webp)

SDDC Manager 升级完成后，检查 **Plan Upgrade**，这里会显示接下来可用的升级组件和需要执行的任务。

![](img_012.webp)

![](img_013.webp)

**下一步：SDDC Manager 配置漂移（Config Drift）**：SDDC Manager UI > Workload Domain > Update/Patches > 在 Available Updates 下 > 选择下一个可下载的升级包，这将下载 Config drift pack。

![](img_014.webp)

![](img_015.webp)

![](img_016.webp)

**SDDC Manager 配置漂移已完成，现在 SDDC Manager 已完全升级到 5.0.0.0 版本。**

![](img_017.webp)

现在在 Available Updates 下可以看到，Bundles applied 显示 5 个中已应用 2 个。

![](img_018.webp)

![](img_019.webp)

**下一步：NSX Manager 升级**：开始下载 NSX 升级包，准备进行下一步升级。

![](img_020.webp)

![](img_021.webp)

选择 **UPDATE NOW**，此环境中没有部署 Edge，因此使用默认选项继续。

![](img_022.webp)

![](img_023.webp)

![](img_024.webp)

点击 VIEW STATUS 查看当前更新进度。

![](img_025.webp)

![](img_026.webp)

我们也可以在 **NSX Manager UI > Upgrade** 中跟踪进度

![](img_027.webp)

升级完成后，在 NSX UI 和 SDDC UI 中都可以看到结果。

![](img_028.webp)

点击右上角的 View Update Activity，它会提供升级过程中每一步操作的详细信息。如果升级失败，这很有用，可以追踪是在哪个阶段失败的。

![](img_029.webp)

![](img_030.webp)

**下一步：vCenter 升级**

![](img_031.webp)

![](img_032.webp)

点击 Update Now 后，会弹出窗口，要求为新 vCenter 提供一个临时 IP。
注意：vCenter 升级完成后，新版本会继续使用旧 vCenter 的 IP。

![](img_033.webp)

![](img_034.webp)

**vCenter 升级成功。**

![](img_035.webp)

**下一步：vSphere 升级。**

![](img_036.webp)

![](img_037.webp)

![](img_038.webp)

![](img_039.webp)

进度也可以在 vCenter 的近期任务中跟踪。

![](img_040.webp)

现在 ESXi 主机的升级已成功完成。

现在管理域的所有组件都已升级到 BOM 版本 5.0.0.0，请执行一次 SOS 健康检查，然后按照相同的流程升级工作负载域集群。

![](img_041.webp)
