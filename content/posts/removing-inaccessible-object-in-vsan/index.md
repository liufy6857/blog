---
title: "在 vSAN 中移除不可访问的对象"
date: 2024-04-18T16:06:58Z
lastmod: 2024-04-18T16:06:58Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以通过以下链接访问并探索 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在实验环境中多次重启主机期间，vCLS 虚拟机变成了不可访问状态。虽然系统已经创建了一个新的虚拟机，但旧对象仍然存在于 vSAN 中。我在虚拟对象中看到了这些不可访问的对象。

![图片](img_001.webp)

在这篇博文中，我想向大家展示如何在 vSAN 中删除此类不可访问的对象。<strong>请务必先确认这些对象，并确保它们已不再需要且可以安全删除。</strong>

1- 打开与 vCenter 的 SSH 会话，并在命令行中输入命令“<strong>rvc localhost</strong>”。

2- 使用“cd”导航到要删除不可访问对象的 vSAN 集群，并在每一步中使用“ls”列出内容，如下所示：

![图片](img_002.webp)

3- 使用命令“vsan.check_state -r”验证 vSAN 对象的状态。该检查包含三个步骤：

- 检查不可访问的 vSAN 对象，
- 验证无效或不可访问的虚拟机，以及
- 检查 VC/hostd/vmx 不同步的虚拟机。

在此检查期间（如下方截图所示），有四个不可访问的对象，其 UUID 与 vSphere Client 中“虚拟对象”里列出的 UUID 相同。

![图片](img_003.webp)

4- 要删除它们，请打开与集群中任意 ESXi 主机的 SSH 会话，并使用以下命令：‘/usr/lib/vmware/osfs/bin/objtool delete -u UUID -f’，将 UUID 替换为您要删除的对象 UUID。

![图片](img_004.webp)

5- 在删除所有不可访问的对象并再次运行 vSAN 检查后，您应该不会再看到任何不可访问的对象。

![图片](img_005.webp)

6- 如果返回 vSphere Client 并检查虚拟对象，不可访问的对象均已被删除，所有对象均处于正常健康状态。

![图片](img_006.webp)
