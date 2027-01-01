---
title: "VMware Avi Load Balancer 31.2 – Enterprise Baseline Deployment (Repeatable Build Guide)"
date: 2026-02-25
source_url: "https://www.aaronrombaut.com/vmware-avi-load-balancer-31-2-enterprise-baseline-deployment-repeatable-build-guide/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

This is my baseline build guide for VMware Avi Load Balancer 31.2.
All future Avi posts assume this deployment model.
This document captures the exact build sequence, non-default decisions, and failure points encountered during cluster formation.

> <strong>Deployment Model Assumed</strong>
>
> - vCenter-integrated Cloud
> - Three-node Controller Cluster
> - Enterprise License
> - Static IP management
> - Dedicated SE management network

---

## RTFM

https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2.html

https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/preparing-for-installation/nsx-advanced-load-balancer-ipam-and-dns/configuring-nsx-advanced-load-balancer-ipam.html

---

## Sticky Points

- Controller clustering must use management IP addresses (not FQDN).
- Controller management interface is configured as either IPv4 or IPv6 (not dual-stack).
- All Controller nodes in a cluster must have identical CPU, memory, and storage configuration.
- For vCenter-integrated clouds, Service Engines (SE) are automatically deployed by the Controller.
- New installations of Avi Controller in VCF 5.2 and later environments must be performed through VCF Lifecycle Management.

---

## VMware Avi Load Balancer Architecture

VMware Avi Load Balancer is an Application Delivery Controller (ADC) that is configured primarily through a REST application programming interface (API) and the web UI. It comprises a <strong>Control Plane</strong> and a <strong>Data Plane</strong>.

Avi Controller (Control Plane) Manages policies, infrastructure discovery, and the lifecycle of Service Engines (SE). It connects to vCenter through APIs and can be deployed as a single instance or a high-availability (HA) cluster.Avi Service Engines (Data Plane) Service Engines (SE) handle application traffic, provide load balancing, and collect end-to-end metrics.

In VMware environments, Avi Controllers and Service Engines run as virtual machines (VMs) managed by vCenter. The Controller can integrate with vCenter, and optionally NSX, through their respective APIs for automated infrastructure discovery, configuration and data plane lifecycle management.

The deployment involves two stages:

1. Installation of the VMware Avi Controller.
2. Cloud Configuration, which has the following four options:
  - VMware vCenter / vSphere ESX cloud
  - NSX Cloud – Overlay segments
  - NSX Cloud – VLAN-backed segments
  - No Orchestrator cloud

---

## Deployment

Ensure management IP addresses, DNS, NTP, and vCenter service account credentials are confirmed before beginning the deployment.

### Deploy the OVA

Deploy the Avi Controller OVA from a Content Library.

![图片](img_001.webp)

Provide a <strong>virtual machine name</strong> and select a location for the virtual machine.

![图片](img_002.webp)

Select a <strong>compute resource</strong>. Leave ‘Automatically power on’ unchecked so you can resize the VM before first boot (recommended, especially for clusters).

![图片](img_003.webp)

Review the details of the template.

![图片](img_004.webp)

Select the appropriate <strong>storage</strong>, disk format, and optionally the storage policy.

![图片](img_005.webp)

Select the <strong>network</strong> to be used for managing the controller nodes.

![图片](img_006.webp)

On the <strong>Customize template</strong> screen, you have the option to configure either an IPv4 address <em><strong>or</strong></em> an IPv6 address on the Management Interface. Unfortunately, this appliance is not currently dual-stack compatible.

The <em>only</em> values that need to be filled in are:

- Default password
- Either Enable IPv4
  - Management Interface IP Address
  - Management Interface Subnet Mask
  - Default Gateway
- Or Enable IPv6
  - Management Interface IPv6 Address
  - Management Interface Subnet Mask (IPv6 prefix length)
  - Default v6 Gateway

![图片](img_007.webp)

Since I configured IPv4 above, I am setting <strong>Enable IPv6</strong> to False.

![图片](img_008.webp)

![图片](img_009.webp)

Finally, review the <strong>Ready to complete</strong> details.

![图片](img_010.webp)

If you are deploying a three-node Controller cluster, repeat the steps for the other two Controller cluster nodes.

> To save time, if you are deploying a cluster, resize the node as necessary following the next section and power up the node. The primary node needs 10 to 20 minutes to fully configure. It is also the node that initially is configured to stand up the cluster.

### Resize the Controller

Edit the virtual machine hardware in vCenter according to the recommended sizing using the table below. Optionally, I included the link with more details on how to appropriately size. This will ensure optimal performance in the environment. Note that if deploying a three node cluster, all nodes <strong>must</strong> be configured with identical CPU, memory, and storage configurations to be in a cluster.

[Avi Load Balancer Controller Sizing](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/preparing-for-installation/nsx-advanced-load-balancer-controller-sizing.html#GUID-6366FAA5-8FDF-4B0F-B170-1D846B6CAF86-en_GUID-5361495E-6481-43AB-B084-1ED1748D54FD)

The size of the deployed appliance is small by default.

| Size | CPU | Memory | Storage |
| --- | --- | --- | --- |
| Small | 6 | 32 GB | 512 GB |
| Large | 16 | 48 GB | 1.4 TB |
| X-Large | 16 | 64 GB | 1.75 TB |

*Allocation Recommendations*

![图片](img_011.webp)

### Power On the Controller

Power on the virtual machines and give them 10 to 20 minutes to fully configure.

### Setting up the Initial Avi Controller

By now, the Avi Controllers should be online. Navigate to the URL using the fully-qualified-domain-name (FQDN) of the designated primary node.

![图片](img_012.webp)

The <strong>Deployment Password</strong> is the password that was configured during the OVA deployment labeled <strong>Default password</strong>.

On the <strong>Welcome Admin</strong> page:

- Enter a <strong>Passphrase</strong> that is used to encrypt sensitive fields for export and periodic backup
- Provide DNS servers (comma separated) — be sure to provide DNS servers with the same IP version that was configured. IPv4 or IPv6, not both.
- Provide the DNS search domain
- Choose whether to join the VMware Customer Experience Improvement Program (CEIP)

![图片](img_013.webp)

Configure the <strong>Email/SMTP</strong> settings if you have them available, otherwise, this can be configured later.

![图片](img_014.webp)

During initial setup, I configured the Multi-Tenant with <strong>Share IP route domain across tenants</strong>, the Service Engines are managed within the <strong>Provider (Shared Across Tenants)</strong>, and with <strong>No Access</strong>. This model reflects a centralized enterprise Application Delivery Controller (ADC) design where infrastructure components (Service Engine Groups, IPAM, DNS profiles, and shared policies) are controlled by the platform team, while logical tenant separation can be introduced later without requiring separate routing domains. It simplifies networking, avoids route duplication, and aligns with most corporate data center deployments.

[Tenant Settings](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-administration-guide/tenant-settings.html#GUID-677CFEEE-FDB4-41A4-8540-7E76FEF2489A-en)

![图片](img_015.webp)

To configure the <strong>Cloud</strong> now, select the <strong>Setup Cloud After</strong> checkbox.

![图片](img_016.webp)

---

## Configuring the Cloud Connector

For simplicity, I am going to configure a VMware vCenter/vSphere ESX cloud. There are various other <strong>Types</strong> that can be configured.

![图片](img_017.webp)

[Configuring the Cloud Connector](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/installing-nsx-alb-in-vmware-vsphere-environments/avi-load-balancer-in-write-access-mode.html)

---

Use the <strong>Get Started</strong> wizard for this. On the <strong>Infrastructure</strong> tab, choose the <strong>Get Started</strong> menu item on the left.

![图片](img_018.webp)

Select <strong>Get Started</strong> under the <strong>[vCenter Cloud Quick Start Wizard](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-installation-guide/installing-nsx-alb-in-vmware-vsphere-environments/avi-load-balancer-in-write-access-mode/quick-start-wizards/vcenter-cloud-quick-start-wizard.html#GUID-e866d0af-a232-446e-b1ea-0f8c1977a585-en)</strong> tile.

Review the <strong>Prerequisites</strong> and select <strong>Completed Prerequisites</strong>.

![图片](img_019.webp)

Since I am only going to configure a single cloud, so I am going to use the <strong>Default Cloud</strong>.

![图片](img_020.webp)

Provide the details of the vCenter server and the credentials. I chose to use a local account on vCenter for this.

![图片](img_021.webp)

Choose a <strong>Datacenter</strong> and <strong>Content Library</strong>.

![图片](img_022.webp)

Configure the <strong>Service Engine Management Networking</strong>. I chose the port group and then configured the network details. I am not using DHCP on this network, so I needed to also configure a pool of addresses. The VMware Avi Load Balancer has a built-in IP Address Management (IPAM) that can be used.

![图片](img_023.webp)

Synchronization will take place. During this time, the Content Library will be populated with the Service Engine OVA, about 4.0 GB.

![图片](img_024.webp)

You can check if the service account logged in to vCenter by checking the top of the vCenter tree on the left > Monitor > Tasks and Events: Sessions

![图片](img_025.webp)

Once the synchronization is complete, the <strong>Review and Confirm</strong> screen will display.

![图片](img_026.webp)

IP Address Management (IPAM) — I do not have an IPAM solution, but I do plan on having automatic VIP allocated. For this, I will still use the Service Engine (SE) network, just a further range of IP addresses.

![图片](img_027.webp)

The next screen allows you to configure other additional settings. In the <strong>Additional Configuration Items</strong> section, I will add additional IPv6 networks to the subnets we made during the wizard.

![图片](img_028.webp)

Since this completes the <strong>vCenter Cloud Quick Start Wizard</strong>, it’s time to <strong>Finish</strong> up here and refine a few additional configuration items.

---

## Additional Configuration Items

### Service Engine Pool IPs

I use IPv6 in my lab, so I want to add a pool of IPv6 addresses to the Service Engine (SE) management subnet. Note that Service Engines can be dual-stacked while the Controller or Controller Cluster can only be single-stack.

<strong>Infrastructure</strong> > <strong>Cloud Resources: Networks</strong> > <strong>VLAN166 – Service Engines</strong> and select <strong>edit</strong>.

Since I plan on assigning static IP addresses, I uncheck the option to <strong>Enable DHCP</strong> and <strong>Enable IPv6 Auto Configuration</strong>.

![图片](img_029.webp)

Select <strong>Add</strong> to add additional networks. Configure the Subnet Prefix and add an IP Address Range. I want to control what each portion of the subnet is used for so I decided to uncheck the <strong>Use Static IP Address for VIPs and SE</strong> option. This is not necessary, I could leave this option checked and let the Avi IPAM handle it, but I wanted to document this split as an option.

> I will match the range of my IPv4 addresses for each use based on the last number, but I know with IPv6, there will actually be 154 usable IP addresses compared to the 100 usable in IPv4. The IPv6 subnet provides more usable addresses than the equivalent IPv4 range.

- 100 – 199 for Service Engine (SE) Management
- 200 – 254 for Virtual IP (VIP)

![图片](img_030.webp)

Now we can verify the Network Settings for our designated Service Engine (SE) Management subnet.

![图片](img_031.webp)

### Configure NTP

Time is a critical component for an enterprise system to function correctly and also a key component in properly securing systems. By default, the Avi Controller will have <strong>NTP Servers</strong> configured, but they may not be the desired sources or fit with the organizational policy.

![图片](img_032.webp)

<strong>Administration</strong> > <strong>System Settings</strong> > <strong>Edit</strong> > <strong>DNS/NTP</strong>

Modify the entries as needed. In my case, I run two Rocky Linux servers that provide NTP services, so I am using those for my infrastructure time.

![图片](img_033.webp)

### Licensing

Without a license configured, we won’t be able to do much. Head over to <strong>Administration</strong> > <strong>Licensing</strong> and select the gear.

![图片](img_034.webp)

I am going to select the <strong>Enterprise Tier</strong> and then save the dialog.

![图片](img_035.webp)

In my case, I am evaluating VMware Avi Load Balancer, so I am going to be using the <strong>Eval</strong> license listed in the available <strong>Licenses</strong>. There is nothing to select. As long as there is a license that has not expired, the Service Engines will deploy. If you have a <strong>License Key</strong>or a <strong>License File</strong>, add them and verify they show in the list of available <strong>Licenses</strong>.

![图片](img_036.webp)

### Service Engine Group

By default, all Service Engines (SE) are deployed into the <strong>Default-Group</strong>. For quick testing, that may work, but it is better to configure prescriptive and deterministic groups.

<strong>Infrastructure</strong> > <strong>Service Engine Group</strong> > Create

I am going to create two groups, one will be for <strong>L4 Pass-through</strong> while the other will be for <strong>L7 Break-and-Inspect</strong>. One thing that I do not see configurable in these menus is anti-affinity rules. According to the documentation, if the SE group is set to Active/Active, the controller will deploy to separate ESXi hosts.

So it may still be necessary to create anti-affinity rules after these deploy. Just know that SEs are ephemeral, meaning they will likely be torn down and rebuilt with major configuration changes. Also, if the last or only virtual service gets removed or disabled, it is also likely the SEs will be destroyed.

#### 1. The “Standard-L4” Group

<strong>Use Case:</strong> L4 Passthrough, DNS, and basic load balancing.

- General > Name: <strong>Standard-L4</strong>
- Placement > High Availability Mode: <strong>N+M (buffer)</strong>
- Placement > Virtual Service Placement Across Service Engines: <strong>Compact</strong> (Pack multiple small services onto the same SE to save resources).
- Resource > Service Engine Folder: <strong>AviSeFolder</strong>
- Resource > Service Engine Name Prefix: <strong>Avi</strong>
- Resource > vCPU per Service Engine: 1
- Resource > Memory per Service Engine: 2 GB

#### 2. The “Secure-L7” Group

<strong>Use Case:</strong> SSL Termination, WAF, and “Break-and-Inspect.”

- General > Name: <strong>Secure-L7</strong>
- Placement > High Availability Mode: <strong>Active/Active</strong>
- Placement > Virtual Service Placement Across Service Engines: <strong>Distributed</strong> (Spread Virtual Services across SEs to ensure no single SE becomes a bottleneck).
- Resource > Service Engine Folder: <strong>AviSeFolder</strong>
- Resource > Service Engine Name Prefix: <strong>Avi</strong>
- Resource > vCPU per Service Engine: 2
- Resource > Memory per Service Engine: 4 GB

---

## Configuring the Cluster

Now we can configure the [Avi Load Balancer Controller Cluster](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/avi-load-balancer/avi-load-balancer/31-2/vmware-avi-load-balancer-administration-guide/controller-cluster.html#GUID-53291097-5C31-4734-BA19-8FA3AF7BD114-en_GUID-01197009-BCB0-4B6C-AEA4-7743ECC20FBE).

> <strong>Clustering Note:</strong> Controller clustering must be performed using <em>management IP addresses</em>. Attempting to use FQDN during cluster formation can result in failed service initialization and persistent HTTP 503 responses across all nodes. If this occurs in a fresh deployment, redeployment is the recommended recovery path.

Before forming the cluster, verify:

- All three Controllers are individually reachable via HTTPS.
- DNS resolution is functional for UI access.
- NTP is configured and time is synchronized across nodes.
- Node sizing is identical.
- Management IPv4 addresses are confirmed and reachable between nodes.

Navigate to <strong>Administration</strong> > <strong>Controller</strong>: <strong>Nodes</strong> and click <strong>Edit</strong>.

Add a <strong>Name</strong>, <strong>Controller Cluster IPv4</strong> or <strong>IPv6</strong> address and add the <strong>Cluster Nodes</strong>. When adding the <strong>Cluster Nodes</strong>, even though the UI mentions FQDN, <em>only</em> use the IPv4 or IPv6 address. For the hostname, it is recommended to use the fully-qualified-domain-name there.

![图片](img_037.webp)

According to the documentation:

> After these steps, the incumbent Controller becomes the leader of the cluster and invites the other Controllers to the cluster as follower members. Avi Load Balancer then performs a warm reboot of the cluster. This process can take 2-3 minutes. The configuration of the leader Avi Load Balancer Controller node is synchronized to the new follower nodes when the cluster comes online following the reboot.

After a few minutes, I received this pop-up.

![图片](img_038.webp)

The primary node started to show an <strong>Inactive</strong> state.

![图片](img_039.webp)

This webpage may also show while the Controller is rebooting.

![图片](img_040.webp)

If this screen is up for more than 30 minutes, however, it’s likely the cluster bring-up failed.

Refresh the browser and log back in if asked. When I logged back in, one of my nodes was a little slow to start up.

![图片](img_041.webp)

After a few more minutes, I just refreshed the browser again and this time, all the nodes showed up as <strong>Active</strong>.

![图片](img_042.webp)

---

## Troubleshooting – Cluster Bring-up Failure

The following scenario was observed during initial lab deployment and is preserved here to prevent repeat failure.

### Symptom

- Web UI unavailable after clustering
- HTTP 503 on all nodes
- UI stuck in reboot state > 30 minutes

### Quick Verification

SSH to one node:

```
systemctl list-units --type=service --failed
```

If multiple `redis-server@xxxx` services are failed, cluster bootstrap did not complete.

```
systemctl list-units --type=service --failed
  UNIT                      LOAD   ACTIVE SUB    DESCRIPTION
● db_cache@5055.service     loaded failed failed DB Cache Redis Server 5055
● motd-news.service         loaded failed failed Message of the Day
● redis-server@5001.service loaded failed failed Redis Server 5001
● redis-server@5035.service loaded failed failed Redis Server 5035
● redis-server@5036.service loaded failed failed Redis Server 5036
● redis-server@5037.service loaded failed failed Redis Server 5037
● redis-server@5038.service loaded failed failed Redis Server 5038
● redis-server@5058.service loaded failed failed Redis Server 5058

Legend: LOAD   → Reflects whether the unit definition was properly loaded.
        ACTIVE → The high-level unit activation state, i.e. generalization of SUB.
        SUB    → The low-level unit activation state, values depend on unit type.

8 loaded units listed.
```

### Evidence

Inspect `/etc/hosts`:

- Presence of `nodeX.controller.local`
- Loopback (127.x.x.x) bindings
- Inconsistent cluster metadata

```
cat /etc/hosts
127.0.0.1       localhost

127.0.0.1    avic-v164-104
#used by zk_servers: node1.controller.local {127.0.0.1, avic-v164-104.lab.aaronrombaut.com}
127.0.0.1  node1.controller.local
#used by zk_servers: node3.controller.local {127.0.0.7, avic-v164-105.lab.aaronrombaut.com}
127.0.0.7  node3.controller.local
#used by zk_servers: node2.controller.local {127.0.0.8, avic-v164-106.lab.aaronrombaut.com}
127.0.0.8  node2.controller.local
```

### Root Cause (Lab Scenario)

Cluster was initiated using FQDN instead of management IP addresses.

Internal ZooKeeper (ZK) cluster metadata was generated using hostname mappings, resulting in inconsistent service discovery and Redis startup failure.

### Resolution

For fresh deployments:

- Destroy Controller nodes.
- Redeploy clean.
- Form cluster using IPv4 management addresses only.
- Do not mix IP versions.
- Do not use FQDN during cluster formation.

Attempting to repair corrupted cluster state is not recommended in non-production environments.

---

## Conclusion

This baseline deployment now serves as the reference model for all subsequent Avi Load Balancer configuration posts. Future topics assume a three-node Controller cluster, vCenter-integrated cloud, defined Service Engine groups, and functional IPAM configuration.
