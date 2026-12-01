---
title: "Windows7签名问题无法安装VMware Tools解决方案"
date: 2021-12-25T12:36:32
lastmod: 2021-12-25T12:38:27
categories:
  - "security"
tags: ["系统", "虚拟化", "SHA1", "SHA2", "vmtools", "签名", "驱动"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2184"
aliases:
  - "/posts/windows7签名问题无法安装vmware-tools解决方案/"
---
签名错误无法安装VMware Tools
更新了VMware后想重新安装一下windows7发现VMware Tools无法安装提示以下错误。
1.签名问题
![](/blog/images/2021/12/25/sDCMYu.png)
2.系统无法自动安装
![](/blog/images/2021/12/25/kqvorE.png)
3.VMware Tools安装失败
![](/blog/images/2021/12/25/WZqkNB.png)
析查证：经过一系列的排除故障与查找错误以及问题最后发现最终导致问题的是微软更换了签名算法，导致了签名错误。
解决方法：
由于微软更新了驱动程序签名算法，2019年开始弃用SHA1，改用SHA2。最新的VMware Tools驱动程序大概是使用了SHA2算法，而Windows7只支持SHA1导致签名问题无法验证，需要下载安装补丁[KB4474419](https://www.catalog.update.microsoft.com/Search.aspx?q=4474419)来支持SHA2算法即可解决问题。
测试发现[KB3033929](https://www.microsoft.com/zh-CN/download/details.aspx?id=46148)也可以解决这个问题，安装Horizon View7.12或者7.13Agent失败也是需要安装这个补丁，参考[在Windows 7安装Horizon Agent 7.12和7.13失败的解决方法](/blog/posts/horizon-agent-7-12-13-install-fix/)
