---
title: "Onboard a local NSX Manager to NSX+"
date: 2023-10-12
source_url: "https://little-stuff.com/2023/10/12/onboard-a-local-nsx-manager-to-nsx/"
source_name: "Little Stuff"
source_lang: "en"
---

Before you can onboard your local NSX Manger to NSX+, you need to make sure that you have a local user created with the <strong>NSX+ Onboarding</strong> role assigned (a new role in NSX 4.1.1, the first supported NSX version with NSX+). You cannot use the built-in admin account for onboarding.

In the NSX Manager’s UI, navigate to <strong>System</strong>> <strong>Settings</strong>> <strong>User Management</strong> > <strong>Local Users</strong> and click <strong>Add</strong> > <strong>Local User</strong>.

![图片](img_001.webp)

Set the username (nsxplususer in this example).

![图片](img_002.webp)

Click <strong>Save</strong>.

![图片](img_003.webp)

Click the three vertical dots next to the new user.

![图片](img_004.webp)

Select <strong>Activate User</strong>.

![图片](img_005.webp)

Set an appropriate password and click the <strong>Save</strong> button.

![图片](img_006.webp)

Click on the<strong>User Role Assignment</strong> tab.

![图片](img_007.webp)

Click the three vertical dots next to the new user.

![图片](img_008.webp)

Select <strong>Edit</strong>.

![图片](img_009.webp)

Click the <strong>1</strong> in the Roles column.

![图片](img_010.webp)

Click the<strong>Add Role</strong>button.

![图片](img_011.webp)

Click the <strong>Select Role</strong> dropdown.

![图片](img_012.webp)

Select the <strong>NSX+ Onboarding</strong>role.

![图片](img_013.webp)

Click the <strong>Add</strong> button.

![图片](img_014.webp)

Click the <strong>Apply</strong> button.

![图片](img_015.webp)

Click the <strong>Save</strong> button.

![图片](img_016.webp)

It is also worth noting that if you plan to onboard your local NSX Manager by FQDN, the FQDN of the NSX cluster VIP must be resolvable by the VCGW appliance.

With the local NSX manager configured, you need to go back to CSP to complete the onboarding.

In CSP, click the <strong>Launch Service</strong> link on the NSXPlus tile.

![图片](img_017.webp)

You should see a page similar to the following which shows an instance created with 0 LMs or SDDCs onboarded.

![图片](img_018.webp)

If you click on the instance, you will see more details. From this page, click on the <strong>Actions</strong>dropdown menu.

![图片](img_019.webp)

Select <strong>Add New Sites</strong>.

![图片](img_020.webp)

As long a you’re not onboarding an SDDC via VMC on AWS, click the <strong>Next</strong>button.

Enter a meaningful name for the site under <strong>Site Name</strong>. Enter the FQDN or IP address for the VIP of the LM cluster under <strong>FQDN/IP</strong>. Enter the username and password that were configured for NSX+ onboarding in the <strong>Username</strong> and <strong>Password</strong>fields. Select the appropriate VCGW and geographic location in the <strong>Cloud Gateway</strong> and <strong>Location</strong>fields.

![图片](img_021.webp)

Click the <strong>Next</strong>button.

You will see the status change from <strong>Prepare for Onboarding</strong> to <strong>Certificate fetch in progress</strong>.

![图片](img_022.webp)

You should eventually see the status change to <strong>Accept Certificate</strong>.

![图片](img_023.webp)

Click the Accept Certificate button.

![图片](img_024.webp)

If the certificate information looks accurate, click the <strong>Accept</strong>button.

The status will change to <strong>Registration in progress</strong>.

![图片](img_025.webp)

While this is happening, you should see two new containers running on the VCGW appliance, specifically related to NSX+.

```bash
docker ps | grep nsx
CONTAINER ID   IMAGE                                           COMMAND                  CREATED          STAT
US          PORTS                NAMES
c7aed2bb0191   a24c8db885c1                                    "/start-scripts/entr"    2 minutes ago    Up 2
minutes     8080/tcp             atlas-nsx-agent-a24c8db885c1
72fdba263f29   b8164133bb85                                    "./start.sh"             5 minutes ago    Up 5
 minutes    8080/tcp             nsx-discovery-agent-b8164133bb85
```

Eventually, the status will change to <strong>Compatible, To be Onboarded</strong>.

![图片](img_026.webp)

You can choose to onboard more than one local NSX Manager at a time here via the <strong>Add NSX Manager</strong> button if you like (I only did one at a time).

Click the <strong>Next</strong>button.

![图片](img_027.webp)

This is a very important warning as its letting you know that there is no going back to non-NSX+-managed local NSX manager after they are onboarded. Click <strong>Continue</strong>to proceed if you’re okay with this.

![图片](img_028.webp)

Click the <strong>Save</strong>button.

![图片](img_029.webp)

Initially, there is not much indication that onboarding is happening but after a short while you will see the Deployment State change to In Progress.

![图片](img_030.webp)

You should see the On-premises count go to 1 and the Deployment State change to Success after a short while.

![图片](img_031.webp)

If you click the 1 next to Subscriptions, you will see more detailed information about how many sites are using the Applied Subscription (one in this example as we have only onboarded a single local NSX manager).

![图片](img_032.webp)

At the top of the NSX+ UI, under the <strong>Global</strong>dropdown, you should now see an entry for the Instance that was deployed and a count of 1 On-Prem local NSX manager onboarded.

![图片](img_033.webp)

Select the NSX+ Instance (EPSG Pre-Prod Trial Instance in this example) to get access to it.

![图片](img_034.webp)

If you go to the Networking tab, you will see nearly the same interface as when using the local NSX manager UI.

![图片](img_035.webp)

Note that the View is showing NSX+ Tier-0 Gateways. Since none have been created yet, there are none displayed. If you change the View to <strong>EPSG-Site-A</strong>, you will see the details for a Tier-0 Gateway that was created on the local NSX manager prior to onboarding to NSX+

![图片](img_036.webp)
