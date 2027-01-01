---
title: "Installing VMware App Volumes Manager"
date: 2021-03-17
source_url: "https://www.aaronrombaut.com/installing-vmware-app-volumes-manager/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Certificate Requirements

Each App Volumes Manager server needs a machine certificate. If there is going to be a load balancer in front, add the load balanced fully qualified domain name to the Common Name (CN) attribute and each server’s fully qualified domain name to the Subject Alternative Name (SAN) attribute of the certificate.

## Microsoft SQL Server Database Requirements

Ensure the Microsoft SQL Server is secured with Transport Layer Security (TLS) certificates. See this page: [Securing Microsoft SQL Server with Transport Layer Security (TLS) Certificates.](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/securing-microsoft-sql-server/)

Ensure there is a designated database for the App Volumes Managers. See this page: [Creating an App Volumes Manager Database](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/creating-an-app-volumes-database/).

Ensure each App Volumes Manager server’s Computer Account is added to the Microsoft SQL Server and the <strong>db_owner</strong> role is assigned to the App Volumes database. See this page: [Adding Active Directory Computer Accounts to Microsoft SQL Server](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/adding-active-directory-computer-accounts-to-microsoft-sql-server/).

## Installing App Volumes Manager

Download VMware App Volumes media from [downloads.vmware.com](https://my.vmware.com/web/vmware/downloads/info/slug/desktop_end_user_computing/vmware_app_volumes/4_x).

Mount the App Volumes media. Right-click the downloaded file and click on <strong>Mount</strong>.

![图片](img_001.webp)

The App Volumes software media location opens.

![图片](img_002.webp)

Double-click the <strong>Installation</strong> folder.

​As an administrative user, right-click the <strong>setup.msi</strong> and choose <strong>Install</strong>.

<strong>Note</strong>: If you are not logged on as an administrative user, open an elevated command prompt or PowerShell window.

![图片](img_003.webp)

The App Volumes Installer Setup opens.

![图片](img_004.webp)

Click the <strong>Next</strong> button.

Review the End-User License Agreement.

Check the <strong>I accept the terms in the License Agreement</strong> checkbox.

![图片](img_005.webp)

Click the <strong>Next</strong> button.

Choose the <strong>Install App Volumes Manager</strong> radio button.

![图片](img_006.webp)

Click the <strong>Install</strong> button.

Respond to the optional User Account Control window.

The App Volumes Manager Setup window opens.

![图片](img_007.webp)

Click the <strong>Next</strong> button.

Choose the <strong>Connect to an existing SQL Server Database</strong> radio button.

![图片](img_008.webp)

Click the <strong>Next</strong> button.

​Type the fully qualified domain name of the Microsoft SQL Server or the Availability Group Listener in the <strong>Choose local or remote database server to use:</strong> textbox.

![图片](img_009.webp)

Ensure the <strong>Windows Integrated Authentication</strong> radio button is selected.

![图片](img_010.webp)

Click the <strong>Browse…</strong> button.

![图片](img_011.webp)

Choose the database target database.

![图片](img_012.webp)

Click the <strong>OK</strong> button.

The <strong>Name of database catalog to use or create:</strong> textbox is populated with the chosen database.

<strong>Warning</strong>: <em>Do not check</em> the <strong>Overwrite existing database (if any)</strong> checkbox unless you are wanting to start from scratch. This will overwrite the current database and will result in permanent data loss of existing data. If you are installing additional App Volumes Managers, leave this checkbox unchecked as well. You have been warned…

Ensure the <strong>Enable SQL Server certificate validation</strong> checkbox is checked.

![图片](img_013.webp)

Click the <strong>Next</strong> button.

​Verify the <strong>HTTPS Port:</strong> is set to 443.

​Verify the <strong>Allow connections over HTTP (insecure)</strong> checkbox is <strong>not</strong> checked.

![图片](img_014.webp)

Click the <strong>Next</strong> button.

​Change the <strong>Location:</strong> or leave the default.

![图片](img_015.webp)

Click the <strong>Next</strong> button.

![图片](img_016.webp)

Click the <strong>Install</strong> button.

​Optional: Check the checkbox to <strong>Show the Windows Installer log</strong>.

![图片](img_017.webp)

Click the <strong>Finish</strong> button.

## Installation Errors and Troubleshooting

![图片](img_018.webp)

If installation errors occur, review the installation logs located at <strong>C:\Program Files (x86)\CloudVolumes\Manager\log</strong> if the default location was used during the Wizard.

A common reason is that the Private Key for the Microsoft SQL Server is not available or the permissions are not set for the service account. Review the following page for help with securing Microsoft SQL Server. [Securing Microsoft SQL Server with Transport Layer Security (TLS) Certificates](https://www.aaronrombaut.com/microsoft/microsoft-sql-server/securing-microsoft-sql-server/)

## References

​<strong>VMware App Volumes Documentation</strong>
https://docs.vmware.com/en/VMware-App-Volumes/index.html
