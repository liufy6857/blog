---
title: "VMware vSphere Replication 8.3 升级到 8.6"
date: 2023-04-18T09:00:52+02:00
lastmod: 2023-04-18T09:00:52+02:00
categories:
  - "storage"
tags: ["vSphere Replication", "vSphere", "升级"]
series: ["vSphere Replication 8.x 运维"]
series_order: 6
---

![vsphere-replication-8.3-upgrade-to-8.6-01](img_001.webp)

将 [VMware vSphere Replication](https://nolabnoparty.com/vsphere-replication-8-x-installazione-pt-1/) 8.3 升级到 8.6 的流程并不复杂，对服务可用性的<strong>影响很小</strong>。

VMware 的 vSphere Replication 8.6 是一种<strong>复制解决方案</strong>，旨在为 vSphere 平台构建 DR 环境，<strong>保护基础设施中的关键 VM</strong>。

## vSphere Replication 升级路径

vSphere Replication 可以根据要升级的起始版本和目标版本，采用多种方式进行升级：

- <strong>ISO 文件</strong> - 用于将 vSphere Replication 升级到 major 版本（例如从 6.5.1 或 8.1 升级到 8.2）
- <strong>VAMI、Update Manager、ISO 文件</strong> - 用于安装更新版本（例如从 8.3 升级到 8.5）

在开始升级之前，需要通过查看 [Compatibility Matrices for vSphere Replication 8.6](https://docs.vmware.com/en/vSphere-Replication/8.6/rn/vsphere-replication-compat-matrix-8-6.html) 确认<strong>正确的升级路径</strong>。由于我们即将升级到 major 版本，因此<strong>不能</strong>使用 <strong>VAMI 或 vSphere Update Manager</strong> 将 vSphere Replication 从 8.3 升级到 8.6。

<strong>不支持直接从 8.3 升级到 8.6</strong>，因此需要经过一个中间步骤。

升级顺序如下：

- 第 1 步 - 从 8.3 升级到 8.5
- 第 2 步 - 从 8.5 升级到 8.6

## 第 1 步：从 8.3 升级到 8.5

从 VMware 网站下载 <strong>ISO 格式</strong>的 vSphere Replication 8.6，并将其保存到<strong>主机可访问的 datastore</strong> 中。

在 vSphere Client 中，右键单击 vSphere Replication Appliance，选择 <strong>Edit Settings</strong>。在 <strong>CD/DVD drive 1</strong> 部分，选择 <strong>Datastore ISO file</strong> 选项，并将其设置为连接 8.5 版本。

![vsphere-replication-8.3-upgrade-to-8.6-02](img_002.webp)

在常用浏览器中，输入 vSphere Replication appliance 当前的 VAMI 地址 <em>https://<IP_Address_VAMI>:5480</em>。输入 <strong>root 凭据</strong>，然后单击 <strong>Login</strong>。

![vSphere Replication 1](img_003.webp)

进入 <strong>Update</strong> 部分，单击 <strong>Settings</strong>。由于我们执行的是 major 升级，需要选择 <strong>Use CDROM Updates</strong> 选项，然后单击 <strong>Save Settings</strong>。

![vSphere Replication 2](img_004.webp)

现在进入 <strong>Status</strong> 部分，单击 <strong>Check Updates</strong>。

![vSphere Replication 3](img_005.webp)

当系统检测到新的 <strong>Available Updates</strong> 时，单击 <strong>Install Updates</strong> 继续升级。

![vSphere Replication 4](img_006.webp)

单击 <strong>Accept</strong> 接受 EULA。

![vSphere Replication 5](img_007.webp)

单击 <strong>OK</strong> 继续。

![vSphere Replication 6](img_008.webp)

升级程序正在安装到系统中。

![vSphere Replication 7](img_009.webp)

几分钟后，将显示新的登录页面。要访问新的 VAMI，<strong>需要管理员密码</strong>，但由于之前的版本中没有该密码，因此需要生成它。

![vSphere Replication 8](img_010.webp)

在 vSphere Client 中，选择 VMware vReplication appliance，单击 <strong>Launch Web Console</strong> 访问控制台。

![vSphere Replication 9](img_011.webp)

选择 <strong>Login</strong> 并按 <strong>Enter</strong>。

![vSphere Replication 10](img_012.webp)

使用之前的版本中使用的 <strong>Password</strong> 输入 <strong>root 凭据</strong>，然后执行 <em>passwd</em> 命令设置新密码。

# passwd admin

![vSphere Replication 11](img_013.webp)

尝试使用新密码访问 VAMI，然后单击 <strong>Log In</strong>。

![vSphere Replication 12](img_014.webp)

登录成功，可以看到<strong>当前安装的版本显示为 8.5.0</strong>。单击右上角的 <strong>Reconfigure</strong>，将 vSphere Replication 连接到 vCenter。

![vSphere Replication 13](img_015.webp)

输入所需的 vCenter 信息，然后单击 <strong>Next</strong>。

![vSphere Replication 14](img_016.webp)

单击 <strong>Connect</strong>。

![vSphere Replication 15](img_017.webp)

将显示指定的 vCenter。单击 <strong>Next</strong>。

![vSphere Replication 16](img_018.webp)

再次单击 <strong>Connect</strong>。

![vSphere Replication 17](img_019.webp)

指定 vSphere Replication 配置所需的信息，然后单击 <strong>Next</strong>。

![vSphere Replication 18](img_020.webp)

单击 <strong>Finish</strong> 完成该过程。

![vSphere Replication 19](img_021.webp)

vSphere Replication 已在 vCenter 中完成配置。

![vSphere Replication 20](img_022.webp)

vCenter 现在显示<strong>注册的版本为 8.5.0.xx</strong>。

![vSphere Replication 21](img_023.webp)

## 第 2 步：从 8.5 升级到 8.6

由于希望安装 vSphere Replication 的最新可用版本，我们需要执行从 8.5 版本升级到 8.6 版本的步骤。

由于我们要升级到 major 版本，需要将 ISO 格式文件连接到 appliance 以进行升级。右键单击 appliance，选择 <strong>Edit Settings</strong>。

由于希望安装 vSphere Replication 的最新可用版本，需要执行从 8.5 到 8.6 的升级步骤。

由于这是升级到 major 版本，<strong>需要将 ISO 文件</strong>连接到 appliance 才能执行升级。右键单击 appliance，选择 <strong>Edit Settings</strong>。

![vSphere Replication 22](img_024.webp)

在 <strong>CD/DVD drive 1</strong> 字段中，选择 <strong>Datastore ISO File</strong> 选项以挂载升级文件。

![vSphere Replication 23](img_025.webp)

选择正确的升级文件，然后单击 <strong>OK</strong>。

![vSphere Replication 24](img_026.webp)

选择 ISO 文件后，确保 <strong>CD/DVD drive 1</strong> 设置为 <strong>Connected</strong>。单击 <strong>OK</strong>。

选择 ISO 文件后，确保 <strong>CD/DVD drive 1</strong> 设置为 <strong>Connected</strong>。单击 <strong>OK</strong>。

![vSphere Replication 25](img_027.webp)

在 vSphere Replication 的 VAMI 中，进入 <strong>Update</strong> 部分，单击 <strong>Edit</strong>。

![vSphere Replication 26](img_028.webp)

选择 <strong>Use CD-ROM</strong> 作为 <strong>Update source</strong>，然后单击 <strong>OK</strong>。

![vSphere Replication 27](img_029.webp)

系统现在检测到新版本。单击 <strong>Install</strong> 继续升级到 8.6 版本。

![vSphere Replication 28](img_030.webp)

接受 EULA 并单击 <strong>Install</strong>。

![vSphere Replication 29](img_031.webp)

升级程序正在安装到系统中。

![vSphere Replication 30](img_032.webp)

在 VAMI 界面中，输入 <em>admin</em> 凭据并单击 <strong>Log In</strong>。

![vSphere Replication 31](img_033.webp)

<strong>显示的版本现为 8.6.0</strong>。升级已成功完成。现在单击右上角的 <strong>Reconfigure</strong>，并按照前面说明的相同步骤操作。

![vSphere Replication 32](img_034.webp)

当与 vCenter 的连接成功建立后，vCenter 显示更新后的版本为 <strong>8.6.0.xx</strong>。

![vSphere Replication 33](img_035.webp)

从 8.3 到 8.6 的升级流程已成功完成。现在可以使用<strong>新增的可用功能</strong>了。

[Tweet](https://twitter.com/intent/tweet?original_referer=https%3A%2F%2Fnolabnoparty.com%2Fvmware-vsphere-replication-8-3-aggiornamento-a-8-6%2F&text=VMware%20vSphere%20Replication%208.3%20aggiornamento%20a%208.6&url=https%3A%2F%2Fnolabnoparty.com%2Fvmware-vsphere-replication-8-3-aggiornamento-a-8-6%2F&via=nolabnoparty)Share[Share](//www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fnolabnoparty.com%2Fvmware-vsphere-replication-8-3-aggiornamento-a-8-6%2F&title=VMware%20vSphere%20Replication%208.3%20aggiornamento%20a%208.6&source=url)[Pin it](http://pinterest.com/pin/create/button/?url=https%3A%2F%2Fnolabnoparty.com%2Fvmware-vsphere-replication-8-3-aggiornamento-a-8-6%2F&schema=Array&description=VMware%20vSphere%20Replication%208.3%20aggiornamento%20a%208.6)[WhatsApp](https://wa.me/?text=VMware%20vSphere%20Replication%208.3%20aggiornamento%20a%208.6%20https%3A%2F%2Fnolabnoparty.com%2Fvmware-vsphere-replication-8-3-aggiornamento-a-8-6%2F)[Telegram](javascript:window.open('https://telegram.me/share/url?url='+encodeURIComponent(window.location.href),%20'_blank'))
