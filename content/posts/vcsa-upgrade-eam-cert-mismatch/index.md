---
title: "升级VCSA后，或者升级失败；更新证书后EAM证书不匹配"
date: 2024-07-21T22:13:26
categories:
  - "security"
tags: ["虚拟化", "EAM", "vcsa", "证书"]
params:
  original_url: "https://omom.cc:4433/?p=3845"
aliases:
  - "/posts/升级vcsa后-或者升级失败-更新证书后eam证书不匹配/"
---
- ESX Agent Manager solution user fails to log in.
- In the /var/log/vmware/eam/eam.log (on VCSA) file or the C:\ProgramData\VMware\vCenterServer\logs\eam\eam.log (on Windows) file for the ESX Agent Manager (EAM), you see entries similar to:


```liunx 
YYYY-MM-DDTHH:MM:SS.MSZ | INFO | eam-0 | VcConnection.java | 167 | Connecting to vCenter as com.vmware.vim.eam extension
YYYY-MM-DDTHH:MM:SS.MSZ | INFO | eam-0 | VcConnection.java | 603 | Connecting to https://vCenter_Server_FQDN:8089/sdk/vimService via vCenter proxy http://localhost:80
YYYY-MM-DDTHH:MM:SS.MSZ | DEBUG | http-bio-0.0.0.0-15005-exec-1 | AllowAllSamlTokenPolicy.java | 24 | HealtStatus request&#039;s token subject name: machine-7502fb4c-3521-48c7-93ed-3d1865e0fff1, subject domain: vsphere.local
YYYY-MM-DDTHH:MM:SS.MSZ | ERROR | eam-0 | VcConnection.java | 179 | Failed to login to vCenter as extension. vCenter has probably not loaded the EAM extension.xml yet.: Cannot complete login due to an incorrect user name or password.
YYYY-MM-DDTHH:MM:SS.MSZ | WARN | eam-0 | VcListener.java | 114 | Trying to recover from error
(vim.fault.InvalidLogin) {
faultCause = null,
faultMessage = null
}
at sun.reflect.GeneratedConstructorAccessor82.newInstance(Unknown Source)
at sun.reflect.DelegatingConstructorAccessorImpl.newInstance(Unknown Source)
at java.lang.reflect.Constructor.newInstance(Unknown Source)
at java.lang.Class.newInstance(Unknown Source)
at com.vmware.vim.vmomi.core.types.impl.ComplexTypeImpl.newInstance(ComplexTypeImpl.java:173)
at com.vmware.vim.vmomi.core.types.impl.DefaultDataObjectFactory.newDataObject(DefaultDataObjectFactory.java:26)
at com.vmware.vim.vmomi.core.soap.impl.unmarshaller.ComplexStackContext.&lt;init&gt;(ComplexStackContext.java:31)
at com.vmware.vim.vmomi.core.soap.impl.unmarshaller.UnmarshallerImpl$UnmarshallSoapFaultContext.parse(UnmarshallerImpl.java:141)
at com.vmware.vim.vmomi.core.soap.impl.unmarshaller.UnmarshallerImpl$UnmarshallSoapFaultContext.unmarshall(UnmarshallerImpl.java:102)
at com.vmware.vim.vmomi.core.soap.impl.unmarshaller.UnmarshallerImpl.unmarshalSoapFault(UnmarshallerImpl.java:89)
at com.vmware.vim.vmomi.core.soap.impl.unmarshaller.UnmarshallerImpl.unmarshalSoapFault(UnmarshallerImpl.java:84)
at com.vmware.vim.vmomi.client.common.impl.SoapFaultStackContext.setValue(SoapFaultStackContext.java:41)
at com.vmware.vim.vmomi.client.common.impl.ResponseUnmarshaller.unmarshal(ResponseUnmarshaller.java:112)
at com.vmware.vim.vmomi.client.common.impl.ResponseImpl.unmarshalResponse(ResponseImpl.java:273)
at com.vmware.vim.vmomi.client.common.impl.ResponseImpl.setResponse(ResponseImpl.java:230)
at com.vmware.vim.vmomi.client.http.impl.HttpExchangeBase.parseResponse(HttpExchangeBase.java:144)
at com.vmware.vim.vmomi.client.http.impl.HttpExchange.run(HttpExchange.java:51)
at com.vmware.vim.vmomi.client.http.impl.HttpProtocolBindingBase.executeRunnable(HttpProtocolBindingBase.java:186)
at com.vmware.vim.vmomi.client.http.impl.HttpProtocolBindingImpl.send(HttpProtocolBindingImpl.java:77)
at com.vmware.vim.vmomi.client.common.impl.MethodInvocationHandlerImpl$CallExecutor.sendCall(MethodInvocationHandlerImpl.java:581)
at com.vmware.vim.vmomi.client.common.impl.MethodInvocationHandlerImpl$CallExecutor.executeCall(MethodInvocationHandlerImpl.java:562)
at com.vmware.vim.vmomi.client.common.impl.MethodInvocationHandlerImpl.completeCall(MethodInvocationHandlerImpl.java:348)
at com.vmware.vim.vmomi.client.common.impl.MethodInvocationHandlerImpl.invokeOperation(MethodInvocationHandlerImpl.java:308)
at com.vmware.vim.vmomi.client.common.impl.MethodInvocationHandlerImpl.invoke(MethodInvocationHandlerImpl.java:182)
at com.sun.proxy.$Proxy48.loginExtensionByCertificate(Unknown Source)
at com.vmware.eam.vc.VcConnection.connectEam(VcConnection.java:171)
at com.vmware.eam.vc.VcListener.login(VcListener.java:149)
at com.vmware.eam.vc.VcListener.main(VcListener.java:129)
at com.vmware.eam.vc.VcListener.call(VcListener.java:111)
at com.vmware.eam.vc.VcListener.call(VcListener.java:60)
at com.vmware.eam.async.impl.AuditedJob.call(AuditedJob.java:35)
at com.vmware.eam.async.impl.FutureRunnable.run(FutureRunnable.java:52)
at java.util.concurrent.ThreadPoolExecutor.runWorker(Unknown Source)
at java.util.concurrent.ThreadPoolExecutor$Worker.run(Unknown Source)
at java.lang.Thread.run(Unknown Source)
YYYY-MM-DDTHH:MM:SS.MSZ | INFO | eam-0 | VcListener.java | 121 | Retrying in 10
```
> Note: The preceding log excerpts are only examples. Date, time, and environmental variables may vary depending on your environment.

- Unable to deploy VIBs to your ESXi hosts from NSX for vSphere or vCloud Networking and Security.
- vCenter Server experiences high CPU usage.

# On vCenter Server for Windows
1. Connect to vCenter Server through a Console or Remote desktop session.
2. Open an elevated command prompt.
3. Create a temporary directory named c:\certificate.
4. Run this command to retrieve the vpxd-extension solution user certificate and key:
```
&quot;%VMWARE_CIS_HOME%&quot;\vmafdd\vecs-cli entry getcert --store vpxd-extension --alias vpxd-extension --output c:\certificate\vpxd-extension.crt
```
```
&quot;%VMWARE_CIS_HOME%&quot;\vmafdd\vecs-cli entry getkey --store vpxd-extension --alias vpxd-extension --output c:\certificate\vpxd-extension.key
 &#x60;&#x60;&#x60;
 
5. Navigate to C:\Program Files\VMware\vCenter Server\vpxd\scripts:

```
cd C:\Program Files\VMware\vCenter Server\vpxd\scripts
```

&gt; Note: The path listed is for a default install of vCenter Server. If you have customized the install location of vCenter Server, change the directory accordingly.
 
6. Run this command to update the extension&#039;s certificate with vCenter Server:

```
"%VMWARE_PYTHON_BIN%" updateExtensionCertInVC.py -e com.vmware.vim.eam -c C:\Certificate\vpxd-extension.crt -k C:\Certificate\vpxd-extension.key -s <PNID/FQDN of vCenter Server> -u Administrator@vsphere.local
```

&gt; Note: The default user and domain is Administrator@vsphere.local. If this was changed during configuration, change the domain to match your environment.
 
7. When prompted, enter the &#x60;Administrator@vsphere.local&#x60; password.
8. Navigate to the &#x60;C:\Program Files\VMware\vCenter Server\bin&#x60; folder:

```
cd C:\Program Files\VMware\vCenter Server\bin
```
 
9. Restart the VMware ESX Manager service with these commands:

```
service-control --stop EsxAgentManager
service-control --start EsxAgentManager
```

# On the vCenter Server Appliance

1. Log in to the vCenter Server Appliance using SSH.
2. Run this command to enable access the Bash shell (Note: this is applicable only on vCenter Server 6.0):

```
shell.set --enabled true
```

3. Type &#x60;shell&#x60; and press Enter.
4. Run this command to retrieve the vpxd-extension solution user certificate and key:

```
mkdir /certificate
```

```
/usr/lib/vmware-vmafd/bin/vecs-cli entry getcert --store vpxd-extension --alias vpxd-extension --output /certificate/vpxd-extension.crt
```

```
/usr/lib/vmware-vmafd/bin/vecs-cli entry getkey --store vpxd-extension --alias vpxd-extension --output /certificate/vpxd-extension.key
 ```
 
5. Run this command to update the extension's certificate with vCenter Server.

```
python /usr/lib/vmware-vpx/scripts/updateExtensionCertInVC.py -e com.vmware.vim.eam -c /certificate/vpxd-extension.crt -k /certificate/vpxd-extension.key -s &lt;PNID/FQDN of vCenter Server&gt; -u Administrator@vsphere.local
```
> Note: The default user and domain is Administrator@vsphere.local. If this was changed during configuration, change the domain to match your environment. When prompted, type in the Administrator@vsphere.local password.
 
6. Restart the VMware ESX Manager service with these commands:

```
service-control --stop vmware-eam
service-control --start vmware-eam
```

- In certain situations, you might receive the error "certificate verify failed: Hostname mismatch, certificate is not valid for 'sdkTunnel'". This error can be safely ignored if you are getting the error after the message "Successfully updated certificate for "com.vmware.vim.eam" extension" as this message confirms that Extension certificate updated successfully with vCenter Server.

```
root@hostname [ ~ ]# python /usr/lib/vmware-vpx/scripts/updateExtensionCertInVC.py -e com.vmware.vim.eam -c /certificate/vpxd-extension.crt -k /certificate/vpxd-extension.key -s vcsa1.test.com -u Administrator@vsphere.local
Password to connect to VC server for user=&quot;Administrator@vsphere.local&quot;:
2021-03-11T22:31:22.517Z  Updating certificate for &quot;com.vmware.vim.eam&quot; extension
2021-03-11T22:31:22.649Z  Successfully updated certificate for &quot;com.vmware.vim.eam&quot; extension
Traceback (most recent call last):
  File &quot;/usr/lib/vmware-vpx/scripts/updateExtensionCertInVC.py&quot;, line 175, in &lt;module&gt;
    update_extension_cert_in_VC()
  File &quot;/usr/lib/vmware-vpx/scripts/updateExtensionCertInVC.py&quot;, line 163, in update_extension_cert_in_VC
    sessionMgr = si.content.sessionManager
  File &quot;/usr/lib/vmware/site-packages/pyVmomi/VmomiSupport.py&quot;, line 577, in __call__
    return self.f(*args, **kwargs)
  File &quot;/usr/lib/vmware/site-packages/pyVmomi/VmomiSupport.py&quot;, line 382, in _InvokeAccessor
    return self._stub.InvokeAccessor(self, info)
  File &quot;/usr/lib/vmware/site-packages/pyVmomi/StubAdapterAccessorImpl.py&quot;, line 42, in InvokeAccessor
    return self.InvokeMethod(mo, info, (prop, ))
  File &quot;/usr/lib/vmware/site-packages/pyVmomi/SoapAdapter.py&quot;, line 1525, in InvokeMethod
    conn.request(&#039;POST&#039;, self.path, req, headers)
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 1277, in request
    self._send_request(method, url, body, headers, encode_chunked)
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 1323, in _send_request
    self.endheaders(body, encode_chunked=encode_chunked)
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 1272, in endheaders
    self._send_output(message_body, encode_chunked=encode_chunked)
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 1032, in _send_output
    self.send(msg)
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 972, in send
    self.connect()
  File &quot;/usr/lib/python3.7/http/client.py&quot;, line 1447, in connect
    server_hostname=server_hostname)
  File &quot;/usr/lib/python3.7/ssl.py&quot;, line 423, in wrap_socket
    session=session
  File &quot;/usr/lib/python3.7/ssl.py&quot;, line 870, in _create
    self.do_handshake()
  File &quot;/usr/lib/python3.7/ssl.py&quot;, line 1139, in do_handshake
    self._sslobj.do_handshake()
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for &#039;sdkTunnel&#039;. (_ssl.c:1076)
```
