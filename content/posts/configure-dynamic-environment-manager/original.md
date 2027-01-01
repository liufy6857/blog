---
title: "Configure Dynamic Environment Manager"
date: 2022-12-11
source_url: "https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/"
source_name: "Yahya Zahedi"
source_lang: "en"
---

User profiles are an important part of desktops that should be considered in a virtual desktop infrastructure. A user profile consists of user-specific settings (desktop shortcuts, background, app settings) that are unique to a specific user so that every user gets his familiar environment when logging in to a desktop.

This is especially important if the user has more than one type of desktop, such as session-based and desktop-based, because the user will get a new profile for each of them, or in a situation where you are using a floating assignment pool, the user gets a new desktop each time they log in.

VMware offers integrated user profile management with Dynamic Enviroment Manager. [VMware Dynamic Environment Manager](https://www.vmware.com/products/dynamic-environment-manager.html) (formerly known as <em>User Environment Manager</em>) combines the ease of managing application and persona settings with providing end users a personalized desktop experience across any virtual, physical, and cloud-based Windows desktop environment. The main features of Dynamic Enviroment Manager (DEM) are as follows:

- Provide consistent & personal desktop experiences
- Simplify profile management
- Accelerate desktop & app delivery
- Improved login times

## <strong>Horizon 8</strong> <strong>Series:</strong>

- [Overview Horizon](https://blog.yahyazahedi.com/2022/11/13/vmware-horizon-8-2209-installation-guide/)
- [Install Horizon Connection Server](https://blog.yahyazahedi.com/2022/11/14/install-horizon-connection-server/)
- [Horizon Initial Configuration](https://blog.yahyazahedi.com/2022/11/15/horizon-initial-configuration/)
- [Deploy an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/)
- [Deploying Published Desktops and Applications](https://blog.yahyazahedi.com/2022/11/29/deploying-published-desktops-and-applications/)
- [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)
- <strong>[Configure Dynamic Environment Manager](https://blog.yahyazahedi.com/2022/12/11/configure-dynamic-environment-manager/)</strong>
- [Deploy and Configure Unified Access Gateway](https://blog.yahyazahedi.com/2022/12/19/deploy-and-configure-unified-access-gateway/)
- [Configure Workspace ONE Access – Part 1](https://blog.yahyazahedi.com/2022/12/22/configure-workspace-one-access-part-1/)
- [Configure Workspace ONE Access – Part 2](https://blog.yahyazahedi.com/2022/12/30/configure-workspace-one-access-part-2/)
- [Configure Workspace ONE Access – Part 3](https://blog.yahyazahedi.com/2023/01/13/configure-workspace-one-access-part-3/)

In this post, I’ll show you the general configuration and deployment tasks for VMware Dynamic Environment Manager. In short, this configuration includes the following tasks:

- Create Share Folders
- Install Dynamic Environment Manager Agent
- Install Dynamic Environment Manager Console
- Group Policy Settings
- Dynamic Environment Manager Configurations
- Test User Personalization

## Create Shared Folders

DEM uses two share folders to store configurations and user data. The <strong>configuration shared folder</strong> contains policy configuration data and is updated by administrators. <strong>Profile archives shared</strong> <strong>folder</strong>is used to store and maintain custom user settings and log files, which are ZIP files. DEM reads personal user settings from the profile archives when a user logs in to the environment and writes the modified settings when the user logs out.

To shorten the login time, it is recommended to redirect some folders such as Documents, Downloads, and Desktop to a shared folder (<strong>Folder Redirection</strong>). So, when DEM reads the ZIP files from the shared profile archives, it takes less time to load the user’s profile when the user logs in to his desktop. So for this purpose <strong>3 shared folders</strong> with the following NTFS and share permissions for each folder are needed.

- <strong>Configuration Share</strong> (DEMConfig)
  - NTFS permissions
    - Horizon Admins = Full Control
    - Horizon Users = Read
    - Domain Computers = Read
  - Share permissions
    - Everyone = Full Control
- <strong>Profile Archives Share</strong> (DEMProfile)
  - NTFS permissions
    - Horizon Admins = Full Control
    - Horizon Users = Read/Execute, Create Folders – this folder only
    - Creator Owner = Full Control
  - Share permissions
    - Everyone = Full Control
- <strong>Folder Redirection Share</strong> (FolderRedirection)
  - NTFS permissions
    - Admins = Full Control
    - Domain Users = Read/Execute, Create Folders – this folder only
    - Creator Owner = Full Control
  - Share permissions
    - Everyone = Full Control

1- On the server acting as File Server, create three folders and name them <strong>DEMConfig</strong>, <strong>DEMProfile,</strong>and <strong>FolderRedirection</strong>.

> Since the procedure is the same, I’ll only follow the step-by-step instructions for one folder, and the other two shared folders can be created in the same way, but with different permissions.

2- Right-click on the folder <strong>DEMConfig</strong> and select <strong>Properties</strong>.

![图片](img_001.webp)

3- Under <strong>Sharing</strong> tab, select <strong>Advanced Sharing</strong> and check the “<strong>Share this folder</strong>” box and click on the <strong>Permissions</strong>button.

![图片](img_002.webp)

4- Give <strong>Everyone</strong> full control and Click OK.

![图片](img_003.webp)

5- In the <strong>Properties</strong>window, on the <strong>Security</strong>tab, click the <strong>Advanced</strong>button to set NTFS permissions. Inheritance is enabled by default, disable it by clicking <strong>Disable inheritance</strong> and then remove unnecessary permissions.

![图片](img_004.webp)

6- Add the required permissions based on the above information for the particular folder. For example, Horizon users must have read permissions for DEMCOnfig. Click <strong>Add</strong>and then click <strong>Select a principal</strong> to select Horizon users, set the required permissions (Read) and click <strong>OK</strong>.

![图片](img_005.webp)

7- Follow the same steps for the other two folders, and you should end up with these three shared folders on your file server.

![图片](img_006.webp)

## Install DEM Agent

VMware Dynamic Environment Manager is available in <strong>Standard</strong>and <strong>Enterprise</strong>editions. The <strong>Standard</strong>edition provides a subset of the options available in the <strong>Enterprise</strong>edition, and the <strong>Computing Environment</strong> and <strong>Application Migration</strong> settings are also not available in <strong>Standard</strong>edition. DEM Enterprise Edition is the full-featured version of VMware Dynamic Environment Manager. In the following figure, you can see the DEM management console in the <strong>Standard</strong>and <strong>Enterprise</strong> versions.

![图片](img_007.webp)

As you can see, for the Standard Edition the <strong>Computer Environment</strong> and <strong>Application Migration</strong> ribbons are not available and the options are also limited compared to the Enterprise Edition. In this post, I will install the Enterprise version, let’s go!

1- Download the installer file from the [Download VMware Dynamic Enviroment Manager](https://customerconnect.vmware.com/downloads/info/slug/desktop_end_user_computing/vmware_dynamic_environment_manager/2209) page and extract the file and <strong>power on</strong> the Golden Image (virtual machine).

![图片](img_008.webp)

2- Copy the <strong>x86</strong> or <strong>x64</strong>installation file depending on the operating system’s architecture to your Golden Image. My Golden Image is Windows 11 64-bit, so I need to install VMware Dynamic Environment Manager 2209 10.7 <strong>x64</strong>.msi.

3- Run the installer and click <strong>Next</strong>.

4- Read and accept the <strong>End User License Agreement</strong> and click <strong>Next</strong>.

5- Accept the default destination folder and click <strong>Next</strong>.

![图片](img_009.webp)

6- On <strong>Choose Setup Type</strong> page, click the<strong>Typical</strong>button which contains the VMware Dynamic Environment <strong>Manager FlexEngine</strong>, <strong>Application Migration</strong>, and <strong>Self-Support</strong> tool. It contains all the functions except the <strong>Management Console</strong>, which is not needed by desktop users.

![图片](img_010.webp)

> The Dynamic Environment Manager agent (<strong>FlexEngine</strong>) reads the centralized configuration file, applies settings, and saves those user settings that end users are allowed to control.

7- Click<strong>Install</strong>, and after the installation is complete, click <strong>Finish</strong>.

![图片](img_011.webp)

8- Shut down the Golden Image and take a <strong>Snapshot</strong>from it.

9- Update the desktop pool with the new version of Golden Image that includes DEM Agent. The following link shows you how to update the desktop with the new Snapshot.

> [Update an Instant-Clone Desktop Pool](https://blog.yahyazahedi.com/2022/11/30/update-an-instant-clone-desktop-pool/)

## Install DEM Management Console

You can use the <strong>Management Console</strong> to manage personalization and application configuration settings for end users. It can be installed on any supported Windows desktop or server that has access to the shared configuration folder (<strong>DEMConfig</strong>).

1- Copy the installation file <strong>“VMware Dynamic Environment Manager 2209 10.7 x64.msi”</strong> to the destination server or desktop that acts as the administration.

2- Run the installer and click <strong>Next</strong>.

3- Read and accept the <strong>End User License Agreement</strong> and click <strong>Next</strong>.

4- Accept the default destination folder and click <strong>Next</strong>.

5- On <strong>Choose Setup Type</strong> page, click the<strong>Custom</strong>button.

![图片](img_012.webp)

6- Deselect <strong>VMware DEM FlexEngine</strong> and select <strong>VMware DEM Management Console</strong> to install and click <strong>Next</strong>.

![图片](img_013.webp)

7- Click<strong>Install</strong>, and after the installation is complete, click <strong>Finish</strong>.

## Group Policy Settings

After installing the <strong>Dynamic Environment Manager agent (FlexEngine)</strong> on desktops, you must configure it to run during Windows logon and logoff operations and read the centralized configuration file, apply settings, and save the user settings.

<strong>FlexEngine</strong>runs during Windows logon to get all the settings for the client device and apply them as soon as the user logs in. During Windows logoff, FlexEngine runs to save all the settings for the client device to the profile archives share. Let’s configure this agent!

1- I extracted the <strong>Dynamic Environment Manager ZIP file</strong> in the last step to install DEM Agent and Management Console. In the same folder, there is a sub-folder called “<strong>Administrative Templates (ADMX)</strong>” which contains group policy templates for DEM.

![图片](img_008.webp)

2- Copy all the ADMX files from the <strong>Administrative Templates (ADMX)</strong> folder to the Sysvol share on your <strong>Domain Controller</strong>. The path is: “`\\`FQDN of Domain`\SYSVOL\<domain-name>\Policies\PolicyDefinitions`“.

![图片](img_014.webp)

As you can see the folder “`PolicyDefinitions`” is not exist because the <strong>Group Policy Object (GPO) Central Store</strong> is not created by default in Active Directory, so if you don’t have a <strong>Central Store</strong> like me, copy the ADMX files to this location on the domain controller: “<em>C:\Windows\PolicyDefinitions</em>“.

![图片](img_015.webp)

3- After that, If you open a <strong>GPO</strong>, you can see the new policy settings for <strong>VMware DEM</strong> under <strong>User Configuration</strong>.

![图片](img_016.webp)

4- Create a new policy and configure the appropriate settings so <strong>DEM Agents</strong> can retrieve and apply their settings. Open Group Policy Management by navigating to the <strong>Start menu, Windows Administrative Tools</strong>, and then select <strong>Group Policy Management</strong>.

![图片](img_017.webp)

5- Right-click the desired OU and then select “<strong>Create a GPO in this domain, and Link it here</strong>” to create a new GPO and link it to this OU.

> It is recommended to create at least one GPO for computer settings and one GPO for user settings.https://support.globalsign.com/application/files/5515/8313/5535/picture_2.jpg

![图片](img_018.webp)

6- Give the new GPO a meaningful name and click <strong>OK</strong>. I have called them <strong>DEM Computer Settings</strong> and <strong>DEM User Settings</strong>.

![图片](img_019.webp)

7- Now you have two GPOs to which you can apply computer settings and user settings respectively. Right-click the “<strong>DEM Computer Settings</strong>” and click <strong>Edit</strong>.

![图片](img_020.webp)

8- Navigate to <strong>Computer Configuration, Policies, Administrative Templates, System, and Logon.</strong> Configure the following policy settings to ensure that the DEM agent (FlexEnginge) runs completely during each login. The reset configurations are user configurations and you can close this policy.

![图片](img_021.webp)

9- Now edit “<strong><strong>DEM User Settings</strong></strong>” and navigate to <strong><strong>User</strong>Configuration, Policies, Administrative Templates, <strong>VMware DEM</strong>, and <strong>FlexEngine</strong>.</strong> Double-click <strong>Flex config files</strong>. Enter the path of the shared folder that was created for <strong>DEM configuration</strong> and add “<strong>\General</strong>” to the end of the path. For this example, the path is `\\FS01.vmware.local\DEMConfig\General`.

![图片](img_022.webp)

10- Double-click the “<strong>Run FlexEngine at logon and logoff”</strong> policy setting and enable the policy to run FlexEngine at logon and logoff.

![图片](img_023.webp)

11- Double-click the “<strong><strong>FlexEngine logging</strong>“</strong> policy setting and set the policy to collect logs. Enter the path of the shared folder that was created for the <strong>DEM profile</strong> and add “<strong>%username%\Logs\FlexEngine.log</strong>” to the end of the path so that a unique subfolder will be created for each user and inside this user profile folder, a log folder is automatically created for each user. For this example, the path is <em>\\fs01.vmware.local\DEMProfiles\%username%\Logs\FlexEngine.log</em>

For the log level, it is recommended to use the <strong>default settings</strong> unless you actually need to troubleshoot something.

![图片](img_024.webp)

12- Double-click the “<strong><strong>Paths unavailable at logon</strong>“</strong> policy setting and set the policy that determines DEM’s behavior when the path to the configuration files or profile archives is unavailable at login. You can enter your custom messages to be displayed when it happens.

![图片](img_025.webp)

13- Double-click the “<strong><strong>Profile archive backups</strong>“</strong> policy setting and set the policy to configure the backup location for profile archives. I enter the path of the shared folder that I created for the DEM profile and add “<strong>%username%\Backups</strong>” to the end of the path. A backup folder is automatically created for each user under their profiles. For this example, the path is <em>\\fs01.vmware.local\DEMProfiles\%username%\Backups</em>

![图片](img_026.webp)

14- Double-click the “<strong><strong>Profile archive</strong>“</strong> policy setting and enter the path of the shared folder created for the DEM profile and add “<strong><strong>%username%\Archives</strong></strong>” to the end of the path so that the Archives folder is automatically created for each user under their profiles. For this example, the path is <em>\\fs01.vmware.local\DEMProfiles\%username%\Archives</em>

![图片](img_027.webp)

These were the necessary configurations to get DEM Agent running, but there are many settings that you can customize depending on your environment and design plan.

## Dynamic Environment Manager Configurations

DEM does not manage Windows applications or environment settings by default. You must initialize it to specify which applications and settings it should manage. To perform an initial configuration of Dynamic Environment Manager, do the following

1- Launch the <strong>Management Console</strong> from the Start Menu in the <strong>VMware DEM</strong> folder.

![图片](img_028.webp)

2- The first time, you are prompted to enter the path to the DEM configuration shared folder and click <strong>OK</strong>.

![图片](img_029.webp)

3- Leave the settings as default and click <strong>OK</strong>.

![图片](img_030.webp)

4- In the <strong>Personalization</strong> tab, click <strong>Easy Start</strong> and select the version of Microsoft Office that is installed on the desktop pool.

![图片](img_031.webp)

5- Click <strong>OK</strong> when configuration items have been installed successfully.

![图片](img_032.webp)

6- In the left pane, under <strong>General</strong>, there are <strong>Applications</strong> whose settings you can customize. Check the default settings and make the changes you want.

![图片](img_033.webp)

7- Navigate to the <strong>User Environment</strong> tab and right-click on <strong>Folder Redirection</strong> and select the only available option!

![图片](img_034.webp)

8- Specify the<strong>Name</strong> and <strong>Remote path</strong>, the path of the shared folder that was created for folder redirection, and add “\<strong>%username%</strong>” to the end of the path so that a unique subfolder will be created for each user. For this example, the path is <em>\\fs01.vmware.local\FolderRedirection\%username%</em>. Select the folders you want to redirect to the shared folder and click <strong>Save</strong>.

![图片](img_035.webp)

> For performance reasons, it is not recommended to redirect folders such as <strong>AppData</strong>and the <strong>Programs Menu</strong>.

End users can now switch between devices or desktops while preserving custom application settings and Windows personalization settings. When a user logs in to a desktop, DEM reads the profile archive file for the user profile and configures the desktop based on that file so that settings are preserved across sessions.

## Test User Personalization

As I mentioned in this [post](https://blog.yahyazahedi.com/2022/11/20/deploy-an-instant-clone-desktop-pool/) when you have a floating desktop pool, users get a random desktop every time they log in, so users do not use the same virtual desktop for subsequent logins. In this exercise, I will log in to a desktop, save some files, change some application settings, log out, and then log in again and verify that the settings have persisted across sessions.

1- Use Horizon Client to log in to the Horizon desktop with an entitled user.

2- Create some files and make some personal changes on your desktop, for example, I changed the theme of my desktop and created a file in Desktop. As you can see I logged in to the virtual machine “<strong>WIN11-IC3</strong>“.

![图片](img_036.webp)

3- I logged out of this session and connected to the desktop again. Since I am using a floating desktop pool, It assigned me a new virtual machine “<strong>WIN11-IC1</strong>“, but as I expected my files and changes are preserved.

![图片](img_037.webp)

I hope this is informative for you. If you have any questions, please do not hesitate to contact me.
