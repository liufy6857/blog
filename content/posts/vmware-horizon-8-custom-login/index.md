---
title: "VMware Horizo​​n 8：自定义登录页面"
date: 2021-12-02T15:45:40
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horiozn", "View", "登陆界面", "自定义", "虚拟桌面"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2171"
aliases:
  - "/posts/vmware-horizo-n-8-自定义登录页面/"
---
![](/blog/images/2021/12/02/GPa5kh.jpg)
您可以通过添加自定义徽标、更改背景和修改显示的文本来自定义VMware Horizo​​n基础架构的登录页面。

当您通过 HTML访问VMware Horizon 时，会显示默认登录页面。
![](/blog/images/2021/12/02/QikjGN.jpg)
自定义登录页面
要提供品牌登录页面，您可以通过不同方式自定义页面：

- 自定义标志
- 修改或删除文本
- 删除下载链接
- 跳过登陆页面
- 不同的背景
![](/blog/images/2021/12/02/PpDZHA.jpg)
# 自定义图像
要插入自定义徽标和不同的背景，您需要将以下图像替换为正确的大小：

标志- logo.png 240 x 113
背景- bg_image.jpg 2560 x 1440
创建映像后，必须将它们复制到`C:\Program Files\VMware\VMware View\Server\broker\webapps\portal\webclient\icons-18199005 folder (Horizon 2106).`
在此示例中，博客徽标将用于 Horizon 登录页面。
![](/blog/images/2021/12/02/UosYHH.jpg)
# 修改文字
要修改文本显示，编辑bundle.properties文件位于下`C:\Program Files\VMware\VMware View\Server\broker\webapps\portal\WEB-INF\classes\com\vmware\vdi\installer\i18 folder.`
![](/blog/images/2021/12/02/q5PeWr.jpg)
例如，可以更改要显示的文本。![](/blog/images/2021/12/02/q5PeWr.jpg)
应用更改的结果（您需要先重新启动服务）。如您所见，登录页面现在显示了自定义徽标、不同的背景和不同的文本。
![](/blog/images/2021/12/02/a2NAvB.jpg)
# 跳过着陆页
要跳过默认登录页并直接转到HTML登录页，请打开位于C:\ProgramData\VMware\VDM\portal目录下的portal-links-HTML-access.properties文件。
![](/blog/images/2021/12/02/Iz6BjL.jpg)
将enable.download参数设置为false。
`enable.download=false`
![](/blog/images/2021/12/02/z5rWV0.jpg)
必须重新启动VMware Horizon View Web组件服务才能激活新的更改。
![](/blog/images/2021/12/02/84osYZ.jpg)
服务重新启动后，再次访问VMware Horizon。现在跳过登录页面并显示带有刚刚配置的自定义的新登录页面。
![](/blog/images/2021/12/02/l40oB8.jpg)
当用户尝试访问VMware Horizon 基础架构时，登录过程现在会更快，因为只需要用户的凭据。
