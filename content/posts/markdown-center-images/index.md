---
title: "Markdown添加图片并居中"
date: 2021-03-01T16:24:41
lastmod: 2023-04-14T14:48:12
categories:
  - "tools"
tags: ["其他", "markdown", "图片"]
params:
aliases:
  - "/posts/markdown添加图片并居中/"
---
## 方式一
```c
<center>
    <img style="border-radius: 0.3125em;
    box-shadow: 0 2px 4px 0 rgba(34,36,38,.12),0 2px 10px 0 rgba(34,36,38,.08);"
    src="这里输入图片地址">
    <br>
    <div style="color:orange; border-bottom: 1px solid #d9d9d9;
    display: inline-block;
    color: #999;
    padding: 2px;">这里输入题注</div>
</center>
```

效果图：
<center>
    <img style="border-radius: 0.3125em;
    box-shadow: 0 2px 4px 0 rgba(34,36,38,.12),0 2px 10px 0 rgba(34,36,38,.08);"
    src="markdown-e6-b7-bb-e5-8a-a0-e5-9b-be-e7-89-87-e5-b9-b6-e5-b1-85-e4-b8-ad_assets/img_001.webp">
    <br>
    <div style="color:orange; border-bottom: 1px solid #d9d9d9;
    display: inline-block;
    color: #999;
    padding: 2px;">这里输入题注</div>
</center>

------------

## 方式二
必须在`<center>`和`![]`中间隔开一行，否则不能正常识别，有的平台不需要。

```c
<center>

![](/blog/images/external/markdown-center-images-center.webp)
</center>
```
效果图：
<center>

![](img_001.webp)
</center>

------------
## 方式三
借助 html 标签`<div>`标签和`align`属性的支持

```c
<div align='center'>

![](img_001.webp)
</div>
```

