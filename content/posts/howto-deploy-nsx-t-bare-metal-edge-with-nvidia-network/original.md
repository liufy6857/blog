---
title: "How to Deploy NSX-T Bare Metal Edge with NVIDIA Networking"
date: 2022-03-08
source_url: "https://networking-docs.nvidia.com/sol/howto-deploy-nsx-t-bare-metal-edge-with-nvidia-network"
source_name: "NVIDIA Networking Docs"
source_lang: "en"
---

<em>Created on Mar 8, 2022</em>

## Introduction
ThisQuick Start Guidedescribes how to install and prepare a VMware NSX Edge on Bare Metal server with NVIDIA®ConnectX®-5 card and NATIVE VMware ESXi Driver on VMware vSphere Cluster version 7.0.3c, and how to perform basic initial configuration steps.

## Abbreviations and Acronyms
## References
- [ConnectX® Ethernet Driver for VMware® ESXi Server](http://www.mellanox.com/page/products_dyn?product_family=29)
- [Install NSX Edge on Bare Metal (vmware.com)](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-21E4C80B-5900-433A-BEA2-EA41FBE690FE.html)

## Key Components and Technologies
## VMware NSX-T Edge
- [<strong>VMware NSX-T Edge</strong>](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-5EF2998C-4867-4DA6-B1C6-8A6F8EBCC411.html)
  Edge nodes are service appliances with pools of capacity, dedicated to run network and security services that cannot be distributed to the hypervisors.
  NSX-T Edge nodes are used for security and gateway services that can’t be run on the distributed routers in use by NSX-T. These edge nodes do things like North/South routing, load balancing, DHCP, VPN, NAT, etc. If you want to use Tier0 or Tier1 routers, you will need to have at least 1 edge node deployed.

- [<strong>NVIDIA ConnectX SmartNICs</strong>](https://www.nvidia.com/en-us/networking/ethernet-adapters/)
  10/25/40/50/100/200 and 400G Ethernet Network Adapters
  The industry-leading NVIDIA® ConnectX® family of smart network interface cards (SmartNICs) offer advanced hardware offloads and accelerations.
  NVIDIA Ethernet adapters enable the highest ROI and lowest Total Cost of Ownership for hyperscale, public and private clouds, storage, machine learning, AI, big data, and telco platforms.

## Hardware and Software Requirements
- A server platform meets the [supported requirements](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-11417AA2-5EBC-49C7-8A86-EB94604261A6.html) with [NVIDIA ConnectX®-5](https://www.nvidia.com/en-us/networking/ethernet/connectx-5/) adapter card (or above) installed
- Console connectivity on the target machine for the installation
- The environment meets the[supported requirements](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-14C3F618-AB8D-427E-AC88-F05D1A04DE40.html)prior to configuring the NSX Edge bare metal
- See NSX Edge network requirements in [NSX Edge Installation Requirements](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-11417AA2-5EBC-49C7-8A86-EB94604261A6.html)

## Procedure
To install NSX Edge on Bare Metal server, you can either use a PXE server for automatic installation, or an ISO file.

This document demonstrates how to manually installNSX Edgenodes on bare metal using an ISO file. This includes configuring networking settings, such as IP address, gateway, network mask, NTP, and DNS.

### Installing NSX Edge on Bare Metal
To install a new NSX Edge on a bare metal server:

1. Download the NSX manager OVA from [my.vmware.com](https://my.vmware.com/en/group/vmware/downloads/info/slug/networking_security/vmware_nsx_t_data_center/3_x).
   ![NSX-T Edge Install 01.PNG](img_001.webp)
2. Log in to the out-of-band management interface (for example, Integrated Lights-Out (ILO) on HP servers) of the bare metal.
3. Before you begin installation, select the boot mode for the NSX Edge node.
  1. Access the <strong>System Setup</strong> screen and select <strong>System BIOS</strong>.
  2. On the <strong>System BIOS Setting</strong> screen, select <strong>Boot Settings</strong>.
  3. On the <strong>Boot Settings</strong> screen, set <strong>Boot Mode</strong> to <strong>Legacy</strong> or <strong>UEFI</strong>.
  4. Click <strong>Back</strong> and <strong>Finish</strong>.
4. Click the <strong>Virtual Media</strong> icon and <strong>Select CD/DVD</strong> → <strong>Local *.iso file</strong>.
   ![NSX-T Edge Install 02.PNG](img_002.webp)
5. <strong>Select</strong> the downloaded file and click <strong>Open</strong> to connect to the virtual media. ![3NSX-T Edge Install 02.PNG](img_003.webp)
   Wait a few seconds for the virtual media to connect.
6. Choose<strong>Interactive install</strong>. There may be a pause for 10 seconds after which you press<strong>Enter</strong>.
   ![NSX-T Edge Install 04interactive.PNG](img_004.webp)
7. In the<strong>Configure the keyboard</strong>window, Select<strong>No</strong>.
   ![NSX-T Edge Install 05interactive.PNG](img_005.webp)
8. Select English US as the language. Click<strong>Enter</strong>.
   ![NSX-T Edge Install 06interactive.PNG](img_006.webp)
9. Wait for the additional components to load.
   ![NSX-T Edge Install 07interactive.PNG](img_007.webp)
10. Select the applicable primary network interface. This is for the management network interface.
    ![NSX-T Edge Install 08interactive.PNG](img_008.webp)
11. Select<strong>Yes</strong>to specify the VLAN ID to connect to a Tagged interface, or<strong>No</strong>if you wish to connect to an Untagged interface.
    ![NSX-T Edge Install 09interactive.PNG](img_009.webp)
12. In our case, we are using DHCP for the network configuration.
    ![NSX-T Edge Install 10interactive.PNG](img_010.webp)
13. Click<strong>Continue</strong>. In this case, kick start is not used.
    ![NSX-T Edge Install 11interactive.PNG](img_011.webp)
14. Select a disk size that meets the [system requirements](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-22F87CA8-01A9-4F2E-B7DB-9350CA60EA4E.html#GUID-22F87CA8-01A9-4F2E-B7DB-9350CA60EA4E).
15. In the Partition disks window, choose one of the following options.
  - <strong>Yes</strong> - in case you want to unmount existing partitions for new partitions to be created on disks.
  - <strong>No</strong> - in case you want to use existing partitions.
16. After the NSX Edge node starts, log in to the CLI with<strong>admin</strong>credentials.
    By default, the<strong>root</strong>login password is<strong>vmware</strong>, and the<strong>admin</strong>login password is<strong>default</strong>.

    Upon initial login, make sure to change the default password.
    ![NSX-T Edge Install 08.PNG](img_012.webp)
    After the NSX Edge node starts, if you do not log in for the first time using admin credentials, the data plane service will not start automatically on the NSX Edge node.
17. Run the<em><strong>get interface eth2</strong></em>(in our case, without VLAN) or<em><strong>get interface ethX.<vlan_ID></strong></em>(with a VLAN) command to verify that the IP address was applied as expected.
    ![NSX-T Edge Install 09.PNG](img_013.webp)
18. Wait for system system reboot, and log with admin credentials.
19. By default, the NSX Edge node Datapath claims all virtual machine NICs except the management NIC (the one that has an IP address and a default route).
    To see physical NICs to be used by NSX-T Data Center dataplane from the list of available PCI devices, run the following command.
    ![NSX-T Edge Install 15interactive.PNG](img_014.webp)
20. (<strong>Optional</strong>) To configure custom NICs for dataplane, run the following commands.
    <strong>NSX-T Edge console</strong>
21. Verify that the NSX Edge node has the required connectivity.
    If you enabled SSH, make sure that you can use SSH to your NSX Edge node and verify the following:
  - You can ping your NSX Edge node management interface.
  - From the NSX Edge node, you can ping the node's default gateway.
  - From the NSX Edge node, you can ping the hypervisor hosts that are either in the same network or in a network reachable through routing.
  - From the NSX Edge node, you can ping the DNS server and NTP Server IP or FQDN. ![verification.PNG](img_015.webp)
22. To establish communication between NSX Edges and NSX Manager or NSX Manager cluster, join NSX Edges with NSX Manager. You only need to register NSX Edges with one NSX Manager to ensure communication with the management plane.
    Open an SSH session or console session to one of the NSX Manager appliances.
    To retrieve the thumbprint of the NSX Manager appliance, at the NSX Manager appliance console, run the get certificate API thumbprint command.
    The command output is a string of alphanumeric numbers that is unique to this NSX Manager.
    For example: ![Join the Bare-Metal NSX-T Edge 01.PNG](img_016.webp)
23. To join the NSX Manager appliance to the NSX Edge node VM, run the`join management-plane`command.
    <em><strong>join management-plane <Manager-IP> thumbprint <Manager-thumbprint> username admin</strong></em>
    Provide the following information:
  - Hostname or IP address of the NSX Manager with an optional port number
  - Username of the NSX Manager
  - Certificate thumbprint of the NSX Manager
  - Password of the NSX Manager

![Join the Bare-Metal NSX-T Edge 02.PNG](img_017.webp)

### Verification
To Verify the result, run the<em><strong>get managers</strong></em>command on your NSX Edge node VMs.
![verification 3.PNG](img_018.webp)

Or alternatively, in the NSX Manager UI, navigate to<strong>System → Fabric → Nodes → Edge Transport Nodes.</strong>
![Join the Bare-Metal NSX-T Edge 03.PNG](img_019.webp)

On the NSX Edge Transport Node page:

- The <strong>Configuration State</strong> column displays `Pending`. Click `Configure NSX` to begin configuration on the node. If the <strong>NSX Version</strong> column does not display the version number installed on the node, try refreshing the browser window.
- Before you configure NSX on the NSX Edge node, the <strong>Node Status</strong> and <strong>Tunnel Status</strong> columns display state <strong>Not Available</strong>. The <strong>Transport Zones</strong> and <strong>N-VDS</strong> switches columns display value `0`, indicating that there are no transport zones attached or N-VDS switches configured on the NSX Edge node.

### Configuring an NSX Edge as a Transport Node
After manually installing NSX Edge Bare Metal, configure the NSX Edge as a transport node in NSX-T Data Center.

A transport node is a node that is capable of participating in an NSX-T Data Center overlay or NSX-T Data Center VLAN networking. Any node can serve as a transport node if it contains an N-VDS. Such nodes include but are not limited to NSX Edges.

An NSX Edge can belong to one overlay transport zone and multiple VLAN transport zones. If a VM requires access to the outside world, the NSX Edge must belong to the same transport zone that the VM's logical switch belongs to. Generally, the NSX Edge belongs to at least one VLAN transport zone to provide the uplink access.

#### Prerequisites
- Transport zones must be configured.
- Verify that compute manager is configured. See [Add a Compute Manager](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-D225CAFC-04D4-44A7-9A09-7C365AAFCA0E.html#GUID-D225CAFC-04D4-44A7-9A09-7C365AAFCA0E).
- An uplink profile must be configured or you can use the default uplink profile for bare-metal NSX Edge nodes.
- An IP pool must be configured or must be available in the network deployment.
- At least one unused physical NIC must be available on the host or NSX Edge node.

Visit [this document](https://docs.nvidia.com/networking/pages/viewpage.action?pageId=71022743#id-(DRAFT)Howto:InstallandConfigureanNSXTwithNVIDIANetworkFabric.-CreateTransportNodesProfilesforESXiHosts.) to perform all configurations needed.

#### Procedure
1. From a browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select <strong>System → Fabric → Nodes → Edge Transport Nodes.</strong>
3. <strong>Select</strong> the <strong>Edge</strong> node and click <strong>Edit</strong>.
   ![image2022-3-8_11-36-48.png](img_020.webp)
4. In the dialogue window, specify the<strong>Edge Switch Name</strong>→<strong>nvds3,</strong>select the<strong>Transport Zone → SL-WL01-Overlay-TZ</strong>and<strong>SL-WL01-VLAN-TZ</strong>,<strong>Uplink Profile → Edge-BM-Uplink-profile</strong>, and<strong>LLDP Profile → LLDP [Send Packet Enabled].</strong>Scroll<strong>down.</strong>
   ![Configure the Bare-Metal NSX-T Edge 02.PNG](img_021.webp)
   <strong>IP Assignment(TEP) → Use IP Pool and the IP Pool → SL-WL01-TEP-Edge-IPpool for</strong><strong>the TEPs for the Edge.</strong><strong>In</strong><strong>Team Policy Uplink Mapping uplink-1</strong>,click<strong>Select Interfaces.</strong>
   Click<strong>SAVE</strong>.
   ![Configure the Bare-Metal NSX-T Edge 03.PNG](img_022.webp)
5. View the connection status on the Transport Nodes page.
   ![Configure the Bare-Metal NSX-T Edge 04.PNG](img_023.webp)
6. To successfully configure firewall rules on the NSX Edge node, enable service core on the transport node.
   <strong>NSX-T Edge console</strong>
7. <strong>(Optional)</strong>View the transport node with the GET https://<nsx-manager>/api/v1/transport-nodes/<transport-node-id> API call.
8. <strong>(Optional)</strong>For status information, use the GET https://<nsx-mgr>/api/v1/transport-nodes/<transport-node-id>/status API call.
9. After an NSX Edge node is migrated to a new host using vCenter Server, you might find NSX Manager UI reporting stale configuration details (Compute, Datastore, Network, SSH, NTP, DNS, Search Domains) of the NSX Edge. To get the latest configuration details of NSX Edge on the new host, run the API command `POST api/v1/transport-nodes/<transport-node-id>?action=refresh_node_configuration&resource_type=EdgeNode`

#### What to do next
Add the NSX Edge node to an NSX Edge cluster. See [Create an NSX Edge Cluster](https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.2/installation/GUID-898099FC-4ED2-4553-809D-B81B494B67E7.html#GUID-898099FC-4ED2-4553-809D-B81B494B67E7).

Done!

## Authors