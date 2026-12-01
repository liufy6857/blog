---
title: "vCPU和pCPU比率"
date: 2023-08-21T15:55:55
lastmod: 2023-08-21T16:00:10
categories:
  - "virtualization"
tags: ["虚拟化", "CPU", "esxi", "pcpu", "vcpu"]
params:
  original_url: "https://omom.cc:4433/?p=3018"
aliases:
  - "/posts/vcpu和pcpu比率/"
---
**From official doc VMware:**

the following  vcpu:pcpu  ratios can be considered a good starting point for a design:
1. 1:1 to 3:1 is not typically an issue
2. With 3:1 to 5:1, you might begin to see performance degradation
3. 6:1 or greater is often going to cause a significant problem for VM performance
I have found this script in VMware Community Site:
```powershell
Foreach($esx in Get-VMHost){
    $vCPU = Get-VM -Location $esx | Measure-Object -Property NumCpu -Sum | select -ExpandProperty Sum
    $esx | Select Name,@{N=‘pCPU’;E={$_.NumCpu}},
        @{N=‘vCPU’;E={$vCPU}},
        @{N=‘Ratio’;E={[math]::Round($vCPU/$_.NumCpu,1)}}
}
```

Output is:

|Name   |  pCPU | vCPU | Ratio |
| ------------ | --------|---|---- |
| phesx01.pre.lab  | 16  |26|1.6|
