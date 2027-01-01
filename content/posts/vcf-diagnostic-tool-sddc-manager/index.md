---
title: "【VMware VCF】使用 VCF Diagnostic Tool 检查 SDDC Manager。"
date: 2024-12-07T13:47:00+08:00
lastmod: 2024-12-07T13:51:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC Manager", "虚拟化", "诊断"]
---

VCF Diagnostic Tool（VDT）是一个在 SDDC Manager 上运行的诊断工具，可以对系统的相关配置进行一系列检查，并针对已知的配置问题向用户报告 <strong>PASS/WARN/FAIL</strong> 结果，详见 [KB 94141](https://knowledge.broadcom.com/external/article?legacyId=94141)。该工具还有一个 vSphere 环境版本叫 vSphere Diagnostic Tool，现在更名为了 VCF Diagnostic Tool for vSphere，之前在这篇（[使用vSphere Diagnostic Tool（VDT）诊断工具检查vCenter Server。](/posts/vsphere-diagnostic-tool-vdt/)）文章介绍过它，详见 [KB 83896](https://knowledge.broadcom.com/external/article?legacyId=83896)。

注，有关更多内容和细节请查看上面提到的知识库文章，下面我将尝试使用该工具在 VCF 环境中对 SDDC Manager 组件执行配置检查。

1.将工具包上传至 SDDC Manager，切换至 root 用户并进入所在目录。

```bash
cd /home/vcf/
```

![图片](img_001.webp)

2.解压该工具包。

```bash
unzip vdt-v2.0.5-06_04_2024.zip
```

![图片](img_002.webp)

3.进入工具目录。

```bash
cd vdt-v2.0.5-06_04_2024/
```

![图片](img_003.webp)

4.查看命令帮助。

```bash
python vdt.py -h
```

![图片](img_004.webp)

5.检查 SDDC Manager。运行命令后，请输入 SSO 管理员用户的密码进行验证。

```bash
python vdt.py -p sddc_manager
```

![图片](img_005.webp)

6.若要检查 vCenter Server 组件，请将工具包上传至 vCenter Server 并使用 root 用户执行。

```bash
python vdt.py
```

![图片](img_006.webp)
