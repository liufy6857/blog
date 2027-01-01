---
title: "Configuring VMware App Volumes Manager"
date: 2021-03-17
source_url: "https://www.aaronrombaut.com/configuring-vmware-app-volumes-manager/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Prerequisites

At least one App Volumes Manager should be installed before following this page. Here is the page for [Installing VMware App Volumes Manager](https://www.aaronrombaut.com/vmware-end-user-computing-euc-technologies/vmware-app-volumes/installing-vmware-app-volumes-manager/).

Ensure Domain Name System (DNS) records exist for forward and reverse look up of all servers in the infrastructure.

## Certificate Requirements

Certificates for App Volumes Managers are in <strong>Privacy Enhanced Mail (PEM)</strong> format. The following table is a quick reference to the required files with more in-depth details to follow.

| Use Case | File Name | File System Location |
| --- | --- | --- |
| Web Interface Certificate | <user-defined>.crt | C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf |
| Web Interface Key | <user-defined>.key | C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf |
| Active Directory (LDAPS) | adCA.pem | C:\Program Files (x86)\Cloud Volumes\Manager\config |
| vCenter Certificate | cacert.pem | C:\Program Files (x86)\Cloud Volumes\Manager\config |

### Replacing the Self-Signed Certificate with a CA-Signed Certificate

The web interface uses a self-signed certificate installed when the App Volumes Manager is installed initially. This should be replaced with a PEM certificate and key. If planning to use a load balancer, ensure the load balanced fully qualified domain name is set for the Common Name (CN) attribute with each App Volumes Manager’s fully qualified domain name added to the Subject Alternative Name (SAN) attribute of the certificate.

Add the certificate and key file to the <strong>C:\Program Files (x86)\CloudVolumes\Manager\nginx\conf</strong> directory.

![图片](img_001.webp)

Open the <strong>nginx.conf</strong> file as an administrative user.

Edit lines 57 (ssl_certificate) and 58 (ssl_certificate_key) to reflect the names of the uploaded certificate and key.

![图片](img_002.webp)

Restart the <strong>App Volumes Manager</strong> service.

### Active Directory (LDAPS) Certificate

The intermediate and root certificates that signed the Active Directory Domain Controller certificate are necessary to use Secure LDAP (LDAPS). The order of the certificate chain I found that works is root + intermediate. The certificate chain is named <strong>adCA.pem</strong> and located at <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong>.

Open each file individually, starting with the root certificate, select all (ctrl + a) the contents, copy all (ctrl + c) the contents, including the <strong>—–BEGIN CERTIFICATE—–</strong> and <strong>—–END CERTIFICATE—–</strong>, and paste (ctrl + v) into a new file. Continue pasting intermediate certificates after the root certificate, without adding extra spaces, if there is more than one intermediate certificate. See below for example of a certificate chain.

```
-----BEGIN CERTIFICATE-----
root certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
intermediate certificate details removed for brevity
-----END CERTIFICATE-----
```

Save this file as <strong>adCA.pem</strong> into the <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> directory.

### vCenter Certificate

The vCenter certificate is needed in order to trust the vCenter Server when setting up a Machine Manager. The order of the certificate chain I found that works is root + intermediate + machine. This file is saved as <strong>cacert.pem</strong> into the <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> directory.

Open each file individually, starting with the root certificate, select all (ctrl + a) the contents, copy all (ctrl + c) the contents, including the <strong>—–BEGIN CERTIFICATE—–</strong> and <strong>—–END CERTIFICATE—–</strong>, and paste (ctrl + v) into a new file. Continue pasting intermediate certificates after the root certificate, without adding extra spaces, if there is more than one intermediate certificate. Continue pasting the machine certificate after the intermediate certificates, without adding extra spaces. See below for example of a certificate chain.

```
-----BEGIN CERTIFICATE-----
root certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
intermediate certificate details removed for brevity
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
machine certificate details removed for brevity
-----END CERTIFICATE-----
```

Save this file as <strong>cacert.pem</strong> into the <strong>C:\Program Files (x86)\CloudVolumes\Manager\config</strong> directory.

### Converting PKCS#12 Format Certificates into PEM

Extract the certificate.

```
openssl pkcs12 -in mycaservercert.pfx -nokeys -out mycaservercert.pem
```

Extract the key.

```
openssl pkcs12 -in mycaservercert.pfx -nodes -nocerts -out mycaservercertkey.pem 
```

Convert the key to RSA.

```
openssl rsa -in mycaservercertkey.pem -check -out mycaservercertkeyrsa.pem
```

## Service Accounts

You will likely want to create a service account to use with App Volumes Manager to connect to Active Directory.

Another account is required to connect App Volumes Manager into vCenter Server. This can be the same account as above, another Active Directory account, or a local vCenter user account. The user can be assigned the Administrator role in vCenter or a custom vCenter Server role can be created with a subset of permissions. (https://docs.vmware.com/en/VMware-App-Volumes/2009/app-volumes-admin-guide/GUID-505624F3-F3EB-428C-BEA0-5BD7F6095A1F.html)

## Security Groups

You will likely want to create various security groups; at a minimum, a security group for <strong>App Volumes Manager Administrators</strong>. I would suggest other groups for placing end-users into, though. This will make assigning applications much easier and aide in license tracking.

## Configuring App Volumes Manager

Open a web browser and type the fully qualified domain name for the App Volumes Manager you are configuring.

![图片](img_003.webp)

A <strong>Welcome to App Volumes Manager</strong> window displays.

Click the <strong>Get Started</strong> button.

### License

Update the license to the license obtained when purchased. This will allow you to attach more than three App Volumes to a virtual machine.

[No screenshot]

### AD Domains

Fill in the details to register an Active Directory domain on the <strong>AD Domains</strong> tab.

![图片](img_004.webp)

Click the <strong>Register</strong> button.

![图片](img_005.webp)

Click the <strong>Next</strong> button.

### Admin Roles

Add <strong>users</strong> or <strong>security groups</strong> to permit administration activities in the <strong>Choose Group:</strong> text box.

Click the <strong>Search</strong> button.

Ensure the correct group populates in the <strong>Choose Group:</strong> drop-down selection.

![图片](img_006.webp)

Click the <strong>Assign</strong> button.

Confirm the group you added is assigned the <strong>Administrators</strong> role. <strong>Note</strong>: One thing here is that if your administrative users only have Smart Card login, this <strong>will not work</strong> with App Volumes. A username and password is the only method, right now, to log in. The service account can be used or alternate accounts can be created that use username and password authentication.

![图片](img_007.webp)

Click the <strong>Next</strong> button.

### Machine Managers

Fill in the details for the machine managers on the <strong>Machine Managers</strong> tab.

![图片](img_008.webp)

Click the <strong>Save</strong> button.

![图片](img_009.webp)

Click the <strong>Next</strong> button.

### Storage

Choose the <strong>Default Storage Location</strong> from <strong>Packages</strong> and <strong>Writable Volumes</strong> panes.

![图片](img_010.webp)

Click the <strong>Next</strong> button.

Choose the <strong>Import volumes immediately</strong> radio button.

![图片](img_011.webp)

Click the <strong>Set Defaults</strong> button.

Click the checkboxes according to your needs or the checkbox in the table header to select all.

![图片](img_012.webp)

Click the <strong>Upload</strong> button.

![图片](img_013.webp)

Click the <strong>Upload</strong> button in the <strong>Confirm Upload Templates</strong> window.

### Settings

Review the settings here. One setting I change is in the <strong>Active Directory</strong> section. I change the <strong>Non-Domain Entities</strong> to <strong>Allow</strong> so that non-domain joined computers are visible and available for provisioning.

If you make any changes, be sure to click the <strong>Save</strong> button.

[No screenshot]

## Troubleshooting

<strong>Web Interface Not Trusted</strong>: See Replacing the Self-Signed Certificate with a CA-Signed Certificate

![图片](img_014.webp)

<strong>Active Directory Domain Not Trusted</strong>: See Active Directory (LDAPS) Certificate

![图片](img_015.webp)

<strong>vCenter Server Certificate Not Trusted</strong>: See vCenter Certificate

![图片](img_016.webp)

## References

<strong>Replace the Self-Signed Certificate with CA-signed Certificate</strong>: https://docs.vmware.com/en/VMware-App-Volumes/4/com.vmware.appvolumes.admin.doc/GUID-EFCC36A2-1609-4B47-969E-2A0CF9BC9B68.html

<strong>Configure CA Certificates in App Volumes Manager</strong>: https://docs.vmware.com/en/VMware-App-Volumes/4/com.vmware.appvolumes.admin.doc/GUID-4EA6EF73-7800-4241-9162-2C407AC4AA7A.html

<strong>App Volumes 2.12.1 – vCenter Certificate becomes unverified. (2150281)</strong>: https://kb.vmware.com/s/article/2150281

---
