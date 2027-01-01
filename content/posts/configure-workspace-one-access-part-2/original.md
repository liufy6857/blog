---
title: "Configure Workspace ONE Access – Part 2"
date: 2022-12-30
source_url: "https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

Welcome to my VMware Horizon series. In the last post, I implemented and configured <strong>Workspace ONE Access</strong> and now I want to install and configure the <strong>Workspace ONE Access Connector</strong>. Workspace ONE Acces connector is a VMware Workspace ONE Access component that integrates with infrastructure such as Active Directory, RSA SecurID, and VMware Horizon to provide directory integration, user authentication, and virtual apps integration.

As I mentioned in the [previous post](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/), I configured Workspace ONE Access on the DMZ network and will configure the Connector on the internal network as shown in the following image.

![图片](img_001.webp)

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
- [<strong>Configure Workspace ONE Access – Part 2</strong>](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Installing Workspace ONE Access

1- In order to install Workspace ONE Access Connector you need a Windows Server that is a member of the domain. I have already created a new virtual machine and installed Windows Server 2019 on it and joined it to the domain. For more information and systems requirements click [here](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/21.08/ws1_access_connector_install/GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92.html#GUID-6A070A5E-3DC3-4D2F-AE5B-8A8201310C92).

2- After you prepared your Windows Server, log in to the Workspace ONE Access console “<strong>https://FQDN of Workspace ONE Access/SAAS/admin</strong>” as the <strong>System domain admin</strong>.

![图片](img_002.webp)

3- Navigate to the <strong>Integrations</strong>tab and from the left pane select <strong>Connectors</strong>and click <strong>New</strong>.

![图片](img_003.webp)

4- Click<strong>GO TO MYVMWARE.COM</strong> to be redirected to the VMware portal.

![图片](img_004.webp)

5- Download the Workspace ONE Access Connector <strong>Installer file</strong>.

![图片](img_005.webp)

6- After downloading the installer, return to the <strong>Admin Console</strong> and click <strong>Next</strong>.

7- On <strong>Download Configuration File</strong> page, enter a password for the configuration file and download it.

![图片](img_006.webp)

8- Click <strong>Close</strong> in the wizard and Copy the <strong>installer</strong>and <strong>configuration file</strong>to the <strong>Windows Server</strong> that you prepared for this purpose.

![图片](img_007.webp)

9- Run the installer file as <strong>Administrator</strong>and click <strong>Next</strong> on the Welcome page. If the server does not have <strong>Microsoft .NET Framework 4.8 Web</strong>, it will be installed first, and then installation proceeds.

![图片](img_008.webp)

10- Accept the license agreement and click <strong>Next</strong>.

![图片](img_009.webp)

11- Here you can select which service to install, leave all as default and select <strong>Next</strong>.

![图片](img_010.webp)

12- Select the <strong>downloaded configuration file</strong> and enter the password you set for it, then click <strong>Next</strong>.

![图片](img_011.webp)

13-Select <strong>Custom</strong>installation.

![图片](img_012.webp)

14- Select <strong>Enable Proxy</strong> box if required. Since I don’t have a proxy server, I skipped that and deselect <strong>Enable Proxy</strong>.

![图片](img_013.webp)

15- Select <strong>Enable Syslog</strong>box if you want to use an external <strong>Syslog</strong>server to store event messages. Enter the <strong>Syslog</strong>server’s IP address or FQDN with the port number, Since this is my lab environment, I skipped this step, because I don’t have a <strong>Syslog</strong>server.

![图片](img_014.webp)

16- Currently we do not have a <strong>Citrix</strong> environment, so click <strong>Next</strong>.

![图片](img_015.webp)

17- Click <strong>Browse</strong>to upload the root or intermediate <strong>certificates</strong>. The root certificate is necessary to:

- Establish trust between the Connector and the Horizon Connection server
- Establish trust between the enterprise services and the Workspace ONE Access

![图片](img_016.webp)

18- Accept the <strong>default port</strong> and click <strong>Next</strong>.

![图片](img_017.webp)

19- Select the <strong>certificate</strong>to use for the connector server. However, if you do not have a certificate, a self-signed certificate is generated.

![图片](img_018.webp)

If you use a self-signed certificate, you will be faced with this question in the next step, which says that you need to add the root certificate to the client’s truststores.

![图片](img_019.webp)

20- Enter the username and password of the domain user account to use to run the <strong>Kerberos Auth service</strong> and <strong>Virtual App service</strong> or click <strong>Browse</strong> and select the domain and user.

![图片](img_020.webp)

21-Review your selections and click <strong>Install</strong>.

![图片](img_021.webp)

22- After installation finishes successfully, return to <strong>Workspace ONE Access</strong> and verify that the new services appear and are in an <strong>Active</strong>state.

![图片](img_022.webp)

## Configuring Active Directory Connection

1- In the Workspace ONE Access console, under the <strong>Integrations</strong> tab, select <strong>Directories</strong> and click <strong>Add Directory</strong> and select <strong>Active Directory</strong>.

![图片](img_023.webp)

2- Enter a <strong>name</strong>for this directory and select <strong>Active Directory over Integrated Windows Authentication</strong>.

![图片](img_024.webp)

3- Enter the <strong>user name</strong> in the following format to query users and groups in <strong>Active Directory</strong>. This user must have the following permission in Active Directory and then click <strong>Save & Configure</strong>.

- Read
- Read All Properties
- Read Permissions

> A user account with a non-expiring password is recommended.

![图片](img_025.webp)

4- Select the domain and click <strong>Next</strong>.

![图片](img_026.webp)

5- Verify that attribute names are mapped to the correct Active Directory attributes. Make changes if necessary and click <strong>Next</strong>. Since these attributes are marked as required, it is important that they <strong>have a value</strong>. In my case, my users don’t have email addresses, so I have two choices: I can set a value for this attribute or I can change it from “required” to “optional”. Let’s continue and I will explain further.

![图片](img_027.webp)

6- Enter the <strong>Base DN</strong> to search for users and groups under that DN and click the <strong>Plus</strong>button. For example, if you want to search for all users and groups under <strong>Users</strong>in <strong>Active Directory</strong>, enter:

CN=users,DC=vmware,DC=local

If you specify a parent DN, as I did, all active directories will be searched.

![图片](img_028.webp)

7- Click on <strong>Select Groups</strong> to specify the group instead of selecting all of them.

![图片](img_029.webp)

8- Now all the groups under the <strong>DN</strong> are listed. Make your selections and click <strong>Save</strong>.

![图片](img_030.webp)

9- The selected group is displayed here, click <strong>Next</strong> to navigate to the user’s page.

![图片](img_031.webp)

10- Leave it at the <strong>default setting</strong> to find all users in this group, or specify the<strong>DNs of the users</strong> as I did for the group.

![图片](img_032.webp)

11- Set up a <strong>sync schedule</strong> to sync users and groups at regular intervals and click <strong>Sync Directory</strong>.

![图片](img_033.webp)

12- In my small lab, it only takes a second to synchronize <strong>users and groups</strong> from <strong>Active Directory</strong>.

![图片](img_034.webp)

13-When you navigate to the <strong>Accounts</strong>tab and select<strong>User Groups</strong>, you will notice the users under your selected group are in the state “<strong>Not Synced</strong>“. The first time you need to synchronize users manually, so click on the <strong>group name</strong>.

![图片](img_035.webp)

14- Under the <strong>Users</strong> tab, click <strong>SYNC USERS</strong>.

![图片](img_036.webp)

15- After successful synchronization, the users were not displayed. As you remember I said above that for proper synchronization all <strong>required attributes</strong> must have a value, users with missing attributes will not be synchronized. I mentioned that the users in my lab have no email address, so this attribute is null, since this attribute is <strong>required</strong>, I would like to change it to <strong>optional</strong>.

![图片](img_037.webp)

16- On the <strong>Settings</strong>tab, click <strong>User Attributes</strong>. The user attributes and the required attributes are displayed here. Uncheck <strong>Email</strong>and click <strong>Save</strong>.

![图片](img_038.webp)

17- Return to the directory and you will notice that the synchronized users are <strong>0</strong>, you can wait until the <strong>next synchronization</strong> or perform <strong>synchronization manually</strong>. I would like to perform it manually, so click the domain or the directory.

![图片](img_039.webp)

18- From the<strong>Sync</strong>menu, select <strong>Sync without Safeguards</strong>.

![图片](img_040.webp)

19- After the <strong>sync process</strong> is complete, you can see the users.

![图片](img_041.webp)

20- Login to the <strong>VMware Workspace ONE Access</strong> console as a synchronized user.

![图片](img_042.webp)

21- There is no application or desktop because Horizon Configuration is not yet complete, but the login with a user from Active Directory was performed successfully. In the next post, I will integrate Horizon with Workspace ONE Access.

![图片](img_043.webp)

I hope this is informative for you.
