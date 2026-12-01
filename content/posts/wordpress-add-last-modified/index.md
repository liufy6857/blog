---
title: "WordPress自动为文章添加最后修改时间"
date: 2021-03-20T16:46:00
lastmod: 2021-03-21T22:17:37
categories:
  - "tools"
tags: ["建站"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1908"
aliases:
  - "/posts/wordpress自动为文章添加最后修改时间/"
---
![](/blog/images/2021/03/20/WechatIMG20.png)
如上图，参考微信公众号文章，在文章底部自动添加文章最新修改时间。
我比较讨厌网站后台装一大堆的插件，今天分享的是不使用插件如何实现这个功能。
首先，我们打开主题的function.php文件，插入进去如下代码即可：
```php
/**
* @desc 文章最后更新时间/全局
* @param $content
* @return string
*/
function my_last_updated_date( $content ) {
$u_time          = get_the_time( &#039;U&#039; );
$u_modified_time = get_the_modified_time( &#039;U&#039; );
$custom_content  = &#039;&#039;;
if ( $u_modified_time &gt;= $u_time + 86400 ) {
$updated_date   = get_the_modified_time( &#039;Y-m-j h:s a&#039; );
$custom_content .= &#039;&lt;p class=&quot;last-updated entry-meta&quot;&gt;最后更新 &#039; . $updated_date . &#039;&lt;/p&gt;&#039;;
}
$custom_content .= $content;
 
return $custom_content;
}
 
add_filter( &#039;the_content&#039;, &#039;my_last_updated_date&#039; );
```
