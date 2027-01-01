---
title: "VMware Horizon 8 (2209) Installation Guide"
date: 2022-11-13
source_url: "https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

Since I am preparing myself for a new virtual desktop experience and on the other hand, I have not dealt with this product for two years professionally, I thought it would be useful to document and publish each step I take in installing a complete Virtual Desktop Infrastructure based on Horizon 8. Each post contains a summary of the solution and step-by-step instructions, so it’s not a comprehensive document like VMware’s, but a summary of the most important information and the knowledge that you required. I believe in writing because it will allow me to understand each topic very well and also provide helpful information to readers interested in Horizon, so, let’s start!

## <strong>Horizon 8</strong> <strong>Series:</strong>

The links will be updated as I publish new posts.

- [<strong>Overview Horizon</strong>](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Installation Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- [Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

## Horizon 8

VMware Horizon is a centralized [<strong>desktop virtualization</strong>](https://blog.yahyazahedi.com/2018/06/25/horizon-view-7-part-2-introduction-of-horizon-view/) solution that enables organizations to deploy virtualized desktop services like remote desktops and applications in the cloud or on-premise and provide those services to employees. Employees get a familiar, personalized environment that they can access from anywhere and on any device, and on the other hand, administrators benefit from centralized control, efficiency and security because the data is stored in the data center.

In this [post](https://blog.yahyazahedi.com/2018/06/25/horizon-view-7-part-2-introduction-of-horizon-view/), I talked a bit about virtual desktop infrastructure (VDI) and discussed the benefits of virtual desktop infrastructure, and then pointed to the VMware Horizon. The latest release of VMware Horizon 8 includes new features that deliver extended service, better security, tool optimizations, and enhanced admin and end-user experiences. For a complete list, visit the [<strong>VMware Horizon 8 2209 Release Notes</strong>](https://docs.vmware.com/en/VMware-Horizon/8-2209/rn/vmware-horizon-8-2209-release-notes/index.html).

## Key components

Horizon contains key components and integrated products that work together and belong together. Before we go through the installation, let’s take a brief overview of these components:

![图片](img_001.webp)

As you can see in the picture, at the highest level, we have <strong>Horizon Clients,</strong>which is an application that installs on a variety of devices and operating systems, including Windows, macOS, iOS, Linux, Chrome, or Android, and provides users with access to their virtual desktop and published applications.

<strong>Workspace ONE Access</strong>(formerly known as VMware Identity Manager) is part of <strong>Workspace ONE</strong> solution that provides users with multi-factor authentication, conditional access controls, and single sign-on.

<strong>Unified Access Gateway</strong>(formerly called Access Point) provides a secure gateway that allows users to access their desktops and applications from outside a corporate firewall and acts as a proxy between inside and outside.

<strong>Horizon Connection Server</strong> acts as an intermediary for client connections through a Unified Access Gateway to access their virtual desktops and native, virtual, or RDSH-based applications.

<strong>Dynamic Environment Manager</strong> (DEM) provides a robust solution for administrators to configure user-specific Windows desktop and application settings (profile management).

<strong>Desktop and Application Resources</strong> are resources provided by <strong>RDSH Farms</strong> ( collection of identical Remote Desktop Session Hosts) or <strong>Desktop Pools</strong> (collection of virtual machines or non-virtual machines). These resources communicate through the Horizon Agent with the Horizon Client on the user’s endpoint to determine which applications and desktops to make available to the user.

<strong>App Volumes</strong>application containers are virtual disks that contain all the components needed to run an application and can be used in seconds without end-user installation. This simplifies application maintenance, deployment, and upgrades.

<strong>Instant-clone provisioning</strong> is a technology for cloning desktops and RDSH servers. It lets administrators quickly create VMs that share virtual disks to save storage space and simplify OS update management.

<strong>vCenter Server and vSphere hosts</strong> are well-known solutions for building and managing virtual infrastructures.

There are more components than I have presented, but these components are the main components of Horizon, and I will try to cover more components and aspects of Horizon 8 with different scenarios. Now it’s time to set up the environment by installing the first component “Horizon Connection Server”.

Please share this article if you think it’s worth sharing. If you have any questions please do not hesitate to contact me on Linkedin, by Email, or by commenting here.
