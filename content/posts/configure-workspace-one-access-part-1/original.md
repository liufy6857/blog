---
title: "Configure Workspace ONE Access – Part 1"
date: 2022-12-22
source_url: "https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

VMware <strong>Workspace ONE</strong> is an intelligence-driven digital workspace platform that enables you to simply and securely deliver and manage any app on any device, anywhere. The VMware <strong>Workspace ONE Access</strong> is part of the VMware <strong>Workspace ONE</strong> solution. <strong>Workspace ONE Access</strong> delivers multifactor authentication (MFA), conditional access, and single sign-on (SSO), and acts as an intermediary to other identity stores and providers to quickly and securely implement application and device strategies.

<strong>Workspace ONE Access</strong> allows you to manage users and groups, set up and manage authentication and access policies, manage entitlements, and manage resources including web applications, Horizon applications, Horizon desktops, and Citrix applications.

The VMware <strong>Workspace ONE Access connector</strong> is a component of VMware Workspace ONE Access that integrates with infrastructures such as Active Directory, RSA SecurID, VMware Horizon, and Citrix to provide directory integration, user authentication, and virtual application integration.

![图片](img_001.webp)

In this post, I describe how to deploy and configure <strong>Workspace ONE Access</strong>.

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- <strong>[Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)</strong>
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Deploy Appliance

The VMware Workspace ONE Access is a Linux distribution (<strong>Photon OS</strong>) appliance that can be installed as a new <strong>standalone</strong> server or in a <strong>cluster</strong>of nodes. In an enterprise environment, deploying a three-node cluster of the Workspace ONE Access service is recommended for high availability. But now I want to install a <strong>standalone</strong>server.

1- Download the [VMware Workspace ONE Access](https://customerconnect.vmware.com/downloads/details?downloadGroup=WS1A_ONPREM_220910&productId=1340&rPId=94109&download=true&fileId=384f0322709da6a630f57d11857e5e35&uuId=64b97b71-c0fb-4fea-97b6-295dfcbe76b1)OVA file.

![图片](img_002.webp)

2- Log in to the vCenter. Right-click <strong>Cluster</strong> and select <strong>Deploy OVF Template</strong>.

![图片](img_003.webp)

3- Select the <strong>Local file</strong> and click <strong>Upload files</strong>. Browse to the downloaded file and click <strong>Open</strong>. The file name should be displayed here.

![图片](img_004.webp)

4- Give a proper <strong>name</strong>and select a folder for the virtual machine and click <strong>Next</strong>.

![图片](img_005.webp)

5- Select the desired <strong>host</strong>or <strong>cluster</strong>and click <strong>Next</strong>.

![图片](img_006.webp)

6- On the <strong>Review Details</strong> page, click <strong>Next</strong>.

![图片](img_007.webp)

7- Accept the terms of the license agreement and click <strong>Next</strong>.

![图片](img_008.webp)

8- On the <strong>Configuration</strong>page, select your desired deployment configuration and click <strong>Next</strong>. Based on the deployment configuration, <strong>Workspace ONE Access</strong> can scale to support a maximum number of users and groups. For more information on sizing <strong>Workspace ONE Access</strong>, click [here](https://docs.vmware.com/en/VMware-Cloud-Foundation/services/vcf-identity-and-access-management-v1/GUID-11969096-00FE-4EC0-8726-032EA0E4F09F.html).

![图片](img_009.webp)

9- Select virtual disk format and a datastore, then click <strong>Next</strong>.

![图片](img_010.webp)

10- Select the<strong>port group</strong> for this appliance and click <strong>Next</strong>. As shown in the first image of this post, It is better to set up the appliance in the <strong>DMZ</strong>network and set up the connectors in the internal network to access the resources.

![图片](img_011.webp)

11- On the <strong>Customize template</strong>page, adjust the<strong>IP configuration</strong> for the appliance.

- Select the correct <strong>time zone</strong>.
- Enter the <strong>FQDN</strong> of the hostname.
- Enter the address for the <strong>Default Gateway</strong>, The <strong>Domain Name</strong> and <strong>Domain Search Path</strong> fields [are not used](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/20.10/workspace_one_access_install/GUID-47DCE6F4-4620-4D0E-A153-186A3A157F47.html). You can leave these blank.

![图片](img_012.webp)

- Enter the address for the <strong>DNS</strong>, <strong>IP Address</strong>, and <strong>Netmask</strong> fields and click <strong>Next</strong>.

![图片](img_013.webp)

12- In the <strong>Ready to complete</strong> page, click <strong>Finish</strong> and power on the virtual machine.

![图片](img_014.webp)

13- After successful initialization (It will take several minutes), the console screen displays the<strong>IP address</strong> and <strong>URLs</strong> that you can use to log in to <strong>Workspace ONE Access</strong> and complete the setup.

![图片](img_015.webp)

## Initial Configuration

1- Open “<strong>https://FQDN of Workspace Access One”</strong> to access the <strong>Access Setup Wizard</strong>.

2- Set passwords for the <strong>Appliance Administrator</strong>, <strong>Appliance root</strong>, and <strong>Remote User</strong>, then click <strong>Continue</strong>.

| <strong>Appliance Administrator</strong> | Who manages the appliance settings |
| --- | --- |
| <strong>Appliance root</strong> | Who has full rights to the appliance |
| <strong>Remote User</strong> | who logs in remotely to the appliance with an SSH connection |

![图片](img_016.webp)

3- On the next page, select the <strong>database</strong> type, consider that the internal database is not recommended for use with production deployments. I will create a new database and a new user that will access this database in <strong>Microsoft SQL Server</strong>.

- Create a new user account in the active directory

![图片](img_017.webp)

- Connect to <strong>SQL Server</strong> via<strong>SQL Server Management Studio</strong> as a user account with <strong>sysadmin</strong>privileges.
- In the toolbar, click <strong>New Query</strong>.

![图片](img_018.webp)

- Enter the following commands in the editor window to [create the database](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-8184612F-1C2D-4945-97DD-46CB963FC7B3.html).

```sql
CREATE DATABASE <saasdb>
COLLATE <Latin1_General_CS_AS>;
ALTER DATABASE <saasdb> SET READ_COMMITTED_SNAPSHOT ON;
GO

IF NOT EXISTS
(SELECT name
FROM master.sys.server_principals
WHERE name=N'<domain\username>')
BEGIN
CREATE LOGIN [<domain\username>] FROM WINDOWS;
END
GO

USE <saasdb>; 
IF EXISTS (SELECT * FROM sys.database_principals WHERE name=N'<domain\username>')
DROP USER [<domain\username>]
GO

CREATE USER [<domain\username>] FOR LOGIN [<domain\username>] 
WITH DEFAULT_SCHEMA=saas;
GO

CREATE SCHEMA saas AUTHORIZATION "<domain\username>"
GRANT ALL ON DATABASE::<saasdb> TO "<domain\username>";
GO

ALTER ROLE db_owner ADD MEMBER "<domain\username>";
GO
```

- The values within angle brackets “< >” are <strong>example values</strong> and they should be adjusted to your configuration, I change the user name to the one that I created for this purpose and also rename the database as you can see in the following image. Once you have replaced the example value, remove the angle brackets and <strong>run</strong>the query.

![图片](img_019.webp)

4- The SQL database server is now ready to be connected to the Workspace ONE Access. Let’s go back to the database configuration wizard. Select <strong>External Database</strong> and enter the [JDBC URL](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/20.10/workspace_one_access_install/GUID-68AF8309-4E53-4E70-BC19-00CC821FFC04.html) of the SQL database server. Here you can find the structure of the <strong>JDBC URL</strong> in <strong>Windows authentication</strong> mode.

```text
jdbc:jtds:sqlserver://db01.vmware.local/ONEAccess;integratedSecurity=true;
domain=vmware.local;useNTLMv2=true
```

```text
jdbc:jtds:sqlserver://db01.vmware.local;DatabaseName=ONEAccess;
integratedSecurity=true;domain=vmware.local;useNTLMv2=true
```

<strong>Both</strong>of them are <strong>correct</strong>.

![图片](img_020.webp)

6- Enter the <strong>username</strong>and <strong>password</strong>you created earlier for this purpose and click <strong>Continue</strong>.

![图片](img_021.webp)

7- The configuration of the database takes time. Once the process is complete, the <strong>Setup is complete</strong> page appears. Click the <strong>Appliance Configurator</strong> to replace the self-signed certificate with a valid certificate in the next step.

![图片](img_022.webp)

8- On the left pane, click <strong>Install SSL Certificates</strong>.

![图片](img_023.webp)

9- Select <strong>Custom Certificate</strong> and import the certificate file and click <strong>Save</strong>. The appliance will be restarted and no certificate warning will be displayed anymore.

![图片](img_024.webp)

10- Go to “<strong>https://FQDN of Workspace ONE Access/SAAS/admin</strong>” to log in to the <strong>Admin Console</strong>.

![图片](img_025.webp)

In the next post, I explain how to install and configure the <strong>Workspace ONE Access Connector</strong>.

I hope this is informative for you.
