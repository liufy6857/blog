---
title: "在WordPress网站上添加图片点击放大效果"
date: 2022-12-06T20:43:31
lastmod: 2023-04-13T16:54:43
categories:
  - "tools"
tags: ["建站", "图片"]
params:
aliases:
  - "/posts/在wordpress网站上添加图片点击放大效果/"
---
WordPress 博客中图片显示太小？想点击放大？除去安装 WordPress 现有插件，我们还可以直接添加代码实现

点击博客中的图片之前是这样的![示例图片](img_001.png)
点击博客中的图片之后，图片放大并呈现在灯箱中，且右上角有全屏、放大、转发的按钮![示例图片](img_002.webp)

## 找到 WordPress 站点目录

在目录底下找到 `wp-content/themes/[WordPress 使用的主题名称]/header.php`，添加以下代码
```c
<!-- 图片放大 -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/fancyapps/fancybox@3.5.7/dist/jquery.fancybox.min.css" />
```

## 修改 footer.php

在同级目录下的 `footer.php`，添加以下代码
```c
<!-- 图片放大 -->
<script src="https://cdn.jsdelivr.net/gh/fancyapps/fancybox@3.5.7/dist/jquery.fancybox.min.js"></script>
```

## 修改 functions.php

在同级目录下的 `functions.php`，添加以下代码
```c
/**图片灯箱自动给图片加链接**/
add_filter('the_content', 'fancybox');
function fancybox($content){
    $pattern = array("/<img(.*?)src=('|\")([^>]*).(bmp|gif|jpeg|jpg|png|swf)('|\")(.*?)>/i","/<a(.*?)href=('|\")([^>]*).(bmp|gif|jpeg|jpg|png|swf)('|\")(.*?)>(.*?)<\/a>/i");
    $replacement = array('<a$1href=$2$3.$4$5 data-fancybox="gallery"><img$1src=$2$3.$4$5$6></a>','<a$1href=$2$3.$4$5 data-fancybox="images"$6>$7</a>');
    $content = preg_replace($pattern, $replacement, $content);
    return $content;
}
```
