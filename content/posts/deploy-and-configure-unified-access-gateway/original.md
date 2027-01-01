---
title: "Deploy and Configure Unified Access Gateway"
date: 2022-12-19
source_url: "https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

VMware Unified Access Gateway (UAG) is an appliance that acts as a security gateway for the internal network. It is normally installed in a demilitarized zone (DMZ) to ensure that the only traffic entering the corporate data center is traffic on behalf of a strongly authenticated remote user to enable secure remote access from an external network to a variety of internal resources for end users.

![图片](img_001.webp)

<strong>Unified Access Gateway</strong> or <strong>UAG</strong>is the key to VMware Horizon and Workspace ONE deployment, it provides multiple essential services for different use cases and protocols, including:

- Secure access to Horizon virtual desktops and applications
- Secure access to internal resources (VMware Tunnel)
- Secure access to internal websites (Web Reverse Proxy)
- Secure access to internal file shares or SharePoint repositories (Content Gateway)
- Secure access to email infrastructure (Secure Email Gateway)

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [<strong>Deploy and Configure Unified Access Gateway</strong>](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

This post will show you how to install and configure UAG for your environment.

## Deploy Unified Access Gateway OVF

There are two ways to deploy the UAG: manually deploying the OVA through <strong>vCenter</strong>or using <strong>Powershell</strong>to automate the process. In this example, I prefer to deploy the OVA manually via vCenter.

1- Download the [VMware Unified Access Gateway 2209](https://customerconnect.vmware.com/en/downloads/details?downloadGroup=UAG2209_DLG&productId=1363&rPId=95699) OVA file.

> There are two versions of the Unified Access Gateway OVA, Non-FIPS version and FIPS version. Normally you need the non-FIPS version.

![图片](img_002.webp)

2- After downloading the OVF file, log in to vCenter, right-click <strong>Cluster</strong>, and select <strong>Deploy OVF Template</strong>.

![图片](img_003.webp)

3- On the <strong>Select an OVF Template</strong> page, select the <strong>Local file</strong> and click <strong>Upload files</strong>. Navigate to the downloaded file and click <strong>Open</strong>. The selected file will be displayed and click <strong>Next</strong>.

![图片](img_004.webp)

4- Give a proper name and select a folder for the virtual machine and click <strong>Next</strong>.

![图片](img_005.webp)

5- On the <strong>Select a compute resource</strong> page, select a host or cluster and click <strong>Next</strong>.

![图片](img_006.webp)

6- On the <strong>Review Details</strong> page, click <strong>Next</strong>.

![图片](img_007.webp)

7- On the <strong>Configuration</strong>page, select your desired deployment configuration and click <strong>Next.</strong> Unified Access Gateway supports deployments with one, two, or three Network Interface Cards (NICs).

- The simplest deployment of UAG is with a <strong>single NIC</strong>, where all network traffic is aggregated into a single network.
- The <strong>two NICs</strong> separate unauthenticated user traffic from backend and management traffic.
- The <strong>three NICs</strong> separate all traffic from each other.

![图片](img_008.webp)

You can find more info about the type of deployment configuration [here](https://docs.vmware.com/en/Unified-Access-Gateway/2209/uag-deploy-config/GUID-FFC6B49E-07E2-42F0-AA6D-8811E5340BD6.html). In a <strong>two-NIC deployment</strong>as shown in the picture above, One NIC is used for unauthenticated Internet access or External network and the other NIC is used for authenticated back-end and management traffic. This type of deployment is suitable for production environments. I have also chosen this type of configuration for this example.

![图片](img_009.webp)

8- On the <strong>Select storage</strong> page, select virtual disk format and a data store and then click <strong>Next</strong>.

![图片](img_010.webp)

9- On the <strong>Select networks</strong>page, select the destination of each source and click <strong>Next</strong>. Because I selected Two-NIC configurations, the Internet should go through one NIC, and management and backend traffic should go through another NIC.

![图片](img_011.webp)

10- On the <strong>Customize template</strong>page, set IPMode <strong>STATICV4</strong>for NIC1 and NIC2 and scroll down.

![图片](img_012.webp)

11- Enter the IPv4 address of NIC1 (eth0) used for the <strong>internet network</strong> (external network) interface and scroll down.

![图片](img_013.webp)

12- Enter DNS addresses, Subnet Mask, and Default Gateway. (I pointed to the internal DNS server, which is located in the DMZ)

![图片](img_014.webp)

13- Enter the IPv4 address of NIC2 (eth1) used for the <strong>management</strong>and <strong>backend network</strong>interface and scroll down.

![图片](img_015.webp)

14- Enter the <strong>Unified Gateway Appliance Name</strong> and scroll down.

![图片](img_016.webp)

15-Specify a <strong>username</strong>and <strong>password</strong>for the <strong>UAG VM</strong> for access to the <strong>console</strong>and scroll down.

![图片](img_017.webp)

16- Enter the password for the <strong>admin</strong> user.

![图片](img_018.webp)

17- Leave other settings as default and click <strong>Next</strong> and then <strong>Finish</strong>. After the virtual machine is deployed successfully, power it on. It should detect both IP addresses you entered during deployment.

![图片](img_019.webp)

## Configure Unified Access Gateway

1- Access to the UAG Administration Console Login using the IP address of UAG with port 9443.

Https://IP of UAG:9443/admin/index.html

![图片](img_020.webp)

2-Log in with the <strong>admin</strong>user and the password you entered during deployment. After A successful login, you redirect to the window where you can import settings or manually configure the UAG appliance. Click <strong>Select</strong> under <strong>Configure Manually</strong>.

![图片](img_021.webp)

3- Under<strong>General Settings</strong>, click on the show toggle next to <strong>Edge Service Settings</strong>, it switches to green after you clicked, and then click the gear icon next to <strong>Horizon Settings</strong>.

![图片](img_022.webp)

4- Enable <strong>Horizon</strong> and configure the following parameters and click <strong>Save</strong>.

![图片](img_023.webp)

- In the <strong>Connection Server URL</strong> field, enter the FQDN of the connection server or load balancer if your connection server is behind the load balancer. Since my domain contains<strong>.local</strong> and it appears that the new <strong>systemd-resolved</strong> method uses <strong>.local</strong> exclusively for <strong>multicast DNS</strong>, I need to edit <strong>resolve.conf</strong>. For more information and instructions visit [this link](https://roderikdeblock.com/vmware-uag-not-using-dns/).

![图片](img_024.webp)

- In the <strong>Connection Server URL Thumbprints</strong> field, enter “`sha1=Horizon Certificate` `Thumbprint` “. To obtain the thumbprint, browse to the Horizon Connection and click the certificate to open the certificate properties, on the <strong>Details tab</strong>, you can find the thumbprint.

![图片](img_025.webp)

- Enable <strong>PCoIP</strong>, <strong>Blast,</strong>and <strong>Tunnel</strong>.
- In the <strong>PCoIP External URL</strong> field, enter the external IP address of UAG with the port number (4172). If you are using a load balancer to balance between multiple UAGs, enter the IP address of the load balancer. Clients that use the PCoIP display protocol can use the PCoIP Secure Gateway.
- In the <strong>Blast External URL</strong> field, enter the FQDN of the load balancer or UAG (https://:8443). It enables users to make secure connections through <strong>Blast Secure Gateway</strong>.
- In the<strong>Tunnel External URL</strong> field, enter the FQDN of the load balancer or UAG (https://:443). Clients that use the RDP display protocol can use the secure tunnel.

![图片](img_026.webp)

5- After you click the<strong>Save</strong>button, all items should be <strong>GREEN</strong>, indicating that the appliance can communicate with the Horizon Connection Server using the various configured protocols.

![图片](img_027.webp)

6. When you are using UAG, you need to [disable the secure gateways](https://docs.vmware.com/en/VMware-Horizon/2209/horizon-installation/GUID-5E008047-8312-40A9-985D-11EA304CBB26.html) on the Connection Server and enable these gateways on the UAG. I have enabled gateways on UAG right now, So I just need to disable them on the Connection Server. In Horizon Administrator Console, navigate to <strong>Settings</strong>, <strong>Servers</strong>, and <strong>Connection Server</strong>, select your Connection Server, and click the <strong>Edit</strong>button.

![图片](img_028.webp)

7- Uncheck the following options and select “<strong>Do not use Blast Secure Gateway</strong>” and click <strong>OK</strong>.

- Use Secure Tunnel connection to machine
- Use PCoIP Secure Gateway for PCoIP connections to machine

![图片](img_029.webp)

8- Try to access Horizon from outside the internal network by using the FQDN of the load balancer or UAG. You can connect through VMware Horizon Client or a browser. You should probably receive the following error message when you try to access it.

![图片](img_030.webp)

The reason for this error is that the <strong>URL that users (or you) are trying to connect</strong>, must be included in the list of known origins for each connection server. This list can be edited by logging into the server acting as Horizon Connection, stopping the “<strong>VMware Horizon View Security Gateway Component</strong>” and then editing the locked.properties file at this address: “C:\Program Files\VMware\VMware View\Server\sslgateway\conf” (this is the default location) and then restarting the service. In this example, my <strong>external IP address</strong> and <strong>external FDQN</strong> need to be added to this list. You can find more information about this error in [this link](https://kb.vmware.com/s/article/85801?lang=en_US).

![图片](img_031.webp)

9 -As you can see, this time I can access the external URL of UAG without any problem. I logged in to Horizon desktop with an authorized user.

![图片](img_032.webp)

It worked and I can see the list of applications and desktops available.

![图片](img_033.webp)

I hope this is informative for you. If you have any questions, please do not hesitate to contact me.
