---
title: "Workspace ONE Access Consent Banner"
date: 2022-07-14
source_url: "https://www.aaronrombaut.com/workspace-one-access-consent-banner/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

You think it would be easier to add a consent banner. You probably already looked under the Administration Console and Appliance Settings. Unfortunately, this setting is <em>not</em> easy to find and there is no global consent banner.

Start by navigating to the Administration Console of the Workspace ONE Access appliance.

Click on the Identity & Access Management tab, then click Setup.

![图片](img_001.webp)

Click on the worker link of the Connector.

![图片](img_002.webp)

Change the selection to Auth Adapters

![图片](img_003.webp)

Click the <strong>CertificateAuthAdapter</strong> link. You are redirected to the <strong>Authentication Adapter</strong> page. Note: it may take a few moments to load. If you see just a name text box, refresh the browser page.

Check the <strong>Enable Certificate Adapter</strong> check box to enable the certificate adapter.

![图片](img_004.webp)

Check the <strong>Enable Consent Form before Authentication</strong> checkbox to enable the consent form before authentication.

Add the <strong>Consent Form Content</strong> text to the text box.

![图片](img_005.webp)

Click <strong>Save</strong>.

Navigate to <strong>Identity & Access Management</strong> > <strong>Manage</strong> > <strong>Policies</strong>.

![图片](img_006.webp)

Click on the Policy Name in use.

![图片](img_007.webp)

Click <strong>Edit</strong>.

![图片](img_008.webp)

Click on <strong>Configuration</strong>.

![图片](img_009.webp)

In my case, I am only concerned with the <strong>Web Browser Device Type</strong>. Click <strong>All Ranges</strong> link on the line for <strong>Web Browser</strong>. Rearrange the policy rules as necessary. Make sure the <strong>then the user may authenticate using</strong> is set to <strong>Certificate</strong> even if smart cards are not being used.

![图片](img_010.webp)

Click <strong>SAVE</strong>, <strong>NEXT</strong>, and <strong>SAVE</strong> again.

Log off or open a new browser window and verify you receive the <strong>Consent Banner</strong> <em>before</em>authentication takes place.

![图片](img_011.webp)
