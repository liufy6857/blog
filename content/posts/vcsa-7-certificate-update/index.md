---
title: "VCSA 7.0更新证书"
date: 2023-05-09T09:22:48
categories:
  - "security"
tags: ["虚拟化", "SSL", "vCenter", "vcsa", "证书"]
params:
  original_url: "https://omom.cc:4433/?p=2700"
aliases:
  - "/posts/vcsa-7-0更新证书/"
---
以前vcenter老版本证书时间很久，后来应该是6.5的时候证书只有2年了，所以要记得更新证书，没过期的时候可以在vcsa图形界面里点，如果过期了只能通过命令行来更新证书。
## 参考文档：
VCSA 6.5.x，6.7.x 或 vCenter Server 7.0.x 中的”签名证书无效”错误 （76719）
https://kb.vmware.com/s/article/76719
如何使用自签名 VMCA 来重新生成 vSphere 6.x 证书 (2112283)
https://kb.vmware.com/s/article/2112283?lang=zh_cn
## 执行kb76719
首先下载kb76719 中的脚本fixsts.sh上传到/tmp目录
```c
cd /tmp
chmod +x fixsts.sh
./fixsts.sh
```

会出现如下的成功字样
![](img_001.jpg)
重启服务，然后看看能不能登录
`service-control –stop –all`
`service-control –start –all`
如果还不行继续运行后面的kb2112283的继续更新其他证书

## 执行kb2112283
查询下其他证书过期情况
```c
for i in $(/usr/lib/vmware-vmafd/bin/vecs-cli store list); do echo STORE $i; /usr/lib/vmware-vmafd/bin/vecs-cli entry list –store $i –text | egrep “Alias|Not After”; done
```
然后会发现还有其他证书也过期了也要继续更新
直接执行下面命令
`/usr/lib/vmware-vmca/bin/certificate-manager`
![](img_002.jpg)
选择选项 8 进行操作，重置所有证书
根据提示，在「Hostname」输入VCSA的FQDN，在VMCA Name输入与Hostname相同的值（如果是以ip部署的vc，请输入ip地址）。
> 注：一开始其他都是默认，比如us，ca之类的，ip也是先默认，然后到了Hostname和VMCA如果你是用了FQDN，那就用你的域名，否则就是输入IP，这2个一定要一致。

执行完成后，会出现下图自动替换证书，并且启动VC，完成之后就可以登录VC了。
![](img_003.jpg)
