---
title: "VMware Cloud Foundation 4.2 Offline Bundle"
date: 2021-01-25
source_url: "https://www.vjonathan.com/post/vmware-cloud-foundation-offline-bundle-4.x/"
source_name: "vJonathan"
source_lang: "en"
---

### Updated blog post on 6-7-2022

Please [click here](https://www.vjonathan.com/post/vmware-cloud-foundation-offline-bundle/#uploading-and-importing-the-offline-bundles-on-the-sddc-manager) to see the new blog post that covers the new changes in the lcm-tool.

This blog post currently goes over how to use markerfile to download VCF bundle upgrades. With new LCM Tools that launched VCF 4.4.1 this process is no longer necessary.

### Updated blog post on 3-4-2022 to include VMware Cloud Foundation 4.4 changes

---

> While upgrading enviroments from 4.3 to 4.4 and deploying new VMware Cloud Foundation 4.4 enviroments. I found that “lcm-tools” was no longer bundled inside the SDDC Manager Appliance. After doing some research I noticed the [VMware Doc for the offline bundle process had changed when going to version 4.4.](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.4/vcf-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html).

Recently I was assigined to a project within my company to deploy VMware Cloud Foundation 4.x within one of our dark sites. The team started researching updating VMware Cloud Foundation when deployed within dark site. We came across [VMware doc](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.1/vcf-41-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html) that went over the process. Over the weekend I decided to deploy [nested VMware Cloud Foudation within my home lab](https://blogs.vmware.com/cloud-foundation/2020/01/31/deep-dive-into-vmware-cloud-foundation-part-1-building-a-nested-lab/) using Intel NUCs. Another blog post will go over in detail on how to deploy nested VMware Cloud Foundation on Intel NUCs.

This walkthrough will go over how to download lcm-tools, manifest file, and offline bundles needed to upgrade your dark site/disconnected VMware Cloud Foundation enviroment.

## Prerequisites

---

You will need the following before continuing:

- VMware Customer Connect account with an entitlement for VMware Cloud Foundation.
- A endpoint (Linux or Windows) that has internet connectivity.
  - For this demo, I will be using a Windows workstation.
- Java Runtime Environment Installed
  - Can be downloaded [here](https://www.java.com/en/download/manual.jsp)
- WinSCP Installed
  - Can be downloaded [here](https://winscp.net/eng/index.php)
- To upload the manifest file from a Windows computer, you must have OpenSSL installed and configured.
- A process worked out with the security team in order to bring JSON and MD5 outside of your enviroment.

## Uploading the Bundle Transfer Utility to SDDC Manager

---

### Download the Bundle Transfer Utility

1. Download the Bundle Transfer Utility on a computer with internet access.
  - Log in to VMware Customer Connect and browse to the Download VMware Cloud Foundation page.
  - In the Select Version field, select the version to which you are upgrading.
  - Click Drivers & Tools
  - Expand VMware Cloud Foundation Tools and click Go To Downloads.
  - Click Download Now for the Bundle Transfer Utility.

![图片](img_001.webp)

### Uploading the Bundle Transfer Utility to SDDC Manager

1. Transfer “lcm-tools-prod.tar.gz” you downloaded from step 1 to the computer with access to SDDC Manager Appliance.
2. Copy the “lcm-tools-prod.tar.gz” to SDDC Manager Appliance.

> Note: I will be using WinSCP to accomplish this task and I will be copying the “lcm-tools-prod.tar.gz” to /home/vcf/ on SDDC Manager Applaince.
>
> How to connect to SDDC Manager using WinSCP
>
> 1. Open WinSCP
> 2. Set file protocol to “SCP”
> 3. Provide the Hostname or IP to your SDDC Manager (example, sddc-manager.esx.lab)
> 4. Port Number should be 22
> 5. Username should be “vcf”
> 6. Enter the password for “vcf” and press login ![图片](img_002.webp)

![图片](img_003.webp)

1. SSH into the SDDC Manager applaince using “vcf” user account.
2. Enter “su” to switch to the root user.
3. Create the lcm-tools directory

> mkdir /opt/vmware/vcf/lcm/lcm-tools

1. Extract the “lcm-tools-prod.tar.gz” to the new “lcm-tools” directory.

> tar -xvzf /home/vcf/lcm-tools-prod.tar.gz -C /opt/vmware/vcf/lcm/lcm-tools/

![图片](img_004.webp)

1. After extracting “lcm-tools-prod.tar.gz” to the new “lcm-tools” directory will need to set the permissions.

```bash
1cd /opt/vmware/vcf/lcm/
2chown vcf_lcm:vcf -R lcm-tools
3chmod 750 -R lcm-tools
```

1. After setting permissions on the “lcm-tools” directory, “exit” the “su” user

![图片](img_005.webp)

1. Navigate to the /opt/vmware/vcf/lcm/lcm-tools/bin/ directory
2. Validate that the utility version matches the target release. Run the following command to display the utility version:

> ./lcm-bundle-transfer-util -v

![图片](img_006.webp)

## How to Generate the Marker File

---

### SSH into SDDC Manager VM

> You can either use openSSH client that is now built into Windows 10 since build 1803 or Putty

1. Use the user name “vcf” and password

![图片](img_007.webp)

1. Change directory to the following location:

> cd /opt/vmware/vcf/lcm/lcm-tools/bin

![图片](img_008.webp)

1. Run the following command to generate the marker file

> From VMware “The marker file (named markerFile) is a JSON file that contains information on the current software versions running on SDDC Manager. It also contains the bundles IDs for bundles that were downloaded before this file was generated. The markerFile.md5 contains the checksum for the markerFile.”

```fallback
1./lcm-bundle-transfer-util --generateMarker
```

If you see “Succesfully created Marker file: /home/vcf/markerFile and Marker MD5 file: /home/vcf/markerFile.md5” then generate command was executed succesfully.

![图片](img_009.webp)

### Copy the markerfile from the internal SDDC Manager VM to the external workstation with Interent Connectivity

1. Verify your in the “/home/vcf” directory after connecting to SDDC Manager via WinSCP.
2. Copy the following files to a directory you created on your workstation (Example, c:\temp\vcf-upgrade) * markerFile * markerFile.MD5

![图片](img_010.webp)

1. Copy the contents of the directory you created on the internal workstation to the external workstation with internet connectivity.

> For this demo, we are going to assume I have the lcm-tools downloaded and the marker files have been copied outside of the dark site/disconnected environment.

## Downloading the Manifest and Offline Bundles

---

### Downloading the mainfest file on the interent connected workstation

> This is a structured metadata file that contains information about the VMware product versions included in the release Bill of Materials.

1. On the workstation with interent access. Run Powershell or Command Prompt as administrator.
2. Chanage directory to the folder you copied over from the internal workstation.
3. Change directory to the “bin” folder
   ![图片](img_011.webp)
   ![图片](img_012.webp)
4. Type the following command: (Note it is case sensitive!)
   This part will require a MyVMware account that has entitlement for VMware Cloud Foundation.

```fallback
1./lcm-bundle-transfer-util --download --manifestDownload --depotUser Username
```

### Downloading offline bundle on the interent connected workstation

1. On the workstation with interent access. Run Powershell or Command Prompt as administrator.
2. Chanage directory to the folder you copied over from the internal workstation.
3. Change directory to the “bin” folder
   ![图片](img_011.webp)
   ![图片](img_012.webp)
4. Type the following command: (Note it is case sensitive!)
   This part will require a MyVMware account that has entitlement for VMware Cloud Foundation. (Note if you have VxRail –pdu or –partnerDepotUser switch would be added.)

```fallback
1.\lcm-bundle-transfer-util --download --outputDirectory C:\temp\VCF-Demo\ --depotUser 'MyVMware Account' --markerFile C:\temp\VCF-Demo\markerFile --markerMd5File C:\temp\VCF-Demo\markerFile.md5
```

1. Type in your MyVMware password
2. Verify the files and versions being downloaded
3. Type in “y” to continue
4. The tool should start downloading the files needed
   ![图片](img_013.webp)
   ![图片](img_014.webp)
   ![图片](img_015.webp)
5. You should see the following output after the download has completed.

## Uploading and Importing the mainfest file on the SDDC Manager

---

### Uploading the manifest file to SDDC Manager

1. Open WinSCP and connect to the SDDC Manager VM
2. Change directory in WinSCP

```fallback
1/home/vcf/
```

1. Copy the manifest file you downloaded into a directory (Ex. /home/vcf/) on the SDDC Manager

```fallback
1lcmManifestv1.json
```

### Importing the manifest file

1. SSH into SDDC Manager VM
2. Change directory to the following

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. Run the following command:

```fallback
1./lcm-bundle-transfer-util --update --sourceManifestDirectory Manifest-Downloaded-Directory --sddcMgrFqdn "SDDC Manager FQDN" --sddcMgrUser administrator@vsphere.local
2
```

![图片](img_016.webp)

1. Wait for the tool to validate the manifest file
2. You should see the following output when the process is completed.

![图片](img_017.webp)

### Verify manifest import within the SDDC Manager client

1. Log into SDDC Manager client using a web browser.

```fallback
1https://sddc-manager.esx.lab
```

1. Go to “Devloper Center”
2. Select “API Explorer” and “APIs for managing LCM Manifest”

![图片](img_018.webp)

1. Expand “GET” and Select “Execute”
2. Under Response select “Manifest” and review the output to verify the manifest was uploaded.

![图片](img_019.webp)

Thats it! You have succesfully imported the manifest file into SDDC manager.

## Uploading and Importing the offline bundles on the SDDC Manager

---

### Uploading the update bundle to the SDDC Manager VM

> For this demo, we are going to assume I have already copied the update bundle back into dark site environment.

1. Open WinSCP and connect to the SDDC Manager VM
2. Change directory in WinSCP

```fallback
1/nfs/vmware/vcf/nfs-mount/
```

1. Create a folder (example, VCF_Offline_Upload)
2. Copy the following contents you downloaded into new directory created on the SDDC Manager

```fallback
1  ├── bundles (Folder)
2  ├── manifests (Folder)
3  ├── tmp (folder)
4  ├── deltafileDownloaded
5  ├── deltafileDownloaded.md5
6  ├── index.v3
```

![图片](img_020.webp)

### In the SDDC Manager VM, change ownership and permissions of the uploaded bundle

1. SSH into SDDC Manager VM
2. Run the following command:

```fallback
1chmod -R 0777 /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_021.webp)

### In the SDDC Manager VM, import the update bundle

1. SSH into SDDC Manager VM
2. Change directory to the following

```fallback
1cd /opt/vmware/vcf/lcm/lcm-tools/bin
```

1. Run the following command:

```fallback
1./lcm-bundle-transfer-util -upload -bundleDirectory /nfs/vmware/vcf/nfs-mount/folderyoucreated
```

![图片](img_022.webp)

1. Wait for the tool to validate all the files. This may take awhile * Note you can see the import process if you log into the SDDC Manager mangement interface.

> Wait for all bundles to be uploaded before proceeding with the upgrade.

1. You should see the following output when the process is completed.

![图片](img_023.webp)

### Verify import within the SDDC Manager client

1. Log into SDDC Manager client using a web browser.

```fallback
1https://sddc-manager.esx.lab
```

1. Go to “Lifecyle Management” and select “Bundle Management”
   ![图片](img_024.webp)
2. You should see the applicable bundles for your environment inside Lifecyle Management. Clicking on download history will show all of the compoments that have been imported.
   ![图片](img_025.webp)
   ![图片](img_026.webp)

Thats it! You have succesfully imported offline bundles into SDDC manager.

## Sources

[Offline Bundle Download for VMware Cloud Foundation](https://docs.vmware.com/en/VMware-Cloud-Foundation/4.4/vcf-lifecycle/GUID-8FA44ACE-8F04-47DA-845E-E0863094F7B0.html)

[Deep dive into VMware Cloud Foundation – Part 1 Building a Nested Lab](https://blogs.vmware.com/cloud-foundation/2020/01/31/deep-dive-into-vmware-cloud-foundation-part-1-building-a-nested-lab/)
