---
title: "vDefend Security Services Platform and Security Segmentation – Part 8 – Promoting NSX Groups"
date: 2026-01-10
source_url: "https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/"
source_name: "VxPlanet"
source_lang: "en"
---

![图片](img_001.webp)

Welcome to <strong>[Part 8](https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-8-promoting-nsx-groups/)</strong> of the blog series on vDefend Security Services Platform and Security Segmentation. In the previous chapters, we demonstrated full and partial hierarchy imports based on the datacenter / application topology and Security Intelligence automated the security tag assignments to workloads, assets and NSX group creation and the necessary infrastructure, environment and application microsegmentation policies.

Hope you might have noticed the naming standard of the inventory assets that were published. Inventory assets and the corresponding NSX groups followed a prescriptive naming standard based on the imported hierarchy. For example, with a full hierarchy import (5 scopes), an application tier asset is named as per the format <Region>_<Zone>_<ENV>_<APP>_<APP_TIER>. While this naming approach is good for greenfield environments, we also have brownfield use cases where application grouping has already been done in NSX manager and we want to onboard these existing security groups to SSP as application or environment assets, retaining the original group names. This process is called <strong>NSX Groups Promotion</strong> in SSP 5.1 Security Journey, and in this chapter, we are going to discuss this in more detail covering two use cases:

- Promoting NSX groups as Environment assets in SSP
- Promoting NSX groups as Application assets in SSP

If you were not following along, I strongly recommend checking out the previous chapters for full and partial hierarchy imports before proceeding with this chapter:

<strong>Part 4: Application Hierarchy Import</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>Part 5: Publishing Assets and Policies</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>Part 6: Segmentation Monitoring and Policy Recommendations</strong>https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>Part 7: Partial Hierarchy and Incremental Import</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

Let’s get started:

#### Promoting NSX Groups as Environment Assets in SSP

To demonstrate this use case, I have deployed a new environment called “<strong>ALL_InsiderLabs</strong>” under a new vCenter resource pool called “Labs” alongside Prod, Dev and BDA environments. This Labs environment currently has 10 IaaS lab VMs (subject to scale) and will be completely isolated from the rest of the environments. Microsegmentation is out of scope for this environment, and our objective is limited to environment separation (or zone segmentation).

![图片](img_002.webp)

A security group for the Labs environment is created in NSX (called ALL_InsiderLabs) with a dynamic membership criteria based on tags and Computer Name. VMs are assigned with few tags, one tag being “Scope: environment and Tag: <strong>labs</strong>”. This specific tag is applied purposefully to discuss tag conflicts and resolution while we do the import to SSP.

![图片](img_003.webp)

![图片](img_004.webp)

<strong>Importing the Topology</strong>

Since the objective is to onboard the NSX group as an environment asset in SSP, we will create a new csv file with a partial hierarchy information, including only the region, zone and environment fields and skipping the application and application tier fields. It is important to include the NSX group along with all the VMs that are expected to be a part of the group, so that SSP can assign the hierarchical tags and match the VMs to the group membership based on the dynamic tag based criteria.

![图片](img_005.webp)

While mapping the column headers, we will leave the application and application tier fields as empty.

![图片](img_006.webp)

![图片](img_007.webp)

<strong>Handling Tag Conflicts</strong>

After analysis, we are presented with tag conflicts for all the lab VMs. This is because the tag that is already in place on the VMs is “Scope: environment and Tag: <strong>labs</strong>”, however the imported csv has a hierarchy column for “environment” with value “<strong>Labs</strong>” (with uppercase L), resulting in a conflict. Tag conflicts is one common situation that can be expected in these brownfield NSX group imports.

![图片](img_008.webp)

Let’s remove the conflicting tags before we proceed.

![图片](img_009.webp)

![图片](img_010.webp)

![图片](img_011.webp)

and we can confirm from NSX inventory that the conflicting tag is removed from the VMs

![图片](img_012.webp)

<strong>Publishing Inventory Assets</strong>

Since the Region and Zone assets were already existing in SSP as part of previous hierarchy import, we see the publishing action as Refresh. This publishing action will update the VMs with Region and Zone tags (as highlighted below)

![图片](img_013.webp)

![图片](img_014.webp)

Before we publish the Environment asset, we have a decision to make:

- Whether to retain the name of the NSX group OR
- Rename the NSX group as per the defined hierarchy.

Since our requirement is to maintain the existing group name, we will choose the first option

![图片](img_015.webp)

and we will now publish the Environment asset. Notice that the publishing action is “Promote”.

![图片](img_016.webp)

![图片](img_017.webp)

If we check the SSP Inventory for environment assets, we see that the existing NSX group name is preserved.

![图片](img_018.webp)

We should also see a new environment tag assigned to the VMs (Scope: environment and Tag: <strong>Labs</strong>) which was earlier removed as part of tag conflict resolution (Scope: environment and Tag: labs)

![图片](img_019.webp)

and a new dynamic criteria is added to the group to match and include the VMs that were a part of the csv import process.

![图片](img_020.webp)

<strong>Publishing Environment Policies</strong>

Since we are promoting NSX group as an Environment asset, we won’t have any infrastructure or application policies to publish. Let’s publish the intra-environment policy for the Labs environment. Note that this rule has an action of “Jump to Application” which can’t be modified from SSP. The environment category default rule was already created in the previous chapter, hence we can delete the same from the recommendation.

<strong>Note:</strong>When we publish the Intra-environment policy, the rule action is “Jump to Application”. This need to be changed to “Allow” from NSX manager once the policy is published.

![图片](img_021.webp)

![图片](img_022.webp)

Because we onboarded a new environment, we have the below 6 environment pairs for create inter-environment policies.

- ALL_InsiderLabs to Prod
- Prod to ALL_InsiderLabs
- ALL_InsiderLabs to Dev
- Dev to ALL_InsiderLabs
- ALL_InsiderLabs to BDA
- BDA to ALL_InsiderLabs

![图片](img_023.webp)

As discussed previously, this Labs environment is completely isolated with no inter-environment flows, hence it’s safe to implement inter-environment protection rules with an action of Deny

![图片](img_024.webp)

We will now publish the policies to NSX manager.

![图片](img_025.webp)

Finally, for the published intra-environment policy, we will change the rule action <strong>from “Jump to Application” to “Allow”</strong> to facilitate zone segmentation. Otherwise, traffic will be evaluated against application category rules which is not intended.

![图片](img_026.webp)

Now let’s discuss the next use case where we promote an NSX group as an application asset in SSP.

#### Promoting NSX Groups as Application Assets in SSP

To demonstrate this use case, I have deployed a new application called “<strong>LiveNews</strong>” in the already existing Prod environment. This is a simple standalone application and don’t have interdependency with any of the previous applications that we deployed.

![图片](img_027.webp)

We have pre-created a security group for this application called “PRD_LiveNews” in NSX manager with a static membership. Security groups for the tiers are not created, and will be done by SSP as part of csv import.

![图片](img_028.webp)

The below table shows the application details, tiers and the VMs that make up the application.

![图片](img_029.webp)

<strong>Importing the Topology</strong>

Since the objective is to onboard the NSX group as an application asset in SSP, we will create a new csv file with a full hierarchy information, including all the 5 hierarchical scopes. It is important to include the NSX group along with all the VMs that are expected to be a part of the group, so that SSP can assign the hierarchical tags and match the VMs to the group membership based on the dynamic tag based criteria.

![图片](img_030.webp)

We will map the csv column headers with the respective fields.

![图片](img_031.webp)

![图片](img_032.webp)

![图片](img_033.webp)

Since we haven’t applied any tags to the VMs in NSX, we won’t see any tag conflict situation.

<strong>Publishing Inventory Assets</strong>

Since the Region, Zone and Environment assets were already existing in SSP as part of previous hierarchy import, we see the publishing action as Refresh. This publishing action will update the VMs with Region, Zone and Environment tags (as highlighted below)

![图片](img_034.webp)

![图片](img_035.webp)

![图片](img_036.webp)

As previously, before we publish the Application asset, we have a decision to make:

- Whether to retain the name of the NSX group OR
- Rename the NSX group as per the defined hierarchy.

Since our requirement is to maintain the existing group name, we will choose the first option.

![图片](img_037.webp)

We will now publish the Application asset. Notice that the publishing action is “Promote”.

![图片](img_038.webp)

![图片](img_039.webp)

Since we didn’t pre-create the security groups for application tiers in NSX, we didn’t provide it’s asset information during csv import. Hence application tiers are created based on the prescriptive hierarchy naming format.

![图片](img_040.webp)

If we check the NSX Inventory, we see that the existing application group name is preserved and the application tier groups are created.

![图片](img_041.webp)

We should see all the five tags assigned to the VMs.

![图片](img_042.webp)

NSX groups for application and application tiers will have a dynamic tag based criteria to match and include VMs that were a part of the csv import process

![图片](img_043.webp)

<strong>Publishing Application Microsegmentation Policies</strong>

Let’s review the flows for the LiveNews application. We see that flows to shared infrastructure services are allowed as we already had the necessary infrastructure policies in place.

![图片](img_044.webp)

![图片](img_045.webp)

We will now run a recommendation and include a segmentation strategy with a default Deny rule (as we are confident about the expected flows of the application)

![图片](img_046.webp)

We will publish the recommendation to NSX manager.

![图片](img_047.webp)

And finally, we will review the Security Explorer canvas for any unprotected flows.

![图片](img_048.webp)

<strong>Excellent!!!</strong> We have successfully promoted NSX security groups as SSP inventory assets and secured them based on their security boundary requirements. I know this has been a lengthy read as we need to go over the process in detail but I hope this was informative.

We have two more scenarios to cover, which is about application scale-out and application transitions, but we will take a break now and meet again in the <strong>[next chapter](https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/)</strong>.

Stay tuned!!! Thanks for reading.

Continue Reading? Here are the other parts of this series:

<strong>Part 1: Introduction</strong>
https://vxplanet.com/2025/12/18/vdefend-security-services-platform-and-security-segmentation-part-1-introduction/

<strong>Part 2: Platform Deployment</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-2-platform-deployment/

<strong>Part 3: NSX Onboarding and Feature Activation</strong>
https://vxplanet.com/2025/12/19/vdefend-security-services-platform-and-security-segmentation-part-3-nsx-onboarding-and-feature-activation/

<strong>Part 4: Application Hierarchy Import</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-4-application-hierarchy-import/

<strong>Part 5: Publishing Assets and Policies</strong>
https://vxplanet.com/2025/12/22/vdefend-security-services-platform-and-security-segmentation-part-5-publishing-assets-and-policies/

<strong>Part 6: Segmentation Monitoring and Policy Recommendations</strong>
https://vxplanet.com/2025/12/23/vdefend-security-services-platform-and-security-segmentation-part-6-segmentation-monitoring-and-policy-recommendations/

<strong>Part 7: Partial Hierarchy and Incremental Import</strong>
https://vxplanet.com/2026/01/08/vdefend-security-services-platform-and-security-segmentation-part-7-partial-hierarchy-and-incremental-import/

<strong>Part 9: Handling App Scaling</strong>
https://vxplanet.com/2026/01/10/vdefend-security-services-platform-and-security-segmentation-part-9-handling-app-scaleout/

<strong>Part 10: Handling App Transitions</strong>
https://vxplanet.com/2026/01/11/vdefend-security-services-platform-and-security-segmentation-part-10-handling-app-transitions/

<strong>Part 11: DFW Rule Analysis</strong>
https://vxplanet.com/2026/01/12/vdefend-security-services-platform-and-security-segmentation-part-11-dfw-rule-analysis/

![图片](img_049.webp)
