---
title: "Configure Security Features in vSAN"
date: 2024-02-28
source_url: "https://blog.yahyazahedi.com/2024/02/28/configure-security-features-in-vsan/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

This is part of the VMware vSAN guide post series. You can access and explore more objectives from the VMware vSAN study guide using the following link.

> [VMware vSAN – Study Guide](https://blog.yahyazahedi.com/2023/06/25/vmware-vsan-a-comprehensive-study-guide/)

In my earlier post, I covered various vSAN security features. You can find the post [here](https://blog.yahyazahedi.com/2024/01/09/security-features-in-a-vsan-environment/). Now, I’d like to illustrate how to activate security features and adjust parameters within a vSAN cluster.

### Data-At-Rest encryption

If you are using vSAN ESA, as I do, Data-At-Rest encryption must be enabled at the time of cluster creation. once it is enabled, it cannot be disabled. I enabled it at the time of cluster buidling up using NativeKP, if you remember from previous post, I mentioned that Data-At-Rest encryption needs key management, either External Key Provider or Native Key Provider. In this series I am utilizing Native Key Provider (NKP).

![图片](img_001.webp)

### Configure a Native Key Provider

VMware offers a Native Key Provider since vSphere 7.0 U2, so let us see how to activate this service.

1. Log in to the vCenter Server and select the vCenter Server instance.
2. Click <strong>Configure</strong>, and under <strong>Security</strong> click <strong>Key Providers</strong>.
3. Click <strong>Add</strong> then click <strong>Add Native Key Provider</strong>.
4. Enter a unique name for the <strong>vSphere Native Key Provider</strong> across all vCenter Server systems, I have only one vCenter Server, so it should be unique within this vCenter Server.
5. If you want this vSphere Native Key Provider to be used only by hosts with a TPM 2.0, select the “<strong>Use key provider only with the TPM protected ESXi hosts</strong>” check box. I mentioned what are the benefits of using Key Provider with TPM, but If your host doesn’t support TPM 2.0, you can ignore it. Click <strong>Add Key Provider</strong>. (I selected this one solely to demonstrate the complete procedure. As I’m utilizing nested Lab and TPM 2.0 isn’t supported in my host, I ignore it.)
6. Select the newly created Key Provider and you will notice the status is “<strong>Not backed up</strong>“.
7. Click <strong>Back Up</strong> to start the procedure, I strongly recommend selecting the “<strong>Protect Native Key Provider data with password</strong>” check box and providing a suitable password to protect the backup.
8. Save the password in a secure location and check <strong>I have saved the password in a secure place</strong> box.
9. Click <strong>Back Up Key Provider</strong> and the browser automatically downloads the backup file in PKCS#12 (P12) format.
10. The status of the NKP changes from <strong>Not Backed Up</strong> to <strong>Active</strong>, which means that the information has been pushed to all the hosts and <strong>NKP is ready</strong>!

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="440" role="img" aria-label="图片"><source src="img_002.mp4" type="video/mp4"></video>

### Change Key Provider

Consider the scenario where either your backup key or encryption keys have been compromised, and you’re planning to change the NKP (Native Key Provider) for the entire vSAN cluster. How should we proceed? I have generated a new NKP, so let’s proceed to update the vSAN cluster with the new NKP.

1. Navigate to the vSAN cluster.
2. Click the <strong>Configure</strong> tab.
3. Under vSAN, select <strong>Services</strong> and click the Data-In-Transit Encryption <strong>Edit</strong>.
4. In the Key Provider settings, select the new Key Provider from the drop-down menu and click <strong>Apply</strong>.
5. This will push new information to every host in the vSAN cluster and the vSAN cluster will be updated with the new Key Provider.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="440" role="img" aria-label="图片"><source src="img_003.mp4" type="video/mp4"></video>

### Data-In-Transit encryption

<strong>Data-in-Transit</strong> encryption encrypts all vSAN traffic in transit across hosts. it uses symmetric keys that are generated dynamically and shared between hosts. Hosts dynamically generate an encryption key when they establish a connection, and they use the key to encrypt all traffic between the hosts.

1. To enable or disable this feature, navigate to an existing cluster.
2. Click the <strong>Configure</strong> tab.
3. Under vSAN, select <strong>Services</strong> and click the Data-In-Transit Encryption <strong>Edit</strong>button.
4. Click to enable <strong>Data-In-Transit encryption</strong>, and select a rekey interval.
5. Click <strong>Apply</strong>.

![图片](img_004.webp)

### Deep and Shallow Rekey Procedure

You can generate new encryption keys including KEK and DEK for Data-At-Rest encryption in case a key expires or becomes compromised. When you want to generate only KEK, it is called <strong>Shallow Rekey</strong>. However, when you want to change both KEK and DEK, it is called <strong>Deep Rekey</strong>.

During a <strong>Shallow Rekey,</strong> a new <strong>KEK</strong>is generated, and all hosts in the vSAN cluster receive the new KEK from the Key Provider. The hosts’ DEKs are then re-encrypted with the new KEK. During a <strong>Deep Rekey</strong>, a new <strong>KEK</strong>and <strong>DEKs</strong> are generated, and all data is re-encrypted using the new keys. Let’s perform a Shallow Rekey or genererate a new KEK:

1. Navigate to the vSAN cluster.
2. Click the <strong>Configure</strong> tab.
3. Under vSAN, select <strong>Services</strong> and click the “<strong>Generate New Encryption Keys</strong>“button.
4. Click “<strong>Generate”</strong>to do a <strong>Shallow Rekey</strong>.
5. Select the first check box to perform a <strong>Deep Rekey</strong>. (It is not supported in vSAN 8 U1)
6. As you see in “<strong>Recent Tasks”</strong> section, vCenter generates a new KEK and pushes it to all hosts in the vSAN cluster.

<video class="article-gif" autoplay loop muted playsinline preload="metadata" width="800" height="448" role="img" aria-label="图片"><source src="img_005.mp4" type="video/mp4"></video>

> A <strong>Deep Rekey</strong> operation for vSAN ESA is only available in vSAN 8 U2 and newer, Since this test lab is running vSAN 8 U1, I plan to upgrde this environment. Once the upgrade is complete, I will return to update this post accordingly.

I hope this is informative for you.

### References

https://core.vmware.com/resource/vsan-encryption-services

https://core.vmware.com/blog/cluster-level-encryption-vsan-express-storage-architecture

[https://core.vmware.com/resource/vsan-frequently-asked-questions-faq](https://core.vmware.com/resource/vsan-frequently-asked-questions-faq#section1)

https://docs.vmware.com/en/VMware-vSphere/8.0/vsan-administration/GUID-F3B2714F-3406-48E7-AC2D-3677355C94D3.html
