---
title: "使用Docker部署一个用于照片、视频去重工具，全部NAS可用"
date: 2025-01-23T11:08:35
categories:
  - "cloud-native"
tags: ["群晖", "Docker", "NAS", "去重", "图片", "视频"]
params:
  original_url: "https://omom.cc:4433/?p=4150"
aliases:
  - "/posts/使用docker部署一个用于照片-视频去重工具-全部nas可用/"
---
>Video Duplicate Finder 是一款跨平台软件，可根据相似性在硬盘上查找重复的视频（和图像）文件。这意味着与其他重复查找器不同，这个查找器还可以找到具有不同分辨率、帧速率甚至带水印的重复项。

![](img_001.png)
# 系统部署
1、docker-compose代码
以下是全平台通用的compose代码，唯一需要修改的就是volumes处，左侧的NAS路径。
```yaml
version: &#039;3&#039;
services:
  video-duplicate-finder:
    image: jlesage/video-duplicate-finder
    ports:
      - &quot;5800:5800&quot;
    volumes:
      # 容器本身持久化存储路径
      - /volume1/docker/video-duplicate-finder:/config
      # 左侧填写需要去重处的NAS真实路径，比如/volume1/home/xxx/photos
      - /volume1/home/xxx/photos:/storage
    environment:
      - TZ=Aisa/Shanghai
    restart: always
```
# 各NAS部署方法
群晖：打开Container Manager，选择项目，点击新建，选择路径，点击下一步。
![](img_002.png)
威联通：打开Container Station，选择【应用程序】，点击【创建】，将代码复制进去，点击验证后部署即可。威联通记得把代码里的version版本改成3。
![](img_003.png)
铁威马：打开Docker Manager，选择【项目】，点击【+】，选择文件路径以后，填入代码。
![](img_004.png)
绿联：打开docker应用，选择【项目】，取一个名字，然后复制代码进去。
![](img_005.png)
# 系统体验
打开项目地址【NAS ip:5800】 首先选择Setting进行对比设置。
![](img_006.png)
左侧的勾选选项，分别是：

```txt

Ignore Read Only Folders：忽略只读文件夹
Include Sub Directories：包含子目录
Include Images：包含图像
Generate Preview Images：生成预览图像
Exclude Reparse Points：排除重解析点
Exclude Hard Links：排除硬链接
Extended FFTools Logging：扩展的 FF 工具日志记录
Always retry failed sampling：始终重试采样失败的任务
Auto backup scan results：自动备份扫描结果
Use native Ffmpeg binding：使用原生 FFmpeg 绑定
Ignore Black Pixels：忽略黑色像素
Ignore White Pixels：忽略白色像素
Compare Horizontally Flipped：比较水平翻转的图像
Save results on exit：退出时保存结果
Scan against non-existing files：针对不存在的文件进行扫描
Scan against entire database：针对整个数据库进行扫描
```
右侧的数值选项，分别是：

```txt
Percent：差异百分比
Duration Difference：时长差异
Thumbnails：缩略图
Max Degree Of Parallelism：最大并行度
Custom FF Arguments：自定义 FF 参数
Hardware Acceleration: More Info：硬件加速：更多信息
Custom Commands：自定义命令
OpenItemInFolder：在文件夹中打开项目
Custom Database Folder：自定义数据库文件夹
```

点击Files，可以设置文件大小、包含路径、排除路径。
![](img_007.png)

识别的速度根据CPU不同有所差异
![](img_008.png)
我们可以自动选择照片删除，自动选择类型包括：100%相同，除了体积100%相同，最差品质，按时间，自定义选择。此外，我们还可以将扫描结果导出、导入，下次使用。
![](img_009.png)
