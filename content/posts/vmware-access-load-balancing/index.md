---
title: "VMware Workspace ONE Access 负载均衡"
date: 2015-09-17T09:30:00
categories:
  - "virtual-desktop"
tags: ["Horizon", "VMware", "Workspace ONE Access", "负载均衡", "VDI"]
series: ["Horizon 组件与运维"]
series_order: 2
aliases:
---
本主题假设你已经按照 [https://www.carlstalhood.com/vmware-access/](https://www.carlstalhood.com/vmware-access/) 中的说明设置好了一台 VMware Workspace ONE 设备。

💡 = [最近更新](https://www.carlstalhood.com/detailed-change-log/)

<a id="changelog"></a>

### 变更日志

- 2021 年 9 月 8 日 – 针对 [VMware Workspace ONE Access 21.08](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_210800&productId=1166&rPId=72076&download=true&fileId=9105132915e73dc7c0019f80b266d79d&uuId=d74aa804-dea0-43aa-ae53-9a64c5454288) 进行了更新
- 2019 年 7 月 20 日 – ADC 负载均衡配置 – 添加了 WebSockets
- 2019 年 4 月 25 日 – 针对 Identity Manager 19.03 更新了文章。
- 2018 年 5 月 27 日 – 根据 VMware Communities 上的 [Proper VMware Identity Manager Node Monitoring when using F5 BIG-IP Appliances-UPDATED](https://communities.vmware.com/message/2667814#2667814) 更新了负载均衡监视器配置

<a id="netscalerconfig"></a>

### Citrix ADC 配置

VMware 建议至少使用三个 VMware Access 节点。请参阅 VMware Docs 上的 [Workspace ONE Access 集群建议](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-3BFB1D4D-D5C2-480D-94E0-31ED6B0CAA63.html)。

请在克隆设备之前设置负载均衡。本节提供 GUI 操作说明，也可跳到 CLI 命令。

1. 在 Citrix ADC 中，转到 **Traffic Management > Load Balancing > Monitors**，然后添加一个监视器。

   ![](img_001.webp)

2. 为监视器命名，并将 *Type* 选择为 **HTTP-ECV**。（来源：[Proper VMware Identity Manager Node Monitoring when using F5 BIG-IP Appliances-UPDATED](https://communities.vmware.com/message/2667814#2667814)，来自 VMware Communities）

   ![](img_002.webp)

3. 在 **Basic Parameters** 部分：
   1. 在 **Send String** 字段中，输入 `GET /SAAS/API/1.0/REST/system/health/heartbeat`
   2. 在 **Receive String** 字段中，输入 `ok`
   3. 勾选 **Secure** 旁边的复选框。忽略 SSL Profile 字段。

      ![](img_003.webp)

4. 向下滚动并单击 **Create**。

   ![](img_004.webp)

5. 转到 **Traffic Management > Load Balancing > Servers**，添加三台服务器，分别指向计划中的三台 VMware Access 设备的 IP 地址。这些设备此时不必已经存在。

   ![](img_005.webp)

   ![](img_006.webp)

   ![](img_007.webp)

6. 转到 **Traffic Management > Load Balancing > Service Groups**，然后添加一个 Service Group。

   ![](img_008.webp)

   1. 为 Service Group 命名。
   2. 协议为 **SSL**。注意：如果你在 VMware Access 中配置了基于证书的客户端身份验证，请使用 SSL_BRIDGE 而不是 SSL。

      ![](img_009.webp)

   3. 向下滚动并单击 **OK** 关闭 **Basic Settings** 部分。

      ![](img_010.webp)

   4. 为其绑定三个成员，并指定端口 **443**。

      ![](img_011.webp)

   5. 单击 **OK** 完成成员添加。
   6. 在左侧的 **Settings** 部分中，单击铅笔图标。

      ![](img_012.webp)

   7. 勾选 **Client IP** 复选框，并在 **Header** 字段中输入 **X-Forwarded-For**。

      ![](img_013.webp)

   8. 绑定一个监视器，选择之前创建的 **Access** 监视器。

      ![](img_014.webp)

   9. 如果单击这三个成员，其中一个应显示为 UP。

      ![](img_015.webp)

7. 转到 **Traffic Management > SSL > Certificates > Server Certificates**，安装与 VMware Access FQDN 匹配的证书。

   ![](img_016.webp)

8. 转到 **Traffic Management > Load Balancing > Virtual Servers**，然后添加一个 Virtual Server。

   ![](img_017.webp)

   1. 为 Load Balancing Virtual Server 命名。
   2. Protocol = **SSL**。注意：如果你在 VMware Access 中配置了基于证书的客户端身份验证，请使用 SSL_BRIDGE 而不是 SSL。
   3. 输入一个新的 VIP。

      ![](img_018.webp)

   4. 单击 **OK** 关闭 **Basic Settings** 部分。
9. 绑定之前创建的 Service Group。

   ![](img_019.webp)

10. 绑定证书。此证书必须与用户访问 VMware Access 时使用的名称匹配。

    ![](img_020.webp)

11. 配置持久性：
   1. 仍在编辑 Virtual Server 时，在右侧的 **Advanced Settings** 列中单击 **Persistence**，将其移到左侧。

      ![](img_021.webp)

   2. 在左侧的 **Persistence** 部分中，选择 **SOURCEIP**，并将超时设置为 60 分钟或更长。COOKIEINSERT 可能无法在某些移动设备上正常工作。
   3. 单击 **OK** 保存 **Persistence** 设置。如果不单击 **OK**，持久性设置将不会保存。

      ![](img_022.webp)

12. 为 Outbound Connectors 启用 WebSockets：
   1. 仍在编辑 Virtual Server 时，在右侧的 **Advanced Settings** 列中单击 **Profiles**，将其移到左侧。

      ![](img_023.webp)

   2. 在左侧的 **Profiles** 部分中，单击 **HTTP Profile** 旁边的 **Add**。

      ![](img_024.webp)

   3. 此 HTTP Profile 的主要用途是启用 WebSockets，因此请相应命名。

      ![](img_025.webp)

   4. 向下滚动时，可选择勾选 **HTTP/2** 旁边的复选框。

      ![](img_026.webp)

   5. 滚动到底部，可选择勾选 **Mark HTTP/0.9 requests as invalid**、**Mark CONNECT Requests as Invalid**、**Mark TRACE Requests as Invalid** 和 **Drop Invalid HTTP requests** 旁边的复选框，

      ![](img_027.webp)

   6. 在右下角，勾选 **Enable WebSocket connections** 旁边的复选框。
   7. 单击 **Create** 完成 HTTP Profile 的创建。

      ![](img_028.webp)

   8. 返回 **Profile** 部分，确保已选中新的 HTTP Profile，然后单击 **OK** 关闭 **Profiles** 部分。请务必在此部分中单击 **OK**，否则新的 HTTP Profile 不会启用。

      ![](img_029.webp)

13. 如果你尚未启用 [Default SSL Profile](https://www.carlstalhood.com/ssl-virtual-servers-netscaler-12/#sslprofile)，请执行其他[常规 SSL 配置](https://www.carlstalhood.com/ssl-virtual-servers-netscaler-12/#sslvserver)，包括：禁用 SSLv3、禁用 TLSv1、禁用 TLSv11、绑定 A+ Cipher Group，以及启用 Strict Transport Security。你可以在 GUI 中 Virtual Server 的 **SSL Parameters** 和 **SSL Ciphers** 部分进行这些设置。set ssl vserver MyvServer -ssl3 DISABLED -tls1 DISABLED -tls11 DISABLED -tls12 ENABLED unbind ssl vserver MyvServer -cipherName DEFAULT bind ssl vserver MyvServer -cipherName SSLLabs-APlus bind ssl vserver MyvServer -eccCurveName ALL
14. 在 HTTP 端口 80 上创建另一个 Load Balancing Virtual Server，并将其配置为[将 HTTP 重定向到 HTTPS](https://www.carlstalhood.com/ssl-virtual-servers-citrix-adc-13/#sslredirectmethods)。

    ![](img_030.webp)

    ![](img_031.webp)

    ![](img_032.webp)

<a id="clicommands"></a>

#### CLI 命令

以下是上述配置对应的 CLI 命令：

```
add server Access01 10.2.2.151
add server Access02 10.2.2.152
add server Access03 10.2.2.153
add lb monitor lbmon-access HTTP-ECV -send "GET /SAAS/API/1.0/REST/system/health/heartbeat" -recv ok -secure YES
add service AlwaysUp 1.1.1.1 HTTP 80 -healthMonitor NO
add serviceGroup svcgrp-Access SSL -cip ENABLED X-Forwarded-For
bind serviceGroup svcgrp-Access Access01 443
bind serviceGroup svcgrp-Access Access02 443
bind serviceGroup svcgrp-Access Access03 443
bind serviceGroup svcgrp-Access -monitorName lbmon-Access
add ns httpProfile httpProfile-WebSockets -dropInvalReqs ENABLED -markHttp09Inval ENABLED -markConnReqInval ENABLED -markTraceReqInval ENABLED -webSocket ENABLED -http2 ENABLED -builtin MODIFIABLE
add lb vserver lbvip-Access-SSL SSL 10.2.5.207 443 -persistenceType SOURCEIP -timeout 60 -httpProfileName httpProfile-WebSockets
add lb vserver lbvip-Access-HTTP-SSLRedirect HTTP 10.2.5.207 80
add responder action http_to_ssl_redirect_responderact redirect "\"https://\" + HTTP.REQ.HOSTNAME.HTTP_URL_SAFE + HTTP.REQ.URL.PATH_AND_QUERY.HTTP_URL_SAFE"
add responder policy http_to_ssl_redirect_responderpol HTTP.REQ.IS_VALID http_to_ssl_redirect_responderact
bind lb vserver lbvip-Access-HTTP-SSLRedirect AlwaysUp
bind lb vserver lbvip-Access-SSL svcgrp-Access
bind lb vserver lbvip-Access-HTTP-SSLRedirect -policyName http_to_ssl_redirect_responderpol -priority 100 -gotoPriorityExpression END -type REQUEST
set ssl vserver lbvip-Access-SSL -sslRedirect ENABLED -ssl3 DISABLED -tls11 ENABLED -tls12 ENABLED
bind ssl vserver lbvip-Access-SSL -cipherName SSLLabs-APlus
unbind ssl vserver lbvip-Access-SSL -cipherName DEFAULT
bind ssl vserver lbvip-Access-SSL -certkeyName WildCorpCom
bind ssl vserver lbvip-Access-SSL -eccCurveName ALL
```

<a id="fqdn"></a>

### VMware Access 负载均衡 FQDN

VMware Access 必须能够通过 HTTPS 443 连接到负载均衡 FQDN。负载均衡证书必须与负载均衡 FQDN 匹配，并且必须得到 VMware Access 的信任。请参阅下文了解如何将根证书导入 VMware Access。

1. 在 VMware Access 设备中，转到 **Monitor** > **Resiliency**。

   ![](img_033.webp)

2. 选择一台设备。然后在右上角单击 **VA Configuration**。

   ![](img_034.webp)

3. 在左侧单击 **Install SSL Certificates**。

   ![](img_035.webp)

4. 在右侧切换到名为 **Trusted CAs** 的选项卡。

   ![](img_036.webp)

5. 粘贴 PEM（Base64）格式的 CA 根证书。这是为绑定到负载均衡 VIP 的服务器证书签名的 CA 证书。单击 **Add**。

   ![](img_037.webp)

6. 单击 **Restart Service**。

   ![](img_038.webp)

   ![](img_039.webp)

7. 在左侧单击 **Workspace ONE Access FQDN** 页面。
8. 输入解析到负载均衡器 VIP 的 FQDN，然后单击 **Save**。

   ![](img_040.webp)

9. 设备将重新启动。

   ![](img_041.webp)

10. 连接到负载均衡的 DNS 名称，选择 **System Domain**，然后以 **admin** 身份登录。

    ![](img_042.webp)

11. 在 22.09 及更新版本中，转到 **Settings** > **New End User Portal UI**，如果尚未启用，请启用它。

    ![](img_043.webp)

12. 在较旧的 VMware Access 中：
   1. 转到 **Catalog > Settings**。

      ![](img_044.webp)

   2. 在左侧单击 **New End User Portal UI**。
   3. 在右侧，如果尚未启用，请单击 **Enable New Portal UI**。

      ![](img_045.webp)

<a id="clone"></a>

### 克隆设备

在 Identity Manager 2.7 及更新版本中，VMware 建议至少使用三个节点。请参阅 VMware Docs 上的 [Workspace ONE Access 集群建议](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/21.08/workspace_one_access_install/GUID-3BFB1D4D-D5C2-480D-94E0-31ED6B0CAA63.html)。

1. 登录设备控制台。
2. 如果看到 **/etc/udev/rules.d/70-persistent-net.rules** 文件，请将其删除。

   ![](img_046.webp)

3. 关闭原始 VMware Access 设备。

   ![](img_047.webp)

4. 右键单击 VMware Access 设备，并将其克隆到新的虚拟机。

   ![](img_048.webp)

5. 为克隆的设备命名。

   ![](img_049.webp)

6. 在 *Select clone options* 页面中，不要自定义，也不要打开机器电源。应先打开原始 VM 的电源，然后再打开新 VM 的电源。单击 **Next**。

   ![](img_050.webp)

7. 在 **Customize vApp properties** 页面中，展开 **Networking Properties**，并更改 **IP Address** 和 **Host Name (FQDN)**。单击 **Next**，然后单击 **Finish**。

   ![](img_051.webp)

8. 克隆完成后，打开原始 VMware Access 设备的电源。在原始设备完全正常运行之前，不要打开克隆设备的电源。

   ![](img_052.webp)

9. 等待原始设备完全启动（你会看到蓝色屏幕）。

   ![](img_053.webp)

10. 原始设备运行后（显示蓝色登录屏幕），即可打开新克隆设备的电源。

    ![](img_054.webp)

11. 两台设备都启动后，登录其中一台并运行 `curl -XGET 'http://localhost:9200/_cluster/health?pretty=true'`。确保显示两个节点，并且 **status** 为 green。两个节点完成集群可能需要几分钟。克隆节点在加入集群之前可能需要重启。

    ![](img_055.webp)

12. 在 VMware Access Admin Console 中，转到 **Monitor >** **Resiliency**。

    ![](img_056.webp)

13. 所有节点都应显示绿色对勾状态。

    ![](img_057.webp)

14. 重复整个本节操作，克隆第三台设备。

<a id="addtons"></a>

### 将克隆设备添加到 NetScaler ADC

1. 在 Citrix ADC 中，转到 **Traffic Management > Load Balancing > Servers**，为新设备添加一台 Server。
   ![](img_058.webp)![](img_059.webp)
2. 转到 **Traffic Management > Load Balancing > Service Groups**，编辑现有的 VMware Access Service Group。

   ![](img_060.webp)

3. 单击 **Members** 部分。

   ![](img_061.webp)

4. 绑定一个新的 **Member**，并在端口 443 上选择新设备。其余负载均衡配置应已经完成。

   ![](img_062.webp)

   ![](img_063.webp)

<a id="multidc"></a>

### 多数据中心

有关多数据中心的信息，请参阅 VMware Tech Zone 上 Workspace ONE Access Architecture 中的组件设计：[Multi-site Design](https://techzone.vmware.com/resource/workspace-one-access-architecture#multi-site-design)。

![](img_064.webp)

另请参阅 VMware Docs 上的 [Setting up a Secondary Data Center for Workspace ONE Access](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-01E56F4E-77D9-42E9-8E51-871418F0AFA5.html)。

- 主数据中心中的数据库会复制到辅助数据中心。
- 辅助数据中心中的 VMware Access 设备对辅助数据中心中的数据库具有只读连接。
- 不支持双活数据中心。辅助数据中心是热备用。
- Horizon Connection Server 组按故障转移顺序进行配置。
- Citrix ADC GSLB 或 F5 GTM 负责 VMware Access DNS 名称的故障转移。
