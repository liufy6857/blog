---
title: "证书不能删除，因为它是使用由1MP节点(s)"
date: 2025-01-23T15:23:56
categories:
  - "network"
tags: ["虚拟化", "NSX-T", "证书"]
params:
  original_url: "https://omom.cc:4433/?p=4161"
aliases:
  - "/posts/证书不能删除-因为它是使用由1mp节点-s/"
---
试图删除的证书中包含-T管理失败的错误：

证书不能删除，因为它是使用由1MP节点(s)。
这是由于证书没有被释放之后，它被用来之前通过一个务-T控制器节点。

要解决这个第一个得到详细的证书的问题。

`GET https://nsx.vmwire.com/api/v1/trust-management/certificates/<cert-id>`
在底部的体的响应你会看到的东西如下：

```shell
{
    &quot;service_type&quot;: &quot;CMB_API&quot;,
    &quot;node_id&quot;: &quot;c1862a42-f52e-af01-f090-ed6482cad394&quot;
}&#039;
```

现在可以SSH到NSX Manager节点使用admin账号登录
然后使用`st e`进入系统控制CLI
```shell
curl -k -X POST -H &quot;Content-Type: application/json&quot; -H &#039;X-NSX-Username:admin&#039; -H &#039;X-NSX-Groups:superuser&#039; -d &#039;{&quot;service_type&quot;:&quot;CBM_API&quot;,&quot;node_id&quot;:&quot;a1c41542-e74f-d82f-fac3-628fe4ed4f4b&quot;}&#039;  &quot;http://localhost:7440/nsxapi/api/v1/trust-management/certificates/6cce6bb2-d14b-4d55-b2f1-495c574b7ce5?action=release&quot;
```
可以通过这个命令进行证书的释放

```txt
service_type&quot;:&quot;CBM_API(修改为对应的证书类型)
node_id&quot;:&quot;a1c41542-e74f-d82f-fac3-628fe4ed4f4b（修改为对应的node id）
6cce6bb2-d14b-4d55-b2f1-495c574b7ce5?action=release（修改为对应的证书id）
```

执行完成后此时可以在NSX UI界面删除证书
