---
title: "无法从 vSphere with Tanzu 的订阅内容库中提取映像，并显示错误“发生常规系统错误：HTTP 请求错误：无法对主机 wp-content.vmware.com 的 SSL 证书进行身份验证"
date: 2024-07-24T16:14:09
categories:
  - "cloud-native"
tags: ["虚拟化", "Docker", "Tanzu", "tkg"]
params:
  original_url: "https://omom.cc:4433/?p=3852"
aliases:
  - "/posts/无法从-vsphere-with-tanzu-的订阅内容库中提取映像-并显示错误-发生常规系统错误-http-请求错误-无法对主机-wp-content-vmware-com-的-ssl-证书进行身份验证/"
---
![](img_001.png)
在vmop pod日志中看到
```c
2024-03-08T00:53:52.148847094Z stderr F E0308 00:53:52.148820 1 contentsource_controller.go:343] controllers/ContentSource &quot;msg&quot;=&quot;failed to difference images&quot; &quot;error&quot;=&quot;Error exporting file ubuntu-ova.ovf. Reason: HTTP request error: cannot authenticate SSL certificate for host wp-content.vmware.com.&quot;
```

这是由于 VMware 向 wp-content.vmware.com 推送的证书更改
由于这是使用已订阅的内容库，因此在证书更改后，它将不再信任任何已订阅的库。

需要重新接受证书
找到内容库
![](img_002.png)
找到 Tanzu订阅的内容库，右键单击该库，然后单击编辑。
![](img_003.png)
然后，在不进行任何更改的情况下，单击“确定”。在此之后，下面将出现一个红色横幅日志，单击“操作”以信任新证书。它将提示您信任新证书。击中 Ok 完成更改。
![](img_004.png)
在此之后，请等待 10-15 分钟，让 VMOP 自动将现在受信任的映像拉回 supervisor 集群。
