---
title: "重置vCenter的SSL证书"
date: 2023-05-24T17:20:05
lastmod: 2023-10-18T10:06:09
categories:
  - "security"
tags: ["虚拟化", "SSL", "vCenter", "vcsa", "证书", "过期"]
params:
  original_url: "https://omom.cc:4433/?p=2831"
aliases:
  - "/posts/重置vcenter的ssl证书/"
---
在 vCenter Appliance 中运行以下命令：
验证vCenter证书
在 vCenter Appliance 中运行以下命令：
```c
for store in $(/usr/lib/vmware-vmafd/bin/vecs-cli store list | grep -v TRUSTED_ROOT_CRLS); do echo &quot;[*] Store :&quot; $store; /usr/lib/vmware-vmafd/bin/vecs-cli entry list --store $store --text | grep -ie &quot;Alias&quot; -ie &quot;Not After&quot;;done;
```
在 Windows vCenter Server 中运行：
```c
$VCInstallHome = [System.Environment]::ExpandEnvironmentVariables(&quot;%VMWARE_CIS_HOME%&quot;);foreach ($STORE in &amp;&quot;$VCInstallHome\vmafdd\vecs-cli&quot; store list){Write-host STORE: $STORE;&amp;&quot;$VCInstallHome\vmafdd\vecs-cli&quot; entry list --store $STORE --text | findstr /C:&quot;Alias&quot; /C:&quot;Not After&quot;}
```

将出现类似于以下内容的输出：

![](img_001.jpg)


启动 vSphere 6.x Certificate Manager。
对于vCenter Server 6.x Appliance:

/usr/lib/vmware-vmca/bin/certificate-manager
对于 Windows vCenter Server 6.x:

C:\Program Files\VMware\vCenter Server\vmcad\certificate-manager
选择选项 4（Regenerate a new VMCA Root Certificate and replace all certificates）

> 也可以选择选项 8（Reset all Certificates）。 这两个选项执行相同的功能。(我一般会使用选项8)
![](img_002.jpg)

在系统提示时，提键入 administrator@vsphere.local 密码。
 
如果这是首次在此系统上重新生成 VMCA 证书，则会要求您配置 certool.cfg。 在后续任务中，会建议您重用这些值。

注意： 这些值将用于定义 VMCA 颁发的证书。

根据 VMCA 的提示，输入以下项的值：
```c
Please configure certool.cfg file with proper values before proceeding to next step.
Press Enter key to skip optional parameters or use Default value.
Enter proper value for &#039;Country&#039; [Default value : US] : (注意: Country 值应仅为 2 位字母)
Enter proper value for &#039;Name&#039; [Default value : Acme] :
Enter proper value for &#039;Organization&#039; [Default value : AcmeOrg] :
Enter proper value for &#039;OrgUnit&#039; [Default value : AcmeOrg Engineering] :
Enter proper value for &#039;State&#039; [Default value : California] :
Enter proper value for &#039;Locality&#039; [Default value : Palo Alto] :
Enter proper value for &#039;IPAddress&#039; [optional] :
Enter proper value for &#039;Email&#039; [Default value : email@acme.com] :
Enter proper value for &#039;Hostname&#039; [Enter valid Fully Qualified Domain Name(FQDN), For Example : example.domain.com] :
Enter proper value for VMCA &#039;Name&#039; :  (注意：vCenter Server 6.0 U3、6.5 及更高版本将要求提供此信息，您可以在此字段中使用 vCenter Server 的 FQDN。 它将作为 VMCA 根证书的公用名)
键入是 (Y) 确认请求，然后继续。
You are going to regenerate Root Certificate and all other certificates using VMCA
Continue operation : Option[Y/N] ? : Y
```
