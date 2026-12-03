---
title: "VCSA 7.0更新证书"
date: 2023-05-09T09:22:48
categories:
  - "security"
tags: ["虚拟化", "SSL", "vCenter", "vcsa", "证书"]
params:
aliases:
  - "/posts/vcsa-7-0更新证书/"
---
以前 vcenter 老版本证书时间很久，后来应该是 6.5 的时候证书只有 2 年了，所以要记得更新证书，没过期的时候可以在 vcsa 图形界面里点，如果过期了只能通过命令行来更新证书。
## 参考文档
VCSA 6.5.x，6.7.x 或 vCenter Server 7.0.x 中的”签名证书无效”错误 （76719）
https://kb.vmware.com/s/article/76719
如何使用自签名 VMCA 来重新生成 vSphere 6.x 证书 (2112283)
https://kb.vmware.com/s/article/2112283?lang=zh_cn
## 执行 kb76719
首先下载 kb76719 中的脚本 `fixsts.sh` 上传到 `/tmp` 目录
```c
cd /tmp
chmod +x fixsts.sh
./fixsts.sh
```

会出现如下的成功字样
![](img_001.webp)
重启服务，然后看看能不能登录
`service-control –stop –all`
`service-control –start –all`
如果还不行继续运行后面的 kb2112283 的继续更新其他证书

## 执行 kb2112283
查询下其他证书过期情况
```c
for i in $(/usr/lib/vmware-vmafd/bin/vecs-cli store list); do echo STORE $i; /usr/lib/vmware-vmafd/bin/vecs-cli entry list –store $i –text | egrep “Alias|Not After”; done
```
然后会发现还有其他证书也过期了也要继续更新
直接执行下面命令
`/usr/lib/vmware-vmca/bin/certificate-manager`
![](img_002.webp)
选择选项 8 进行操作，重置所有证书
根据提示，在「Hostname」输入 VCSA 的 FQDN，在 VMCA Name 输入与 Hostname 相同的值（如果是以 ip 部署的 vc，请输入 ip 地址）。
> 注：一开始其他都是默认，比如 us，ca 之类的，ip 也是先默认，然后到了 Hostname 和 VMCA 如果你是用了 FQDN，那就用你的域名，否则就是输入 IP，这 2 个一定要一致。

执行完成后，会出现下图自动替换证书，并且启动 VC，完成之后就可以登录 VC 了。
![](img_003.webp)
