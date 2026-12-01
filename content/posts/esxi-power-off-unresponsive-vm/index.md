---
title: "在 ESXi 主机上关闭无响应的虚拟机电源"
date: 2021-11-11T14:43:02
lastmod: 2021-11-11T14:49:11
categories:
  - "virtualization"
tags: ["虚拟化", "关机", "关闭电源", "无响应", "死机", "虚拟机"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2153"
aliases:
  - "/posts/在-esxi-主机上关闭无响应的虚拟机电源/"
---
如果从 vSphere Web Client 或 Host Client 关闭虚拟机电源不起作用，则必须使用命令行方法。
 
- 确定虚拟机的位置
- 确定虚拟机运行所在的主机。在 vCenter Web Client 中查看时，此信息在虚拟机的摘要选项卡中。

# 使用 ESXi 命令行
1. 使用 SSH 以 root 身份登录到 ESXi。
2. 通过运行以下命令获取所有已注册虚拟机的列表，由其 VMID 和显示名称标识：
```C
vim-cmd vmsvc/getallvms
```

![vim-cmd](/blog/images/2021/11/11/rtaImageeidka0f4000000qAMNfeoid00Nf400000Tyi5Crefid0EMf4000001l0CN.png)
3. 记下受影响的虚拟机 ID VMID
4. 通过运行以下命令获取虚拟机当前的状态：
```C
vim-cmd vmsvc/power.getstate VMID
```
![](/blog/images/2021/11/11/rtaImageeidka0f4000000qAMNfeoid00Nf400000Tyi5Crefid0EMf4000001l0CS.png)

5. 通过运行以下命令检查受影响的虚拟机上是否有挂起的任务阻止了机器开机：
```C
vim-cmd vmsvc/get.tasklist VMID
```

```c
(ManagedObjectReference) [
&#039;vim.Task:haTask-2-vim.VirtualMachine.createSnapshot-182550283&#039;,
&#039;vim.Task:haTask-2-vim.VirtualMachine.consolidateDisks-182550274&#039;
]
```
6. 运行 `vim-cmd vimsvc/task_info task_id` 命令查看任务的更多信息。
例如使用第 5 步中数据：

```c

vim-cmd vimsvc/task_info haTask-2-vim.VirtualMachine.createSnapshot-182550283
 
vim.TaskInfo) {
dynamicType = &lt;unset&gt;,
key = &quot;haTask-2-vim.VirtualMachine.createSnapshot-182550283&quot;,
task = &#039;vim.Task:haTask-2-vim.VirtualMachine.createSnapshot-182550283&#039;,
description = (vmodl.LocalizableMessage) null,
name = &quot;vim.VirtualMachine.createSnapshot&quot;,
descriptionId = &quot;VirtualMachine.createSnapshot&quot;,
entity = &#039;vim.VirtualMachine:2&#039;,
entityName = &quot;VMware vCenter Server Appliance5-1&quot;,
state = &quot;running&quot;,
cancelled = false,
cancelable = false,
error = (vmodl.MethodFault) null,
result = &lt;unset&gt;,
progress = 50,
reason = (vim.TaskReasonUser) {
dynamicType = &lt;unset&gt;,
userName = &quot;vpxuser&quot;,
},
queueTime = &quot;2014-11-09T17:49:01.171933Z&quot;,
startTime = &quot;2014-11-09T17:49:01.175521Z&quot;,
completeTime = &lt;unset&gt;,
eventChainId = 182550283,
changeTag = &lt;unset&gt;,
parentTaskKey = &lt;unset&gt;,
rootTaskKey = &lt;unset&gt;,
}
```
7. 任务挂起，需要取消，使用如下命令：
```C
vim-cmd vimsvc/task_cancel task_id
```

> 注意：并非所有任务都可以取消。例如在上面的示例中，可以看到快照任务的可取消标志设置为 false (cancelable = false)。

8. 使用在步骤 3 中找到的 VMID 并运行以下命令关闭虚拟机：
```C
vim-cmd vmsvc/power.shutdown VMID
```

> 注意：如果虚拟机无法关闭，请运行以下命令：:

`vim-cmd vmsvc/power.off VMID`
![](/blog/images/2021/11/11/rtaImageeidka0f4000000qAMNfeoid00Nf400000Tyi5Crefid0EMf4000001l0CX.png)
# 使用 ESXi esxcli 命令

1. 使用 SSH 以 root 身份登录到 ESXi。
2. 通过运行以下命令获取正在运行的虚拟机列表，由其 World ID 和显示名称标识：
```C
esxcli vm process list
```
![](/blog/images/2021/11/11/rtaImageeidka0f4000000qAMNfeoid00Nf400000Tyi5Crefid0EMf4000001l0CI.png)
3. 记下无响应虚拟机的 World ID。例如，在第 3 步中，World ID 是 750434。
4. 通过运行以下命令之一关闭列表中的虚拟机：

```c
esxcli vm process kill -t=soft -w=WorldID
esxcli vm process kill -t=hard -w=WorldID
esxcli vm process kill -t=force -w=WorldID
```
> 注意：这些命令提供了虚拟机强制停止的不同级别的：

- Soft 是最安全的
- Hard 是立即关闭
- Force 是最后的手段
