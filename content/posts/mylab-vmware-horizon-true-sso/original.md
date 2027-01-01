---
title: "MyLab: VMware Horizon True SSO"
date: 2023-10-27
source_url: "https://www.aaronrombaut.com/mylab-vmware-horizon-true-sso/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

An Enterprise Certificate Authority needs to be accessible. Certificates are a big part of True SSO. There are going to be short term certificates that will be issued. True SSO will require the following servers and services:

- A deployed and configured [Workspace ONE Access](https://www.aaronrombaut.com/mylab-vmware-workspace-one-access/) appliance
- A configured Workspace ONE Access connector with the VMware Virtual App Sync service configured
- A synced Virtual Apps Collection in Workspace ONE Access
- An Enterprise Certificate Authority
- Smart Cards authentication configured in Active Directory
- VMware Horizon Connection Server
- VMware Horizon Enrollment Server
- VMware Workspace ONE Access appliance
- VMware Workspace ONE Access Connector

Familiarity with the command line is helpful, but not necessary as well.

## Configure the Enterprise Certificate Authority

I was able to get True SSO working without this step, but for completness sake, I am going to include, here.

Configure the CA for non-persistent certificate processing.

```
certutil -setreg DBFlags +DBFLAGS_ENABLEVOLATILEREQUESTS 
```

<strong>(Optional)</strong> Ignore offline Certificate Revocation List (CRL) errors .

```
certutil -setreg ca\CRLFlags +CRLF_REVCHECK_IGNORE_OFFLINE
```

Restart the Certificate Authority service.

```
sc stop certsvc
sc start certsvc
```

---

## Create Certificate Templates for True SSO Use

ref: https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-0341205C-07E2-4285-9538-F7992EDF5341.html

Create a Security Group (VMware Horizon Enrollment Servers) and add the enrollment server objects. This security group will be added to the permissions of the two certificate templates configured, here.

On the certificate authority computer that issues certificates, open the Certification Authority (certsrv.msc) Microsoft Common Console (MMC).

Expand Certification Authority (Local) tree to find <strong>Certificate Templates</strong>. Right-click and select <strong>Manage</strong>.

![图片](img_001.webp)

### Smartcard Logon Template

Duplicate the <strong>Smartcard Logon</strong> template.

<strong>Important:</strong> If someone else is duplicating the template, be sure they set the <strong>Compatibility</strong> and <strong>General</strong> settings before saving the template.

![图片](img_002.webp)

<strong>Compatibility Tab</strong>

Set the <strong>Certification Authority</strong> and <strong>Certificate recipient</strong> settings.

![图片](img_003.webp)

<strong>General Tab</strong>

Change the <strong>Template display name</strong> accordingly. Set the <strong>Validity period</strong> and <strong>Renewal period</strong>.

VMware recommends, “Change the validity period to a period that is as long as a typical working day; that is, as long as the user is likely to remain logged into the system.” and “Change the renewal period to 50%-75% of the validity period.”

![图片](img_004.webp)

<strong>Request Handling Tab</strong>

Change the purpose to <strong>Signature and smartcard logon</strong> and check the box <strong>For automatic renewal of smart card…</strong>

![图片](img_005.webp)

<strong>Cryptography Tab</strong>

<strong>Note:</strong> If the Provider Category is greyed out, duplicate a new <strong>Smartcard Logon</strong> template and be sure to set the <strong>Compatibility</strong>.

Change the <strong>Provider Category</strong> to <strong>Key Storage Provider</strong> and set the <strong>Algorithm name</strong> to <strong>RSA</strong>.

![图片](img_006.webp)

<strong>Server Tab</strong>

Select <strong>Do not store certificates and requests in the CA database</strong> and <em>deselect</em> <strong>Do not include revocation information in issued certificates</strong> (this box gets selected automatically).

![图片](img_007.webp)

<strong>Issuance Requirements Tab</strong>

Select <strong>This number of authorized signatures</strong> and type <strong>1</strong> in the box. For <strong>Policy type</strong>, select <strong>Application policy</strong> and set the policy to <strong>Certificate Request Agent</strong>. Finally, select <strong>Valid existing certificate</strong> for <strong>Require the following for reenrollment</strong>.

![图片](img_008.webp)

<strong>Security Tab</strong>

Add the security group containing the Horizon Enrollment Server objects and select the <strong>Read</strong> and <strong>Enroll</strong> permissions.

![图片](img_009.webp)

Select <strong>Apply</strong> and <strong>OK</strong> to save and close the certificate template.

---

### Enrollment Agent (Computer) Template

Add the security group containing the Horizon Enrollment Server objects and select the <strong>Read</strong> and <strong>Enroll</strong> permissions.

![图片](img_010.webp)

---

## Select Certificates to Issue

Back on the <strong>Certification Authority</strong> window, right-click <strong>Certificate Templates</strong>, select <strong>New</strong>, and select <strong>Certificate Template to Issue</strong>.

![图片](img_011.webp)

Select the <strong>Enrollment Agent (Computer)</strong> template to issue.

![图片](img_012.webp)

Repeat the steps above to issue the <strong>True SSO</strong> certificate template.

![图片](img_013.webp)

A view of the Certificate Authority with the two additional templates.

![图片](img_014.webp)

---

## Install and Set Up an Enrollment Server

ref: https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-63B1EA25-FBED-465B-B695-7C1982CE860A.html

Log into a Windows Server and open the <strong>Certificates – Local Computer</strong> MMC (certlm.msc).

Right-click the white space or the Personal > Certificates folder, select <strong>All Tasks</strong> and then <strong>Request New Certificate…</strong>

![图片](img_015.webp)

Select the <strong>Enrollment Agent (Computer)</strong> certificate and select <strong>Enroll</strong>.

![图片](img_016.webp)

Verify the certificate is in the list.

![图片](img_017.webp)

---

<strong>Install the VMware Horizon Enrollment Server</strong>

Run the installer and choose <strong>Horizon Enrollment Server</strong>.

![图片](img_018.webp)

![图片](img_019.webp)

![图片](img_020.webp)

![图片](img_021.webp)

![图片](img_022.webp)

![图片](img_023.webp)

I chose to deselect <strong>Show the documentation</strong>.

![图片](img_024.webp)

You can verify the VMware Horizon Connection Server exists in <strong>Apps & features</strong>.

![图片](img_025.webp)

---

## Export the Enrollment Server Client Certificate

From a <strong>Horizon Connection Server</strong>, open the Certificates – Local Computer (certlm.msc) MMC. Navigate through the tree to <strong>VMware Horizon View Certificates</strong> > <strong>Certificates</strong>.

![图片](img_026.webp)

Look for the certificate with the Friendly Name <strong>vdm.ec</strong>. Right-click the certificate and export it.

![图片](img_027.webp)

In the Certificate Export wizard, accept the defaults, including leaving the <strong>No, do not export the private key</strong> radio button selected.

![图片](img_028.webp)

Either the <strong>DER encoded binary X.509 (.CER)</strong> or the <strong>Base-64 encoded X.509 (.CER)</strong> formats can be used. I <em>prefer</em> to use the <strong>Base-64 encoded X.509 (.CER)</strong> format.

![图片](img_029.webp)

Save the certificate in a location that is easily accessible.

![图片](img_030.webp)

Review the Certificate Export Wizard settings and click <strong>Finish</strong>.

![图片](img_031.webp)

---

## Import the Enrollment Service Client Certificate on the Enrollment Server

On the <strong>Horizon Enrollment Server</strong>, open the Certificates – Local Computer (certlm.msc) MMC. Navigate through the tree to <strong>VMware Horizon View Enrollment Server Trusted Roots</strong> > <strong>Certificates</strong>. Right-click on <strong>Certificates</strong>, select <strong>All Tasks</strong>, then <strong>Import…</strong>

![图片](img_032.webp)

Follow the prompts to import the certificate that was just exported from the previous task.

![图片](img_033.webp)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

After clicking on <strong>Finish</strong>, a pop-up should show that the import was successful.

![图片](img_037.webp)

The certificate is imported. Notice there is no Friendly Name assigned to the certificate.

![图片](img_038.webp)

Right-click the certificate and choose <strong>Properties</strong>. Add <strong>vdm.ec</strong> to the Friendly name.

![图片](img_039.webp)

Now the certificate has a Friendly Name assigned.

![图片](img_040.webp)

---

## Configure SAML Authentication on Horizon Console to Work with True SSO

ref: https://docs.vmware.com/en/VMware-Horizon/2306/horizon-console-administration/GUID-9522ACDA-91A1-4666-BCA5-FC48777746C5.html

<strong>Note:</strong> I recommend using trusted certificates from an Enterprise Certification Authority (CA). Make sure the Workspace ONE Access appliance has trusted certificates before configuring the following.

Log in to the <strong>Horizon Console</strong> and verify <strong>Single Sign-On (SSO)</strong> is <strong>Enabled</strong> in Global Settings.

![图片](img_041.webp)

In <strong>Horizon Console</strong>, under <strong>Settings</strong> > <strong>Servers</strong>, select the <strong>Connection Servers</strong> tab.

![图片](img_042.webp)

Select a <strong>Connection Server</strong> instance, and select <strong>Edit</strong>. When the <strong>Edit Connection Server Settings</strong> window opens, select the <strong>Authentication</strong> tab.

On the <strong>Authentication</strong> tab, from the <strong>Delegation of authentication to VMware Horizon (SAML 2.0 Authenticator)</strong> drop-down menu, select <strong>Allowed</strong> or <strong>Required</strong>. I select <strong>Allowed</strong> while I am initially configuring.

![图片](img_043.webp)

Click <strong>Manage SAML Authenticators</strong>. When the window opens, click <strong>Add</strong>. Configure the SAML Authenticator settings with your Workspace ONE Access instance settings.

<strong><YOUR HORIZON SERVER NAME></strong> is actually the fully qualified domain name (FQDN) of the Workspace ONE Access appliance.

The <strong>Administration URL</strong> is the Workspace ONE Access appliance FQDN, with the port number (:8443) appended to the end.

![图片](img_044.webp)

<strong>Note</strong>: I am using an Enterprise CA in my lab, I do not get any prompts for trusting certificates since I have my trust chain configured. At this point, if you are using self-signed certificates, you will <em>likely</em> get a security prompt to trust the self-signed certificate.

After clicking <strong>OK</strong>, the SAML Authenticator <em>should</em> be listed.

![图片](img_045.webp)

The configuration health can be viewed by navigating to <strong>System</strong> <strong>Health</strong> > <strong>View</strong>(at the bottom of the <strong>System Health</strong> view) > <strong>Other Components (0)</strong> > <strong>SAML 2.0</strong>.

![图片](img_046.webp)

<strong>Note</strong>: These next step require a configured Workspace ONE Access appliance, connector, directory, and Virtual Apps Collections.

Log in to the <strong>VMware Workspace ONE Access</strong> console, navigate to <strong>Resources</strong> > <strong>Virtual Apps</strong> <strong>Collections</strong>, and select the collection to edit.

![图片](img_047.webp)

Select <strong>Pod and Federation</strong> and then select the <strong>Horizon Connection Server</strong> instance to configure by clicking on the link.

![图片](img_048.webp)

<strong>Enable</strong> the <strong>True SSO</strong> setting and click <strong>Save</strong>.

![图片](img_049.webp)

On the <strong>Configuration</strong> page, select <strong>Next</strong> and on the <strong>Summary</strong> page, select <strong>Save</strong>.

---

## Configure Horizon Connection Server for True SSO

Verify you have the fully qualified domain name (FQDN) for the following servers:

- Connection Server
- Enrollment Server
- Enterprise Certificate Authority (CA)

The following commands are going to use the vdmUtil command-line interface. This utility is located at in a default installation:

`C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd`

Most of the commands will require the same information. I find it easier to create a text document before starting and get all the statements worked out, first.

<strong>–authAs</strong> : Specifies the name of the user to authenticate to the broker as

<strong>–authDomain</strong>: Specifies the domain name of the user to authenticate to the broker as

<strong>–authPassword</strong> : Specifies the password for the user to authenticate to the broker as

<strong>–enrollmentServer</strong> : FQDN of Enrollment Server

<strong>Add an Enrollment Server</strong>

On a <strong>Horizon Connection Server</strong>, open a <strong>Command Prompt</strong> (cmd.exe) and enter the following command to <em><strong>add an enrollment server</strong></em>.

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --environment --add --enrollmentServer enroll-server-fqdn
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --environment --add --enrollmentServer hzne-92-31.aaronrombaut.com
```

![图片](img_050.webp)

<strong>List Information for the Enrollment Server</strong>

The following command <em><strong>lists information for the enrollment server</strong>.</em>

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --environment --list --enrollmentServer enroll-server-fqdn --domain domain-fqdn
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --environment --list --enrollmentServer hzne-92-31.aaronrombaut.com --domain aaronrombaut.com
```

![图片](img_051.webp)

<strong>Create a True SSO Connector</strong>

The following command will <strong><em>create a True SSO connector</em></strong>. For the –template switch, use the information from the previous command. In this example, it is <strong>TrueSSO</strong>. For the –certificateServer switch, use the information from the previous command. Use the Certificate Authority (CA) where the template is issuing from.

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --create --connector --domain domain-fqdn --template TrueSSO-template-name --primaryEnrollmentServer enroll-server-fqdn --certificateServer ca-common-name --mode enabled
```

```
Example:
"C:\Program Files\VMware\VMware View\Server\tools\bin\vdmutil.cmd" --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --create --connector --domain aaronrombaut.com --template TrueSSO --primaryEnrollmentServer hzne-92-31.aaronrombaut.com --certificateServer aaronrombaut-ICA-92-13-CA --mode enabled
```

![图片](img_052.webp)

<strong>Discover Available SAML Authenticators</strong>

The following command shows the name of the authenticator and shows whether True SSO is enabled.

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --list --authenticator
```

```
Example:
vdmUtil --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --list --authenticator
```

![图片](img_053.webp)

<strong>Enable the Authenticator to use True SSO</strong>

This step <em>is not necessary</em> if the True SSO mode above is set to ENABLED (ENABLE_IF_NO_PASSWORD) or ALWAYS (ENABLE_ALWAYS).

```
vdmUtil --authAs admin-role-user --authDomain domain-name --authPassword admin-user-password --truesso --authenticator --edit --name authenticator-fqdn --truessoMode {ENABLED|ALWAYS}
```

```
Example:
vdmUtil --authAs svc.horizon --authDomain aaronrombaut.com --authPassword VMware1!VMware1! --truesso --authenticator --edit --name "Workspace ONE Access" --truessoMode ENABLED
```

![图片](img_054.webp)

---
