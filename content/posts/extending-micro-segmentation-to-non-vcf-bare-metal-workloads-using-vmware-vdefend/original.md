---
title: "Extending Micro-Segmentation to non-VCF Bare Metal Workloads using VMware vDefend"
date: 2026-10-12
source_url: "https://vxplanet.com/2026/10/12/extending-micro-segmentation-to-non-vcf-bare-metal-workloads-using-vmware-vdefend/"
source_name: "VxPlanet"
source_lang: "en"
---

![图片](img_001.webp)

As we modernize our infrastructure with VMware Cloud Foundation (VCF) and secure it with VMware vDefend, a common challenge emerges – protecting application workloads that remain hosted on standalone Bare Metal servers or on non-VCF estate. VMware vDefend addresses this gap by extending its micro-segmentation capabilities beyond the VCF boundary.

Starting with version 5.1, vDefend Security Services Platform introduced Bare Metal Security, bringing scalable Layer 2 – 4 micro-segmentation to physical infrastructure. This capability allows us to enforce Distributed Firewall (DFW) policies on non-VCF bare metal workloads and manage the policies directly from the same vDefend console used for VMs and VKS workloads. Please note that this feature requires VCF 9.0 or later and is supported on select operating system versions.

In this article, we will dive into the high-level architecture, the step-by-step deployment process, and the configuration of bare metal security policies.

Let’s get started:

#### Bare Metal Security Architectural Components

Below is a high-level architectural diagram of the components involved in Bare Metal security:

![图片](img_002.webp)

Let’s discuss the role of these components:

- <strong>Bare Metal Orchestrator (BMO):</strong> This component serves as the management plane responsible for bare metal agent lifecycle management. One instance of the Bare Metal Orchestrator is deployed (as a pod) in SSP
- <strong>Bare Metal Controller (BMC):</strong> This component serves as the control plane. It is responsible for synchronizing Bare Metal Server inventory with SSP and NSX Manager, pushing DFW policies to Bare Metal Servers, and receiving the policy enforcement and realization statuses. The Bare Metal Controller is deployed as a 3-node cluster in SSP, with each controller node managing a set number of Bare Metal servers, as shown below:

![图片](img_003.webp)

- <strong>Bare Metal Agent:</strong> This is the BMS agent package deployed on the Bare Metal Servers. It is responsible for receiving configurations from the BMO and BMC, translating and implementing security policies in the data plane and streaming flow statistics and performance metrics back to SSP.

#### Activating Bare Metal Security in SSP

For this walkthrough, I am reusing the same lab environment from my [previous blog series on Malware Prevention & Sandboxing](https://vxplanet.com/2026/10/05/distributed-malware-prevention-sandboxing-for-vcf-with-vmware-vdefend-part-2-deployment/). The current lab environment is a 4-node VCF 9.1.1 cluster deployed in a consolidated architecture (handling both management and compute roles). vDefend Security Services Platform 5.2 is already installed on the cluster, and the NSX manager instance has been successfully onboarded.

![图片](img_004.webp)

![图片](img_005.webp)

To support Bare Metal Security, the SSP instance requires a minimum of 5 worker nodes deployed with at least a Large form factor.

![图片](img_006.webp)

To activate the feature, let’s navigate to System -> Platform & Features -> Features -> Bare Metal Security and activate the tile.

![图片](img_007.webp)

![图片](img_008.webp)

![图片](img_009.webp)

![图片](img_010.webp)

Now that the Bare Metal Security feature is activated, we should see the Bare Metal Orchestrator and Bare Metal Controller pods deployed in SSP under the nsxi-platform namespace.

![图片](img_011.webp)

SSP automatically registers the Bare Metal Controller instances with the associated NSX Manager.

![图片](img_012.webp)

Finally, we should see the Bare Metal Security Management UI become available within the SSP console.

![图片](img_013.webp)

#### Downloading the Registration Token and Installer

To onboard a bare metal server to SSP, we need the agent installer and the registration token. These can be downloaded from the Bare Metal Servers Management UI within SSP. Keep a note of the passphrase, as it is required during the onboarding process.

![图片](img_014.webp)

![图片](img_015.webp)

Next, we will transfer these files over to the bare metal server for installation.

![图片](img_016.webp)

#### Installing the BMS Installer Agent on the Bare Metal Server

<strong>Note:</strong> For demonstration purposes, the ‘<strong>Bare Metal</strong>‘ server used in this article is actually a VM mimicking physical hardware, running a supported OS version on a network that has not been prepared for NSX..

Before installing the BMS agents and onboarding the Bare Metal server to SSP, be sure to check the official documentation for the list of supported operating systems for Bare Metal server security.

<strong>https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/supported-operating-systems.html</strong>

Let’s extract the BMS Installer tar archive, navigate to vdefend-cli directory and install the BMS Installer agent. This will install the management agent on the Bare Metal host. We will also add the CLI binary location to the PATH environment variable so we can easily execute the CLI from any directory.

![图片](img_017.webp)

![图片](img_018.webp)

![图片](img_019.webp)

#### Onboarding Bare Metal Servers to SSP

We will now install the BMS Agent on the Bare Metal host. This process registers the server with SSP and activates network security policies.

![图片](img_020.webp)

![图片](img_021.webp)

Once the agent installation succeeds, we will verify the connectivity of the agents to the Bare Metal Orchestrator, Bare Metal Controller and Metrics Manager components.

![图片](img_022.webp)

We should now see the Bare Metal server successfully registered in SSP. Notice that this server is managed by a specific instance within the Bare Metal Controller cluster – in this case, <strong>controller-1</strong>, as highlighted below:

![图片](img_023.webp)

Because the Bare Metal Controllers synchronize the bare metal server inventory with the NSX Manager, we will also see the bare metal server listed as an inventory object in NSX.

![图片](img_024.webp)

#### Creating DFW Policies for Bare Metal Servers

The system automatically creates a default bare metal server group (<strong>System_AllBMSGroup</strong>) when we onboard the first bare metal server to SSP. It also generates a default global DFW rule for bare metal servers.

![图片](img_025.webp)

And we see these rules are enforced in the Bare Metal data plane.

![图片](img_026.webp)

<strong>Did you notice something interesting?</strong> We only see rule IDs 9 and 10 enforced in the data plane. What about the other rules, especially those with the Applied-To field set to ANY? The answer is that <strong>for a rule to be enforced in the data plane of a bare metal server, the Applied-To field must be explicitly set to a bare metal group.</strong>

To create our own policies, we first need to build a custom group. Let’s assign a tag to our bare metal server and create a dynamic, tag-based group for it.

![图片](img_027.webp)

![图片](img_028.webp)

Next, we will write some specific rules for this server. The rule below (ID 1001), placed under the Infrastructure category, allows the bare metal server to communicate with SSP over the required ports.

![图片](img_029.webp)

We also have custom, app-specific micro-segmentation rules applied to the bare metal server, utilizing a default-deny application strategy.

![图片](img_030.webp)

We see that the rules are successfully enforced in the data plane.

![图片](img_031.webp)

![图片](img_032.webp)

<strong>However, the below highlighted policy will not work for Bare Metal security, as the Applied-To field is not set to a Bare Metal group.</strong>

![图片](img_033.webp)

![图片](img_034.webp)

#### Unsupported Features for Bare Metal Security

Bare Metal security currently supports Layer 2 – 4 DFW rules as of vDefend SSP 5.2 release. Deep packet Inspection with L7 context profiles and IDPS are not supported at this time.

For a detailed list, please refer to the below official documentation on unsupported features for Bare Metal Security:

[<strong>https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/unsupported-features-for-bare-metal-security-in-security-services-platform.html</strong>](https://techdocs.broadcom.com/us/en/vmware-security-load-balancing/vdefend/security-services-platform/5-2/bare-metal-server/unsupported-features-for-bare-metal-security-in-security-services-platform.html)

And that’s a wrap!!! We’ve reached the end of our article.

I hope the article was informative.

Thanks for reading and will meet later in the next post.

![图片](img_001.webp)
