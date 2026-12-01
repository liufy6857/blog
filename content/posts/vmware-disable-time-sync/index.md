---
title: "在 VMware 中完全禁用时间同步"
date: 2023-07-17T14:46:13
categories:
  - "virtualization"
tags: ["虚拟化", "ntp", "vsphere", "时间", "虚拟机"]
params:
  original_url: "https://omom.cc:4433/?p=2984"
aliases:
  - "/posts/在-vmware-中完全禁用时间同步/"
---
即使您已取消选中 VMware Tools 中的时间同步复选框，同步仍可能发生。特别是当执行某些操作时，例如断电/开机、挂起/恢复、快照处理等，仍会发生时间同步。

要完成禁用时间同步，即使在上述事件期间，也必须向 VMware VM 配置添加其他参数。有两种方法可以做到这一点。

请注意，您需要先关闭计算机电源，然后才能执行这些更改。

# 编辑 .vmx 文件并直接添加参数
使用文本编辑器直接编辑 .vmx 文件，并添加所需的参数：
```c
tools.syncTime = &quot;0&quot;
time.synchronize.continue = &quot;0&quot;
time.synchronize.restore = &quot;0&quot;
time.synchronize.resume.disk = &quot;0&quot;
time.synchronize.shrink = &quot;0&quot;
time.synchronize.tools.startup = &quot;0&quot;
time.synchronize.tools.enable = &quot;0&quot;
time.synchronize.resume.host = &quot;0&quot;
```
请注意，0 表示“禁用”，1 表示“已启用;”。
> 对于 GSX、VMware Fusion 和 VMware Workstation 用户，您需要将 0 和 1 替换为 FALSE 和 TRUE！

# 使用 vSphere Client
对于 ESX 和 ESXi，可以使用 vSphere 客户端添加参数。

关闭计算机电源，然后编辑 VM 的设置。在“选项”选项卡上，查找“常规”（在“高级”下）。单击“配置参数”按钮，然后开始添加行：
![](img_001.png)
请注意，参数 tools.syncTime 将在您添加并单击“确定”后立即消失。这是正常的，.vmx文件将包含参数作为tools.syncTime = “FALSE”
