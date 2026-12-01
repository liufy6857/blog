---
title: "查看NBU得AIR复制以及取消"
date: 2025-11-06T10:44:33
lastmod: 2025-11-07T13:48:39
categories:
  - "storage"
tags: ["备份", "air", "NBU", "slp"]
params:
  original_url: "https://omom.cc:4433/?p=4396"
aliases:
  - "/posts/查看nbu得air复制以及取消/"
---
查看NBU当前的air复制，或者air复制失败后取消一直尝试air复制
```bash
-bash-4.2# nbstlutil stlilist -image_incomplete  #查看命令

V7.6.0 I NKGINFSP0001.Aosmith.global_1754524718 RDC_2W_CEP_2W 2
V7.6.0 C *Remote*Master*:RDC_2W_CEP_2W 1

-bash-4.2# nbstlutil cancel -lifecycle RDC_2W_CEP_2W   #取消命令
Canceling these images will cause some or all of the images to be expired. Do you want to see the list of images that will be expired? (y/n):y
        1. NKGINFSP0001.Aosmith.global_1754524718, copy number = 1, slp = RDC_2W_CEP_2W, slp version = 3, will be expired in 45 hours
        2. NKGINFSP0001.Aosmith.global_1754524718, copy number = 102, slp = RDC_2W_CEP_2W, slp version = 3, will be expired immediately
Canceling these images will cause some or all of the images to be expired. Do you want to proceed with the cancellation? (y/n):y
2 image copies have been canceled s

-bash-4.2# nbstlutil stlilist -image_incomplete   #再次查看
No images or lifecycles matching criteria found.
```
