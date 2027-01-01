---
title: "NetApp VSC 9.7 upgrade with latest patch"
date: 2021-01-27
source_url: "https://domalab.com/netapp-vsc-9-7-upgrade/"
source_name: "Domalab"
source_lang: "en"
---

This article covers the steps on how to run the NetApp VSC 9.7 upgrade to the latest release patch. The process is very easy to follow and most of all quick to execute. Before proceeding with any upgrade it is always a good idea to visit the NetApp site and check the [Interoperability Matrix](https://www.netapp.com/company/interoperability/) and make sure of all supported combinations between VMware vSphere components (vCenter and ESXi Hosts) with the NetApp ONTAP and VSC releases. It could be a good idea to test the procedure in a separate environment when possible ad certainly the [homelab](https://domalab.com/build-homelab-setup-idea/) is a great place to reproduce and learn more about the possible scenarios. Although the process is very easy to follow, in practice might present some minor challenges. Typically the services or plugin registrations not working as expected and primarily due to firewall blocking ports and certificates that are expired or not valid.

The NetApp VSC 9.7 upgrade process essentially requires

- disabling the plugin from the VMware vSphere Client
- remove the plugin configuration files
- restart the vCenter services
- upgrade the NetApp VSC appliance
- register the new plugin

In this article some quick details on how to complete the process.

## The NetApp VSC 9.7 upgrade process

The first thing to do when running the NetApp VSC 9.7 upgrade (apart from reading the cautionary notes above!) is to disable the current plugin installed in the vCenter. This can be easily accomplished from the vCenter > Administration > Plugins > select the NetApp plugin and disable.

![domalab.com NetApp VSC 9.7 upgrade](img_001.webp)

Now that the plugin is disabled in the vSphere Client next step is to remove the plugin files from the VCSA appliance. This can be done by accessing the VCSA locally and enabling the “shell” context.

![图片](img_002.webp)

From the shell, the NetApp plugin files are generally located in <em>/etc/vmware/vsphere-client/vc-packages/vsphere-client-serenity/</em>

![图片](img_003.webp)

Another location is also <em>/etc/vmware/vsphere-ui/vc-packages/vsphere-client-serenity/</em>

Usually these files start with com.netapp.*

![图片](img_004.webp)

A quick “rm -rf com.netapp.*” will delete the matching files. Of course paying attention to which files are going to be deleted is critical as this operation cannot be undone.

![图片](img_005.webp)

Next step is to stop the vsphere-client and vsphere-ui services

![图片](img_006.webp)

And now to start the vsphere-client and vsphere-ui services again.

![图片](img_007.webp)

In theory these actions should suffice to remove the NetApp plugin from the vSphere Client. In reality only a full reboot of the VCSA will clear the NetApp plugin configuration as per screenshot below.

![图片](img_008.webp)

Should there still be pending plugin details, another way to remove them is to unregister them from the built-in object browser in the VCSA. Typically this can be accessed from <em>https://VCSA_IP/mob > content > ExtensionManager > UnregisterExtension > extension name.</em>As shown in the screenshot:

- com.netapp.vsch5
- com.netapp.nvpf

![domalab.com NetApp VSC 9.7 upgrade](img_009.webp)

Now that the previous plugin has been removed the next step for the NetApp VSC 9.7 upgrade is to mount the ISO with the latest patch. The ISO file is available in the download section of the NetApp website.

![图片](img_010.webp)

Before proceeding it is recommended to assign at least 12 GB RAM Memory to the NetApp VSC appliance to successfully run the upgrade.

![domalab.com NetApp VSC 9.7 upgrade](img_011.webp)

The NetApp VSC appliance is now booting in the default mode.

![domalab.com NetApp VSC 9.7 upgrade](img_012.webp)

Next is to login with “maint” user credentials.

![domalab.com NetApp VSC 9.7 upgrade](img_013.webp)

In this console the next step is to start the System Configuration menu with option 2.

![domalab.com NetApp VSC 9.7 upgrade](img_014.webp)

At this point in this menu the option to start the upgrade process. A warning shows about new requirements starting from version 7.1.

![domalab.com NetApp VSC 9.7 upgrade](img_015.webp)

The wizard now has all the info to proceed with the NetApp VSC upgrade process directly on the appliance. It show the current and upgrade versions.

![domalab.com NetApp VSC 9.7 upgrade](img_016.webp)

The process at this point is not very long. Of course depending also on allocated resources.

![domalab.com NetApp VSC 9.7 upgrade](img_017.webp)

A few moments later the NetApp VSC appliance shows the familiar menu and addresses to complete the new plugin registration.

![图片](img_018.webp)

By browsing the <em>https://NetAppVSC_IP:9083</em>it shows the updated version to NetApp VSC 9.7P2

![domalab.com NetApp VSC 9.7 upgrade](img_019.webp)

Browsing the other port at https://NetAppVSC_IP:8143 it brings the Plugin registration service.

![domalab.com NetApp VSC 9.7 upgrade](img_020.webp)

Upon successful registration the VCSA contacts the NetApp VSC appliance to download the plugin package and execute the files in the archive. This step takes only a few moments to complete.

![domalab.com NetApp VSC 9.7 upgrade](img_021.webp)

And a few moments later, browsing the NetApp plugin in the vSphere Client console shows the managed NetApp ONTAP clusters.

![domalab.com NetApp VSC 9.7 upgrade](img_022.webp)
