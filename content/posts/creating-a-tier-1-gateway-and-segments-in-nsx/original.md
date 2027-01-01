---
title: "Creating a Tier-1 Gateway and Segments in NSX+"
date: 2023-10-12
source_url: "https://little-stuff.com/2023/10/12/creating-a-tier-1-gateway-and-segments-in-nsx/"
source_name: "Little Stuff"
source_lang: "en"
---

Site B (nsxmanager-01b.corp.vmw) was onboarded after Site A (nsxmanager-01a.corp.vmw) in my previous posts. There is already an Edge cluster deployed and all ESXi hosts are prepped in this installation.

If you’ve ever configured a Tier-1 gateway and segments in NSX before, you’ll find the process almost identical in NSX+.

My goal in this series of posts it is to configure a T0, T1, segments, DFW and NAT rules to support a three-tier web app. There will also be some BGP configuration to allow for routes to be shared outside of the local NSX environment.

There is a three-tier app at Site B that is using NSX networking. The app consists of three web VMs, and app VM, a DB VM and a load balancer (LB) VM. All VMs are on different networks (the three web VMs are on the same network).

The app is arbitrarily named cda. There is a similar app at Site A named dist but most work in NSX+ will be with the cda app VMs in Site B.

| app network | 172.32.1.0/24 |
| --- | --- |
| db network | 172.32.2.0/24 |
| lb network | 172.32.0.0/24 |
| web network | 172.32.3.0/24 |

| App VMs | cda-app-01 |
| --- | --- |
| DB VMS | cda-db-01 |
| LB VMs | cda-lb-01 |
| Web VMS | cda-web-01<br>cda-web-02<br>cda-web-03 |
| DNS Server | 192.168.110.10 |
| NTP Server | 192.168.100.1 |

Traffic Flow:

- HTTP/HTTPS (80/443), from any source to VMs on the lb network
- HTTP (80), from VMs on the lb network to VMs on the web network
- 8443/TCP, from VMs on the web network to VMs on the app network
- 8080/TCP, from VMs on the app network to VMs on the db network
- DNS (53), from VMs on any configured network to 192.168.110.10
- NTP (123) from VMs on any configured network to 192.168.100.1

The core NSX infrastructure is already deployed at Site B. Originally, all necessary components were configured on the LM at Site B but this has all been torn down so it can be recreated in NSX+.

Once the T0 has been created at Site B, you can move on to creating T1s.

Ensure that you are in the Instance-specific view in NSX+ (not the Global view)

In the NSX+ UI, navigate to <strong>Networking</strong>> <strong>Connectivity</strong>> <strong>Tier-1 Gateways</strong>

![图片](img_001.webp)

Click the <strong>Add Tier-1 Gateway</strong>button. Complete the form as appropriate.

![图片](img_002.webp)

Be sure to pick the T0 from Site B in the <strong>Linked Tier-0 Gateway</strong> dropdown.

![图片](img_003.webp)

Note the different icons next to each option. The purple globe indicates that the T0 at Site B is managed by NSX+ while the orange datacenter next to the T0 at site A indicates that is is managed by the local NSX Manager at site B.

Click the <strong>Save</strong>button.

![图片](img_004.webp)

Click <strong>Yes</strong>.

Expand Route Advertisement and enable the appropriate sources.

![图片](img_005.webp)

Click the <strong>Save</strong>button.

Click the <strong>Close Editing</strong> button.

Before continuing with the rest of the T1 configuration, I needed to create the segments to be used by the three-tier app at Site B.

Navigate to <strong>Networking</strong>> <strong>Connectivity</strong>> <strong>Segments</strong>.

![图片](img_006.webp)

Click the <strong>Add Segment</strong> button. Complete the form as appropriate.

![图片](img_007.webp)

.

In this example, I’m starting with configuring the app segment, Be sure to pick the correct gateway (T1-Dist-App at Site B for this segment).

<strong>Note:</strong>You should be aware that once you have selected a gateway, the only Traffic Type is Overlay and you cannot choose which transport zone is used (it will use the default overlay transport zone in this example). If you do not select a gateway, the default Traffic Type is VLAN and the default VLAN transport zone will be used. Also, with the Traffic Type set to Overlay, you have to specify a subnet. This is not a requirement when completing the same segment configuration on a local NSX manager.

Click the <strong>Save</strong>button.

![图片](img_008.webp)

Click <strong>No</strong>.

![图片](img_009.webp)

Repeat this for any more segments that are needed. For the three-tier app at Site B, this needs to be done for the db, lb and web segments.’

When the necessary Segments created, expand the<strong>Service Interfaces</strong> section of the T1 and click <strong>Set</strong>.

![图片](img_010.webp)

![图片](img_011.webp)

Click the <strong>Add Interface</strong> button. Complete the form as appropriate

![图片](img_012.webp)

Click the <strong>Save</strong>button. Click the <strong>Close</strong>button.

Repeat the above steps for any additional interfaces that are needed. For the three-tier app at Site B, interfaces for the lb, db and web networks are needed.
