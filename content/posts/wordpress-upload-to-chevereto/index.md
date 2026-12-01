---
title: "WordPress编辑器中添加“上传到Chevereto图床”"
date: 2021-03-02T18:05:24
lastmod: 2021-03-22T22:26:52
categories:
  - "tools"
tags: ["建站", "wordprss", "图床"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1830"
aliases:
  - "/posts/wordpress编辑器中添加-上传到chevereto图床/"
---
# 效果图：
[![Chevereto](/blog/images/2021/03/02/Chevereto.png)](/blog/images/2021/03/02/Chevereto.png)
`支持多张图片上传`
# 获取API Key
准备一个Chevereto搭建的图床，转到仪表盘-设置-API，将API v1 key记录下来，一会儿要用
# API后端设置
进入Chevereto的安装目录，将app/routes/route.api.php文件拷贝到app/routes/overrides/route.api.php文件
## 允许跨域
打开`app/routes/overrides/route.api.php`，第二行（<?php后面）添加如下几行

``` php
header(&#039;Access-Control-Allow-Origin: https://blog.virtualvmw.com:9043&#039;);
header(&#039;Access-Control-Allow-Methods: POST&#039;);
header(&#039;Access-Control-Allow-Headers: Content-Type, Accept, Authorization, X-Requested-With, Origin, Accept&#039;);
```


在`app/routes/overrides/route.api.php`中，找到

```php
$uploaded_id = CHV\Image::uploadToWebsite($source);
```

那一行，更改为

```php
$uploaded_id = CHV\Image::uploadToWebsite($source,spirit);
```
将`spirit`替换为图床中的用户

# 前端添加上传按钮(media button)
将以下代码添加到WordPress正在使用的主题目录的`functions.php`中(不能直接在主题编辑器中添加，需要通过sftp方式或者其他直接修改文件才可以)

```php
//添加图床上传按钮
add_action(&#039;media_buttons&#039;, &#039;add_my_media_button&#039;);
function add_my_media_button() {
    $currentUser = wp_get_current_user();
        if(!empty($currentUser-&gt;roles) &amp;&amp; in_array(&#039;administrator&#039;, $currentUser-&gt;roles)){
            $DOMAIN=&quot;图床的域名&quot;;
            $APIkey=&quot;图床的API v1 key&quot;;// 是管理员
        }
        else
            return 0;  // 非管理员
    echo &#039;
            &lt;input id=&quot;up_to_chevereto&quot; type=&quot;file&quot; accept=&quot;image/*&quot; multiple=&quot;multiple&quot;/&gt;
            &lt;label for=&quot;up_to_chevereto&quot; id=&quot;up_img_label&quot;&gt;&lt;i class=&quot;fa fa-picture-o&quot; aria-hidden=&quot;true&quot;&gt;&lt;/i&gt; 上传图片到Chevereto&lt;/label&gt;
          &#039;;
?&gt;
&lt;style type=&quot;text/css&quot;&gt;
#up_to_chevereto {
  display: none;
}
#up_img_label {
  color: #fff;
  background-color: #16a085;
  border-radius: 5px;
  display: inline-block;
  padding: 5.2px;
}
&lt;/style&gt;
&lt;script type=&quot;text/javascript&quot;&gt;
jQuery(&#039;#up_to_chevereto&#039;).change(function() {
  window.wpActiveEditor = null;
  for (var i = 0; i &lt; this.files.length; i++) {
    var f=this.files[i];
    var formData=new FormData();
    formData.append(&#039;source&#039;,f);
    jQuery.ajax({
        async:true,
        crossDomain:true,
        url:&#039;https://&lt;?php echo $DOMAIN; ?&gt;/api/1/upload/?key=&lt;?php echo $APIkey; ?&gt;&amp;format=json&#039;,
        type : &#039;POST&#039;,
        processData : false,
        contentType : false,
        data:formData,
        beforeSend: function (xhr) {
            jQuery(&#039;#up_img_label&#039;).html(&#039;&lt;i class=&quot;fa fa-spinner rotating&quot; aria-hidden=&quot;true&quot;&gt;&lt;/i&gt; Uploading...&#039;);
        },
        success:function(res){
            wp.media.editor.insert(&#039;&lt;a href=&quot;&#039;+res.image.url+&#039;&quot;&gt;&lt;img src=&quot;&#039;+res.image.url+&#039;&quot; alt=&quot;&#039;+res.image.title+&#039;&quot;&gt;&lt;/img&gt;&lt;/a&gt;&#039;);
            jQuery(&quot;#up_img_label&quot;).html(&#039;&lt;i class=&quot;fa fa-check&quot; aria-hidden=&quot;true&quot;&gt;&lt;/i&gt; 上传成功,继续上传&#039;);
        },
        error: function (){
            jQuery(&quot;#up_img_label&quot;).html(&#039;&lt;i class=&quot;fa fa-times&quot; aria-hidden=&quot;true&quot;&gt;&lt;/i&gt; 上传失败，重新上传&#039;);
        }
    });
  }
});
&lt;/script&gt;
&lt;?php
}
```

style里的样式可以根据自己偏好自定义

这里我的编辑器用的是WP Editor.md，界面不同但不影响上传按钮的使用
![29cc590dd171182f21d9772b635f8f64](/blog/images/2021/03/02/29cc590dd171182f21d9772b635f8f64.gif)
