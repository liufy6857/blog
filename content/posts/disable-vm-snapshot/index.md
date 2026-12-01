---
title: "禁用虚拟机创建快照"
date: 2021-12-15T17:39:43
categories:
  - "network"
tags: ["虚拟化", "NSX", "vCenter", "快照", "虚拟机"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2172"
aliases:
  - "/posts/禁用虚拟机创建快照/"
---
因为VMware的有些角色不支持快照回滚方式，回滚会对环境造成不可修复的问题，可以使用以下方式禁用虚拟机创建快照。

1. 在 vSphere Client 中找到设备虚拟机。
2. 关闭虚拟机电源。
3. 右键单击虚拟机，然后选择编辑设置。
4. 单击虚拟机选项选项卡，然后展开高级。
5.在配置参数字段中，单击编辑配置...。
6. 在配置参数窗口中，单击添加配置参数。
7. 输入以下内容：
 - 在“名称”中，输入 snapshot.MaxSnapshots。
 - 在“值”中，输入 0。
8. 单击确定保存更改。
9. 重新打开虚拟机电源。

>建议对不支持快照的角色进行快照禁用比如开启了VCHA后的vCenter或者NSX Manager、Edge、全局管理器.
