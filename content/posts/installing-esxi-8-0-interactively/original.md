---
title: "Installing ESXi 8.0 Interactively"
date: 2022-10-12
source_url: "https://www.vjonathan.com/post/installing-esxi-8-0-interactively/"
source_name: "vJonathan"
source_lang: "en"
---

This blog post will walk you through how to install ESXi interactively.

## ESXi Requirements

---

Review the following:

> Note: New Limitations with this Release
>
> - Deprecation of USB or SD card devices for full ESXi installation: Starting with ESXi 8.0, legacy SD and USB devices are supported with limitations and certification of new platforms with SD cards is not supported. SD and USB devices are supported for boot bank partitions. The use of SD and USB devices for storing ESX-OSData partitions is being depreciated and the best practice is to provide a separate persistent local device with a minimum of 32 GB to store the ESX-OSData volume.
> - ESXi boot memory requirements increased: The minimum memory requirements for ESXi to boot have increased from 4GB to 8GB. The minimum amount of memory needed to run VMs remains unchanged at 8GB.
> - The ‘reboot -f’ option is not supported for ESXi installation with a DPU: Although ESXi supports the -f force reboot option, if you use reboot -f on an ESXi configuration with a DPU, the forceful reboot might cause an invalid state.
> - You cannot install ESXi on DPUs by using Auto Deploy. You can use the interactive and scripted methods for fresh installations of ESXi on DPU.

> Note: Upgrades and Installations Disallowed for Unsupported CPUs
>
> - For ESXi hosts using Broadcom bnxtnet NIC drivers, make sure the NIC firmware is a compatible version such as 222.1.68.0 or higher, before you install or upgrade to ESXi 8.0.
> - vSphere 8.0 no longer supports CPUs which have been marked as End of Support or End of Life from hardware vendors. For more details, see VMware knowledge base article [82794.](https://kb.vmware.com/s/article/82794)
> - Deprecation of legacy BIOS: In vSphere 8.0, booting ESXi hosts with the Unified Extensible Firmware Interface (UEFI) is strongly recommended. Some ESXi 8.0 hosts might not successfully boot in legacy BIOS mode.

- [ESXi System Storage Overview](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-474D003B-C6FB-465D-BC1B-5FD30F8E2209.html)
- [ESXi Hardware Requirements](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DEB8086A-306B-4239-BF76-E354679202FC.html)
- [Using Remote Management Applications](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-0E82A6CA-202A-4C5D-8811-53A7CF8D5CDC.html)
- [Recommendations for Enhanced ESXi Performance](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-FF4F7C0F-FDED-4256-8331-037EC5A91A22.html)
- [Incoming and Outgoing Firewall Ports for ESXi Hosts](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-171B99EA-15B3-4CC5-8B9A-577D8336FAA0.html)
- [Required Free Space for System Logging](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DD8C6FF2-1949-4C82-A4BA-578988CA7BA1.html)
- [VMware Host Client System Requirements](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-83042A09-281D-4B74-9176-8E882AD23432.html)
- [ESXi Passwords and Account Lockout](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-DC96FFDB-F5F2-43EC-8C73-05ACDAE6BE43.html)

## Downloading ESXi Installer

---

> Note: Check with your server vendor to verify they don’t provide custom ISO with vendor specific drivers before continuing. In this DEMO I will be using standard ESXi ISO.

1. Log in to VMware Customer Connect with Customer Connect Account
2. Navigate to Products and Accounts > All Products.

![图片](img_001.webp)

1. Find VMware vSphere and click Download Product.

![图片](img_002.webp)

1. Select a VMware vSphere version from the Select Version drop-down menu.
2. Select a version of VMware vSphere Hypervisor (ESXi) and click GO TO DOWNLOADS.

![图片](img_003.webp)

1. Download an ESXi ISO image

![图片](img_004.webp)

> Note: See “Custom ISOs” for vendor specific custom ISOs. ![图片](img_005.webp)

## Installing ESXi

---

In this Demo I will be installing ESXi on server via IPMI. I will be mounting the ISO through its remote console and installing ESXi interactively.

> Note: I highly recommend that you Enable UEFI with Secure Boot and make sure TPM is configured in the BIOS before installing ESXi 8. As the deprecation of Legacy BIOS support was annoucned in this release.

> If TPM is configured and enabled, the ESXi host will encrypt ESXi configuration. This feature was added in vSphere 7.0 Update2. See [“Securing the ESXi Configuration”](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.security.doc/GUID-88CDDC04-73F4-44DB-BEF7-E7847E656E84.html) for more info. .

1. Boot from the ESXi installer ISO via USB, IPMI, idrac, iLO, etc.

![图片](img_006.webp)

![图片](img_007.webp)

![图片](img_008.webp)

1. After loading the ESXi insatller, press the “enter” key at the “Welcome to the VMware ESXi Installation” dialog box.

![图片](img_009.webp)

1. Press “F11” at the “End User License Agreement (EULA)” dialog.

![图片](img_010.webp)

1. The ESXi installer will scan for storage devices. After storage devices have been discovered, use the arrow keys on your keyboard and select the storage device you want. Press “Enter” to select the storage you want to install ESXi partitions on.

![图片](img_011.webp)

1. Select your keyboard layout, use the arrow keys on your keyboard to scroll and then press “Enter” to continue.

![图片](img_012.webp)

1. Enter a root password and then press “Enter” to continue.

![图片](img_013.webp)

1. Press “F11” to confirm the storage device will be repartitioned and start the install.

![图片](img_014.webp)

![图片](img_015.webp)

1. Press “Enter” at the “Installation Complete” dialog to restart and boot into ESXi.

![图片](img_016.webp)

![图片](img_017.webp)

1. After booting into ESXi, you will be presented with DCUI (Direct Console User Interface). In the DCUI you can configure the managment network setting. This allows you to configure static IP address, DNS, VLAN, IPv6,etc. For more info about the DCUI see the following [VMware DOC](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-installation/GUID-41638619-B14E-4074-BB90-DACAA1440C1C.html).

> Note: In this DEMO I am using DHCP to configure the management network.

> DCUI ALT + Function keys
>
> - ALT+F1 = Switches to the console.
> - ALT+F2 = Switches to the DCUI.
> - ALT+F11 = Returns to the banner screen.
> - ALT+F12 = Displays the VMkernel log on the console.

![图片](img_018.webp)

1. Note the IP address on the DCUI we will use this to access the ESXi Host Client via Web Browser.
2. Type in “https://” in the address bar of your web browser and accept the certificate warning.

![图片](img_019.webp)

1. Login via the “root” account at the ESXi host client login page.

![图片](img_020.webp)

1. Configure CEIP and Click “OK” to continue

![图片](img_021.webp)

1. You have succesfully installed ESXi

![图片](img_022.webp)

### Whats next?

You have two paths you can either add the ESXi to vCenter server or manage this host as a standalone ESXi host. See the following VMware Docs:

[About vSphere Single Host Management - VMware Host Client](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-esxi-host-client/GUID-509C12B2-32F2-4928-B81B-DE87C7B2A5F6.html) [Add a Host to a Folder or a Data Center in vCenter](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-vcenter-esxi-management/GUID-CCE2AEC1-FE9F-4387-8EBF-512CB4B51B26.html)

## ESXi Host Client v2

---

I thought it was worth noting that a new version of ESXi host client was released with vSphere 8. This new verison brings a new look to the user interface using Clarity Design System, new accessibility options, customize user theme preferences, administrator login banner, and browser support updates. See [“ESXi Host Client v2 usability updates”](https://blogs.vmware.com/code/2022/10/12/esxi-host-client/) for more info.

![图片](img_023.webp)
