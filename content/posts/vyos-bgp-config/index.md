---
title: "vyos配置bgp"
date: 2025-12-10T12:57:33
categories:
  - "network"
tags: ["网络", "BGP", "vyos"]
params:
  original_url: "https://omom.cc:4433/?p=4415"
aliases:
  - "/posts/vyos配置bgp/"
---
```bash
set interfaces ethernet eth2 mtu 9000
commit
save
set interfaces ethernet eth2 vif 100 address 100.100.100.254/24
set interfaces ethernet eth2 vif 100 description bgp100
set interfaces ethernet eth2 vif 100 mtu 9000
set interfaces ethernet eth2 vif 200 address 200.200.200.254/24
set interfaces ethernet eth2 vif 200 description bgp200
set interfaces ethernet eth2 vif 200 mtu 9000
set interfaces dummy dum01 address 1.1.1.1/24
set protocols bgp parameters router-id 1.1.1.1
set protocols bgp system-as 65001
set protocols bgp neighbor 100.100.100.1 remote-as 65000
set protocols bgp neighbor 200.200.200.1 remote-as 65000
set protocols bgp neighbor 100.100.100.1 address-family ipv4-unicast
set protocols bgp neighbor 200.200.200.1 address-family ipv4-unicast
set protocols bgp address-family ipv4-unicast redistribute connected
set protocols bgp address-family ipv4-unicast redistribute static
commit
save
exit
show bgp summary
```
