---
title: "vSphere 使用Lifecycle Manager升级ESXI报错处理"
date: 2025-03-01T09:48:00+08:00
categories:
  - "virtualization"
tags: ["VMware", "vSphere", "ESXi", "Lifecycle Manager", "排错"]
---
> 背景：需要将ESXI7.0版本升级到ESXI8.0版本，不想通过IDRAC或者U盘升级，找到的方案说Lifecycle Manager可以升级，但是在升级中出现了一个警告，特记录处理步骤

## 1.异常报错信息

```text
详细信息：
升级中包含具有缺少依赖项的 VIB:
MEL_bootbank_mft_4.25.0.703-0
MEL_bootbank_nmst_4.25.0.703-1OEM.703.0.0.18644231
MIS_bootbank_ssacli2_6.30.8.0-7.0.0.15525992.oem
QLC_bootbank_qedf_2.74.1.0-1OEM.700.1.0.15843807
QLC_bootbank_qedi_2.74.1.0-1OEM.700.1.0.15843807
MEL_bootbank_mft-oem_4.25.0.703-0

请移除 VIB，或者使用 Image Builder 创建包含缺少的依赖项的自定义升级 ISO 映像，然后重新尝试升级。
```

## 2.登录esxi查看VIB

```bash
[root@esx04:~] esxcli software vib list
Name                           Version                               Vendor  Acceptance Level  Install Date
-----------------------------  ------------------------------------  ------  ----------------  ------------
bnxtnet                        228.0.116.0-1OEM.700.1.0.15843807     BCM     VMwareCertified   2024-06-18
bnxtroce                       228.0.116.0-1OEM.700.1.0.15843807     BCM     VMwareCertified   2024-06-18
lsi-mr3                        7.726.02.00-1OEM.700.1.0.15843807     BCM     VMwareCertified   2024-06-18
lpfc                           14.2.567.0-1OEM.700.1.0.15843807      EMU     VMwareCertified   2024-06-18
amsd                           701.11.10.0.4-1OEM.701.0.0.16850804   HPE     VMwareAccepted    2024-06-18
amsdv                          701.11.6.0.3-1OEM.701.0.0.16850804    HPE     VMwareAccepted    2024-06-18
fc-enablement                  700.3.9.0.4-1OEM.700.1.0.15843807     HPE     PartnerSupported  2024-06-18
hpe-upgrade                    901.1.4.9-1OEM.700.1.0.15843807       HPE     PartnerSupported  2024-06-18
ilo                            700.10.8.2.2-1OEM.700.1.0.15843807    HPE     PartnerSupported  2024-06-18
ilorest                        700.4.9.0.0.3-15843807                HPE     PartnerSupported  2024-06-18
sut                            701.5.0.0.16-1OEM.701.0.0.16850804    HPE     VMwareAccepted    2024-06-18
vnic-enablement                700.2.10.10-1OEM.700.1.0.15843807     HPE     PartnerSupported  2024-06-18
i40en                          2.5.2.0-1OEM.700.1.0.15843807         INT     VMwareCertified   2024-06-18
iavmd                          3.5.1.1002-1OEM.700.1.0.15843807      INT     VMwareCertified   2024-06-18
icen                           1.12.5.0-1OEM.702.0.0.17630552        INT     VMwareCertified   2024-06-18
igbn                           1.11.2.0-1OEM.700.1.0.15843807        INT     VMwareCertified   2024-06-18
ixgben                         1.15.1.0-1OEM.700.1.0.15843807        INT     VMwareCertified   2024-06-18
mft-oem                        4.25.0.703-0                          MEL     PartnerSupported  2024-06-18
mft                            4.25.0.703-0                          MEL     PartnerSupported  2024-06-18
nmlx4-core                     3.19.70.2001-1OEM.700.1.0.15843807    MEL     VMwareCertified   2024-06-18
nmlx4-en                       3.19.70.2001-1OEM.700.1.0.15843807    MEL     VMwareCertified   2024-06-18
nmlx4-rdma                     3.19.70.2001-1OEM.700.1.0.15843807    MEL     VMwareCertified   2024-06-18
nmlx5-core                     4.22.73.1004-1OEM.703.0.0.18644231    MEL     VMwareCertified   2024-06-18
nmlx5-rdma                     4.22.73.1004-1OEM.703.0.0.18644231    MEL     VMwareCertified   2024-06-18
nmst                           4.25.0.703-1OEM.703.0.0.18644231      MEL     PartnerSupported  2024-06-18
smartpqi                       70.4600.0.115-1OEM.700.1.0.15843807   MIS     VMwareCertified   2024-06-18
ssacli2                        6.30.8.0-7.0.0.15525992.oem           MIS     PartnerSupported  2024-06-18
qlnativefc                     5.3.82.0-1OEM.703.0.0.18644231        MVL     VMwareCertified   2024-06-18
ionic-en                       18.0.12-1OEM.700.1.0.15843807         PEN     VMwareCertified   2024-06-18
qcnic                          2.0.66.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
qedentv                        3.70.52.0-1OEM.700.1.0.15843807       QLC     VMwareCertified   2024-06-18
qedf                           2.74.1.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
qedi                           2.74.1.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
qedrntv                        3.70.50.0-1OEM.700.1.0.15843807       QLC     VMwareCertified   2024-06-18
qfle3                          1.4.46.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
qfle3f                         2.1.33.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
qfle3i                         2.1.14.0-1OEM.700.1.0.15843807        QLC     VMwareCertified   2024-06-18
atlantic                       1.0.3.0-8vmw.703.0.20.19193900        VMW     VMwareCertified   2024-06-18
brcmfcoe                       12.0.1500.2-3vmw.703.0.20.19193900    VMW     VMwareCertified   2024-06-18
elxiscsi                       12.0.1200.0-9vmw.703.0.20.19193900    VMW     VMwareCertified   2024-06-18
elxnet                         12.0.1250.0-5vmw.703.0.20.19193900    VMW     VMwareCertified   2024-06-18
irdman                         1.3.1.22-1vmw.703.0.50.20036589       VMW     VMwareCertified   2024-06-18
iser                           1.1.0.1-1vmw.703.0.50.20036589        VMW     VMwareCertified   2024-06-18
lpnic                          11.4.62.0-1vmw.703.0.20.19193900      VMW     VMwareCertified   2024-06-18
lsi-msgpt2                     20.00.06.00-4vmw.703.0.20.19193900    VMW     VMwareCertified   2024-06-18
lsi-msgpt35                    19.00.02.00-1vmw.703.0.20.19193900    VMW     VMwareCertified   2024-06-18
lsi-msgpt3                     17.00.12.00-2vmw.703.0.105.22348816   VMW     VMwareCertified   2024-06-18
mtip32xx-native                3.9.8-1vmw.703.0.20.19193900          VMW     VMwareCertified   2024-06-18
ne1000                         0.9.0-1vmw.703.0.50.20036589          VMW     VMwareCertified   2024-06-18
nenic                          1.0.33.0-1vmw.703.0.20.19193900       VMW     VMwareCertified   2024-06-18
nfnic                          4.0.0.70-1vmw.703.0.20.19193900       VMW     VMwareCertified   2024-06-18
nhpsa                          70.0051.0.100-4vmw.703.0.20.19193900  VMW     VMwareCertified   2024-06-18
ntg3                           4.1.9.0-5vmw.703.0.90.21686933        VMW     VMwareCertified   2024-06-18
nvme-pcie                      1.2.3.16-3vmw.703.0.105.22348816      VMW     VMwareCertified   2024-06-18
nvmerdma                       1.0.3.5-1vmw.703.0.20.19193900        VMW     VMwareCertified   2024-06-18
nvmetcp                        1.0.0.3-1vmw.703.0.125.23794027       VMW     VMwareCertified   2024-06-18
nvmxnet3-ens                   2.0.0.22-1vmw.703.0.20.19193900       VMW     VMwareCertified   2024-06-18
nvmxnet3                       2.0.0.30-1vmw.703.0.20.19193900       VMW     VMwareCertified   2024-06-18
pvscsi                         0.1-4vmw.703.0.20.19193900            VMW     VMwareCertified   2024-06-18
qflge                          1.1.0.11-1vmw.703.0.20.19193900       VMW     VMwareCertified   2024-06-18
rste                           2.0.2.0088-7vmw.703.0.20.19193900     VMW     VMwareCertified   2024-06-18
sfvmk                          2.4.0.2010-6vmw.703.0.20.19193900     VMW     VMwareCertified   2024-06-18
vmkata                         0.1-1vmw.703.0.20.19193900            VMW     VMwareCertified   2024-06-18
vmkfcoe                        1.0.0.2-1vmw.703.0.20.19193900        VMW     VMwareCertified   2024-06-18
vmkusb                         0.1-8vmw.703.0.85.21424296            VMW     VMwareCertified   2024-06-18
vmw-ahci                       2.0.11-3vmw.703.0.125.23794027        VMW     VMwareCertified   2024-06-18
bmcal                          7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
cpu-microcode                  7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
crx                            7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
elx-esx-libelxima.so           12.0.1200.0-4vmw.703.0.20.19193900    VMware  VMwareCertified   2024-06-18
esx-base                       7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
esx-dvfilter-generic-fastpath  7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
esx-ui                         2.13.2-22721163                       VMware  VMwareCertified   2024-06-18
esx-update                     7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
esx-xserver                    7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
esxio-combiner                 7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
gc                             7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
loadesx                        7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
lsuv2-hpv2-hpsa-plugin         1.0.0-3vmw.703.0.20.19193900          VMware  VMwareCertified   2024-06-18
lsuv2-intelv2-nvme-vmd-plugin  2.7.2173-1vmw.703.0.20.19193900       VMware  VMwareCertified   2024-06-18
lsuv2-lsiv2-drivers-plugin     1.0.0-12vmw.703.0.50.20036589         VMware  VMwareCertified   2024-06-18
lsuv2-nvme-pcie-plugin         1.0.0-1vmw.703.0.20.19193900          VMware  VMwareCertified   2024-06-18
lsuv2-oem-dell-plugin          1.0.0-1vmw.703.0.20.19193900          VMware  VMwareCertified   2024-06-18
lsuv2-oem-hp-plugin            1.0.0-1vmw.703.0.20.19193900          VMware  VMwareCertified   2024-06-18
lsuv2-oem-lenovo-plugin        1.0.0-1vmw.703.0.20.19193900          VMware  VMwareCertified   2024-06-18
lsuv2-smartpqiv2-plugin        1.0.0-9vmw.703.0.105.22348816         VMware  VMwareCertified   2024-06-18
native-misc-drivers            7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
trx                            7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
vdfs                           7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
vmware-esx-esxcli-nvme-plugin  1.2.0.44-1vmw.703.0.20.19193900       VMware  VMwareCertified   2024-06-18
vmware-fdm                     8.0.2-1.23504390                      VMware  VMwareCertified   2025-02-08
vsan                           7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
vsanhealth                     7.0.3-0.125.23794027                  VMware  VMwareCertified   2024-06-18
tools-light                    12.3.5.22544099-23794019              VMware  VMwareCertified   2024-06-18
[root@esx04:~] 
```

## 3.卸载冲突的VIB

```bash
esxcli software vib remove -n mft-oem
esxcli software vib remove -n mft
esxcli software vib remove -n nmst
esxcli software vib remove -n ssacli2
esxcli software vib remove -n qedf
esxcli software vib remove -n qedi
```

## 4.完成ESXI升级

![图片](img_001.webp)
