---
title: "关闭 VMware Converter Standalone的SSL传输提高P2V的性能"
date: 2023-07-14T15:19:15
lastmod: 2023-07-14T15:21:54
categories:
  - "virtualization"
tags: ["虚拟化", "P2V", "V2V", "vCenter", "迁移"]
params:
  original_url: "https://omom.cc:4433/?p=2962"
aliases:
  - "/posts/关闭-vmware-converter-standalone的ssl传输提高p2v的性能/"
---
默认情况下，VMware vCenter Converter Standalone 5.x 和 6.0 默认 Converter Worker 使用 SSL 加密数据流。加密通信可提高安全性，但可能会降低性能。
要对 Converter Worker 禁用 SSL 加密，请执行以下操作：

1. 备份 converter-worker.xml 文件。默认情况下，此文件的位置如下：

```cmd
- Windows 7/Server 2008 及更高版本 – C:\ProgramData\VMware\VMware vCenter Converter Standalone
- Windows Vista、XP 和 2003 Server – %ALLUSERSPROFILE%\VMware\VMware vCenter Converter Standalone
- 在较早的 Windows 版本中 – %ALLUSERSPROFILE%\Application Data\VMware\VMware vCenter Converter Standalone
```

2. 使用文本编辑器打开 `converter-worker.xml`文件。
3. 找到标记对 `<useSsl></useSsl>`。它位于 `<nfc>` 标记内，值为 `true`。
4. 将该值更改为 `false`。
5. 保存并关闭该文件。
6. 在计算机上重新启动 VMware vCenter Converter Standalone Worker 服务。
