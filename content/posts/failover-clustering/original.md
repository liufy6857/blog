---
title: "Failover Clustering"
date: 2021-07-27
source_url: "https://www.aaronrombaut.com/failover-clustering/"
source_name: "Aaron Rombaut"
source_lang: "en"
---

## TLS Certificate Considerations

When adding a certificate for Windows Server Failover Clustering on general purpose servers, ensure the fully qualified domain name (FQDN) for the cluster name, essentially the load-balanced name, is in the Subject Name of the certificate using the Common Name (CN) attribute. The FQDN of the cluster name and the FQDN of all the individual servers making up the cluster should also be in the Subject Alternative Name (SAN) field of the certificate using the DNS attribute.

|  | Subject | Subject Alternative Name |
| --- | --- | --- |
| Load-balanced FQDN | X | X |
| Individual Server FQDN |  | X |

*General Purpose Server*

![图片](img_001.webp)

The exception to this is if you are setting up clustering for Microsoft SQL Server in preparation for an Always On High Availability group. In this case, the FQDN of the individual SQL server is required to be the Subject field, with the name of the cluster and all participating servers in the Subject Alternative Name field.

|  | Subject | Subject Alternative Name |
| --- | --- | --- |
| Load-balanced FQDN |  | X |
| Individual Server FQDN | X | X |

*Microsoft SQL Server*

![图片](img_002.webp)

## Active Directory Considerations

Add your computer objects to an Organizational Unit (OU) in Active Directory. If you pre-stage the failover cluster computer object, ensure the object is disabled. This will let the Failover Cluster wizard know that object is not in use anywhere.

![图片](img_003.webp)

## Networking Requirements

It is a good idea to add a Layer 2 network interface to each participating server for cluster heartbeats. It does not need to have a Layer 3 address as the traffic does not need to be routed.

## Adding the Failover Cluster Feature

Open the <strong>Add Roles and Features Wizard</strong> from <strong>Server Manager</strong>.

![图片](img_004.webp)

Click the <strong>Next</strong> button.

![图片](img_005.webp)

Click the <strong>Next</strong> button.

![图片](img_006.webp)

Click the <strong>Next</strong> button.

![图片](img_007.webp)

Click the <strong>Next</strong> button. Choose the <strong>Failover Clustering</strong> checkbox.

![图片](img_008.webp)

A pop-up window should appear prompting to add <strong>Remote Server Administration Tools</strong> for the requested feature. Click the <strong>Add Features</strong> button.

![图片](img_009.webp)

You will be returned back to the <strong>Add Roles and Features Wizard</strong>.

![图片](img_010.webp)

Click the <strong>Next</strong> button.

![图片](img_011.webp)

Click the <strong>Install</strong>button. An installation progress bar will appear.

![图片](img_012.webp)

Wait for the feature installation to complete as indicated by the progress bar.

![图片](img_013.webp)

Click the <strong>Close</strong> button after receiving the message that a restart is pending. Restart the server.

Repeat the installation on each server that is going to participate in the Failover Cluster.

## Configuring the Failover Cluster

From <strong>Server Manager</strong>, select <strong>Tools</strong>, then <strong>Failover Cluster Manager</strong>.

![图片](img_014.webp)

In the <strong>Actions</strong> pane, choose <strong>Validate Configuration…</strong>

![图片](img_015.webp)

Click the <strong>Next</strong> button.

![图片](img_016.webp)

Click the <strong>Browse…</strong> button.

![图片](img_017.webp)

The object type, <strong>Computers</strong>, should already be selected. Type in the first few characters of the group of servers to lookup. Click the <strong>Check Names</strong> button.

![图片](img_018.webp)

Choose all the participating servers by either using the shift key or ctrl key. Ensure the cluster computer object <em>is not</em> selected.

![图片](img_019.webp)

Click the <strong>OK</strong> button.

![图片](img_020.webp)

Click the <strong>OK</strong> button.

![图片](img_021.webp)

Click the <strong>Next ></strong> button.

![图片](img_022.webp)

Click the <strong>Next ></strong> button.

![图片](img_023.webp)

Click the <strong>Next ></strong> button.

![图片](img_024.webp)

The validation tests will start to run. Once complete, a summary screen should appear.

![图片](img_025.webp)

Assuming the validation checks all pass, click the checkbox to <strong>Create the cluster now using the validated node…</strong> and then the <strong>Finish</strong> button.

![图片](img_026.webp)

Click the <strong>Next</strong> button. Type in the <strong>Cluster Name</strong> in the text box and provide an <strong>IP address</strong> in the appropriate octet.

![图片](img_027.webp)

Click the <strong>Next</strong> button.

![图片](img_028.webp)

<em>Uncheck</em>the checkbox to <strong>Add all eligible storage to the cluster</strong>. Click the <strong>Next</strong> button.

![图片](img_029.webp)

A progress bar should display the cluster configuration.

![图片](img_030.webp)

Assuming the cluster configures, click the <strong>Finish</strong> button.

Expand the cluster object in the <strong>Failover Cluster Manager</strong> and choose <strong>Nodes</strong>.

![图片](img_031.webp)

Ensure all the participating servers are present and the status is <strong>Up</strong>.

Expand the cluster object in the <strong>Failover Cluster Manager</strong> and choose <strong>Networks</strong>.

![图片](img_032.webp)

If a second network interface was added and configured prior to the cluster configuration, there should be at least two networks in the list. The default configuration (as seen in the image) is acceptable.

## Conclusion

This concludes the installation and configuration of the Windows Server Failover Cluster (WSFC) feature.
