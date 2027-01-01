---
title: "【VMware VCF】删除 SDDC Manager 中的失败任务。"
date: 2024-09-05T16:19:00+08:00
lastmod: 2024-09-08T13:42:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "VCF", "SDDC Manager", "虚拟化"]
---

VMware Cloud Foundation 中执行某些任务的时候，也许会因为配置错误或者环境原因导致子任务失败进而导致整个任务失败，你可以通过修正后重新启动该任务使其执行成功，不过有些任务可能不支持你重新启动。最终，这些失败的任务会一直显示在 SDDC Manager 任务视图当中，如下图所示。

![图片](img_001.webp)

这对于一个具有强迫症的人来说（比如我），是绝对不能容忍的，必须给它安排地整整齐齐！所以，下面就来告诉大家如何去删除 SDDC Manager 中的失败任务，并让视图保持干净的状态。

首先，需要获取到失败任务的 ID。通过点击某个失败的任务并进入到子任务中，可以在浏览器的地址栏中找到该任务 ID，如下图所示。

![图片](img_002.webp)

通过 SSH 登录到 SDDC Manager 并切换至 root 用户，使用下面的 cURL 命令执行删除操作。

```bash
curl -X DELETE http://localhost/tasks/registrations/{任务 ID}
```

![图片](img_003.webp)

再次刷新 SDDC Manager UI，可以发现刚才那个失败的任务已经不在了。

![图片](img_004.webp)

使用相同的方式删除其他失败任务后，即可得到一个干净的任务视图。

![图片](img_005.webp)
