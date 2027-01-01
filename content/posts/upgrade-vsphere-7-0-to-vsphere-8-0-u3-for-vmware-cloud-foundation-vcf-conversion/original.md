---
title: "Upgrade vSphere 7.0 to vSphere 8.0 U3 for VMware Cloud Foundation (VCF) Conversion"
date: 2025-03-24
source_url: "https://www.aaronrombaut.com/upgrade-vsphere-7-0-to-vsphere-8-0-u3-for-vmware-cloud-foundation-vcf-conversion/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

VMware Cloud Foundation (VCF) is a suite of products that you are likely already familiar with if you have used VMware products in the past. VCF is not a product in of itself and does not require use of a public cloud; it allows you to build and maintain your <em>own</em> private cloud.

The current General Availability (GA) release includes at the core the following products:

- VMware Aria Suite
- VMware vCenter Server Appliance
- VMware ESXi
- VMware vSAN
- VMware NSX
- VMware HCX

There are additional software licensing that can be obtained such as VMware Avi Load Balancer and VMware vDefend Firewall.

This post will first start out by upgrading the infrastructure up to vSphere 8. Then we will convert the cluster to a VMware Cloud Foundation (VCF) management workload domain (WLD).

---

## Lab Configuration

For this post, I am using <strong>VMware</strong> <strong>vCenter Server Appliance 7.0 Update 3p (22837322)</strong> and <strong>VMware ESXi 7.0 Update 3n (21930508)</strong>. The versions of 7 <em>should</em> not matter, however.

![图片](img_001.webp)

![图片](img_002.webp)

### Networking

The three nodes are connected via a vSphere Distributed Switch (VDS). The are configured to separate the host management from the virtual machine managers, such as vCenter, NSX, NSX Edge nodes, and Aria Suite Lifecycle Manager.

![图片](img_003.webp)

The ESXi hosts are connected to the <strong>Host Management</strong> distributed port group with a <strong>Static</strong> <strong>binding</strong> configuration. vCenter is connected to the <strong>VM Management</strong> distributed port group with an <strong>Ephemeral – no binding</strong> configuration.

An ephemeral port group <em><strong>is required</strong></em> for the vCenter upgrade (ref: https://knowledge.broadcom.com/external/article/324492/static-nonephemeral-or-ephemeral-port-bi.html)

![图片](img_004.webp)

The distributed switch is configured with jumbo frames since I am primarily using iSCSI storage.

![图片](img_005.webp)

### Storage

For storage, I am using the <strong>iSCSI Software Adapter</strong> included with VMware vSphere.

![图片](img_006.webp)

The storage device, <em>the datastore</em>, is iSCSI backed and configured with Multiple Path Input/Output (MPIO). The <em>Multipathing Policy</em> is configured with <strong>Round Robin</strong>.

![图片](img_007.webp)

---

## Upgrade vCenter

The first step in this process is to upgrade vSphere. I am going to focus on upgrading to the Bill of Materials (BOM) versions.

- VMware vCenter Server Appliance – 8.0 Update 3c (24305161)
- VMware ESXi – 8.0 Update 3b (24280767)

Newer versions of the <strong>VCF Import Tool</strong> can convert vSphere with newer versions. We start with the vCenter Server, then move on to upgrading the ESXi hosts.

<strong>Note</strong>: Before deploying a new vCenter Server appliance, configure <strong>vSphere DRS</strong> from <em>Fully Automated</em> to either <em>Manual</em> or <em>Partially Automated</em>.

![图片](img_008.webp)

<strong>Note</strong>: Ensure the <strong>vCenter server has a current backup</strong>, not just a snapshot. Snapshots are not backups! You will be asked if the vCenter server was backed up as part of the upgrade process. If vCenter Server backup needs to be configured, review the following section for more information.

vCenter Server Backup

---

### Stage 1: Deploy New vCenter Server

Mount and start the installer.

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

On the next screen, you will be asked to provide the address for the current vCenter Server <strong>to be upgraded</strong>.

![图片](img_012.webp)

The next screen will ask for SSO information from the current vCenter as well as the appliance root password. It will also ask for the host information that hosts the current appliance.

![图片](img_013.webp)

Verify and accept the SHA1 thumbprints of the certificates.

![图片](img_014.webp)

Provide identity information for the ESXi host to deploy the <em>new</em> appliance to.

![图片](img_015.webp)

Accept the Certificate Warning.

![图片](img_016.webp)

Provide a VM name and root password for the new vCenter Server appliance.

![图片](img_017.webp)

Choose a Deployment size.

![图片](img_018.webp)

Select a storage location.

![图片](img_019.webp)

Configure the network settings for the new (replacement) vCenter Server appliance. This will <strong><em>require</em></strong> a temporary IP address. If you are unable to find the network port group you are expecting, ensure the <em>Distributed Port Group</em> that vCenter uses is configured as an <strong>Ephemeral – no binding</strong> port group. (ref: https://knowledge.broadcom.com/external/article/324492/static-nonephemeral-or-ephemeral-port-bi.html)

![图片](img_020.webp)

Review the configured settings and go back, if necessary, to correct.

![图片](img_021.webp)

*plays hold music 🎶 *

![图片](img_022.webp)

* grabs a beverage 🧋*

![图片](img_023.webp)

At this point, Stage 1: Deploy vCenter Server is complete.

---

### Stage 2: Upgrade Source vCenter Server

After clicking on the <strong>Continue</strong> button, you are brought to the <strong>Introduction</strong> page for Stage 2.

![图片](img_024.webp)

There will be a transition window that checks <strong>Pre-upgrade</strong> elements. It uses the information from Stage 1, where you populated the Source vCenter and the ESXi host information. You will have to wait for it to complete before proceeding.

![图片](img_025.webp)

A <strong>Pre-Upgrade check</strong> <strong>result</strong> window will appear with any Warnings and corresponding Resolutions.

![图片](img_026.webp)

Since these are all benign <strong>Warnings</strong> for me, I will proceed by clicking on the <strong>Close</strong> button. Obviously, if you receive actionable <strong>Warnings</strong>, you will likely have to resolve them before proceeding. This will bypass the <strong>Connect to source vCenter Server</strong> task and move on to the next element.

The next page will request <em>what</em> to copy from the <strong>source</strong> vCenter Server Server. Make smart choices, here! Depending on how much information there is, the age of the appliance, and maybe if some of this information is already being shipped off to other destinations should be considered. For this post, I am going to choose just the <strong>Configuration and Inventory</strong>.

![图片](img_027.webp)

![图片](img_028.webp)

Make sure there is a good backup of vCenter, not just a snapshot. See below if you need to configure a backup for vCenter.

![图片](img_029.webp)

![图片](img_030.webp)

The data transfer can take quite awhile. This is a good time to take a break.

![图片](img_031.webp)

* takes a nap 💤 *

![图片](img_032.webp)

* went to workout 🏋🏻 *

![图片](img_033.webp)

* watched my children grow up 🧑🏼👨🏻‍🎓 *

![图片](img_034.webp)

Finally after quite a long time, Stage 2 is complete. You can see that the URL is what the source vCenter Server was.

After I log into vCenter Server, I can verify that the vCenter version has been upgraded.

![图片](img_035.webp)

When I look at the inventory, I see that I also need to delete the old vCenter and rename the temporary appliance back to the original vCenter name.

![图片](img_036.webp)

![图片](img_037.webp)

Once this is complete, it <em>should</em> be safe to return the <strong>Distributed Resource Scheduler (DRS)</strong> back to a <strong>Fully Automated</strong> configuration.

![图片](img_038.webp)

In the next section, we will update the vSAN Hardware Compatibility List (HCL) and Release Catalog.

---

## Update vSAN HCL and Release Catalog

If you are running vSAN and your vCenter is not connected to the internet, the vSAN Hardware Compatibility List (HCL) and Release Catalog <strong>will need</strong> to be updated <strong>before</strong> trying to upgrade the ESXi hosts.

vSAN HCL
https://knowledge.broadcom.com/external/article/315556/updating-the-vsan-hcl-database-manually.html

vSAN Release Catalog
https://knowledge.broadcom.com/external/article/326877/vsan-health-service-vsan-build-recommen.html

Next up, we will upgrade the ESXi hosts.

---

## Upgrade ESXi

There are <em>two</em> case for upgrading ESXi hosts. One is where the vCenter is connected to the internet and an image can be built by downloading the components directly and the other is where the vCenter is disconnected from the internet and it takes a little more work to build the image. In <em>either</em>case, vSphere Lifecycle Manager <em>is going to be used</em> and images <em>are going to be configured</em> against the cluster.

To start the process, select the cluster in the inventory. At the top, select <strong>Updates</strong>.

![图片](img_039.webp)

Unless images were already in use, you should be on <strong>Baselines</strong>. Select <strong>Image</strong>. Notice the screen tells you that the ESXi hosts are running some version of ESXi 7.0. The next click, selecting <strong>Setup Image Manually</strong> is where the process deviates for either a disconnected vCenter or a connected vCenter. Please choose the following process accordingly.

![图片](img_040.webp)

### Upgrading ESXi Hosts – Disconnected vCenter

If you try to set up the image manually on a disconnected vCenter, you will find that there are no ESXi versions available.

![图片](img_041.webp)

You can directly download an ESXi ISO from Broadcom’s support portal or if there is another vCenter in the organization that is connected, an image cluster can be built and used to build an image. That image can then be exported and transported by sneaker net to the disconnected systems. Unfortunately, there are an uncanny amount of steps here and I will not be able to discuss all of them.

The short story is to get <em>one</em> of the hosts in the cluster upgraded <strong>interactively</strong> to the destination version. Put the host into maintenance mode and let DRS move all the workloads automatically or manually move all of the workloads off of it. Once it’s in maintenance mode, reboot the host and if it’s a Dell host, use the iDRAC, if it’s a Cisco host, use the UCSM, and on HPE, use the iLO.

Starting an <strong>Interactive</strong> upgrade.

Press <strong>Enter</strong> to continue.

![图片](img_042.webp)

Press <strong>F11</strong> to continue.

![图片](img_043.webp)

Choose the disk to upgrade.

![图片](img_044.webp)

If there is more than one disk available, be sure to press <strong>F1</strong> to view the <strong>Details</strong> of the disks. Below is a screenshot showing that ESXi was found. This indicates that it is <em>likely</em> the OS disk and should be used for the upgrade.

![图片](img_045.webp)

When performing the upgrade, be sure to choose the option to <strong>Upgrade</strong> or <strong>Preserve</strong> <strong>the VMFS</strong> datastore. One of these options will be present depending on the versions being upgraded.

![图片](img_046.webp)

You may (most likely will) encounter a warning about the CPU not being supported in future versions. The other option is that you encounter an unsupported CPU like what is here in my lab. Be sure to check the hosts against the [Broadcom Hardware Compatibility Guide](https://compatibilityguide.broadcom.com/search?program=server&persona=live&column=partnerName&order=asc) to ensure correct versions can be supported.

![图片](img_047.webp)

Asking if I want to force an unsupported installation.

![图片](img_048.webp)

Finally, the last step before the actual upgrade takes place.

![图片](img_049.webp)

When the upgrade is complete, reboot the host and wait for it to reappear in vCenter as a connected host.

![图片](img_050.webp)

(ref: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/esxi-upgrade-8-0/upgrading-esxi-hosts-upgrade/upgrade-or-migrate-hosts-interactively-upgrade.html)

Now that the ESXi host has been updated and show as connected in Maintenance mode in the cluster, select the cluster and get back to vSphere Lifecycle Manager. It will probably appear that nothing has changed. Select <strong>Check again</strong>.

![图片](img_051.webp)

Once the cluster checks the hosts again, it <em>should</em> find the upgraded ESXi version.

![图片](img_052.webp)

Select the updated version checkbox and select <strong>Proceed with this Image</strong>.

Skip the next section to view how to apply the image to the cluster.

---

### Upgrading ESXi Hosts – Connected vCenter

If vCenter is connected to the internet and vSphere Lifecycle Manager has been able to perform a sync operation, the list of available ESXi versions should be populated.

![图片](img_053.webp)

Additionally, the <strong>Vendor Addon</strong> options should also be populated.

![图片](img_054.webp)

Choose the appropriate <strong>ESXi Version</strong> and <strong>Vendor Addon</strong>. Choose <strong>Save</strong>.

![图片](img_055.webp)

While the cluster is checking for image compliance, select <strong>Finish Image Setup</strong>.

![图片](img_056.webp)

There will be a pop-up informing you that finishing image setup will <strong>replace</strong> baselines. Select <strong>Yes, Finish Image Setup</strong>.

![图片](img_057.webp)

Go to the next section to view how to apply the image to the cluster.

---

### Applying the Image to the Cluster

If you made a mistake or need to change the version, you can edit the image before proceeding. I am going to assume you are ready to apply the image to the cluster, however.

Navigate back to the vSphere Lifecycle Manager for the cluster if you have navigated away. Notice this time, you <em>should</em> be on the Image menu.

![图片](img_058.webp)

Now that an image has been built and compliance against the cluster has been checked, you only have to select <strong>Remediate All</strong>.

<strong>Note</strong>: If there are <em>any</em> issues regarding vSAN devices, make sure the vSAN HCL and Release Catalog are updated.

vSphere Lifecycle Manager will handle the rest. Workloads will be migrated off, assuming DRS is configured, the host will be placed into Maintenance Mode, updated, rebooted, and then be taken out of Maintenance Mode automatically.

My hosts are getting old and unsupported, but still work for testing and lab purposes, like writing this post. You <em>should not</em> see the warning regarding <strong>unsupported</strong> CPU for your upgrade.

![图片](img_059.webp)

Select <strong>Remediate All</strong>. Review the Impact Summary of the remediation. If all is good, select <strong>Start Remediation</strong>.

![图片](img_060.webp)

The cluster will continue to be upgraded. At the end, there will be an <strong>Image Compliance</strong> message.

![图片](img_061.webp)

Once all the hosts in the cluster have been upgraded, you can move on to preparing the environment for a VCF Conversion.

---

## VCF Conversion

I am not going to go off script here. The documentation for this has step by step direction. I will add notes and screenshots where needed.

(ref: https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/map-for-administering-vcf-5-2/importing-existing-vsphere-environments-admin/convert-or-import-a-vsphere-environment-into-vmware-cloud-foundation-admin.html)

### Copy the VCF Import Tool to the Target vCenter Appliance

![图片](img_062.webp)

### Run a Precheck on the Target vCenter Before Conversion

```
python3 vcf_brownfield.py precheck --vcenter '<my-vcenter-address>' --sso-user '<my-sso-username>' --sso-password '<my-sso-password>'
```

![图片](img_063.webp)

We can see here that there was a <strong>failure</strong>. (<strong>Note</strong>: this was an intentional failure to show a possible fail status. In this case, even though the hosts are connected to a vSphere Distributed Switch, I had them connected to an Ephemeral – no binding port group. <em>Only</em> VM Management virtual machines, such as vCenter and SDDC Manager, should be connected to an ephemeral port group. I moved all the host networking to a Static binding and re-ran the precheck.)

Work through any failures and re-run the precheck until all the checks pass.

![图片](img_064.webp)

Be sure to remove the VCF Import Tool from the vCenter Server after all the checks succeed.

```
rm --recursive /tmp/vcfimport/
```

### Deploy the SDDC Manager Appliance on the Target vCenter

Locating this on the Broadcom Support portal is a little tricky. I will post a screenshot for locating it.

```
My Downloads > VMware Cloud Foundation > VMware Cloud Foundation 5.2 > 5.2.1 > Drivers & Tools
```

![图片](img_065.webp)

Make sure to add a forward and reverse DNS entry for SDDC Manager prior to deploying the appliance.

Deploy the downloaded OVA to the vCenter Server.

![图片](img_066.webp)

![图片](img_067.webp)

![图片](img_068.webp)

I suggest <em>not</em> selecting the Automatically power on deployed VM checkbox so that a snapshot can be made prior to startup.

![图片](img_069.webp)

![图片](img_070.webp)

![图片](img_071.webp)

Choose the appropriate datastore.

![图片](img_072.webp)

Choose a <strong>VM Management</strong> network. This network should have an Ephemeral – no binding configuration.

![图片](img_073.webp)

Fill in the appropriate information as requested.

![图片](img_074.webp)

![图片](img_075.webp)

![图片](img_076.webp)

![图片](img_077.webp)

Review all the settings and go back if needed. Sometimes, while gathering information to fill in the forms will timeout the operation. Simply restart the deployment and fill in the information again.

![图片](img_078.webp)

When the deployment is successful, be sure to take a <strong>snapshot</strong>!

![图片](img_079.webp)

Power on the virtual machine.

### Generate an NSX Deployment Specification

Deploying NSX will require four IP addresses. One for the VIP and three for the nodes. The configured network <em>should</em> be on the <strong>VM Management</strong> port group which is configured as <strong>Ephemeral – no binding</strong>. The deployment specification is what configures the NSX cluster.

NSX deployment <strong>requires</strong> a minimum of 3 hosts.

```
{
 "license_key": "AAAAA-BBBBB-CCCCC-DDDDD-EEEEE",
 "form_factor": "medium",
 "admin_password": "****************",
 "install_bundle_path": "/nfs/vmware/vcf/nfs-mount/bundle/bundle-133764.zip",
 "cluster_ip": "172.16.11.71",
 "cluster_fqdn": "sfo-m01-nsx01.sfo.rainpole.io",
 "manager_specs": [{
   "fqdn": "sfo-m01-nsx01a.sfo.rainpole.io",
   "name": "sfo-m01-nsx01a",
   "ip_address": "172.16.11.72",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 },
 {
   "fqdn": "sfo-m01-nsx01b.sfo.rainpole.io",
   "name": "sfo-m01-nsx01b",
   "ip_address": "172.16.11.73",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 },
 {
   "fqdn": "sfo-m01-nsx01c.sfo.rainpole.io",
   "name": "sfo-m01-nsx01c",
   "ip_address": "172.16.11.74",
   "gateway": "172.16.11.1",
   "subnet_mask": "255.255.255.0"
 }]
}
```

### Upload the Required Software to the SDDC Manager Appliance

Download the NSX deployment bundle (install bundle) from Broadcom Support Portal.

![图片](img_080.webp)

Upload the following to SDDC Manager:

- VCF Import Tool 5.2.1.2 (Do not use version 5.2.1.1) to `/home/vcf/vcf-import-package`
- NSX deployment bundle to `/nfs/vmware/vcf/nfs-mount/bundle/`
- Copy the completed NSX Deployment Specification (the JSON file) to `/home/vcf/`

![图片](img_081.webp)

Navigate to the `/home/vcf/vcf-import-package` directory, switch to the `root` account using `su`, and run the `install.sh` script.

Switch back to the `vcf` account and test the installation.

```
python3 /home/vcf/vcf-import-package/vcf-brownfield-import-5.2.1.2-24494579/vcf-brownfield-toolset/vcf_brownfield.py --help
```

![图片](img_082.webp)

<strong>Now</strong> is a good time to make a snapshot of the SDDC Manager appliance.

### Run a Detailed Check on the Target vCenter

As the `vcf` user, run the following command from the <strong>SDDC Manager</strong> targeting the vCenter to convert.

```
python3 vcf_brownfield.py check --vcenter '<my-vcenter-address>' --sso-user '<my-sso-username>'
```

After running the script, it will prompt for passwords. Supply the appropriate passwords when requested. There will also be an SHA256 thumbprint verification.

![图片](img_083.webp)

There will likely be <em>some</em> errors to work through. Open up the log file and do a search for <strong>VALIDATION_FAILED</strong>. The log files location are provided in the output from the check.

![图片](img_084.webp)

See the <strong>Additional Items</strong> section below for a few errors and resolutions I ran into.

Keep resolving and re-running the check until you receive the following line:

```
Total checks: 84, Successful checks: 84, Failed checks: 0, Internal errors: 0
```

![图片](img_085.webp)

### Convert or Import the vSphere Environment into the SDDC Manager Inventory

To perform a convert:

```
python3 vcf_brownfield.py convert --vcenter '<vcenter-fqdn>' --sso-user '<sso-user>' --domain-name '<wld-domain-name>' --nsx-deployment-spec-path '<nsx-deployment-json-spec-path>'
```

My lab is slow; this took almost two hours and that was modifying the deployment to only one NSX node. See the <strong>Additional Items</strong> section if you are testing in a lab with limited resources.

![图片](img_086.webp)

<To be continued…>

---

## Additional Items

### All Cluster Hosts Connected to vDS Check

When performing the Brownfield Import `precheck` on the vCenter, the <em>All cluster hosts connected to vDS check</em> may fail. Create a vSphere Distributed Switch (vDS), Distributed Port Groups for necessary services (iSCSI, NFS, vMotion, vSAN, host Management, virtual machine traffic, etc.). Connect the hosts to the vDS and configure the VMKernel adapters accordingly.

Once complete, re-run the precheck.

---

### vSphere Config Profiles (VCP) enabled cluster presence validation

This solution was found and provided by Scott Bell.

```
---
* Object Type: VcManager
  Object Name: vcsa.lab.home
  Day-N Operation: Import
  Severity Level: ERROR
  Status: VALIDATION_FAILED
  Check Name: vSphere Config Profiles (VCP) enabled cluster presence validation
  Description: Validates if vSphere Config Profiles (VCP) enabled cluster presence in vCenter 8f010c2f-a9d9-4db1-ae40-79f8d86f9f16
  Details: Cluster validation - vSphere Config Profiles (VCP) enabled cluster presence is failed.
  Remediation: Please ensure there are no vSphere Config Profiles (VCP) enabled clusters present.
```

When creating a new cluster, the checkbox to <strong>Manage configuration at a cluster level</strong> <em>must not</em> be checked. If the cluster was created this way, create a new cluster and migrate the hosts to the new cluster

![图片](img_087.webp)

---

### vCenter Server Backup

On the vCenter to be upgraded (the source vCenter), log into the VMware Appliance Management Interface (VAMI) with the `root` account.

```
https://fqdn:5480
```

Choose <strong>Backup</strong>.

![图片](img_088.webp)

If there are no backup settings configured, choose <strong>Configure</strong>.

![图片](img_089.webp)

Configure the appropriate information for the organization.

(ref: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/configuring-vcenter-server-8-0/configuring-vcenter-server-using-the-management-interface/configure-and-schedule-backups.html)

![图片](img_090.webp)

To perform a backup, choose <strong>Backup Now</strong>.

![图片](img_091.webp)

The <strong>Backup Now</strong> window will pop-up. Select the checkbox to use the settings configured earlier. You will still need to provide passwords.

![图片](img_092.webp)

Verify the backup activity.

![图片](img_093.webp)

---

### ESXi upgrade policy validation across vCenter and SDDC Manager

We need to adjust the vSphere Lifecycle Manager settings accordingly. Navigate to the vSphere Lifecycle Manager.

![图片](img_094.webp)

Select <strong>Settings</strong>, then <strong>Images</strong> under <strong>Cluster lifecycle</strong>.

![图片](img_095.webp)

Adjust the <strong>VM migration</strong> policy according to this https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/esx-upgrade-policy-guardrail-failure.html.

![图片](img_096.webp)

If you are performing a VCF Import check on the SDDC Manager, re-run the check.

---

### Cluster common datastore check

<strong>Description:</strong> Validates whether the common datastore for all hosts is VSAN skyline health check compatible or with NFS3 version or FC storage.

No common datastore (vSAN, NFS, or FC) matches import criteria.

This message appears in this case because the hosts are using <em>only</em> iSCSI storage. This is not supported by the VCF Import Tool at this time.

If able, attach an NFS datastore to the hosts in the cluster and rerun the check.

![图片](img_097.webp)

---

## vSAN cluster Per-NIC Default Gateway validation

<strong>Description</strong>: Checks if Per-NIC Default Gateway is disabled in the vSAN cluster

vSAN uses the default gateway of the Management VMkernel interface by default. This configuration uses a separate VMkernel NIC and subnet for vSAN traffic, which is recommended.

![图片](img_098.webp)

To fix this, select the <strong>Default gateway</strong> checkbox and configure the appropriate gateway address. Note, this is required even if the traffic is not routed and there is no switched virtual interface (SVI) for the subnet.

![图片](img_099.webp)

---

### VCF Import Tool Cleanup Tasks

This list is probably not complete. These are the items I have found that are leftover or need to be accomplished to revert back from a conversion.

- Remove anti-affinity rule for NSX Managers
- Remove NSX from hosts from NSX Manager
- Remove the NSX Manager virtual machines
- Remove the NSX Manager extension from vCenter using https://fqdn/mob > content > extensionManager
- Move the vCenter Server out of the Resource Pool
- (Optional) If an SDDC Manager snapshot was taken and an action will be performed again, move the SDDC Manager out of the Resource Pool
- Remove the Resource Pool
- Remove the SDDC Manager extension from vCenter using `https://fqdn/mob > content > extensionManager`
- Remove `vcf_imported`Cluster Tag in vCenter
- Remove ESXi service accounts

---

### Single Node NSX Manager Modification for Testing in a Lab

My lab is fairly robust but my storage is not the quickest. I still want to test out the VCF Import Tool in my lab and I think the slowness in my lab storage is causing the NSX deployment workflow to fail.

1. Log into the SDDC Manager appliance with `vcf` account.
2. Switch to `root` account with `su -`.
3. Add the following to this file: `/etc/vmware/vcf/domainmanager/application-prod.properties`
  - `nsxt.manager.cluster.size=1`
  - `nsxt.manager.wait.minutes=120`
4. `systemctl restart domainmanager.service`

The NSX Deployment Specification still <strong>must</strong> contain information for the <strong>VIP</strong> and <strong>four</strong> nodes. Even though the spec file will specify all the nodes, only the first one will deploy.

---
