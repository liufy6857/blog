---
title: "uPic 图床配置教程 - Chevereto"
date: 2021-11-13T15:34:19
lastmod: 2021-11-13T15:35:55
categories:
  - "tools"
tags: ["其他", "Chevereto", "URL", "图床", "图片"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2154"
aliases:
  - "/posts/upic-图床配置教程-chevereto/"
---
> 很多用户在使用 Chevereto 搭建图床很好用，但是 uPic 里无法配置成功。
所以写一篇 uPic 通过自定义图床配置 Chevereto 的教程。需 uPic v0.18.2 及以后

#  配置参数准备
- 上传服务地址: [你的 Chevereto 地址]/api/1/upload。例如 https://demo.chevereto.com/api/1/upload
- API Key: 在浏览器登录你的 Chevereto 后，打开仪表盘->设置->API。拷贝 API v1 Key

# 基础配置
1. API 地址: 填写上面准备好的 [上传服务地址]
2. 请求方式: POST
3. 使用 Base64: 勾选
4. 文件字段名: source
5. URL 路径: 上传完成后获取图片链接的路径。`['image', 'url']`
![](/blog/images/2021/11/13/xlP6tM.png)
![](/blog/images/2021/11/13/4xsWQp.png)
# 扩展配置
- Headers
`Content-Type: multipart/form-data; charset=utf-8;`
- Bodys
key: 填写上面准备好的 [API Key]
`action: upload`
![](/blog/images/2021/11/13/T4oeCY.jpg)
