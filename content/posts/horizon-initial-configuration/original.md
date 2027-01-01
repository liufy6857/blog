---
title: "Horizon Initial Configuration"
date: 2022-11-15
source_url: "https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

In the last post, I installed Horizon Connection Server and now I want to configure the Connection Server to be able to create pools of desktops and RDSH-published applications. This configuration includes the following tasks:

- Creating appropriate domain users and OUs
- Adding vCenter Server
- Appointing an instant-clone domain administrator
- Entering the license key
- Setting up the event database

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- <strong>[Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)</strong>
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## <strong>Creating appropriate domain users and OUs</strong>

1- Log in to the Active Directory and open <strong>Active Directory Users and Computers</strong> from Server Manager.

![图片](img_001.webp)

2- Create one organizational unit (OU) for Horizon and two sub-organizational units for users and virtual machines farm. and then create two organizational units in the farm for Desktop pools and RDSH-Servers. In order to create OU, right-click the domain name, <strong>New</strong>, and <strong>Organizational Unit</strong>.

![图片](img_002.webp)

> Depending on your environment and architecture, you may need different OU structures. This is my prefer way to differentiate between different types of servers, desktop, and users to apply better policies, but it may not fit your environment.

3- Create a user account in Active Directory that is responsible for creating and deleting cloned desktops and servers.

![图片](img_003.webp)

4- This user needs to have some privileges to create and delete VMs in the organization unit. In this step, I will assign permissions to this user so that the user account can manage computer accounts in the “<strong>Farm</strong>” OU. To delegate control of OUs, right-click on OU and select <strong>Delegate Control</strong>. On the <strong>Users or Groups</strong> page, enter the name of the domain user you just created; in my example, this is <strong>Horizonuser,</strong> and click <strong>Next</strong>.

![图片](img_004.webp)

5- Select Create a custom task to delegate, and click <strong>Next</strong>.

6- Select the following checkboxes and click <strong>Next</strong>.

![图片](img_005.webp)

7- Select the following checkboxes and click <strong>Next</strong>and then <strong>Finish</strong>.

![图片](img_006.webp)

Now you are sure that control of the OU has been delegated to the right user account with the right permissions.

## <strong>Adding vCenter Server</strong>

vCenter plays an important role in Horizon, it creates and manages the virtual machines used in Horizon desktop pools automatically.

> It is recommended to create a new user in vCenter for Horizon and not use the predefined Administrator user for this purpose. This user must have certain privileges, which are specified in [this link](https://docs.vmware.com/en/VMware-Horizon/2206/horizon-installation/GUID-467F552F-3034-4917-A985-B5E5FEC5C68F.html).

In this case, I created a new role “Horizon Administrator Role” with [appropriate permissions](https://docs.vmware.com/en/VMware-Horizon/2206/horizon-installation/GUID-467F552F-3034-4917-A985-B5E5FEC5C68F.html) and then assigned that role to the “horizonuser” that I created in the active directory.

![图片](img_007.webp)

1- Log in to the Horizon web console with an admin user account.

> URL: https://Connection Server FQDN/admin/

1- In the Horizon console, navigate to <strong>Settings</strong>, <strong>Servers</strong>, and then click the <strong>Add</strong> button under the<strong>vCenter Servers</strong> tab

![图片](img_008.webp)

2- Complete the following fields and then click <strong>Next</strong>.

![图片](img_009.webp)

> Enter the vCenter FQDN, user, and password, and leave the other text boxes as default.

3- Since I did not change the certificate in my lab, I received the message “Invalid certificate detected”, click <strong>View Certificate</strong> and then click <strong>Accept</strong>.

4- On the remaining pages, click <strong>Next</strong>to accept the default settings and then click <strong>Submit</strong>.

![图片](img_010.webp)

## <strong>Appointing an instant-clone domain administrator</strong>

I already have created a domain user account and added vCenter to Horizon with that user. Now I want to add this user to Horizon as an instance clone domain account to be able to join the cloned virtual machines to the domain and create and manage a computer account in Active Directory.

1- In the Horizon console, navigate to <strong>Settings</strong>, <strong>Domains</strong>, and then click the <strong>Add</strong> button under <strong>Instant Clone Domain Accounts</strong> tab.

![图片](img_011.webp)

2- Enter the username and password for the user you created earlier for this purpose and click <strong>Ok</strong>.

![图片](img_012.webp)

## <strong>Entering the license key</strong>

1- In the Horizon console, navigate to <strong>Settings</strong>, <strong>Product Licensing, and Usage</strong>, and then click the <strong>Edit License</strong>button under the<strong>Licensing</strong>tab.

![图片](img_013.webp)

2- Enter the serial number and click <strong>OK</strong>.

![图片](img_014.webp)

3- Verify if the license is the same as the one purchased.

## <strong>Setting up the event database</strong>

You can configure Horizon to record events in a Microsoft SQL Server or Oracle database. I use SQL Server to record events such as end-user actions, administrator actions, alerts about system failures, and so on.

> I have currently SQL Server 2019 installed and configured.

1- Log in to the server where SQL Server is installed and <strong>connect</strong>to SQL via SQL Server Management Studio. If you don’t have SQL Server Management, you can download it from [here](https://learn.microsoft.com/en-us/sql/ssms/download-sql-server-management-studio-ssms?view=sql-server-ver16).

2- Right-click <strong>Databases</strong>, and select <strong>New Database</strong>.

![图片](img_015.webp)

3- Create a new Database for Horizon events and leave the other settings as default, and click <strong>OK</strong>.

![图片](img_016.webp)

4- To connect Horizon View to the SQL server, you need a login, so, expand the <strong>Security</strong> folder, right-click <strong>Logins</strong>, and select <strong>New Login</strong>

![图片](img_017.webp)

5- Enter the login name and proper password. Select <strong>SQL Server authentication</strong> and Set the default database to the database you have already created for Horizon events.

> Windows authentication is not supported

![图片](img_018.webp)

6- Under <strong>Server Roles</strong>, check the <strong>sysadmin</strong> box.

![图片](img_019.webp)

7- Under <strong>User Mapping</strong>, in the <strong>Users mapped to this login</strong> section, check the box for the <strong>HorizonEvents</strong> database, and click <strong>OK</strong>.

![图片](img_020.webp)

8- Now come back to the Horizon console, navigate to <strong>Settings</strong>, then <strong>Event Configuration</strong>, and click the <strong>Edit</strong>button.

![图片](img_021.webp)

9- Complete the following fields and then click <strong>OK</strong>.

![图片](img_022.webp)

10- As you can see, the event database is successfully configured.

![图片](img_023.webp)

Now I have initialized the mandatory or important configuration of Horizon. The next step will be to create a desktop pool.

Please share this article if you think it’s worth sharing. If you have any questions please do not hesitate to contact me on Linkedin, by Email, or by commenting here.
