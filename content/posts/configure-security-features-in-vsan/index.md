---
title: "在 vSAN 中配置安全功能"
date: 2024-02-28T10:18:46Z
lastmod: 2024-02-28T10:18:46Z
categories:
  - "storage"
tags: ["VMware", "vSAN", "存储", "安全"]
---

这是 VMware vSAN 指南博文系列的一部分。您可以通过以下链接访问并了解 VMware vSAN 学习指南中的更多目标。

> [VMware vSAN – 学习指南](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

在我之前的博文中，我介绍了各种 vSAN 安全特性。您可以在[此处](https://blog.yahyazahedi.com/2024/01/09/security-features-in-a-vsan-environment/)找到该博文。现在，我想演示如何在 vSAN 集群中激活安全特性并调整相关参数。

### 静态数据加密（Data-At-Rest encryption）

如果您和我一样使用的是 vSAN ESA，静态数据加密必须在创建集群时启用。一旦启用，就无法禁用。我是在使用 NativeKP 构建集群时启用的。如果您还记得上一篇博文，我提到过静态数据加密需要密钥管理，可以是外部密钥提供程序（External Key Provider），也可以是原生密钥提供程序（Native Key Provider）。在本系列中，我使用的是原生密钥提供程序（NKP）。

![图片](img_001.webp)

### 配置原生密钥提供程序（Native Key Provider）

VMware 自 vSphere 7.0 U2 起提供了原生密钥提供程序，下面让我们看看如何激活此服务。

1. 登录 vCenter Server 并选择该 vCenter Server 实例。
2. 点击<strong>配置 (Configure)</strong>，并在<strong>安全 (Security)</strong>下点击<strong>密钥提供程序 (Key Providers)</strong>。
3. 点击<strong>添加 (Add)</strong>，然后点击<strong>添加原生密钥提供程序 (Add Native Key Provider)</strong>。
4. 为 <strong>vSphere 原生密钥提供程序 (vSphere Native Key Provider)</strong> 输入一个在所有 vCenter Server 系统中唯一的名称；我只有一个 vCenter Server，因此在该 vCenter Server 内保持唯一即可。
5. 如果您希望该 vSphere 原生密钥提供程序仅供配备 TPM 2.0 的主机使用，请选中“<strong>仅在受 TPM 保护的 ESXi 主机上使用密钥提供程序 (Use key provider only with the TPM protected ESXi hosts)</strong>”复选框。我之前提到过结合 TPM 使用密钥提供程序的好处，但如果您的主机不支持 TPM 2.0，可以忽略此项。点击<strong>添加密钥提供程序 (Add Key Provider)</strong>。（我勾选此项仅仅是为了演示完整流程。由于我使用的是嵌套实验室环境，且我的主机不支持 TPM 2.0，因此我忽略了它。）
6. 选择新创建的密钥提供程序，您会注意到其状态为“<strong>未备份 (Not backed up)</strong>”。
7. 点击<strong>备份 (Back Up)</strong> 开始备份流程，我强烈建议选中“<strong>使用密码保护原生密钥提供程序数据 (Protect Native Key Provider data with password)</strong>”复选框，并提供合适的密码来保护备份。
8. 将密码保存在安全位置，并勾选<strong>我已将密码保存在安全位置 (I have saved the password in a secure place)</strong>复选框。
9. 点击<strong>备份密钥提供程序 (Back Up Key Provider)</strong>，浏览器将自动下载 PKCS#12 (P12) 格式的备份文件。
10. NKP 的状态从<strong>未备份 (Not Backed Up)</strong>变为<strong>活动 (Active)</strong>，这意味着信息已推送至所有主机，<strong>NKP 已准备就绪</strong>！

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="440" role="img" aria-label="图片"><source src="img_002.mp4" type="video/mp4"></video>

### 更改密钥提供程序

设想这样一种场景：您的备份密钥或加密密钥已泄露，并且您计划为整个 vSAN 集群更改 NKP（原生密钥提供程序）。我们该如何操作？我已经生成了一个新的 NKP，现在让我们继续使用新的 NKP 更新 vSAN 集群。

1. 导航至 vSAN 集群。
2. 点击<strong>配置 (Configure)</strong>选项卡。
3. 在 vSAN 下，选择<strong>服务 (Services)</strong>，然后点击传输中数据加密旁边的<strong>编辑 (Edit)</strong>。
4. 在密钥提供程序设置中，从下拉菜单中选择新的密钥提供程序，然后点击<strong>应用 (Apply)</strong>。
5. 这会将新信息推送到 vSAN 集群中的每台主机，vSAN 集群将更新为使用新的密钥提供程序。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="440" role="img" aria-label="图片"><source src="img_003.mp4" type="video/mp4"></video>

### 传输中数据加密（Data-In-Transit encryption）

<strong>传输中数据 (Data-in-Transit)</strong>加密会对主机间传输的所有 vSAN 流量进行加密。它使用动态生成并在主机之间共享的对称密钥。主机在建立连接时会动态生成加密密钥，并使用该密钥加密主机之间的所有流量。

1. 要启用或禁用此功能，请导航至现有集群。
2. 单击 <strong>Configure</strong>（配置）选项卡。
3. 在 vSAN 下，选择 <strong>Services</strong>（服务），然后单击传输中文档加密（Data-In-Transit Encryption）下的 <strong>Edit</strong>（编辑）按钮。
4. 单击以启用 <strong>Data-In-Transit encryption</strong>（传输中加密），并选择重新生成密钥间隔（rekey interval）。
5. 单击 <strong>Apply</strong>（应用）。

![图片](img_004.webp)

### Deep Rekey 与 Shallow Rekey 流程

若密钥过期或泄露，你可以为静态数据加密（Data-At-Rest encryption）生成新的加密密钥，包括 KEK 和 DEK。当只需重新生成 KEK 时，称为 <strong>Shallow Rekey</strong>（浅度重新生成密钥）。而当需要同时更改 KEK 和 DEK 时，则称为 <strong>Deep Rekey</strong>（深度重新生成密钥）。

在 <strong>Shallow Rekey</strong> 期间，系统会生成一个新的 <strong>KEK</strong>，并且 vSAN 集群中的所有主机都会从 Key Provider 接收新的 KEK。然后，主机的 DEK 会使用新的 KEK 重新加密。在 <strong>Deep Rekey</strong> 期间，系统会生成新的 <strong>KEK</strong> 和 <strong>DEK</strong>，并且所有数据都会使用新密钥重新加密。接下来我们执行一次 Shallow Rekey 或生成一个新的 KEK：

1. 导航至 vSAN 集群。
2. 单击 <strong>Configure</strong>（配置）选项卡。
3. 在 vSAN 下，选择 <strong>Services</strong>（服务），然后单击“<strong>Generate New Encryption Keys</strong>（生成新的加密密钥）”按钮。
4. 单击“<strong>Generate</strong>（生成）”以执行 <strong>Shallow Rekey</strong>。
5. 勾选第一个复选框以执行 <strong>Deep Rekey</strong>。（vSAN 8 U1 中不支持此操作）
6. 正如你在“<strong>Recent Tasks</strong>（近期任务）”部分所见，vCenter 会生成一个新的 KEK 并将其推送到 vSAN 集群中的所有主机。

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="448" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

> 针对 vSAN ESA 的 <strong>Deep Rekey</strong> 操作仅在 vSAN 8 U2 及更高版本中可用。由于此测试实验环境运行的是 vSAN 8 U1，我计划升级该环境。升级完成后，我将返回并相应更新此文章。

希望这对你有所帮助。

### 参考资料

https://core.vmware.com/resource/vsan-encryption-services

https://core.vmware.com/blog/cluster-level-encryption-vsan-express-storage-architecture

[https://core.vmware.com/resource/vsan-frequently-asked-questions-faq](https://core.vmware.com/resource/vsan-frequently-asked-questions-faq#section1)

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-F3B2714F-3406-48E7-AC2D-3677355C94D3.html
