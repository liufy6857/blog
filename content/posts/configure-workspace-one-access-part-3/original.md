---
title: "Configure Workspace ONE Access – Part 3"
date: 2023-01-13
source_url: "https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

Welcome to another post in this series, but not the last! If you’ve followed all the steps I’ve outlined, you should already have a configured Workspace ONE and be able to log in to it, but there was nothing there yet! In this post, I’ll show you how to configure Horizon to give Workspace One access to Horizon resources such as applications and virtual machines.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [<strong>Configure Workspace ONE Access – Part 3</strong>](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Configure Horizon in Workspace ONE Access

1- Log in to the Workspace ONE Access console and under the <strong>Resources</strong>tab, select <strong>Virtual Apps Collections</strong> and click <strong>GET STARTED</strong>. If you are visiting this page for the second time, click <strong>New</strong>.

![图片](img_001.webp)

2- Select <strong>Horizon</strong>as the source type.

![图片](img_002.webp)

3- In the <strong>New Horizon Collection</strong> wizard, enter a <strong>Name</strong>for this collection, select the <strong>connector</strong> and click <strong>Next</strong>.

![图片](img_003.webp)

4- Click <strong>Add a POD</strong> to enter Horizon connections information

![图片](img_004.webp)

5- Enter the FQDN of the connection server and specify the username and password for this connection server. Leave the other settings as default for now and click <strong>Add</strong>.

![图片](img_005.webp)

3- After successful authorization, your connection server should be displayed here, and click <strong>Next</strong>.

![图片](img_006.webp)

4- Set <strong>how often</strong> Horizon resources should be <strong>synchronized</strong> with Workspace ONE. You can also set a threshold for the number of changes in the resources at each synchronization, but the first time this configuration is ignored and synchronization occurs without any limit. By default, the threshold is set to 10% for all categories. I leave the security settings at the default values for now and click <strong>Next</strong>.

![图片](img_007.webp)

5- Review the selections and click <strong>Save</strong>.

![图片](img_008.webp)

6- Horizon has been successfully added to Workspace ONE. Now you can customize the users to connect to a specific connection server based on the network range, and you can also specify the Client Access FQDNs. Click the virtual app collection you created, and on the <strong>Network Ranges</strong> tab, select <strong>ALL RANGES</strong> and Client Access FQDNs for end users (I added my external UAG URL in this case).

![图片](img_009.webp)

7- Now under the <strong>Overview</strong> tab, select <strong>SYNC,</strong>and from the drop-down menu select <strong>Sync without safeguards</strong>.

![图片](img_010.webp)

8- If you go to the <strong>Virtual Apps</strong> under <strong>Resources</strong> tab, you will see syncronized application and desktops.

![图片](img_011.webp)

9- In next step, I will configuire SAML to allow users to launch desktops and applications using <strong>single sign-on</strong>, because without the SAML configuration, end users will need a second login procedure.

## Configure SAML Authentication

1- In Workspace ONE under <strong>Resources</strong> tab, select <strong>Virtual Apps</strong> and click <strong>SETTINGS</strong>.

![图片](img_012.webp)

2- From the left pane, select <strong>SAML Metadata</strong> and click <strong>Copy URL</strong> next to the <strong>Identity Provider (IdP) metadata</strong> link.

![图片](img_013.webp)

3- Log in to the Horizon Console and from the left pane, select <strong>Servers,</strong>and then under <strong>Connection Server</strong> select the connection server and click <strong>Edit</strong>.

![图片](img_014.webp)

4- On the <strong>Authentication</strong> tab, select Required from the <strong>Delegation of authentication to VMware Horizon</strong>drop-down menu and click on <strong>Manage SAML Authenticators</strong>.

| <strong>Disabled</strong> | Remote desktops and applications run <strong>only</strong>from <strong>Horizon Client</strong>. |
| --- | --- |
| <strong>Allowed</strong> | Remote desktops and applications from <strong>both Horizon Client</strong> and <strong>Workspace ONE Access</strong> or a <strong>third-party</strong> device. |
| <strong>Required</strong> | Remote desktops and applications <strong>only</strong>from <strong>Workspace ONE Access</strong>or a <strong>third-party</strong> device. |

![图片](img_015.webp)

5- Click <strong>Add</strong>in the new window.

![图片](img_016.webp)

6- Enter a proper name for this <strong>Authenticator</strong> and paste the URL you copied in the previous steps into the<strong>Metadata URL</strong> field.

![图片](img_017.webp)

7- If you are not using a valid certificate, a warning message is displayed. Click <strong>View Certificate</strong> and accept it.

![图片](img_018.webp)

8- As you can see, the SAML authenticator has been successfully added and its status is <strong>enabled</strong> and click <strong>OK</strong>.

![图片](img_019.webp)

9- Select <strong>Enable Workspace ONE mode</strong> and enter the Workspace ONE FQDN in the field.

![图片](img_020.webp)

10- Now log in to the <strong>VMware Workspace ONE Access</strong> console. You can view the desktop and applications in the Workspace ONE Access console and also launch the resources without having to re-enter your credentials.

![图片](img_021.webp)

I hope this is informative for you.
