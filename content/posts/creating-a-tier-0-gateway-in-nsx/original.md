---
title: "Creating a Tier-0 Gateway in NSX+"
date: 2023-10-12
source_url: "https://little-stuff.com/2023/10/12/creating-a-tier-0-gateway-in-nsx/"
source_name: "Little Stuff"
source_lang: "en"
---

Site B (nsxmanager-01b.corp.vmw) was onboarded after Site A (nsxmanager-01a.corp.vmw) in my previous posts. There is already an Edge cluster deployed and all ESXi hosts are prepped in this installation.

If you’ve ever configured a Tier-0 gateway in NSX before, you’ll find the process almost identical in NSX+.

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

In the NSX+ UI, on the Global page, you can see that there is a single instance with two sites.

![图片](img_001.webp)

Switch from the Global view to the Instance view.

![图片](img_002.webp)

![图片](img_003.webp)

Click on the <strong>Networking</strong>tab. Navigate to <strong>Connectivity</strong>> <strong>Tier-0 Gateways</strong>.

![图片](img_004.webp)

Click the <strong>Add Tier-0 Gateway</strong> button and start completing the form as appropriate.

![图片](img_005.webp)

Be sure to set the <strong>Location</strong>correctly as this will determine which local NSX manager the T0 is realized on. If you have multiple local NSX managers onboarded, you don’t want to find the T0 on the wrong one.

Click the <strong>Save</strong>button.

![图片](img_006.webp)

Click <strong>Yes</strong>.

Before continuing on with the configuration in NSX+, you can check the local NSX manager UI to make sure that the T0 has been created.

![图片](img_007.webp)

Note the small <strong>NSX+</strong> bubble next to the name. This is a very quick way of knowing that this T0 is managed by NSX+. It’s also letting you know that you won’t be able to modify this T0 outside of NSX+.

Back in NSX+, under <strong>Interfaces</strong> on the T0 page, click <strong>Set</strong>.

![图片](img_008.webp)

![图片](img_009.webp)

Click the <strong>Add Interface</strong> button. Complete the form as appropriate.

![图片](img_010.webp)

The Location and Edge Node values will be filtered to EPSG Site B in this example since that is where the T0 was created.

Click the <strong>Save</strong>button.

![图片](img_011.webp)

Click the <strong>Close</strong>button.

And again, back in the local NSX manager UI, you can validate that the interface has been configured:

![图片](img_012.webp)

One interesting point here, note that the MTU is 8940. There is no MTU configured in NSX+ (on the T0 or globally). This is taken from the global MTU setting on the LM.

Back in NSX+, expand the BGP section and complete the form as appropriate.

![图片](img_013.webp)

Under <strong>Route Aggregation</strong>, click <strong>Set</strong>.

![图片](img_014.webp)

Click the <strong>Add Prefix</strong> button. Complete the form as appropriate.

![图片](img_015.webp)

Click the <strong>Add</strong>button.

![图片](img_016.webp)

Click the <strong>Apply</strong>button.

Under <strong>BGP Neighbors</strong>, click <strong>Set</strong>.

![图片](img_017.webp)

![图片](img_018.webp)

Click the <strong>Add BGP Neighbor</strong> button. Complete the form as appropriate.

![图片](img_019.webp)

Click the <strong>Save</strong>button.

![图片](img_020.webp)

Click the <strong>Close</strong>button.

![图片](img_021.webp)

Under <strong>Route Re-Distribution,</strong> click <strong>Set</strong>.

![图片](img_022.webp)

![图片](img_023.webp)

Click the <strong>Add Route Re-Distribution</strong> button. Enter an appropriate name.

![图片](img_024.webp)

Click <strong>Set</strong>under <strong>Route Re-Distribution</strong>. Enable route re-distribution for the appropriate sources.

![图片](img_025.webp)

Click the <strong>Apply</strong>button.

![图片](img_026.webp)

Click the <strong>Add</strong> button.

![图片](img_027.webp)

Click the <strong>Apply</strong>button.

![图片](img_028.webp)

Click the <strong>Close Editing</strong>button.

![图片](img_029.webp)
