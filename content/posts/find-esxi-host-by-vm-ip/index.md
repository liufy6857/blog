---
title: "VMware环境中根据虚拟机IP找寻所在ESXi主机"
date: 2024-12-25T15:43:23
lastmod: 2024-12-25T15:44:15
categories:
  - "virtualization"
tags: ["虚拟化", "IP", "Mac", "python", "虚拟机"]
params:
  original_url: "https://omom.cc:4433/?p=4027"
aliases:
  - "/posts/vmware环境中根据虚拟机ip找寻所在esxi主机/"
---
在VMware vSphere虚拟环境中我们有时需要找寻某IP所在的虚拟机及ESXi宿主机。若VMware虚拟机安装了VMware tools, 则可以通过API直接查找该IP所在位置，但我们的环境中并不是所有的虚拟机都已安装，因而我们只能通过MAC地址来查找。

假设目标IP为10.95.48.11，首先我们从与目标IP位于相同二层网络内的虚拟机上获取10.95.48.11对应的MAC地址:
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
获取到MAC地址为```00:0c:29:26:18:c8```。

若是环境中ESXi主机较少，可以通过SSH直接登录ESXi主机挨个进行查找。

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
每台虚拟机目录中的vmx文件中存储了系统为虚拟网卡生成的MAC地址，如:
```powershell
ethernet0.generatedAddress = &quot;00:0c:29:26:18:c8&quot;
ethernet0.generatedAddressOffset = &quot;0&quot;
```
我们可以从vmx文件中搜索MAC地址，找到相应的虚拟机，如:
```powershell
[root@esxi-01:/vmfs/volumes/595b7497-d8849df8-8d7c-6c92bf585d10] find . -name &#039;*.vmx&#039; | xargs grep &#039;00:0c:29:26:18:c8&#039;./dev01-10.95.48.11/dev01-10.95.48.11.vmx:ethernet0.generatedAddress = &quot;00:0c:29:26:18:c8”
```
若是环境中ESXi主机非常多，一台一台搜索非常低效，我们可以基于VMware官方提供的SDK来编写程序来找到相应的MAC地址。

```python
#!/usr/bin/env python
import atexit

from pyVim import connect
from pyVmomi import vmodl
from pyVmomi import vim

def print_vm_info(virtual_machine):
    for device in virtual_machine.config.hardware.device:
        if (device.key &gt;= 4000) and (device.key &lt; 5000):
            if device.macAddress == &#039;00:0c:29:26:18:c8&#039;:
                print(&#039;device.macAddress==&#039;, device.macAddress)

                summary = virtual_machine.summary
                print(&quot;Name       : &quot;, summary.config.name)
                print(&quot;Template   : &quot;, summary.config.template)
                print(&quot;Path       : &quot;, summary.config.vmPathName)
                print(&quot;Guest      : &quot;, summary.config.guestFullName)
                print(&quot;Host       : &quot;, summary.runtime.host.name)

def main():
    try:
        service_instance = connect.SmartConnect(host=&quot;10.10.10.10&quot;,
                                                user=&quot;administrator@vsphere.local&quot;,
                                                pwd=&quot;123456&quot;,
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
        print(&quot;Caught vmodl fault : &quot; + error.msg)
        return -1

    return 0

# Start program
if __name__ == &quot;__main__&quot;:
    main()
```
虚拟机的设备key值位于4000-5000表示网络设备，我们在网络设备的属性中查找MAC信息。程序中的连接信息可以是ESXi主机信息，也可以是vCenter信息。直接连接vCenter则可以将环境中所有ESXi主机全部搜索完, 避免一台一台主机搜索。

程序的执行结果，如下:
```powershell
[root@vagrant-centos65 samples]# python get_vm_from_mac.py 
(&#039;device.macAddress==&#039;, &#039;00:0c:29:26:18:c8&#039;)
(&#039;Name       : &#039;, &#039;dev01-10.95.48.11&#039;)
(&#039;Template   : &#039;, False)
(&#039;Path       : &#039;, &#039;[datastore1] dev01-10.95.48.11/dev01-10.95.48.11.vmx&#039;)
(&#039;Guest      : &#039;, &#039;CentOS 4/5/6/7 (64-bit)&#039;)
(&#039;Host       : &#039;, ‘esxi-01’)
```
