---
title: "VMware Blast Extreme 组策略设置"
date: 2022-05-03T22:42:29Z
lastmod: 2022-05-03T22:42:29Z
categories:
  - "virtual-desktop"
tags: ["VMware", "Horizon", "虚拟桌面", "Blast Extreme"]
---

所需的策略文件为 <strong>vdm_blast.admx</strong> 和 <strong>vdm_blast.adml</strong>。它们随 <strong>VMware-Horizon-Extras-Bundle</strong> 一起下载。

在典型环境中，admx 策略文件应放入 \\<domain name>\SYSVOL\<domain name>\Policies\PolicyDefinitions。adml 文件则放入语言文件夹中（在我的环境中为 en-US）。如果组策略编辑器（Group Policy Editor）已经处于打开状态，请将其关闭并重新打开以使更改生效。

注册表路径：HKEY_LOCAL_MACHINE\SOFTWARE\Policies\VMware, Inc.\VMware Blast\Config

如果取值范围是 0-1，则表示 0 为禁用，1 为启用。

| 设置 | 注册表名称 | 默认值 | 范围 |
| --- | --- | --- | --- |
| 音频播放 | AudioEnabled |  | 0-1 |
| Blast 编解码器质量 | BlastCodecMinQp | 0 | 0-8 |
| Blast 编解码器质量 | BlastCodecMaxQp | 0 | 0-8 |
| Cookie 清理间隔 | CookieCleanupIntervalMsec | 1000 | 100-65535 |
| 光标跳动（Cursor Warping） | CursorWarpingEnabled |  | 0-1 |
| 图像质量 | JpegQualityLow | 25 | 10-100 |
| 图像质量 | JpegQualityMid | 35 | 10-100 |
| 图像质量 | JpegQualityHigh | 90 | 10-100 |
| DSCP 标记 | NetworkVVCQoSPolicyEnabled |  | 0-1 |
| 来自 Agent 的 DSCP，TCP/IPv4 | QoSPolicyDscpAOutTCPv4 | 0 | 0-63 |
| 来自 Agent 的 DSCP，TCP/IPv6 | QoSPolicyDscpAOutTCPv6 | 0 | 0-63 |
| 来自 Agent 的 DSCP，UDP/IPv4 | QoSPolicyDscpAOutUDPv4 | 0 | 0-63 |
| 来自 Agent 的 DSCP，UDP/IPv6 | QoSPolicyDscpAOutUDPv6 | 0 | 0-63 |
| 来自 BSG 到 Client 的 DSCP，TCP/IPv4 | QoSPolicyDscpBDownTCPv4 | 0 | 0-63 |
| 来自 BSG 到 Client 的 DSCP，TCP/IPv6 | QoSPolicyDscpBDownTCPv6 | 0 | 0-63 |
| 来自 BSG 到 Client 的 DSCP，UDP/IPv4 | QoSPolicyDscpBDownUDPv4 | 0 | 0-63 |
| 来自 BSG 到 Client 的 DSCP，UDP/IPv6 | QoSPolicyDscpBDownUDPv6 | 0 | 0-63 |
| 来自 BSG 到 Agent 的 DSCP，TCP/IPv4 | QoSPolicyDscpBUpTCPv4 | 0 | 0-63 |
| 来自 BSG 到 Agent 的 DSCP，TCP/IPv6 | QoSPolicyDscpBUpTCPv6 | 0 | 0-63 |
| 来自 BSG 到 Agent 的 DSCP，UDP/IPv4 | QoSPolicyDscpBUpUDPv4 | 0 | 0-63 |
| 来自 BSG 到 Agent 的 DSCP，UDP/IPv6 | QoSPolicyDscpBUpUDPv6 | 0 | 0-63 |
| 来自 Client 的 DSCP，TCP/IPv4 | QoSPolicyDscpCOutTCPv4 | 0 | 0-63 |
| 来自 Client 的 DSCP，TCP/IPv6 | QoSPolicyDscpCOutTCPv6 | 0 | 0-63 |
| 来自 Client 的 DSCP，UDP/IPv4 | QoSPolicyDscpCOutUDPv4 | 0 | 0-63 |
| 来自 Client 的 DSCP，UDP/IPv6 | QoSPolicyDscpCOutUDPv6 | 0 | 0-63 |
| 编码器图像缓存大小 (KB) | EncoderImageCacheSizeKB | 256000 | 0-2147483647 |
| H.264 高色彩保真度 | EncoderH264YUV444 |  | 0-1 |
| H.264 | EncoderH264Enabled |  | 0-1 |
| H.264 质量 | H264minQP | 10 | 0-51 |
| H.264 质量 | H264maxQP | 36 | 0-51 |
| HEVC 高色彩保真度 | EncoderHEVCYUV444 |  | 0-1 |
| HEVC | EncoderHEVCEnabled |  | 0-1 |
| HTTP 服务 | PortSecure | 22443 | 0-1 |
| 最大会话带宽 kbit/s 兆像素斜率 | MaxBandwidthKbpsPerMegaPixelSlope | 6200 | 100-100000 |
| 最大帧率 | EncoderMaxFPS | 30 | 10-60 |
| 最大会话带宽 | MaxBandwidthKbps | 2147483647 | 256-2147483647 |
| 最小会话带宽 | MinBandwidthKbps | 256 | 128-2147483647 |
| PNG | EncoderPNGEnabled |  | 0-1 |
| 屏幕清屏（Screen Blanking） | BlankScreenEnabled |  | 0-1 |
| UDP 协议 | UdpEnabled |  | 0-1 |
| 键盘区域设置同步 | KeyboardLocaleSyncEnabled |  | 0-1 |
