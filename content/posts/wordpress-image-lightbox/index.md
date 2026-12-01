---
title: "在WordPress网站上添加图片点击放大效果"
date: 2022-12-06T20:43:31
lastmod: 2023-04-13T16:54:43
categories:
  - "建站与工具"
tags: ["建站", "图片", "放大图片", "灯箱"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2255"
aliases:
  - "/posts/在wordpress网站上添加图片点击放大效果/"
---
WordPress博客中图片显示太小？想点击放大？除去安装WordPress现有插件，我们还可以直接添加代码实现

点击博客中的图片之前是这样的![示例图片](img_001.png)
点击博客中的图片之后，图片放大并呈现在灯箱中，且右上角有全屏、放大、转发的按钮![示例图片](img_002.png)

首先在服务器上找到WordPress站点目录
在目录底下找到 wp-content/themes/[WordPress使用的主题名称]/header.php，添加以下代码
```c
&lt;!-- 图片放大 --&gt;
&lt;link rel=&quot;stylesheet&quot; href=&quot;https://cdn.jsdelivr.net/gh/fancyapps/fancybox@3.5.7/dist/jquery.fancybox.min.css&quot; /&gt;
```
在同级目录下的footer.php，添加以下代码
```c
&lt;!-- 图片放大 --&gt;
&lt;script src=&quot;https://cdn.jsdelivr.net/gh/fancyapps/fancybox@3.5.7/dist/jquery.fancybox.min.js&quot;&gt;&lt;/script&gt;
```

在同级目录下的functions.php，添加以下代码
```c
/**图片灯箱自动给图片加链接**/
add_filter(&#039;the_content&#039;, &#039;fancybox&#039;);
function fancybox($content){ 
    $pattern = array(&quot;/&lt;img(.*?)src=(&#039;|\&quot;)([^&gt;]*).(bmp|gif|jpeg|jpg|png|swf)(&#039;|\&quot;)(.*?)&gt;/i&quot;,&quot;/&lt;a(.*?)href=(&#039;|\&quot;)([^&gt;]*).(bmp|gif|jpeg|jpg|png|swf)(&#039;|\&quot;)(.*?)&gt;(.*?)&lt;\/a&gt;/i&quot;);
    $replacement = array(&#039;&lt;a$1href=$2$3.$4$5 data-fancybox=&quot;gallery&quot;&gt;&lt;img$1src=$2$3.$4$5$6&gt;&lt;/a&gt;&#039;,&#039;&lt;a$1href=$2$3.$4$5 data-fancybox=&quot;images&quot;$6&gt;$7&lt;/a&gt;&#039;);
    $content = preg_replace($pattern, $replacement, $content);
    return $content;
}
```
