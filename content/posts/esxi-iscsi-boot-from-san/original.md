---
title: "ESXi – iSCSI Boot from SAN"
date: 2025-05-02
source_url: "https://www.aaronrombaut.com/esxi-iscsi-boot-from-san/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

If you’re setting up iSCSI boot from SAN for your ESXi hosts, there’s an important detail to keep in mind right from the start: each ESXi host gets its own dedicated LUN. That means there’s a one-to-one relationship between LUNs and hosts—these boot LUNs can’t be shared across multiple hosts.

Once your hosts are up and running, you’ll notice something interesting: the host “sees” an iSCSI configuration. You won’t find additional virtual switches, but there will be an additional custom VMkernel interface related to iSCSI, called <strong>iScsiBootPG</strong>.

That said, everything you’d normally configure after installing ESXi on local storage still applies. You’ll still need to set up two separate subnets and two VMkernel adapters for proper iSCSI multipathing to shared storage. Configure the iSCSI adapter, whether hardware or not. If you don’t have a hardware iSCSI adapter, you’ll need to configure the Software iSCSI adapter. After that, you can configure your datastore—and if it’s freshly provisioned, go ahead and format it for VMFS.

---

## Configure Firmware – Legacy Boot

Everything in the System Setup <em>seems</em> so buried in the Dell iDRAC! I will do my best to illustrate this. Manufacturers will all have different methods to configure. Some will be right in the firmware of the NIC.

For this, I am starting out in the System Setup. Select <strong>Device Settings</strong>.

![图片](img_001.webp)

I am only going to configured the first integrated NIC.

![图片](img_002.webp)

Select <strong>iSCSI Configuration</strong>.

![图片](img_003.webp)

Select <strong>iSCSI Initiator Parameters</strong>.

![图片](img_004.webp)

Add in the iSCSI initiator details. Provide a unique iSCSI Qualified Name (IQN) per node.

IQN Format: <em>iqn.yyyy-mm.naming-authority:unique-name</em>

![图片](img_005.webp)

Add in the iSCSI target details. These may have to be obtained from the storage administrator, especially the iSCSI Name.

![图片](img_006.webp)

For my particular host, I set the <strong>Legacy Boot Protocol</strong> as well. Mileage will <em>likely</em> vary for other hosts and manufacturers.

![图片](img_007.webp)

This will <em>not</em> be a selection if the host is configured for UEFI boot, like I have mine configured. In this case, a different method will need to take place.

---

## Configure Firmware – UEFI

From <strong>System Setup</strong>, select <strong>Network Settings</strong>.

![图片](img_008.webp)

Scroll down to <strong>UEFI ISCSI Settings</strong>. Configure the <em>initiator</em>name and enable the device.

![图片](img_009.webp)

Enable the first connection and select <strong>Connection 1 Settings</strong>.

![图片](img_010.webp)

Configure the settings appropriate for your environment.

- Interface to use
- Protocol
- VLAN
- Initiator settings
- Target settings
- CHAP settings

<strong>Note:</strong> I had to add an Initiator Gateway even though I do not have an SVI built.

![图片](img_011.webp)

![图片](img_012.webp)

Exit out of all the screens and reboot the host. If all was configured <em>correctly</em>, then the host <em>should</em> boot to the iSCSI target.

---

## Installing and Reviewing the ESXi Configuration

When installing ESXi, now, there <em>should</em> be a <strong>Remote</strong> disk to install to.

![图片](img_013.webp)

After installing ESXi, go ahead and reboot the host. Wait for the DCUI (Direct Console User Interface) to load, then log in and take care of the basic identity settings—like setting the hostname, DNS, and so on.

Once that’s done, you can log into the host using a web browser.

As mentioned earlier in this post, you’ll probably notice something a bit unusual: the <strong>iSCSI Software Adapter</strong> is already enabled and configured. That’s not the default behavior—it’s specific to boot-from-SAN setups. If you take a look under the <em>Static Targets</em> section, you’ll see that the boot target has already been defined there.

![图片](img_014.webp)

Next up, let’s take a look at the networking side of things. You’ll notice a few extra components here that you wouldn’t normally see in a typical setup.

One of the key additions is a port group called <strong>iScsiBootPG</strong>. This port group is part of a dedicated network I’ve set up specifically for iSCSI boot traffic—completely separate from the rest of my environment. It’s configured with the appropriate VLAN to make sure that traffic flows correctly between the host and the storage target.

![图片](img_015.webp)

You’ll also see <strong>vmk1</strong> listed—this is a VMkernel adapter that’s been automatically created to handle the iSCSI boot traffic. It’s what allows the host to communicate with the SAN over the network during the boot process. Without this adapter, the host wouldn’t be able to reach its boot LUN.

![图片](img_016.webp)

---

## Wrapping Up

Booting ESXi from an iSCSI SAN might seem a bit intimidating at first, but once you understand the flow, it all clicks into place. The key things to remember are: each host needs its own dedicated LUN, and while the environment may look slightly different—like the presence of the iScsiBootPG port group and the vmk1 adapter—it still follows many of the same configuration steps you’d use with local storage.

Setting up the firmware correctly (whether using Legacy or UEFI boot) is a critical part of the process, and the steps vary depending on the hardware vendor. Once that’s squared away, installing ESXi and reviewing the post-boot configuration becomes a pretty familiar experience.

In the end, iSCSI boot from SAN offers flexibility and centralized storage management, especially for stateless or diskless hosts. As long as your networking is clean, your firmware is configured correctly, and your storage team has your back with the right target details, you’ll be up and running in no time.

---
