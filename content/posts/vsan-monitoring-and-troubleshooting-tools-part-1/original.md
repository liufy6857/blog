---
title: "vSAN Monitoring and Troubleshooting Tools – Part 1"
date: 2024-04-28
source_url: "https://blog.yahyazahedi.com/2024/04/28/vsan-monitoring-and-troubleshooting-tools-part-1/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. You can access and explore more objectives from the VMware vSAN study guide using the following link.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

Up to this point of vSAN study guide, I’ve primarily discussed configuration, settings, features, and the process of running a vSAN cluster, along with keeping it updated. So far, everything’s been working good! However, what happens when issues arise? What tools does vSAN offer for troubleshooting and monitoring? In this post and upcoming posts, I aim to address to these queries.

There are several tools available to achieve this purpose, and it is necessary to be familiar with these tools in order to facilitate faster troubleshooting. In this post and upcoming ones, I’ll address the following objectives:

- <strong>vSAN Skyline Health</strong>
- vSAN Cluster Level Monitoring
- vSAN Host Monitoring
- vSAN VM Monitoring

Let’us start with Skyline Health.

### vSAN Skyline Health

[In previous post](https://blog.yahyazahedi.com/2024/04/22/updating-the-vsan-cluster/), I mentioned several times to <strong>Skyline Health</strong>, and you may noticed a difference in GUI of Skyline Health before and after the update. In this post, I want to go deeper and explore this feature further.

![图片](img_001.webp)

<strong>Skyline Health</strong> is a self-service diagnostics feature designed to detect and address issues in both vSphere and vSAN environments. It’s important to note that while it’s commonly associated with vSAN, it’s also available for vSphere. So, it’s not exclusive to vSAN; you can utilize it for vSphere as well.

![图片](img_002.webp)

Today, I want to leverage Skyline Health for vSAN. You can access it by navigating to the vSAN cluster, then selecting the <strong>Monitor</strong> tab and selecting <strong>Skyline Health</strong> under the vSAN section. Here, you’ll find two cards within the Overview section: the <strong>Cluster Health Score</strong>, which operates on recent health findings and <strong>Health Score Trend</strong>, which show health score trend over the past 24 hours. This trend is customizable, allowing you to specify a particular time frame.

![图片](img_003.webp)

Under <strong>health findings</strong>, there four categories, <strong>Unhealthy</strong>, <strong>Healthy</strong>, <strong>Info</strong>, <strong>Silenced</strong>which you can utilize them to diagnose issues, troubleshoot and remediate problems. let’s start with the first category of findings:

Unhealthy findings refer to important issues that needs attention, for example, in my case I am not using VMware certified device storage and If you look at the impact area of this issue, it shows <strong>Compliance</strong>, which means my device storages are not compliance with VMware hardware compatibility list (HCL).

As you can see, there are three options:

- <strong>Silence Alert</strong>: This option silences the alert and moves the card to the <strong>Silenced</strong> category.
- <strong>Troubleshoot</strong>: This option shows a new card with instructions on how to resolve the issue.
- <strong>View History Details</strong>: This option provides a history of the issue.

Click on <strong>View History Details</strong>.

![图片](img_004.webp)

A new card will be displayed, providing historical information on this particular issue. You’ll be able to see how many times it has occurred and on which days.

![图片](img_005.webp)

If you click <strong>Troubleshoot</strong>, a new card will be displayed, providing information regarding the issue and its root cause to facilitate resolution. In the “<strong>Why is the issue occurring?</strong>” section, you’ll find the reasons behind the problem. In the “<strong>How to troubleshoot and fix</strong>” section, you’ll discover further details about the issue, in my case, which devices are experiencing hardware compatibility issues, along with recommended actions to resolve it effectively.

![图片](img_006.webp)

The second category is <strong>Healthy</strong>, which refers findings with no issues, hence requiring no additional attention. Everything is functioning smoothly, indicated by the green status. Our primary goal is to ensure that all findings fall within this category, leaving other categories empty.

![图片](img_007.webp)

The third category is <strong>Info</strong>, refer to findings that may not impact the state of vSAN directly but are important for enhancing the overall health and efficiency of the vSAN clsuter. This category includes some best practices and recommendations aimed at optimizing the performance and stability of the to improve the vSAN cluster.

![图片](img_008.webp)

The forth category is <strong>Silenced</strong>, If you silence any findings from any other categories, they will appear here. If you have some issues and are actively addressing them for along time or for any other reason prefer to not display them in <strong>Unhealthy</strong> category or other categories, you can click on <strong>Silence Alert</strong> to move them in this category.

![图片](img_009.webp)

In the next post, I will explain more about vSAN Cluster Monitoring.
