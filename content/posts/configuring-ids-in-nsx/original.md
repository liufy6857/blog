---
title: "Configuring IDS in NSX+"
date: 2023-10-12
source_url: "https://little-stuff.com/2023/10/12/configuring-ids-in-nsx/"
source_name: "Little Stuff"
source_lang: "en"
---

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

Before configuring IDS in NSX+, you must enable it on the local NSX manager first.

On the local NSX manager, navigate to <strong>Security</strong>> <strong>Policy Management</strong> ><strong>IDS/IPS & Malware Prevention</strong>.

![图片](img_001.webp)

Click the <strong>Skip Setup</strong> button.

![图片](img_002.webp)

Click the <strong>Skip Setup</strong> button again.

![图片](img_003.webp)

Navigate to <strong>Settings</strong>><strong>Shared</strong>.

![图片](img_004.webp)

Set <strong>IDS/IPS</strong> to <strong>On</strong>for the cluster.

![图片](img_005.webp)

Click the <strong>Yes</strong>button.

![图片](img_006.webp)

Back in the NSX+ UI, ensure that you are in the Instance-specific view in NSX+ (not the Global view).

Navigate to <strong>Security</strong>> <strong>Policy Management</strong> > <strong>IDS/IPS</strong> > <strong>Signature Management</strong>.

![图片](img_007.webp)

If you click the <strong>Update Now</strong> link, it should import the most recent signatures.

![图片](img_008.webp)

![图片](img_009.webp)

Click <strong>Select</strong>under <strong>Site Assignment</strong>. Chose sites appropriately.

![图片](img_010.webp)

Click the <strong>Assign</strong>button.

![图片](img_011.webp)

Click on the <strong>Profiles</strong>tab.

![图片](img_012.webp)

Click the <strong>Add Profile</strong>button. Provide a meaningful name and select appropriate intrusion severities (all in this example).

![图片](img_013.webp)

Click the <strong>Save</strong>button.

![图片](img_014.webp)

Click on the <strong>Distributed Rules</strong> tab.

![图片](img_015.webp)

Click on <strong>Add Global Policy</strong>. Provide a meaningful name.

![图片](img_016.webp)

This policy is called Protect Web since it will be used to monitor the Web VMs in the three tier app.

Click the <strong>Security Profiles</strong> area. Click the <strong>Add Profile</strong> button and select the <strong>All Signatures</strong> profile created earlier.

![图片](img_017.webp)

Click the <strong>Apply</strong>button.

![图片](img_018.webp)

Click in the <strong>Applied To</strong> area. Set <strong>Select Applied To</strong> to <strong>Groups</strong>and then find and select an appropriate group (Web VMs in this example).

![图片](img_019.webp)

Click the <strong>Apply</strong>button.

![图片](img_020.webp)

Click the <strong>Publish</strong>button.

![图片](img_021.webp)

Next, I generated some suspicious activity from one of the Web VMs (<strong>Note:</strong>I had to disable the DROP DFW rule to allow this traffic out…I could also have created a new rule to explicitly allow it for the Web VMs).

![图片](img_022.webp)

You should see iDS events generated in NSX+ and on the local NSX manager.

On the local NSX manager:

![图片](img_023.webp)

You can also check the `/var/log/nsx-idps logs` on the ESXi hosts where the VMs are running to see evidence of detected events.

In the NSX+ UI:

![图片](img_024.webp)
