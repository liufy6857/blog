---
title: "STS 服务 SSL 证书无法验证"
date: 2020-03-06T00:36:00Z
lastmod: 2020-03-06T00:36:00Z
categories:
  - "network"
tags: ["VMware", "证书", "STS", "安全"]
---

在更换了带有嵌入式 PSC 的 VCSA 新证书后，我在 NSX Manager 仪表板的 Lookup Service 部分看到了断开连接（disconnected）的状态。

> [更换 vCenter Server 证书在 85% 时发生回滚](https://blog.yahyazahedi.com/2020/02/26/replacing-vcenter-server-certificates-rollback-at-85/)

当我尝试在 NSX Manager 中配置 Lookup Service 时遇到了以下错误，搜索后我找到了[这篇知识库文章（KB）](https://kb.vmware.com/s/article/2121696)。按照该 KB 中所述，我再次检查了端口，但一切似乎都正常。不过，我认为这依然是证书问题，因为在更换证书之前它是可以正常工作的。

![图片](img_001.webp)

直到我看到了这篇[文章](https://kb.vmware.com/s/article/2121696)，它对我帮助很大，在此我将其总结如下。虽然该文章针对的是外部 Platform Services Controller (PSC)，但它同样适用于带有嵌入式平台服务的 vCenter Server。

出现此问题的原因是，在更换新的 VCSA 证书后，VMware Lookup Service 中对应的服务注册信息并未更新；即使您已成功更换了证书，当诸如 NSX 之类的解决方案想要连接到 vCenter Server 或 Platform Services Controller 时，它们会去读取包含服务 URL 以及旧证书 sslTrust 字符串的服务注册信息。这里我们提供针对带有嵌入式 PSC 的 vCenter 的解决方案，如果您使用的是外部 PSC，步骤会略有不同，请参考这篇[文章](https://kb.vmware.com/s/article/2121696)。

<strong>我解决此问题的步骤如下：</strong>

<strong>1-</strong> 通过 SSH 登录到 vCenter Appliance。
<strong>2-</strong> 输入 Shell 并运行以下命令，以获取当前为 Platform Services Controller 存储的 sslTrust 锚点

```
 /usr/lib/vmidentity/tools/scripts/lstool.py list --url https://localhost/lookupservice/sdk --no-check-cert --ep-type com.vmware.cis.cs.identity.sso 2>/dev/null
```

![图片](img_002.webp)

*SSL 信任信息位于我指出的红色方括号内。*

<strong>3-</strong> 运行以下命令，获取 Platform Services Controller 在 443 端口上当前使用的 SSL 证书：

```
echo | openssl s_client -connect localhost:443
```

![图片](img_003.webp)

<strong>4-</strong> 验证返回的 SSL 证书是否匹配。在我的环境中它们并不匹配，因此我需要使用新证书来更新服务。
<strong>5-</strong> 在浏览器中打开以下地址，并使用 administrator@vsphere.local 登录。

```
https://vCenterAddress/lookupservice/mob?moid=ServiceRegistration&method=List
```

<strong>6-</strong> 在 filterCriteria 文本字段中，修改 value 字段使其仅显示标签（tags），然后单击“Invoke Method”。

![图片](img_004.webp)

<strong>7-</strong> 搜索“https://vcenteraddress:443/sdk””，并将 sslTrust 字段的内容复制到一个文本文档中。。

![图片](img_005.webp)

<strong>8-</strong> 在文本字符串开头添加 —–BEGIN CERTIFICATE—–，在文本字符串末尾添加 —–END CERTIFICATE—–，并将此文档保存为 old_machine.crt。

```
-----BEGIN CERTIFICATE-----
MIIFlzCCBH+gAwIBAgITGQAAAFnb+ntdj99qvwABAAAAWTANBgkqhkiG9w0BAQsFADBDMRUwEwYKCZImiZPyLGQBGRYFbG9jYWwxFTATBgoJkiaJk/IsZAEZFgVXT0NQUzETMBEGA1UEAxMKV09DUFMtQ0EtQTAeFw0yMDAyMTkwODIxMTZaFw0yMjAyMTkwODMxMTZaMHUxCzAJBgNVBAYTAklSMQ8wDQYDVQQIEwZUZWhyYW4xDzANBgNVBAcTBlRlaHJhbjEMMAoGA1UEChMDQVBLMRswGQYDVQQLExJWTXdhcmUgRW5naW5lZXJpbmcxGTAXBgNVBAMTEHZjc2Eud29jcHMubG9jYWwwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDFtrsFaWFIvXMqrcegC3fJPEVNTEzTMAzwOs3+H3kg+js9R0hoqKH5D7zhMiVXHi/8idOj+LzK8rcBPBEj9t7ZhrLPdv1h9kr+1H1S4BsR9Fm89kOzm9Nbd8vJmRr8vvNeBTZtUp5sMyme1+S1oeab6M4wxtMDNK5VUQe46zSUMObL06JN7eF9mJYFeF3rcfm/dmz/lVyKJV7AZfDSRp9QATb/9tKvosBnY/264Vk5jPshDrVJ/OknsSQ4QKRwWaiq2I02RT7/2KVEJ5uxmFb4ERYGq+joixCe8pr/2wvBDqOdW5WL2om9kfIDHJg+mS7j4mYxd6xlH+iNdU9NS2bjAgMBAAGjggJQMIICTDAdBgNVHQ4EFgQUn4X1+/H+GBJBm9beDtq4xBqUTbMwMwYDVR0RBCwwKoEWeS56YWhlZGlmYXJkQGFway5jby5pcoIQdmNzYS53b2Nwcy5sb2NhbDAfBgNVHSMEGDAWgBQ7dvE36o3mBbBJuTPTyKQ12QY6BDCBxgYDVR0fBIG+MIG7MIG4oIG1oIGyhoGvbGRhcDovLy9DTj1XT0NQUy1DQS1BLENOPURDLTAxLENOPUNEUCxDTj1QdWJsaWMlMjBLZXklMjBTZXJ2aWNlcyxDTj1TZXJ2aWNlcyxDTj1Db25maWd1cmF0aW9uLERDPVdPQ1BTLERDPWxvY2FsP2NlcnRpZmljYXRlUmV2b2NhdGlvbkxpc3Q/YmFzZT9vYmplY3RDbGFzcz1jUkxEaXN0cmlidXRpb25Qb2ludDCBvAYIKwYBBQUHAQEEga8wgawwgakGCCsGAQUFBzAChoGcbGRhcDovLy9DTj1XT0NQUy1DQS1BLENOPUFJQSxDTj1QdWJsaWMlMjBLZXklMjBTZXJ2aWNlcyxDTj1TZXJ2aWNlcyxDTj1Db25maWd1cmF0aW9uLERDPVdPQ1BTLERDPWxvY2FsP2NBQ2VydGlmaWNhdGU/YmFzZT9vYmplY3RDbGFzcz1jZXJ0aWZpY2F0aW9uQXV0aG9yaXR5MA4GA1UdDwEB/wQEAwIF4DA9BgkrBgEEAYI3FQcEMDAuBiYrBgEEAYI3FQiBi9kEhemTZ4SRlTOEzqIkhqzDA3GGqO5Tg96RJQIBZAIBBDANBgkqhkiG9w0BAQsFAAOCAQEAFKZiMGOy4k8pCQZW300HyQNzEpXkRJN9abtaG8ZCnaj9PbPcE3TH7T3nJyHWKkPTF6YQMzOzTj0sdXfkNGFtfqPpmdu6Elt9Vk2ew/m+o/LnXmSBAf04ijllH8wdrESjGKJKTUsBG6XtA+XDkD260EtihyAm6H9HGLG4Zv6cWfy4xVTm8BW+maLFGk0T0PihUOpv8xtySptpbmUGCBhHmRuPYDorFrG2FLDFNic6BzEyMk9feue5UBH0Tb3M21fNjXrH6hl41JfgKZQNqdiAjTqXdhnpnYpiJD/1rRAFuIQTuveshCnWiXKBUJHVlq8eTj5FRliuyfecnAjMEN2N1Q==
-----END CERTIFICATE-----
```

<strong>9-</strong> 将证书上传到 VCSA 中的某个位置，例如 <strong>/Certs/old_mahine.crt</strong>，返回 VCSA <strong>SSH</strong> 并运行以下命令。

```
 openssl x509 -in /certificates/old_machine.crt -noout -sha1 -fingerprint
```

<strong>10-</strong> 提取指纹（thumbprint）并将其保存在文本文件中。

![图片](img_006.webp)

<strong>11-</strong> 从 vCenter Appliance 中检索新证书，并将其导出到类似 <strong>/Certs/new_mahine.crt</strong> 的位置。

```
/usr/lib/vmware-vmafd/bin/vecs-cli entry getcert --store MACHINE_SSL_CERT --alias __MACHINE_CERT --output /certs/new_machine.crt
```

![图片](img_007.webp)

<strong>12-</strong> 现在我们拥有了旧 vCenter Server Appliance 的指纹以及新证书。我们必须运行更新以便完整应用新证书。切换到以下目录并运行下一条命令。

```
cd /usr/lib/vmidentity/tools/scripts/
python ls_update_certs.py --url https://vcenterserver/lookupservice/sdk --fingerprint 11:11:AF:D8:CF:27:6B:EF:F7:49:20:3E:D7:90:8C:F6:A0:A2:E2:30 --certfile /certificate/new_machine.crt --user Administrator@vsphere.local --password "Password"
```

![图片](img_008.webp)

完成后，您将看到类似于上图的消息。现在返回并尝试在 NSX Manager 中配置 Lookup Service，如您所见，配置已顺利完成。

![图片](img_009.webp)
