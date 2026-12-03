---
title: "重置VMware UAG的Admin密码"
date: 2021-05-21T10:24:01
categories:
  - "virtual-desktop"
tags: ["虚拟化", "Horizon", "UAG", "VMware"]
params:
aliases:
  - "/posts/重置vmware-uag的admin密码/"
---
## 问题

1）登录 uag 的 admin 界面无法登录，密码忘记。
2）密码过期，提示重置密码

## 处理

1）用 root 登录 uag 虚拟机，执行 `adminpwd`，按提示输入密码；注，修改完成后再次登录 uag 的 api admin 页面，会提示密码过期，只需要再次重新输入新的密码就可以
![](/blog/images/2021/05/21/20201222170402231.webp)
2）如果 uag 的斑斑过低，没有 `adminpwd` 这个命令，会提示 “-bash: adminpwd: command not found”
![](/blog/images/2021/05/21/20201222170642611.webp)
以下这些版本可以使用该命令
![](/blog/images/2021/05/21/watermarktype_ZmFuZ3poZW5naGVpdGkshadow_10text_aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3hpbWVuamlhbnh1ZQsize_16color_FFFFFFt_70pic_center.webp)
```c
echo ‘adminPassword=<Password>’ > /opt/vmware/gateway/conf/firstboot.properties  //3.3版本中不存在该文件
chown gateway /opt/vmware/gateway/conf/firstboot.properties
supervisorctl rstart admin
```
![](/blog/images/2021/05/21/20201222171606137.webp)
重启 admin 后，可在 `/opt/vmware/gateway/logs/admin.log` 日志看到如下信息：
Successfully set initial settings from firstboot.properties.

但是据资料显示，3.3.0.0-1 版本中上述方式不成功，谁有好办法欢迎留言，或持续关注
https://communities.vmware.com/t5/Horizon-Desktops-and-Apps/UAG-admin-password/m-p/2293476

注：或者可以尝试将 UAG appliance 挂载 linux 镜像，切入到 uag 的 linux 系统里，用 admin 密码创建 `/opt/vmware/gateway/conf/firstboot.properties` 文件，然后退出，重启 uag，这是 uag 会执行类似第一次部署的初始化，启动后可用新的密码尝试登录 API admin 界面。相关资料显示 UAG3,2 版本有效。

3）如果紧急的话，记录导出配置，进行 uag 重新部署,正常不会影响业务，或可先行部署，然后业务迁移后，在对原 uag 删除，实际生产环境建议后者。
