---
title: "vCenter Server启动停止服务"
date: 2025-11-07T10:05:43
lastmod: 2025-11-07T13:47:10
categories:
  - "virtualization"
tags: ["虚拟化", "vcsa", "服务"]
params:
  original_url: "https://omom.cc:4433/?p=4398"
aliases:
  - "/posts/vcenter-server启动停止服务/"
---
```bash
List vCenter Server Appliance services:
Using the vCenter Server Appliance Management Interface (VAMI):
Log into the vCenter Appliance Management Interface (VAMI) as root: https://&lt;vCenter_FQDN_or_IP_ADDRESS&gt;:5480
Go to Services
Using the command-line:
SSH as root or access console session to the vCenter server

Via service-control command:
List the vCenter Server Appliance services:

# service-control --list 

View the current status of the vCenter Server Appliance services:

# service-control --status --all

Via vmon-cli command:
List the vCenter Server Appliance services:

# service-control --list 

View the current status of the vCenter Server Appliance services:

# service-control --status ALL

Stop, Start and Restart vCenter Appliance services:

Using the vCenter Server Appliance Management Interface (VAMI):
Log into the vCenter Appliance Management Interface (VAMI) as root: https://&lt;vCenter_FQDN_or_IP_ADDRESS&gt;:5480

Go to Services
Select the service and click Start, Stop or Restart
Using the command-line:
SSH as root or access console session to the vCenter server

Via service-control command:
Start, stop, or a specific service:

# service-control --start &lt;servicename&gt;
# service-control --stop &lt;servicename&gt;

Start or stop all services using the following commands:

service-control --start --all 
service-control --stop --all

Note: To restart all services, first stop then start all the services: 

# service-control --stop --all &amp;&amp; service-control --start --all
```
