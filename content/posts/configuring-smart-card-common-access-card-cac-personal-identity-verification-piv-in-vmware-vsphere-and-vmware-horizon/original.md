---
title: "Configuring Smart Card | Common Access Card (CAC) | Personal Identity Verification (PIV) in VMware vSphere and VMware Horizon"
date: 2023-11-22
source_url: "https://www.aaronrombaut.com/configuring-smart-card-common-access-card-cac-personal-identity-verification-piv-in-vmware-vsphere-and-vmware-horizon/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

I use a YubiKey 5Ci (by Yubico) in my lab. This allows me to log in with a smart card interface. If you are looking for information on how to configure smart card access in your lab, please reference the following post: [MyLab: Smart Card Authentication](https://www.aaronrombaut.com/mylab-smart-card-authentication/)

## Certificates, Smart Cards, and YubiKeys

First, smart cards are nothing more than storage devices that store user-based certificates. These can be an actual card similar in appearance to a debit or credit card that has a chip. The alternative can be a USB storage device, like a YubiKey, that can also act as a smart card.

A certificate authority needs to be present and configured in the domain. I also have a post for configuring a certificate authority, [MyLab: The Certificates](https://www.aaronrombaut.com/mylab-the-certificates/). When it comes to the certificates, there is a trust chain. This trust chain can contain one or more signing certificates. Usually, I see two levels under (an intermediate CA and a root CA), however, there is <em>not a standard</em>. The thing to take away from here is that <em>all</em> certificates that make up the chain <em>must</em> be present for the chain to be trusted. In my lab, I have a root CA and an intermediate CA. My lab is fairly simple. Some environments may consist of multiple root CA servers and subsequent intermediate CA servers, and the chain of trust can get lengthy.

## Prerequisites

Ensure the following prerequisites are configured before setting up Smart Card authentication.

1. Make sure the vCenter Server has a trusted TLS certificate configured. (https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-BD70615E-BCAA-4906-8E13-67D0DBF715E4.html)
2. Make sure the vCenter Server has a configured <strong>Identity Source</strong> using <strong>Active Directory over LDAP</strong>. (https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-98B36135-CDC1-435C-8F27-5E0D0187FF7E.html)
3. Assign administrative users to the Administrator role, preferably using an Active Directory Security Group. (https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-7877D42E-9EB3-40D3-B92F-E86559966BBC.html)
4. Configure the <strong>Reverse Proxy</strong> and <em>restart</em> the virtual machine. (See next section for details) (https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-DE48ED27-E48B-4FDA-B3C8-DD7127BF6879.html)

## VMware vSphere

The high level steps here are:

1. Configuring vCenter Server to request certificates.
2. Activating the smart card configuration.
3. Applying a certificate revocation policy.

<strong>Configure vCenter Server to Request Certificates</strong>

ref: https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-DE48ED27-E48B-4FDA-B3C8-DD7127BF6879.html

<strong>Note</strong>: This will <em>require</em> uploading certificate files to the vCenter Server appliance. In some organizations, simply using WinSCP or a similar utility can be used. If the organization does not have the tools or does not allow these utilities, you can sometimes make an SSH connection to the vCenter Server appliance and write the files using <strong>vi</strong>.

Start by taking a fresh snapshot!

For this activity, I am going to connect with SSH to the vCenter Server appliance using the fully qualified domain name. If prompted, type <strong>shell</strong> to launch BASH.

![图片](img_001.webp)

We need to create <em>and</em> populate a file, called <strong>clienttrustCA.pem</strong>, with <em>all</em> of the certificates (all root and intermediate certificates) that are used to sign the user certificates stored on the Smart Card or PIV.

As you can see, my appliance does not currently contain the file.

```
/usr/lib/vmware-sso/vmware-sts/conf/clienttrustCA.pem
```

![图片](img_002.webp)

I am going to open the certificate files on my desktop and create a <strong>single</strong> temporary file.

![图片](img_003.webp)

Copy all the contents in the temporary file so they are in the buffer.

On the SSH window, create a new file using <strong>vi</strong>.

```
vi /usr/lib/vmware-sso/vmware-sts/conf/clienttrustCA.pem
```

<em>Put</em> the contents using the letter <strong>p</strong> or just paste the contents from the buffer after pressing the letter <strong>i</strong>.

![图片](img_004.webp)

Save the file [in <strong>vi</strong>, press colon (:) and then w (for write) and q (for quit)] and <em>cat</em> the file back out to ensure there are no issues reading the file.

```
:wq
```

![图片](img_005.webp)

The file permissions on the <strong>clienttrustCA.pem</strong> file should be:

```
-rw-r--r-- 1 root root      0 Nov 27 10:09 clienttrustCA.pem
```

The KB says to <strong>Restart the Security Token Service (STS) Service</strong>, however, I find this doesn’t work, so just restart the entire virtual machine.

```
/usr/lib/vmware-vmon/vmon-cli --restart sts
```

---

<strong>Activating the smart card configuration.</strong>

ref: https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.authentication.doc/GUID-6C2C8A6E-612D-49B8-B300-81606957D120.html

Log in to the vSphere Client and navigate to <strong>Administration</strong> > <strong>Single Sign On</strong>: <strong>Configuration</strong> > <strong>Identity Provider: Smart Card Authentication</strong>. Select <strong>Edit</strong> on the <strong>Authentication Method</strong> table.

![图片](img_006.webp)

For testing, select <strong>Enable both options</strong>.

For production, select <strong>Enable smart card authentication</strong>.

![图片](img_007.webp)

When you log out of the vSphere Client and log back in, there should now be a new option for <strong>Use Smartcard authentication</strong>.

![图片](img_008.webp)

Make sure the user with the smart card to test log in has been configured to log into the appliance and also that the smart card reader has been configured in the browser. Once the Smart card authentication is configured and confirmed, be sure to adjust the authentication method above (only Smart card vs both methods) as required.

![图片](img_009.webp)

---

## Troubleshooting

I find that browser cookies get in the way…<em>a lot</em>. Sometimes, simply removing the browser cookies and restarting the browser is <em>enough</em>.

---

If you are <strong>unable</strong> to log in, the <strong>Certificate revocation</strong> settings <em>may</em> need to be adjusted. Back on the vSphere Client, navigate to <strong>Administration</strong> > <strong>Single Sign On</strong>: <strong>Configuration</strong> > <strong>Identity Provider: Smart Card Authentication</strong>. Under <strong>Smart card authentication settings</strong>, select <strong>Certificate revocation</strong>, and then edit.

![图片](img_010.webp)

Change the <strong>Revocation check</strong> as necessary.

![图片](img_011.webp)

---

### Unable to validate the submitted credential.

When trying to log in to the appliance, you receive the message, <strong>Unable to validate the submitted credential.</strong>

![图片](img_012.webp)

The fix for this is to add certificates at <strong>Administration</strong> > <strong>Single Sign On: Configuration</strong> > <strong>Identity Provider: Smart Card Authentication</strong>. Maybe newer signing CAs have been implemented since the initial configuration.

Click <strong>Add</strong> under <strong>Smart card authentication settings</strong>: <strong>Trusted CA certificates</strong>.

![图片](img_013.webp)

---

### User Name and Password are Required When Using Firefox

When trying to log in to the appliance with Firefox, you receive the message, <strong>User Name and password are required.</strong>

ref: https://kb.vmware.com/s/article/90207

![图片](img_014.webp)

<strong>Enable the flag to use client certificates in CORS pre-flight requests:</strong>

```
about:config
```

![图片](img_015.webp)

Toggle the following configuration item to <strong>true</strong>.

```
network.cors_preflight.allow_client_cert
```

![图片](img_016.webp)

Remove any cookies, close the browser, open a new Firefox window, and try to authenticate with the Smart Card, again.

---

### User Name and Password are Required Regardless of Browser

When trying to log in to the appliance regardless of browser, you receive the message, <strong>User Name and password are required.</strong>

The first thing to do is check the logs on the vCenter

```
tail -f /var/log/vmware/sso/websso.log
```

![图片](img_017.webp)

Examples of messages that may be found:

```
Responded with ERROR 401 message Unable to validate the submitted credential.
```

```
Ignoring exception while iterating providers: Failed in account linking using certificate SAN: <username>@domain.com
```

Check that the user certificate’s Subject Alternative Name (SAN) has an entry that matches the Active Directory User Principle Name (UPN) for the user.

![图片](img_018.webp)

Note that vCenter queries the pre-Windows 2000 entry when searching for users.

![图片](img_019.webp)

![图片](img_020.webp)

---
