---
title: "MyLab: Configuring VMware Horizon on Unified Access Gateway (UAG)"
date: 2023-11-09
source_url: "https://www.aaronrombaut.com/mylab-configuring-vmware-horizon-on-unified-access-gateway-uag/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

This post will document how to configure VMware Horizon on Unified Access Gateway (UAG). To get this working the first time, ensure the following appliances are configured. A [Unified Access Gateway](https://www.aaronrombaut.com/mylab-vmware-unified-access-gateway-uag/) should already be deployed and configured. Reference the link for more information on how to:
* Log into the Appliance Settings
* Configure NTP servers
* Configure TLS settings (Admin and Internet interfaces)
* Configure a SAML Identity Provider (IdP)
* Configure High Availability Settings (if required)
* Configure network settings.

The other technology that should already be configured are the [VMware Horizon Connection](https://www.aaronrombaut.com/mylab-vmware-horizon-connection-server/) servers. It is ideal to have separate Horizon Connection servers for internal and external endpoints. The configurations for these servers are different when dealing with tunnels and secure gateways. Ensure the Horizon Connection servers have TLS certificates configured.

## Verify Unified Access Gateway (UAG) Settings

Log into the Unified Access Gateway and select <strong>Configure Manually</strong>.

![图片](img_001.webp)

<strong>Verify Network Settings</strong>

Under <strong>Advanced</strong> > <strong>System Configuration</strong>, verify:

<strong>UAG Name</strong> – <em>Should</em> be a fully qualified domain name.

![图片](img_002.webp)

<strong>DNS</strong>

![图片](img_003.webp)

<strong>DNS Search</strong>

![图片](img_004.webp)

<strong>NTP Servers</strong>

![图片](img_005.webp)

---

Under <strong>Advanced</strong> > <strong>Network Settings</strong>, verify:

<strong>IPv4 Default Gateway</strong>

![图片](img_006.webp)

<strong>NIC 1 : Internet facing interface</strong> (IPv4 Address; IPv4 Netmask; IPv4 Static Routes)

![图片](img_007.webp)

<strong>NIC 2 : Management network interface</strong> (IPv4 Address; IPv4 Netmask; IPv4 Static Routes)

![图片](img_008.webp)

---

You will be unable to <em>visually</em> verify <strong>TLS</strong> <strong>Server Certificate Settings</strong> and <strong>SAML Settings</strong> in the UI. The browser will show a lock symbol <em>if</em> the appliance has a valid Admin interface TLS certificate.

---

## Configure Smart Card or PIV in Authentication Settings on the Unified Access Gateway (UAG)

Under <strong>General Settings</strong> > <strong>Authentication Settings</strong>, configure <strong>X.509 Certificate</strong>.

![图片](img_009.webp)

<strong>Enable X.509</strong> <strong>Certificate</strong> by sliding the toggle to enable. Add <em>all</em> intermediate and root certificates that signed the user smart card or PIV tokens in the <strong>Root and Intermediate CA Certificates</strong> section.

![图片](img_010.webp)

<strong>Note:</strong>You will not be able to <em>visually</em> verify the added certificates in the UI.

---

## Configuring a Trust Between Horizon and UAG for SAML (High Level)

1. On the UAG, configure the <strong>SAML Identity Provider Settings</strong>.

![图片](img_011.webp)

1. On the Horizon Connection Server (Windows Console), <strong>Change the Expiration Period for Service Provider Metadata on Connection Server</strong>. (https://docs.vmware.com/en/VMware-Horizon/2309/horizon-console-administration/GUID-3E170C23-097F-46D0-82BD-7CACFF04FC9A.html)

![图片](img_012.webp)

![图片](img_013.webp)

```
cs-samlencryptionkeyvaliditydays=number-of-days
cs-samlsigningkeyvaliditydays=number-of-days
```

![图片](img_014.webp)

1. On the Horizon Connection Server (Horizon Console), <strong>enable</strong>, <strong>Configure a SAML Authenticator</strong>, and <strong>Associate</strong> a SAML Authenticator and a Connection Server.

![图片](img_015.webp)

![图片](img_016.webp)

![图片](img_017.webp)

1. In the browser, <strong>Generate SAML Metadata So That Connection Server Can Be Used as a Service Provider</strong> (https://docs.vmware.com/en/VMware-Horizon/2309/horizon-console-administration/GUID-C5D01C30-C84E-4199-92E8-9B1E324C40A5.html)

```
https://<fully-qualified-domain-name>/SAML/metadata/sp.xml
```

```
https://hzn-92-30.aaronrombaut.com/SAML/metadata/sp.xml
```

![图片](img_018.webp)

Right-click and select <strong>View Page Source</strong>.

![图片](img_019.webp)

1. On the UAG, configure the <strong>SAML Service Provider Settings</strong> using the metadata from step 4, above.

![图片](img_020.webp)

<strong>Note:</strong> The <strong>Service Provider Name</strong> used (HorizonCS in this example) will be the name used (case sensitive) when setting up the Horizon Settings, detailed in the next part of this post.

---

## Configure VMware Horizon Settings on Unified Access Gateway (UAG)

Under <strong>General Settings</strong>, expand the <strong>Edge Service Settings</strong>.

![图片](img_021.webp)

Select the gear to the right of <strong>Horizon Settings</strong>.

![图片](img_022.webp)

Expand the <strong>Enable Horizon</strong> toggle. Fill out the necessary details:

<strong>Connection Server URL</strong>

![图片](img_023.webp)

<strong>Connection Server URL Thumbprint</strong> (required if using an Enterprise issued certificate)

<strong>Connection Server IP mode</strong>

![图片](img_024.webp)

<strong>Client Encryption Mode</strong>

![图片](img_025.webp)

<strong>Auth Methods</strong> – Set this according to your requirements. If only Smart Card or PIV, set to <em>only</em> X.509 Certificate. Passthrough will allow a user name and password.

![图片](img_026.webp)

<strong>Enable Blast</strong>

![图片](img_027.webp)

<strong>Blast External URL</strong>

![图片](img_028.webp)

<strong>SAML SP</strong> – Use the name and exact case of the name used when setting up the SAML Service Provider.

![图片](img_029.webp)

<strong>Gateway Location</strong>

![图片](img_030.webp)

<strong>Disable HTML Access</strong> – HTML Access cannot be used with Smart Card or PIV authentication, the browser does not pass the token through. The Horizon Client, either on a thick client or thin client <em>must</em> be used.

![图片](img_031.webp)

---

## Disable Gateways on the Horizon Console

When a Unified Access Gateway (UAG) is associated with a Horizon Connection Server, the UAG will handle the security gateway and BLAST security gateway functionality. These <strong>must</strong> be turned off on the associated Horizon Connection servers.

In Horizon Console, navigate to <strong>Settings</strong> > <strong>Servers</strong> > <strong>Connection Servers</strong>. Choose a <strong>Connection Server</strong> from the list and select <strong>Edit.</strong>

![图片](img_032.webp)

On the <strong>General</strong> tab, under <strong>HTTP(s) Secure Tunnel</strong>, de-select <strong>Use Secure Tunnel connection to machine</strong>.

![图片](img_033.webp)

On the <strong>General</strong> tab, under <strong>Blast Secure Gateway</strong>, select <strong>Do not use Blast Secure Gateway</strong>.

![图片](img_034.webp)

---
