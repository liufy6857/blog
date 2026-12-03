---
title: "VID、DID、SID\/SSID、SVID都是些什么东西"
date: 2023-09-01T15:10:56
categories:
  - "virtualization"
tags: ["系统", "虚拟化", "兼容性", "硬件"]
params:
aliases:
  - "/posts/vid-did-sid-ssid-svid都是些什么东西/"
---
## VID、DID、SID/SSID、SVID 都是些什么东西

VID：全称 Vendor Identification，又称 Vendor ID，是代表发明设备的专利所有者(技术厂商)的识别码，即常说的厂商 ID，这个 ID 是 PCI-SGI 组织统一编制命名的，是唯一的厂商标识，不允许重名。例如：ATI 的 VID 是 0x1002，而 NVIDIA 的 VID 则是 0x10DE。

DID：全称 Device Identification，又称 Device ID，是针对设备本身标识的代码，即常说的设备 ID。这个 ID 标识主要区别同类设备的不同型号，一般由技术发明厂商按 PCI 规范命名，不同厂商的设备可以有重名(由于不同厂商都有唯一的 VID，因此并不会混淆

份)。例如：同样研发代号为 R350 的 ATI 9800 和 ATI 9800XT，设备 ID 却不同，分别为：0x4E48 和 0x4E4A。

SID/SSID：全称 Subsystem-Identification，又称 Sub-ID 子(次要)系统(设备)识别码，是授权被制造的设备的二次编码。和 DID 的区别是这个代码不是原技术厂商设备的代码，而是二级制造厂商代工设备的代码。有时候，如果是由技术厂商自己组织制造设备，这个编码也可以和 DID 同名。

SVID：全称 Subsystem-Vendor Identification，又称 Sub-Vendor ID 子(次要)系统厂商识别码，是由 PCI-SGI 组织认证的二级制造厂商的识别码，同样是唯一的厂商标识，不允许重名，但同一家技术厂商的 VID 和 SVID 可以重名。SID 和 SVID 代码通常放在一起，作为设备二次认证的 IDs。例如：8139 网卡的 Subsystem IDs 组合是 0x813910EC，前面的 8139 是 SID，后面的 10EC 是 SVID。

RID：全称 Revision ID，又称 Rev ID。即通常所说的版本号：REV.X.

CC：全称 Class-Code，类型代码，是区别不同类或者同类不同规格设备类型的编码。对于每一种设备如显示、声卡、SCSI、USB 设备等等都有各自的标准分类。例如：Class-Code：000c0300，代表 UHCI 类型的 USB 设备；而 Class-Code: 000c0310，则代表 OHCI 类型的 USB 设备。
