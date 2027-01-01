---
title: "MyLab: Workspace ONE Access (post v2)"
date: 2023-10-27
source_url: "https://www.aaronrombaut.com/mylab-workspace-one-access-post-v2/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Preparing to Deploy the VMware Workspace ONE Access Appliance

Preparation tasks include the following:

- Download the VMware Workspace ONE Access OVA file (customerconnect.vmware.com)
- Create DNS records (forward (A) and reverse lookup (PTR) records are <em>required</em>)
- Obtain IP addresses
- Create the Workspace ONE Access Service Database (either using Windows Authentication Mode or Local SQL Server Authentication) — <em>Explained later in this post</em>
- Change SQL Server Database Auto Growth Settings for Workspace ONE Access — <em>Explained later in this post</em>

Not documented in official VMware documentation (that I could find) at this step, but very helpful:

- Create a VMware Workspace ONE Access Service Account (svc.wsoa)
- Create a VMware Workspace ONE Access DB Account (svc.wsoa-db)
- Create a VMware Workspace ONE Access LDAP Account (svc.wsoa-ldap)
- Create a VMware Workspace ONE Access Kerberos account (svc.wsoa-kerberos)
- Review the [Deployment Checklists](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-3BE4CD76-9AD4-4B7C-BFD9-33B05D0AA244.html).
- Create a TLS certificate for the Workspace ONE Access Appliance <em>or</em> create a TLS certificate to use on a load balancer.
- Have NTP server addresses available.

## How to Deploy VMware Workspace ONE Access Appliance

The Identity Manager OVA is very easy to deploy. Either using the <strong>ESXi Host Client</strong>or <strong>vSphere Client</strong>, deploy the appliance. For this example, I am going to use the <strong>ESXi Host Client</strong>.

![图片](img_001.webp)

Enter a name for the virtual machine and click to add the OVA.

![图片](img_002.webp)

Select the storage type and datastore.

![图片](img_003.webp)

Review the License Agreements and click <strong>I Agree</strong> before proceeding.

![图片](img_004.webp)

Select the appropriate deployment options.

![图片](img_005.webp)

Expand <strong>Application</strong> and <strong>Networking Properties</strong> to complete the deployment parameters.

![图片](img_006.webp)

Review your settings selection and finish the wizard.

![图片](img_007.webp)

Monitor the <strong>Recent tasks</strong> pane for deployment details. When the deployment completes, select the virtual machine and review the console while it boots. A few bring up tasks will take place, but when it completes, you will be presented with a blue console window displaying an address to navigate to with an Internet browser.

![图片](img_008.webp)

Now is a good time to take a Snapshot!

---

## How to Initially Configure the Workspace ONE Access Appliance

In a production scenario, it is recommended to use an external database. For this example, I am going to configure a database on Microsoft SQL Server 2019 Standard.

Refer to [VMware documentation](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/workspace_one_access_install/GUID-1D13F575-4DB7-4FA5-AC97-5203F9F749B9.html) for the appropriate script. I am opting to use an account with Windows Authentication. My SQL Server is already properly secured with a TLS certificate.

<strong>Note:</strong> Be sure to use an UPPERCASE domain for the user!

```
/*
Values within angle brackets (< >) are example values. When replacing the example value,
remove the angle brackets. The database name is case sensitive, and the name must be one word with no spaces. 
Make sure you enter the database name the same in all instances.
*/

CREATE DATABASE wsoadb
COLLATE Latin1_General_CS_AS;
ALTER DATABASE wsoadb SET READ_COMMITTED_SNAPSHOT ON;
GO

IF NOT EXISTS
(SELECT name
FROM master.sys.server_principals
WHERE name=N'AARONROMBAUT\svc.wsoa-db')
BEGIN
CREATE LOGIN [AARONROMBAUT\svc.wsoa-db] FROM WINDOWS;
END
GO

USE wsoadb; 
IF EXISTS (SELECT * FROM sys.database_principals WHERE name=N'AARONROMBAUT\svc.wsoa-db')
DROP USER [AARONROMBAUT\svc.wsoa-db]
GO

CREATE USER [AARONROMBAUT\svc.wsoa-db] FOR LOGIN [AARONROMBAUT\svc.wsoa-db] 
WITH DEFAULT_SCHEMA=saas;
GO

CREATE SCHEMA saas AUTHORIZATION "AARONROMBAUT\svc.wsoa-db"
GRANT ALL ON DATABASE::wsoadb TO "AARONROMBAUT\svc.wsoa-db";
GO

ALTER ROLE db_owner ADD MEMBER "AARONROMBAUT\svc.wsoa-db";
GO
```

And then another script to increase the Autogrowth of files to 128MB.

```
ALTER DATABASE <saasdb>

        MODIFY FILE ( NAME = N'wsoadb', FILEGROWTH = 128MB )

GO
```

The following script will confirm the Microsoft SQL Database is correctly configured for Workspace ONE Access.

```
 execute as user = 'AARONROMBAUT\svc.wsoa-db' 

/* Check if user is db owner. Return true */
SELECT IS_ROLEMEMBER('db_owner') as isRoleMember 
 
/* Make sure user is not sysadmin. Should return false */
SELECT IS_SRVROLEMEMBER('sysadmin')  as isSysAdmin
 
/* check if saas schema exists, should be not null */
SELECT SCHEMA_ID('saas') as schemaId
 
/* check schema owner, should be user provided to installer */
SELECT SCHEMA_OWNER FROM INFORMATION_SCHEMA.SCHEMATA where SCHEMA_NAME='saas'
 
/* check if saas is user default schema, should return saas */
SELECT SCHEMA_NAME() as SchemaName
 
/* check db collation, should return Latin1_General_CS_AS */
SELECT DATABASEPROPERTYEX('wsoadb', 'Collation') AS Collation
 
/* check if read committed snapshot is on, should return true */
SELECT is_read_committed_snapshot_on FROM sys.databases WHERE name='wsoadb'
```

---

## Use the Setup Wizard to Configure the Workspace ONE Access Appliance and Complete the Installation

Navigate to the URL that is displayed on the console; use the fully qualified domain name (FQDN) or there will be an error as displayed below.

![图片](img_009.webp)

The following view shows Firefox configured with HSTS and not allowing me to continue.

![图片](img_010.webp)

Accept the certificate (if possible). A browser without an HSTS policy is <em>required</em> to configure the appliance.

Set the passwords for the following users, paying attention to the character requirements:

<strong>Appliance Administrator Account (admin)</strong> – 8 characters

<strong>Appliance Root Account (root)</strong> – 14 characters

<strong>Remote User Account (sshuser)</strong> – 14 characters

![图片](img_011.webp)

<strong>Note:</strong> The step below is by far the most difficult step of this process for me! Mileage may very in your environment and I do hope it is easier for you!

Select the database type. As I mentioned above, it is recommended to use an External Database and for this example, one has already been configured. Please review the earlier part of this post for more details.

The syntax is:

```
jdbc:sqlserver://<hostname_or_IP_address:port#>;DatabaseName=<saasdb>;integratedSecurity=true;authenticationScheme=NTLM;domain=<domainname>
```

Here is an example of this JDBC URL.

```
jdbc:sqlserver://sql-92-14.aaronrombaut.com:1433;DatabaseName=wsoadb;integratedSecurity=true;authenticationScheme=NTLM;domain=aaronrombaut.com
```

Provide a Database Username and Database Password. Please note that the following <em>may</em> not work for you. <em>Continue reading for more information.</em>

![图片](img_012.webp)

In my case, I received an error at the top of the window:

```
Error testing DB Connection with jdbc url: jdbc:sqlserver://sql-92-14.aaronrombaut.com:1433;DatabaseName=wsoadb;integratedSecurity=true;authenticationScheme=NTLM;domain=aaronrombaut.com, user: AARONROMBAUT\svc.wsoa-db.
```

Reviewing the Log File from Microsoft SQL, I see a Login failed message. Unfortunately, I do not get any more details like what the format of the log in string may look like. Either way, this is quite interesting as I am certain I used the correct username and password.

![图片](img_013.webp)

It turns out <strong>that I only needed to include the username portion and <em>not</em> the domain</strong>. So what finally worked for me looks like the following.

![图片](img_014.webp)

Once the database and credentials are set correctly, a window will pop up while the database is configuring.

![图片](img_015.webp)

Once the database is configured and the appliance is back online, you <em>should</em> receive the following window.

![图片](img_016.webp)

---

## Housekeeping Items I Like to Perform

Click the <strong>Appliance Configurator</strong> link to perform a couple housekeeping tasks while we are here and before we move on. The following shows a view of the Configurator.

![图片](img_017.webp)

Click on <strong>Install SSL Certificates</strong>, import the certificate file and key (if using PEM) or just the certificate file and password.

![图片](img_018.webp)

After you click Save, the following window <em>should</em> show up, indicating the certificate is being installed and the server is restarted,

![图片](img_019.webp)

The browser page should refresh automatically and show a lock symbol, indicating the connection to the appliance is now secure.

![图片](img_020.webp)

Click on <strong>Time Synchronization</strong> and add an NTP server.

![图片](img_021.webp)

![图片](img_022.webp)

At this point, the Workspace ONE Appliance is fully deployed and minimally configured, ready for integration. The rest of this post will describe administration of the appliance.

---

## Installing VMware Workspace ONE Access Connector – Ramblings

A Windows Server is required and <em>should</em> <em>already</em> be joined to the domain. Review [VMware documentation](https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-4E328EAB-3345-41F4-8251-E8446B9DB764.html) for more details on Windows Server requirements and compatibility.

I am also going to create a VMware Workspace ONE Access service account for the Kerberos Auth service (svc.wsoa-kerberos) since it has different password requirements. The following are the password requirements for the Kerberos service account.

`! ( & % @ / = ? * , .`

The ‘<strong>#</strong>‘ symbol is also not supported in version 22.09.1.0.

I found that the the only way to install the connector and have the services stay running is by adding the domain user account that is going to be used to install the connector to the local computer Administrators group. <em>Add the account even</em> if the account is in a nested Security Group.

Additionally, for this example, the the certificate I used for the Workspace ONE Access appliance included the Windows Server in the Subject Alternative Name (SAN), so I am just going to reuse that certificate. Otherwise, a trusted TLS certificate is required for the Kerberos Auth service. This can be configured after the connector is installed, but I think it is easier to

Ok…enough rambling…let’s get to it, already!

## Download the VMware Workspace ONE Access Connector

Navigate to the Workspace ONE Access appliance and log in with the <strong>admin</strong> account from the System Domain.

![图片](img_023.webp)

Navigate to <strong>Integrations</strong> > <strong>Connectors</strong> and click <strong>New</strong>.

![图片](img_024.webp)

Click <strong>OK</strong> on the <strong>Connector Usage Confirmation</strong> window.

![图片](img_025.webp)

Click <strong>OK</strong> on the <strong>Confirm Connector selection</strong> window.

![图片](img_026.webp)

The <strong>Add New Connector</strong> window opens. If you have not already downloaded the connector installer, click on the link to <strong>Go To MyVMware.com</strong>.

![图片](img_027.webp)

On the <strong>Download Configuration File</strong> page, create a password following the guidance below and then click <strong>Download Configuration File</strong>.

The password must have a minimum of 14 characters and include at least one number, one uppercase character, and one special character. Only the following special characters are allowed:

`@ ! , # $ { } ( ) _ + . < > ? *`

All characters must be visible, printing ASCII characters.

![图片](img_028.webp)

On the <strong>Summary</strong> page, click <strong>Close</strong>.

![图片](img_029.webp)

Transfer the installer and configuration file to your Windows server to begin the installation.

---

## Install the VMware Workspace ONE Access Connector

ref: https://docs.vmware.com/en/VMware-Workspace-ONE-Access/22.09/ws1_access_connector_install/GUID-62084B58-850F-4688-BECF-C8EA594C688D.html

All of the services can be installed on a single Windows Server or distributed. For this example, I am using a single Windows Server.

On the Windows Server designated for the WS1 Access Connector, add the installer and configuration file into the same directory.

![图片](img_030.webp)

Double-click the WS1 Access Connector installer file to begin the installation.

![图片](img_031.webp)

Select <strong>I accept the terms in the license agreement</strong> and click <strong>Next</strong>.

![图片](img_032.webp)

Review the following services and deselect services as necessary. I am going to install all the services on this server, so I am going to leave the defaults.

![图片](img_033.webp)

If the <strong>es-config.json</strong> file is in the same directory, the installer <em>should</em> pick it up automatically. Otherwise, navigate to where the file was downloaded. Provide the password that was used when creating the file.

<strong>Note:</strong>Do not enable FIPS — Workspace ONE Access connector in FIPS mode is supported with Workspace ONE Access FedRAMP tenants only. Other types of tenants and on-premises Workspace ONE Access installations do not support the connector in FIPS mode.

![图片](img_034.webp)

Select <strong>Custom</strong> installation.

![图片](img_035.webp)

Select <strong>Enable Proxy?</strong> if required. I will show both windows, here, but I am <em>not</em> enabling the Proxy in my lab.

![图片](img_036.webp)

![图片](img_037.webp)

Select <strong>Enable Syslog?</strong> if required. I will show both windows, here, but I am <em>not</em> enabling the Syslog in my lab.

![图片](img_038.webp)

![图片](img_039.webp)

On the <strong>Citrix configuration</strong> page, select the options that apply to your scenario. I do not have a Citrix configuration to use, so I will leave the options de-selected.

![图片](img_040.webp)

On the <strong>Install Trusted Root Certificates</strong> page, click <strong>Browse…</strong> and add intermediate and root certificates that signed the WS1 Access Appliance certificate.

![图片](img_041.webp)

I am leaving the default ports set.

![图片](img_042.webp)

On the <strong>Install SSL Certificate for Kerberos Auth Service</strong> page, select <strong>Would you like to use your own SSL certificate?</strong> I included this server’s Distinguished Name (DN) in the Subject Alternative Name (SAN) of the certificate I am using for the WS1 Appliance.

Browse to the certificate and provide a password, if necessary.

![图片](img_043.webp)

This next step is a little kludgy. I find it easiest to click <strong>Browse…</strong> and type in the <strong>Domain or server</strong>, then click <strong>Browse</strong> for the <strong>User name</strong>. Mileage may vary, however, depending on the environment.

![图片](img_044.webp)

Add the password for the service account.

The Kerberos Auth service only supports the following special characters in the domain user account password:

! ( & % @ / = ? * , .

If the password contains any other special characters, Kerberos Auth service installation fails.

![图片](img_045.webp)

Review the <strong>Ready to Install the Program</strong> page. When ready, click <strong>Install</strong>.

![图片](img_046.webp)

After a short time, the installer will complete.

![图片](img_047.webp)

After the <strong>Installation Wizard Completed</strong> window shows, click <strong>Finish</strong>.

At this point, it’s a good idea to check the running services. I went with a consolidated installation, so all the services are on the same server. The services that get installed are:

- <strong>VMware Directory Sync Service</strong>
- <strong>VMware Kerberos Auth Service</strong>
- <strong>VMware User Auth Service</strong>
- <strong>VMware Virtual App Service</strong>

![图片](img_048.webp)

If you find that the services are installed, but not running, check that the account used to run the installer is added to the local Administrators Security Group <em>prior</em> to installing the software. This is the <em>only</em> way I have found to install the connector and the subsequent services and have them running after completion.

Next, we need to check WS1 Access to see if the services are communicating to the appliance. Log back into the WS1 Access console and navigate to <strong>Integrations</strong> > <strong>Connectors</strong>. Click the refresh icon if there are no connectors present.

![图片](img_049.webp)

Once the page is refreshed, there should be a connector with a list of the installed services and they should all be healthy as indicated by the green check marks in circles.

![图片](img_050.webp)

At this point, Workspace ONE Access and the Workspace ONE Access Connector are fully installed and configured. The next sections will explain how to integrate Active Directory, configure Certificate based authentication (for use with Smart Cards or PIV), and integrate VMware Horizon.

---

## Integrate Active Directory

In Workspace ONE Access (WS1 Access), navigate to <strong>Integrations</strong> > <strong>Directories</strong>.

![图片](img_051.webp)

Click <strong>Add Directory</strong> > <strong>Active Directory</strong>.

Provide a <strong>Directory Name</strong> and make sure <strong>Active Directory over LDAP</strong> is selected. The <strong>Directory Name</strong> setting is metadata <em>only</em> and does not get used in making the connection to the directory. Leave all of the other settings at their default value.

![图片](img_052.webp)

Scroll down and select <strong>STARTTLS required for all connections</strong>. Add the Intermediate and Root certificate for the domain controllers in the domain.

Add the <strong>Base DN</strong>, <strong>Bind User DN</strong>, and <strong>Bind User Password</strong> for the LDAP account that can search for users. I use a service account (svc.wsoa-ldap) for this.

![图片](img_053.webp)

When all the necessary information is added, click <strong>Save & Configure</strong>. If all the settings are correct, you should see a few message boxes pop up and fade away.

On the <strong>Select the Domains</strong> page, verify the correct domain is selected and click <strong>Next</strong>.

![图片](img_054.webp)

On the <strong>Map User Attributes</strong> page, notice that the top four attributes <em>are required</em>! This is important to note because if these attributes are not populated in Active Directory for users, <em>they will not sync</em>.

Adding the required attribute information does not need to be completed at this moment, but will need to be completed after the initial sync so that they will sync to WS1 Access, later.

![图片](img_055.webp)

On the <strong>Select the groups you want to sync</strong> page, add the DN for the top-level group from Active Directory and click the green plus on the same line. Select the checkbox to <strong>Select All</strong>. This will select all nested groups in Active Directory. Alternatively, click <strong>Select Groups</strong> and select the groups to sync.

![图片](img_056.webp)

On the <strong>Select the Users you would like to sync</strong> page, click the green plus on the <strong>Specify the user DNs</strong> line. Add the DN for the top most level in active Directory and click <strong>Test</strong> on the same line. This is where user searches will start. Any users not at this level or below will not be found and therefore, not synced.

If there are special accounts, like service accounts, that should not be synced, click the green plus on the <strong>Add a filter to exclude users</strong> line. I am going to add my service accounts as they <em>should</em> not be synced to WS1 Access.

![图片](img_057.webp)

Set the <strong>Sync Frequency</strong> accordingly.

![图片](img_058.webp)

When ready, click <strong>Sync Directory</strong>. A few messages <em>should</em> pop up. If they close before being able to ready them, they basically state that a sync is taking place and you can monitor the progress by viewing the sync log.

![图片](img_059.webp)

To get to the sync log, click on the link for the directory that was just added.

![图片](img_060.webp)

Click <strong>Sync Log</strong> to see the progress of the sync.

![图片](img_061.webp)

In my lab, notice in the example screenshot that I have alerts. Click the link to view the alerts. Some may be cleared by adding missing information or filtering out users that are not necessary.

![图片](img_062.webp)

![图片](img_063.webp)

If there are users that are syncing, like my service accounts above, click <strong>Sync Settings</strong> > <strong>Users</strong>. In the case of this example, I used the wrong attribute. Notice in the following screenshot, my filtered attribute is set to<strong>name</strong>. I need to change this to <strong>sAMAccountName</strong> since I use a standardized format for my service accounts (svc.<name>). The <strong>begins with</strong> filter is still appropriate since I want to exclude any accounts beginning with <strong>svc.</strong>

![图片](img_064.webp)

![图片](img_065.webp)

When configured as desired, click <strong>Save</strong> and <strong>Close</strong>. Run a new <strong>Sync</strong> by clicking the green <strong>Sync</strong> button.

![图片](img_066.webp)

![图片](img_059.webp)

This time, the Sync has no alerts and shows that 1 User was affected.

![图片](img_067.webp)

At this point, Active Directory is configured and will sync according to the schedule that was set. If accounts or groups seem to be missing, check the DNs in the Sync Settings and run a new Sync. In the next section, we will look at the users and groups that were synced.

---

## Review Synced Users and Groups

Log in to Workspace ONE Access console and navigate to <strong>Accounts</strong>. This view will show synced Users.

![图片](img_068.webp)

Click <strong>User Groups</strong> to see Synced Groups.

![图片](img_069.webp)

Notice that the <strong>Users in Groups</strong> shows <strong>Not Synced</strong>. Click on a group that you want populated. In the next example, I want to assign a <strong>Super Admin</strong> role to the <strong>VMware Workspace ONE Access Admins@aaronrombaut.com</strong> User Group, so I need the users Synced. Click the <strong>Users</strong> tab and then click <strong>Sync Users.</strong>

![图片](img_070.webp)

Click <strong>Refresh</strong>.

![图片](img_071.webp)

Notice that the group now has users synced.

![图片](img_072.webp)

---

## Assign Roles to User Groups

Navigate to <strong>Accounts</strong> > <strong>Roles</strong>. Select the radio button for the role to assign the group to.

![图片](img_073.webp)

Click <strong>Assign</strong>.

Start typing the name of the Security Group. If it is not found, review the Sync Settings for the Directory and re-sync the directory, then sync the users in the group.

![图片](img_074.webp)

Choose the Security Group and click <strong>Save</strong>.

![图片](img_075.webp)

To verify the assignments for the role, select the Role and click <strong>Assign</strong>.

---

## Configure Certificate Based Authentication

<strong>Enable the Authentication Method</strong>

Log in to Workspace ONE Access console and navigate to <strong>Integrations</strong> > <strong>Authentication Methods</strong>.

Select <strong>Certificate (cloud deployment)</strong> and then <strong>Configure</strong>.

![图片](img_076.webp)

Toggle the <strong>Enable Certificate Adapter</strong> to say <strong>Yes</strong>.

Add <em>all</em> root and intermediate certificates that may be used for user authentication. This has to be accomplished one file at a time, unfortunately.

Select <strong>upn | subject</strong> from <strong>User Identifier Search Order</strong>. Leave <strong>Validate UPN Format</strong> toggled to <strong>Yes</strong>.

![图片](img_077.webp)

![图片](img_078.webp)

Toggle <strong>Enable Consent Form before Authentication</strong> to <strong>Yes</strong> and add any necessary verbiage to the <strong>Consent Form Content</strong> textbox.

![图片](img_079.webp)

After enabling this Authentication Method and loading certificates, the appliance <strong><em>must</em></strong> be restarted! Smart card authentication <em>will not work</em> without this configuration step!

---

<strong>Modify the Identity Provider to include the Certificate (cloud provider) Authentication Method.</strong>

Navigate to <strong>Integrations</strong> > <strong>Identity Providers</strong>. Click on the link for the Identity Provider that is used with the Smart Cards or PIV.

![图片](img_080.webp)

Under <strong>Authentication Methods</strong>, select the check box for the <strong>Associate Authentication Method</strong>.

Ensure <strong>ALL RANGES</strong> is selected under <strong>Network</strong>.

![图片](img_081.webp)

Click <strong>Save</strong>.

---

<strong>Modify the Default Access Policy</strong>

Navigate to <strong>Resources</strong> > <strong>Policies</strong> and click on <strong>default_access_policy_set</strong>.

![图片](img_082.webp)

Click <strong>Edit</strong>.

![图片](img_083.webp)

Click <strong>Configuration</strong>. Click <strong>ALL RANGES</strong> on the <strong>Web Browser</strong> line.

![图片](img_084.webp)

Add <strong>Certificate (cloud deployment)</strong> as a secondary authentication method. Add <strong>Password (cloud deployment)</strong> as a tertiary authentication method. Ensure the <strong>Password (Local Directory)</strong> is set as the last option. Refer to the following screenshot if necessary.

![图片](img_085.webp)

Click <strong>Save</strong>, then <strong>Next</strong>, and finally, <strong>Save</strong> again.

As long as the <em>appliance was restarted</em>after adding the certificates, the <strong>Super Admin</strong> role was assigned to a User Group that was synced (users are populated), it should be safe to log out of the appliance as the <strong>Local Admin</strong> and log back in as a member of the User Group that was assigned. This time, the browser (also assuming this is configured for Smart Card or PIV, correctly) should prompt for a user token to authenticate with. If the browser is still not prompting for a token, try to clear the browser cookies or open a private window. There is likely an authentication cookie that is cached.

The following screenshot shows the Consent Form that we configured for the Certificate (cloud deployment) authentication method.

![图片](img_086.webp)

The following screenshot indicates that our Directory sync is configured correctly and is being recognized.

![图片](img_087.webp)

Being prompted for a certificate indicates that the Certificate (cloud deployment) authentication method is configured correctly.

![图片](img_088.webp)

---

## Integrate VMware Horizon

This assumes that there is an already configured and established [VMware Horizon](https://www.aaronrombaut.com/mylab-vmware-horizon-connection-server/) environment and [True SSO](https://www.aaronrombaut.com/mylab-vmware-horizon-true-sso/) has been configured. Review the links provided for reference if necessary.

Navigate to <strong>Resources</strong> > <strong>Virtual Apps Collections</strong>. Click <strong>New</strong>.

![图片](img_089.webp)

For this example and for my lab, I am using VMware Horizon. Click <strong>Select</strong> under the Horizon source.

Provide a <strong>Name</strong>. This is a metadata field and is not passed along. I <em>only</em> have one connector, but if you have numerous connectors, you can specify the connector to use.

![图片](img_090.webp)

On the <strong>Pod and Federation</strong> tab, click <strong>Add a Pod</strong>.

![图片](img_091.webp)

On the <strong>Add a Pod</strong> page, add the <strong>Horizon Connection Server</strong> for your environment. It is recommended to have a purpose-built Horizon Connection server or servers built for this purpose. Provide an appropriate <strong>Username</strong> and <strong>Password</strong>. Be sure the account used can already log into the specified Horizon Connection server or add the account to a security group that has a Horizon Admin role.

Enable <strong>Smart Card Authentication</strong> and <strong>True SSO</strong>.

![图片](img_092.webp)

Click <strong>Next</strong> and modify the <strong>Sync Frequency</strong>, if necessary.

![图片](img_093.webp)

Click <strong>Next</strong>, review the <strong>Summary</strong> page, and when ready, click <strong>Save & Configure</strong>.

![图片](img_094.webp)

Back on the <strong>Virtual Apps Collections</strong>, page, select the collection that was just added and notice the <strong>Sync Status</strong>. If necessary, click <strong>Sync</strong> > <strong>Sync without safeguards</strong>. The <strong>Sync Status</strong> should change to <strong>Started</strong>.

![图片](img_095.webp)

Refresh the column to see the updated status.

![图片](img_096.webp)

Navigate to <strong>Resources</strong> > <strong>Virtual Apps</strong>.

![图片](img_097.webp)

This table will show all the resources (Published Applications and Desktops) from VMware Horizon. The entitlements will carry forward from VMware Horizon. They <em>are not</em> assigned here in WS1 Access.

You can add <strong>Categories</strong> to help organize the resources. If a category does not already exist, select the <strong>Categories</strong> field and type in the desired Category name. When set, click <strong>Add Category <name of category></strong>.

![图片](img_098.webp)

As an end user, log into Workspace ONE Access and verify that you can log in. Also verify that the expected published applications or desktops are visible. If using a Smart Card or PIV, VMware Horizon HTML Access <em>cannot</em> be used. The Horizon Client <strong>must</strong> be installed on the computer the end user is planning to use.

---
