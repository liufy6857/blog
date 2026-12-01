---
title: "在Esxi中对虚拟机禁用热添加\/热插拔"
date: 2020-06-08T03:32:22
lastmod: 2021-11-07T16:09:02
categories:
  - "virtualization"
tags: ["虚拟化"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=586"
aliases:
  - "/posts/在esxi中对虚拟机禁用热添加-热插拔/"
---
# 在Esxi中对虚拟机禁用热添加/热插拔

网卡和 SCSI 控制器显示为可移除设备。
与该虚拟硬件对应的“安全移除硬件”选项显示在 Windows 系统任务栏中。
如果正在使用 VMware View，您会注意到具有持久磁盘的 View 桌面正在断开连接。
您可以使用 vSphere Client 或通过编辑 .vmx 文件来禁用热插拔功能。

要使用 vSphere Client 禁用热插拔功能，请执行以下操作：

要通过编辑 .vmx 文件来禁用热插拔功能，请执行以下操作：

关闭虚拟机电源。

使用 SSH 客户端访问 ESXi/ESX 服务控制台。

在文本编辑器中打开虚拟机配置文件 (.vmx)。 默认位置为：

`/vmfs/volumes/<em>datastore_name</em>/<em>vm_name</em>/<em>vm_name</em>.vmx`

添加以下行：

`devices.hotplug = false`

注意： 此设置不影响热插拔 CPU/内存。

保存并关闭该文件。

打开虚拟机电源。

注意： 如果正在使用 VMware View，请先对父虚拟机执行上述过程之一，然后再执行以下步骤：

1. 创建父虚拟机的新快照：
2. 在 vSphere Client 中，右键单击父虚拟机，然后单击快照 > 生成快照。
3. 输入快照的名称和描述。
4. 单击确定。
5. 将受影响的池重组到此新快照中：
6. 在 View Manager 控制台中，选择并打开一个池。
7. 单击 View Composer > 重组，然后选择新生成的快照。
8. 单击下一步。
9. 配置调度和警告选项。
10. 单击下一步。
11. 检查确认信息。
12. 单击完成并验证重组操作是否成功完成。
13. 对所有受影响的池重复重组过程。


参考官方KB知识库
> https://kb.vmware.com/s/article/1012225?lang=zh_CN
