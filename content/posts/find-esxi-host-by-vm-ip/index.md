---
title: "VMware环境中根据虚拟机IP找寻所在ESXi主机"
date: 2024-12-25T15:43:23
lastmod: 2024-12-25T15:44:15
categories:
  - "virtualization"
tags: ["虚拟化", "IP", "Mac", "虚拟机"]
params:
aliases:
  - "/posts/vmware环境中根据虚拟机ip找寻所在esxi主机/"
---
## 获取目标虚拟机的 MAC 地址

在 VMware vSphere 虚拟环境中我们有时需要找寻某 IP 所在的虚拟机及 ESXi 宿主机。若 VMware 虚拟机安装了 VMware tools, 则可以通过 API 直接查找该 IP 所在位置，但我们的环境中并不是所有的虚拟机都已安装，因而我们只能通过 MAC 地址来查找。

假设目标 IP 为 `10.95.48.11`，首先我们从与目标 IP 位于相同二层网络内的虚拟机上获取 `10.95.48.11` 对应的 MAC 地址:
```powershell
[root@localhost ~]# ping 10.95.48.11 -c 2
PING 10.95.48.11 (10.95.48.11) 56(84) bytes of data.
64 bytes from 10.95.48.11: icmp_seq=1 ttl=64 time=0.141 ms
64 bytes from 10.95.48.11: icmp_seq=2 ttl=64 time=0.137 ms

--- 10.95.48.11 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 999ms
rtt min/avg/max/mdev = 0.137/0.139/0.141/0.002 ms
[root@localhost ~]# ip neighbor |grep 10.95.48.11
10.95.48.11 dev eth0 lladdr 00:0c:29:26:18:c8 REACHABLE
```
获取到 MAC 地址为 `00:0c:29:26:18:c8`。

## 通过 SSH 登录 ESXi 主机查找

若是环境中 ESXi 主机较少，可以通过 SSH 直接登录 ESXi 主机挨个进行查找。

首先进入虚拟机的存储目录，不同环境中数据存储的名字可能不同:
```powershell
cd /vmfs/volumes/datastore1/
```
该目录存储的是各个虚拟机的相关文件，一个虚拟机对应一个目录，如:
```powershell
[root@esxi-01:/vmfs/volumes/595b7497-d8849df8-8d7c-6c92bf585d10] ls -l
total 176
drwxr-xr-x    1 root     root           420 Sep 14 02:30 centos-68
drwxr-xr-x    1 root     root          1820 Oct  9 09:55 dev01-10.95.48.11
drwxr-xr-x    1 root     root          3080 Sep 14 03:37 dev02-10.95.48.12
```
每台虚拟机目录中的 vmx 文件中存储了系统为虚拟网卡生成的 MAC 地址，如:
```powershell
ethernet0.generatedAddress = "00:0c:29:26:18:c8"
ethernet0.generatedAddressOffset = "0"
```
我们可以从 vmx 文件中搜索 MAC 地址，找到相应的虚拟机，如:
```powershell
[root@esxi-01:/vmfs/volumes/595b7497-d8849df8-8d7c-6c92bf585d10] find . -name '*.vmx' | xargs grep '00:0c:29:26:18:c8'./dev01-10.95.48.11/dev01-10.95.48.11.vmx:ethernet0.generatedAddress = "00:0c:29:26:18:c8”
```
## 使用 SDK 编写程序查找

若是环境中 ESXi 主机非常多，一台一台搜索非常低效，我们可以基于 VMware 官方提供的 SDK 来编写程序来找到相应的 MAC 地址。

```python
#!/usr/bin/env python
import atexit

from pyVim import connect
from pyVmomi import vmodl
from pyVmomi import vim

def print_vm_info(virtual_machine):
    for device in virtual_machine.config.hardware.device:
        if (device.key >= 4000) and (device.key < 5000):
            if device.macAddress == '00:0c:29:26:18:c8':
                print('device.macAddress==', device.macAddress)

                summary = virtual_machine.summary
                print("Name       : ", summary.config.name)
                print("Template   : ", summary.config.template)
                print("Path       : ", summary.config.vmPathName)
                print("Guest      : ", summary.config.guestFullName)
                print("Host       : ", summary.runtime.host.name)

def main():
    try:
        service_instance = connect.SmartConnect(host="10.10.10.10",
                                                user="administrator@vsphere.local",
                                                pwd="123456",
                                                port=443)

        atexit.register(connect.Disconnect, service_instance)

        content = service_instance.RetrieveContent()

        container = content.rootFolder  # starting point to look into
        viewType = [vim.VirtualMachine]  # object types to look for
        recursive = True  # whether we should look into it recursively
        containerView = content.viewManager.CreateContainerView(
            container, viewType, recursive)

        children = containerView.view
        for child in children:
            print_vm_info(child)

    except vmodl.MethodFault as error:
        print("Caught vmodl fault : " + error.msg)
        return -1

    return 0

# Start program
if __name__ == "__main__":
    main()
```
虚拟机的设备 key 值位于 4000-5000 表示网络设备，我们在网络设备的属性中查找 MAC 信息。程序中的连接信息可以是 ESXi 主机信息，也可以是 vCenter 信息。直接连接 vCenter 则可以将环境中所有 ESXi 主机全部搜索完, 避免一台一台主机搜索。

程序的执行结果，如下:
```powershell
[root@vagrant-centos65 samples]# python get_vm_from_mac.py
('device.macAddress==', '00:0c:29:26:18:c8')
('Name       : ', 'dev01-10.95.48.11')
('Template   : ', False)
('Path       : ', '[datastore1] dev01-10.95.48.11/dev01-10.95.48.11.vmx')
('Guest      : ', 'CentOS 4/5/6/7 (64-bit)')
('Host       : ', ‘esxi-01’)
```
