---
title: "Brocade SAN交换机porterrshow命令输出信息详细解释"
date: 2020-06-05T10:01:01
lastmod: 2021-03-01T16:38:05
categories:
  - "network"
tags: ["网络", "交换机", "存储"]
params:
aliases:
  - "/posts/brocade-san交换机porterrshow命令输出信息详细解释/"
---
`Porterrshow` 用来展示交换机上面所有端口错误统计信息，详细解释如下：

## Frame(tx/rx)

tx 代表端口发送的数据帧，rx 代表端口收到的数据帧。

## Enc_in

8b/10b 或者 64b/6bb 数据帧帧内编码错误。在正常情况下 20 分钟会出现一次这个报错，交换机端口（offline/online）会产生这个错误。

## Crc_err

数据帧 CRC 校验错误。根据实际统计，如果 crc_err 和 enc_out 同时出现，通常代表 GBIC/SFP 有硬件问题。

## Crc_g_eof

数据帧 CRC 校验错误，但是数据帧 EOF 是正常的。

## Too_long

数据帧总长度超过 2148 字节或者 workload 长度超过 2112 字节。

## Too_short

小于 36 个字节长度的帧（workload 字节长度等于 0）。

## Bad_eof

数据帧 EOF 错误。

## Enc_out

8b/10b 或者 64b/66b 数据帧帧外编码错误。在正常情况下 20 分钟会出现一次这个报错，交换机端口（offline/online）会产生这个报错，另外在 HBA 卡和交换机端
口速率不同，而又使用的是静态配置端口速率的时候也会产生这个错误。单一的这个报错反映光纤线可能有问题；如果是 Enc_out 和 crc_err 同时报错代表 GBIC/SFP 有硬件问题。

## Disc c3

Class 3 被交换机丢弃的数据帧。常见情形帧的目标地址不可达或者源端口还没有 FLOGI 交换机。这个参数仅仅代表有丢包发生，不能用来判定问题的具体原因。

## Link-fail

当交换机端口在 LR Receive State 时间超过 R_A_TOV 就会产生这个错误。这个错误经常和 loss of signal 或者 loss of sync 同时出现。

## Loss sync

bit 或者 transmission-word synchronization 失败都会产生这个错误。当交换机端口（offline/online）会产生这个问题。

## Loss sig

链路收不到信号。当交换机端口（offline/online）会产生这个问题。

## Frjt

用于 class 2。代表数据帧无法处理。

## Frbsy

用于 class 2。数据帧无法在 E_D_TOV 时间内传输出去，超时后会产生这个问题。

## 小结

1． Loss sync，Loss sig，Link-fail 这三个错误在链路初始化的过程中都会产生。当链路不稳定时候，通常这些错误计数器比较高。

2． Frjt，Frbsy 用于 class 2。SAN 存储通常使用的是 class 3，所以这两个错误很少见。

3． Enc_out 和 Crc_err 两个计数器同时比较高，通常需要更换 GBIC/SFP。

4． Disk c3 只能代表链路有丢包现象。原因可能有很多种，具体问题具体分析。如果这个值过高，链路性能可能会受到影响。
