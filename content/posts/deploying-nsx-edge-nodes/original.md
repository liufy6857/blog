---
title: "Deploying NSX Edge Nodes"
date: 2025-01-05
source_url: "https://www.aaronrombaut.com/deploying-nsx-edge-nodes/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## Overview

NSX Edge nodes have mystified me and have been quite a challenge figuring out. I have to admit, the number of components, getting the correct VLANs and segments configured and all in the right place has been challenging to learn for some reason. I think, after reading the current iteration of documentation and having conversations with colleagues, I finally have this sorted out!

This post assumes NSX is configured on vSphere.
<strong>vSphere Version</strong>: 8.0.3
<strong>NSX Version</strong>: 4.2.1.1

![图片](img_001.webp)

---

## Physical Networking

### ESXi Hosts

A conversation about <em>virtual networking</em> doesn’t make sense without writing about the physical networking.

For my lab, I have two identical Dell PowerEdge servers with two 10 Gbit/s fiber adapters uniformly configured.

![图片](img_002.webp)

The hosts are both attached to a <em>Distributed Switch</em> with both adapters. vmnic0 and vmnic1 are 10 Gbit/s, the unused adapters are 1 Gbit/s and not used.

![图片](img_003.webp)

### Top of Rack (ToR)

I have a 10G Data Center Switch configured with VLANs and BGP.

VLANs for this post are 1610 through 1613.

![图片](img_004.webp)

Here is the BGP configuration. Notice I am <em>simulating</em> having two Top of Rack switches by using two separate VLAN interfaces.

![图片](img_005.webp)

---

## The Edge Transport Node Puzzle Pieces

In no particular order, the following components need to be configured for Edge Transport Nodes to be successfully configured.

- Distributed Port Groups on the Distributed Switch
- Transport Node Profile
- Hosts prepared
- Segments
- IP Address Pools
- Uplink Profiles
- Named Teaming Policy
- Transport Zones
- Edge Transport Nodes
- Edge Clusters
- Tier-0 Gateways
- Gateway Interfaces
- BGP ASN
- BGP Neighbors

---

## Order of Operations

1. Transport Zones
2. Compute Managers
3. Uplink Profiles
4. IP Address Pools
5. Prepare uplinks (<em>Distributed Port Groups</em> as VLAN trunking in <strong>vSphere Client</strong> or <em>NSX Segments</em> in <strong>NSX</strong>)
6. Create an NSX Edge Transport Node

If you plan to use Uniform Passthrough (UPT) mode, consult the [Installation Guide](https://techdocs.broadcom.com/us/en/vmware-cis/nsx/vmware-nsx/4-2/installation-guide/installing-nsx-edge/create-an-edge-transport-node.html) for more details on requirements. I do not have SmartNIC capability in my lab to take advantage of this.

---

## Transport Zones

System > Configuration > Fabric: Transport Zones > Transport Zones

<em>Transport Zones</em> control the reach of Layer 2 networks in NSX. N-VDS is a software switch that gets created on a transport node. For each transport zone that an NSX Edge belongs to, a single N-VDS gets installed on the NSX Edge.

Create two <em>Transport Zones</em>, an <strong>Overlay Transport Zone</strong> for internal NSX tunneling between transport nodes and a <strong>VLAN Transport Zone</strong> for uplinks external to NSX.

![图片](img_006.webp)

For <strong>Host Transport Nodes</strong>, attach both <em>Transport Zones</em> in the Transport Node Profile. Without the VLAN Transport Zone, NSX VLAN segments <em>will not</em> be accessible on the host.

![图片](img_007.webp)

For <strong>Edge Transport Nodes</strong>, attach both <em>Transport Zones</em> on each configured Edge Node in the N-VDS configuration.

![图片](img_008.webp)

---

## Compute Managers

System > Configuration > Fabric: Compute Managers

Add a role and service account to vCenter and then configure a Compute Manager in NSX. This allows visibility into vSphere Resources like Distributed Switches and ESXi hosts. This is also how the Edge Transport Nodes will be deployed.

![图片](img_009.webp)

---

## Uplink Profiles

System > Configuration > Fabric: Profiles > Uplink Profiles

An uplink is a link from the NSX Edge nodes or hypervisor nodes to the top-of-rack switches or NSX logical switches. A link is from a physical network interface on an NSX Edge node or hypervisor nodes to a switch.

<strong>Important</strong> information to take note of regarding Uplink Profiles. The <em>Transport VLAN</em> set in the Uplink Profile tags <strong>Overlay</strong> traffic only and is used by the <strong>Tunnel Endpoint Pools</strong> (TEP IP Pools).

### Host Uplink Profile

For the <strong>Host</strong> Uplink Profile, do not configure an MTU in the Uplink Profile. It gets configured on the Distributed Switch in the vSphere Client. Since the Host TEP VLAN is configured to use VLAN 1610, set the Transport VLAN in the Uplink Profile to 1610.

![图片](img_010.webp)

### Edge Transport Node Uplink Profile

For the <strong>Edge</strong> <strong>Transport Node</strong> Uplink Profile, set the Transport VLAN to 1611 for Tunnel Endpoints (TEP) and set the MTU accordingly.

![图片](img_011.webp)

### Teamings

For both Uplink Profiles, I am using the <strong>[Default Teaming]</strong> policy. A Named Teaming Policy can be configured to override the default teaming policy for VLAN backed segments. Named Teaming Policies are used to steer VLAN traffic to specific uplinks.

---

## IP Address Pools

Networking > IP Management > IP Address Pools

I created two IP Address Pools, one for <strong>Host</strong>Tunnel Endpoints (TEP) and the other for <strong>Edge Transport Node</strong> TEPs.

![图片](img_012.webp)

For <em><strong>Hosts</strong></em>, these are used in the <em>Transport Node Profiles</em> in the <em>Host Switch</em> configuration.

![图片](img_013.webp)

For <em><strong>Edge Transport Nodes</strong></em>, these are used when configuring the <em>NSX Virtual Distributed Switch (N-VDS)</em> information for the node.

![图片](img_014.webp)

---

## Prepare Uplinks

At one time, I did not know the answer to the design decision on whether to configure the VLAN type for a <em>Distributed Port Group</em> as <em>VLAN</em>(i.e. access port) or <em>VLAN trunking</em> (i.e. trunk port). I was happy to finally read the following statement in the <em>Installing NSX Edge: NSX Edge Networking Setup</em> section of the <em>NSX Installation Guide</em>. That one statement makes this <em>so much easier</em> for me; it’s one less design decision to make!

> Notice that the VLAN and tunnel port groups are configured as trunk ports. This is required.

![图片](img_015.webp)

Now, while reading the documentation, in the <em>prerequisites</em>, there is a statement that <em>doesn’t make sense</em> and is confusing.

> Prepare uplinks. For example, distributed port groups as trunk in vCenter Server or NSX Segments in NSX.
>
> - <em>Create distributed trunk port groups in VMware vCenter for <strong>management</strong></em>, TEP and overlay networks if you plan to connect NSX Edge network interfaces to a VDS in VMware vCenter.

First, <strong>do not</strong> create a VLAN trunking Distributed Port Group for Management. The <strong>Management</strong>Distributed Port Group is used when configuring the Management Interface for the Edge Transport Node, but there is no place to specify a VLAN and the Edge Transport Node will fail to register.

![图片](img_016.webp)

Instead, create a new VLAN Distributed Port Group or use a Distributed Port Group already configured for VM Management. For example, I have a VLAN 165 configured for my virtual machine management like vCenter and NSX Manager.

![图片](img_017.webp)

Second, when reading, “TEP and overlay networks”, it seems like two separate Distributed Port Groups need to be created. Two separate distributed port groups <em>do</em> need to be created, but <em>only</em> one Distributed Port Group needs to be created for the Overlay. The other Distributed Port Group that needs to be configured is for the Edge Transport Node Uplinks. Yes this <em>is</em> very confusing (and frustrating) and <em>yes</em>, this has also tripped me up tremendously!

---

For the <strong>Overlay</strong>network, a single VLAN trunking Distributed Port Group is appropriate.

![图片](img_018.webp)

---

For the <strong>Edge Transport Node Uplinks</strong>, one or two <em>Distributed Port Groups</em> can be configured. One Distributed Port Group is needed if only using <em>one</em>VLAN transport zone and two Distributed Port Groups are needed if using <em>two</em>VLAN transport zones for redundant uplinks. For this example, only one Distributed Port Group is configured.

![图片](img_019.webp)

---

## Where The Networks Are Used

I have had confusion with this in the past, so I wanted to take a moment to distill this down and illustrate this with examples.

The <strong>Management</strong> network is used when configuring the Edge Transport Node. It is in the <strong>Configure Node Settings</strong> step when creating the Edge Transport Node.

![图片](img_020.webp)

The <strong>Overlay</strong>network, that is to say, the network used for the Tunnel Endpoints (TEP), is configured in the Uplink Profile for the Edge Transport Node.

![图片](img_021.webp)

This Uplink Profile is then selected in the <strong>Configure NSX</strong> step when creating the Edge Transport Node. This is what sets the <strong>Teaming Policy Uplink Mapping</strong> for the N-VDS switch.

![图片](img_022.webp)

Finally, we have the <strong>Edge Transport Node Uplinks</strong>. These can also be found in the <strong>Configure NSX</strong> step when creating the Edge Transport Node. The number of and name of these Uplinks are configured in the selected Uplink Profile.

![图片](img_023.webp)

---

## Add Edge Node

Ok, this is where the rubber meets the road. Assuming that the above has all been configured, the Edge Transport Node creation should deploy successfully.

Provide a <strong>Name</strong>, <strong>Host name/FQDN</strong>, optional <strong>Description</strong>, and select the appropriate <strong>Form Factor</strong>.

![图片](img_024.webp)

Provide <strong>Passwords</strong> as necessary and choose whether to <strong>Allow SSH Login</strong>. For a production install, I would recommend leaving Allow SSH Login disabled. The administrator can always login at the virtual machine console.

![图片](img_025.webp)

Choose a <strong>Compute Manager</strong>, <strong>Cluster</strong>, optional <strong>Resource Pool</strong>, optional <strong>Host</strong>, and <strong>Datastore</strong>.

![图片](img_026.webp)

Select an appropriate <strong>Management IP Assignment</strong> and <strong>Type</strong>. Provide a <strong>Management IP</strong> in CIDR notation, <strong>Default Gateway</strong>, and a <strong>Management Interface</strong> that corresponds to the Management IP addressing.

Provide a list of <strong>Search Domain Names</strong>, <strong>DNS Servers</strong>, and <strong>NTP Servers</strong>.

![图片](img_027.webp)

Choose an <strong>Edge Switch Name</strong> or leave the default. Choose one <strong>Transport Zone</strong> for Overlay traffic and one or more for VLAN Transport Zones. Choose an appropriate <strong>Uplink Profile</strong>. Select the <strong>IP Address Type (TEP)</strong>, <strong>IPv4 Assignment (TEP)</strong>, and <strong>IPv4 Pool</strong> (if using an IP Pool). Finally, for the <strong>Teaming Policy Uplink Mapping</strong>, select the appropriate Distributed Port Group(s) if using a Distributed Switch with vSphere or the appropriate NSX VLAN Segment(s). The number of uplinks presented directly corresponds to the selected Uplink Profile.

An Edge Transport Node can belong to one overlay zone and multiple VLAN transport zones. VLAN transport zone provides the uplink access.

N-VDS Switch

- One vNIC is dedicated to Management traffic
- One vNIC is dedicated to Overlay traffic (fp-eth0)
- Two vNICs are dedicated to external traffic (fp-eth1, fp-eth2)

![图片](img_028.webp)

---
