---
title: "如何更改WordPress文章中的外链图床的网址"
date: 2023-04-13T14:07:03
lastmod: 2023-04-13T14:07:47
categories:
  - "tools"
tags: ["建站", "图床"]
params:
aliases:
  - "/posts/如何更改wordpress文章中的外链图床的网址/"
---
相信很多站长都是把网站的图片放到其他免费空间或者大流量的 VPS 上面的（简称图床），但是如果因为某种原因，比如免费空间不能再使用了，需要修改外链图床的网址，该怎么办呢？

如果一篇一篇地去修改 WordPress 的文章，那样太麻烦了。简便点的方法，就是从 MySQL/MariaDB 下手了。MySQL/MariaDB 有很多命令，其中就有批量替换内容的命令。

## 下载原图床图片

首先，使用 FTP 软件把原图床的图片都下载回来（如果本地有备份，可以省略此步骤），然后使用 FTP 把图片都上传到新的服务器。

## 批量替换图片网址

然后按照下面的方法批量修改 MySQL/MariaDB 数据库中外链图床的网址。

## 备份数据库

重要提示：进行下面步骤前，请务必先备份好 MySQL/MariaDB 数据库的数据！

比如图床的图片的地址都是http://img.domain.com，我需要替换成https://images.domain.com。

如果使用 PHPMyAdmin，点选 WordPress 数据库和 wp_posts 这张表，然后点**SQL**，输入代码以下点**执行**：
```sql
UPDATE wp_posts SET post_content = REPLACE( post_content, 'http://img.domain.com/', 'https://images.domain.com/' )
```
