#!/usr/bin/env python3
"""从微软官方 Sysinternals 目录生成工具箱条目与详情页。

用法：python3 scripts/import_sysinternals_tools.py
生成：content/tools/<slug>.md（每个工具一个页面），数据来自微软官方页面。
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

BASE = "https://learn.microsoft.com/en-us/sysinternals/downloads/"
INDEX_URL = BASE
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "content" / "tools"
CHECKED_AT = "2026-12-21"
UA = {"User-Agent": "Mozilla/5.0 (compatible; OmomBlogToolboxImporter/1.0)"}

# 中文简介、使用提示、分组、平台、推荐权重（小者靠前）
META = {
    "AccessChk": ("security", ["Windows"], "查看文件、目录、注册表键、服务、进程及内核对象的有效权限，用于定位权限配置问题。", "使用命令行指定要检查的对象和用户/组，查看实际生效的权限；常用于排查服务账户、目录或注册表项的访问拒绝问题。", 110),
    "AccessEnum": ("security", ["Windows"], "扫描目录、文件与注册表键的访问控制列表（ACL），快速发现权限过宽或异常授权。", "选择要扫描的目录或注册表范围，比较不同账户的访问权限，定位潜在权限漏洞。", 111),
    "AdExplorer": ("ad", ["Windows"], "Active Directory 查看与编辑工具，可浏览域对象、属性和结构，并保存快照用于离线分析。", "连接域控制器浏览 AD 对象，支持保存快照后在离线环境查看和比较目录变化。", 112),
    "AdInsight": ("ad", ["Windows"], "实时监控 Active Directory 客户端应用发出的 LDAP 请求，用于排查目录查询和登录问题。", "在出现问题的客户端上运行，捕获并分析实时 LDAP 流量，定位慢查询或异常请求。", 113),
    "AdRestore": ("ad", ["Windows"], "恢复被删除的 Active Directory 对象（适用于仍处于删除保留期内的对象）。", "以有权限的账户运行，按对象名称或 GUID 搜索并恢复已删除的 AD 对象。", 114),
    "Autologon": ("startup", ["Windows"], "配置 Windows 自动登录，使指定账户在开机时跳过密码输入界面。", "填写用户名、域和密码后写入自动登录配置；会保存登录凭据，只建议在受控设备上使用并做好物理安全防护。", 115),
    "Autoruns": ("startup", ["Windows"], "查看并管理 Windows 所有自启动位置，包括注册表 Run 键、启动文件夹、服务、计划任务、驱动和浏览器扩展等。", "以管理员身份运行，切换到对应标签页筛选可疑自启动项；取消勾选可临时禁用，确认无用后再删除。", 12),
    "BgInfo": ("desktop", ["Windows"], "自动生成包含主机名、IP、系统版本等信息的桌面背景，方便识别服务器或虚拟机。", "运行后选择需要显示的字段与桌面背景，可配置为登录时自动更新，或通过命令行批量部署。", 30),
    "BlueScreen": ("desktop", ["Windows"], "蓝屏屏保，可模拟 Windows 蓝屏和重启效果，常用于演示或测试。", "运行后作为屏幕保护程序启用，可选择蓝屏样式和是否模拟重启。", 150),
    "CacheSet": ("process", ["Windows"], "查看并调整 Windows Cache Manager 的工作集大小，用于系统缓存与内存行为调试。", "使用命令行或界面设置/恢复缓存工作集大小，调整后可通过重启或重新运行恢复默认值。", 151),
    "ClockRes": ("process", ["Windows"], "显示系统时钟分辨率以及当前最大定时器精度。", "直接运行命令行程序即可读取当前时钟分辨率，适合排查定时器精度或虚拟化环境中的时间相关问题。", 152),
    "Contig": ("disk", ["Windows"], "针对单个文件进行碎片整理，或创建连续存放的新文件。", "常用命令：`contig -a <文件或目录>` 进行分析，`contig <文件>` 进行整理；完整参数见官方文档。", 153),
    "Coreinfo": ("process", ["Windows"], "显示逻辑处理器与物理核心、NUMA 节点、插槽及缓存之间的映射关系。", "在命令行中运行，可按 `-c`、`-l`、`-m` 等选项输出 CPU、缓存、NUMA 与内存拓扑信息。", 154),
    "Ctrl2Cap": ("desktop", ["Windows"], "通过内核驱动将 Caps Lock 键重新映射为 Ctrl 键。", "安装后需重启生效；卸载或恢复键位映射前请保留原驱动程序与注册表设置。", 155),
    "DebugView": ("monitor", ["Windows"], "实时捕获并记录程序输出的调试信息，包括 Win32 的 OutputDebugString 和内核 DbgPrint。", "本机调试直接运行即可；远程捕获可在客户端运行并配置为远程调试服务，支持将日志保存到文件。", 156),
    "Desktops": ("desktop", ["Windows"], "创建多个虚拟桌面并通过托盘图标或快捷键快速切换。", "运行后在系统托盘管理最多 4 个桌面，可用快捷键切换不同工作区。", 157),
    "Disk2vhd": ("disk", ["Windows"], "将正在运行的物理磁盘或分区转换为 VHD/VHDX 虚拟磁盘，便于 P2V 迁移。", "以管理员身份运行，选择要捕获的卷和保存位置生成 VHDX；转换期间避免对源磁盘进行大量写入。", 28),
    "DiskExt": ("disk", ["Windows"], "显示卷与物理磁盘之间的映射关系。", "直接运行 `diskext` 即可列出各卷对应的磁盘和分区信息。", 158),
    "Diskmon": ("disk", ["Windows"], "实时捕获硬盘读写活动，也可作为任务栏上的磁盘活动指示灯。", "运行后查看磁盘 I/O 事件；可筛选指定磁盘或将其最小化到托盘当作磁盘活动灯使用。", 159),
    "DiskView": ("disk", ["Windows"], "以图形方式查看磁盘扇区与文件簇的分布情况。", "选择磁盘或卷后在图形界面中浏览扇区使用情况，可用于分析磁盘空间和文件分布。", 160),
    "Disk Usage (DU)": ("disk", ["Windows"], "按目录统计磁盘占用，快速定位占用空间较大的文件夹。", "在命令行运行 `du <目录>`，可结合选项控制递归深度与输出格式，完整参数见官方文档。", 161),
    "EFSDump": ("disk", ["Windows"], "查看使用 EFS 加密的文件及其加密用户信息。", "直接运行 `efsdump` 或指定目录路径，即可列出加密文件及对应用户。", 162),
    "FindLinks": ("disk", ["Windows"], "查询文件索引和同一卷内的硬链接，找出指向同一数据的所有路径。", "运行 `findlinks <文件路径>`，可查询文件索引及硬链接；目标需要为 NTFS 卷上的文件。", 163),
    "Handle": ("process", ["Windows"], "查看指定进程打开了哪些文件、目录、注册表键或其他句柄对象，也可按句柄名反查进程。", "管理员命令行运行 `handle <关键字>` 搜索占用句柄的进程；使用 `-a` 查看所有句柄，`-c` 可关闭指定句柄（谨慎使用）。", 18),
    "Hex2dec": ("desktop", ["Windows"], "在十六进制与十进制数值之间快速转换。", "命令行运行 `hex2dec <数值>`，即可完成十六进制与十进制互换。", 164),
    "jcd": ("desktop", ["Linux", "macOS"], "面向 Linux 和 macOS 的增强目录跳转工具，支持子串匹配和智能路径选择。", "从官方 GitHub 仓库下载安装后，在 shell 中配置 `jcd` 别名或初始化脚本，即可按目录名片段快速跳转。", 165),
    "Junction": ("disk", ["Windows"], "创建和查看 NTFS 目录联接（符号链接），用于兼容旧路径或重定向目录。", "命令行运行 `junction <链接路径> <目标路径>` 创建目录联接，直接运行 `junction` 可列出已有联接。", 166),
    "LDMDump": ("disk", ["Windows"], "转储 Windows 逻辑磁盘管理器（LDM）磁盘上的分区数据库内容。", "以管理员身份运行 `ldmdump`，查看动态磁盘的分区表和 LDM 数据库细节。", 167),
    "ListDLLs": ("process", ["Windows"], "列出进程当前加载的所有 DLL，并显示加载路径和版本信息。", "运行 `listdlls <进程名或 PID>` 查看指定进程的 DLL 列表；不带参数时列出所有进程。", 168),
    "listent": ("security", ["macOS"], "用于发现和列出 macOS 可执行文件代码签名授权（entitlements）的命令行工具，支持静态扫描与实时进程监控。", "从官方 GitHub 仓库下载后运行，可对可执行文件做静态扫描，或监控实时进程与后台守护进程。", 169),
    "LiveKd": ("monitor", ["Windows"], "使用微软内核调试器检查正在运行的系统，无需先配置完整的崩溃转储。", "以管理员身份运行 `livekd`，配合 WinDbg 打开实时内核调试会话；首次使用需允许工具生成符号或辅助文件。", 170),
    "LoadOrder": ("process", ["Windows"], "查看 Windows 启动时设备的加载顺序。", "运行 `loadorder` 查看驱动与设备的加载顺序，用于排查驱动依赖或启动问题。", 171),
    "LogonSessions": ("startup", ["Windows"], "列出系统中的活动登录会话及关联的用户、进程和登录类型。", "运行 `logonsessions` 查看所有活动登录会话；加上 `-p` 可显示每个会话关联的进程。", 172),
    "MoveFile": ("disk", ["Windows"], "安排文件移动或删除操作在下一次系统重启时执行，用于替换正在被占用的文件。", "运行 `movefile <源文件> <目标路径>` 安排移动，或指定空目标安排下次重启删除；可通过 `PendMoves` 查看待执行任务。", 173),
    "NotMyFault": ("memory", ["Windows"], "故意触发系统崩溃、挂起或内核内存泄漏，用于测试系统故障处理与转储配置。", "运行后选择崩溃、挂起或泄漏模式；仅在测试环境使用，执行前确认已保存工作并配置好转储收集。", 174),
    "NTFSInfo": ("disk", ["Windows"], "查看 NTFS 卷的 MFT、元数据文件大小与位置等详细信息。", "以管理员身份运行 `ntfsinfo <盘符>`，查看指定 NTFS 卷的布局与元数据统计。", 175),
    "PendMoves": ("disk", ["Windows"], "列出将在下一次重启时执行的待处理文件重命名和删除操作。", "直接运行 `pendmoves`，查看已排队的下次启动文件移动/删除任务。", 176),
    "PipeList": ("process", ["Windows"], "列出系统中的命名管道，以及每个管道的实例数量等状态信息。", "直接运行 `pipelist`，查看当前命名管道列表，可结合参数按前缀筛选。", 177),
    "PortMon": ("network", ["Windows"], "监控串口和并口活动，支持捕获与过滤 IOCTL 及收发数据。", "运行后选择要监控的端口，使用过滤条件查看串口/并口通信详情；适合排查传统设备的串并口通信。", 178),
    "ProcDump": ("monitor", ["Windows", "Linux", "macOS"], "捕获进程转储文件，可根据 CPU 峰值、窗口挂起或未处理异常自动触发，常用于分析卡顿与崩溃。", "例如 `procdump -ma <PID>` 生成完整转储，`procdump -e -ma <进程名> <输出目录>` 在异常时自动捕获；完整选项见官方文档。", 15),
    "Process Explorer": ("process", ["Windows"], "高级进程管理工具，可查看进程树、句柄、DLL、权限所有者及资源占用，并替代任务管理器进行排错。", "以管理员身份运行可获得更完整的进程信息；在 `Find` 中搜索句柄或 DLL 定位占用者，右键可查看属性、挂起进程或生成转储。", 10),
    "Process Monitor": ("monitor", ["Windows", "Linux"], "实时监控文件系统、注册表、进程、线程和 DLL 活动，支持强大的过滤与堆栈查看。", "运行后先设置过滤条件（如进程名或路径）以减少噪音，再复现问题并分析事件；可保存 PML 日志用于后续排查。", 11),
    "PsExec": ("remote", ["Windows"], "在本地或远程 Windows 系统上执行进程和命令，无需预先安装客户端。", "例如 `psexec \\\\<远程主机> -u <用户> cmd` 打开远程命令行；需要目标主机开启管理共享并具备管理员凭据。", 16),
    "PsFile": ("remote", ["Windows"], "查看远程系统上被打开的文件及访问用户。", "运行 `psfile \\\\<主机>` 查看远程打开的文件，可配合 `-c` 关闭指定句柄（谨慎操作）。", 179),
    "PsGetSid": ("remote", ["Windows"], "查询计算机或用户的 SID（安全标识符）。", "运行 `psgetsid` 查看本机/当前用户 SID，或指定 `\\\\<主机>` 与用户名查询远程 SID。", 180),
    "PsInfo": ("remote", ["Windows"], "收集本地或远程系统的系统信息，包括安装日期、内核版本、CPU、内存与补丁等。", "运行 `psinfo \\\\<主机>` 获取远程概览，或使用 `-s`、`-d` 等选项输出软件、磁盘和详细信息。", 181),
    "PsKill": ("process", ["Windows"], "终止本地或远程进程，支持按进程名或 PID 操作。", "运行 `pskill <PID或进程名>` 结束本地进程，指定 `\\\\<主机>` 可结束远程进程。", 182),
    "PsPing": ("network", ["Windows"], "测量网络延迟、带宽和 TCP 端口连通性，是增强版的 ping 工具。", "常用 `psping <主机>:<端口>` 测试 TCP 延迟与连通性，也可使用 ICMP 模式或带宽测试参数；完整用法见官方说明。", 183),
    "PsList": ("process", ["Windows"], "显示本地或远程系统的进程和线程详细信息。", "运行 `pslist` 查看本地进程列表，指定 `\\\\<主机>` 可列出远程进程，支持按名称筛选。", 184),
    "PsLoggedOn": ("startup", ["Windows"], "查看本地或远程系统上当前登录的用户。", "运行 `psloggedon` 查看本机登录用户，指定 `\\\\<主机>` 可查询远程系统。", 185),
    "PsLogList": ("remote", ["Windows"], "导出并查看本地或远程 Windows 事件日志记录。", "运行 `psloglist \\\\<主机> <日志名>` 读取远程事件日志，可指定 `-d` 等选项控制输出格式。", 186),
    "PsPasswd": ("remote", ["Windows"], "修改本地或远程系统的账户密码。", "运行 `pspasswd \\\\<主机> <用户名> <新密码>` 修改远程账户密码，也可在本地执行；操作前确认权限与凭据。", 187),
    "PsService": ("remote", ["Windows"], "查看和控制本地或远程 Windows 服务的状态、启动类型与配置。", "例如 `psservice \\\\<主机> query`、`psservice \\\\<主机> restart <服务名>` 管理远程服务。", 188),
    "PsShutdown": ("remote", ["Windows"], "关闭、重启、注销或锁定本地与远程计算机。", "运行 `psshutdown \\\\<主机>` 按参数执行关机或重启，可先使用 `-c` 允许取消、`-t` 设置延迟。", 189),
    "PsSuspend": ("process", ["Windows"], "暂停或恢复本地或远程进程的执行。", "运行 `pssuspend <PID或进程名>` 暂停进程，加 `-r` 参数恢复运行。", 190),
    "PsTools": ("remote", ["Windows"], "PsTools 命令行工具合集，包含远程进程管理、服务控制、事件日志导出、系统信息查询等实用工具。", "下载解压后按需运行其中各工具；许多工具支持 `\\\\<主机>` 远程操作，完整列表与用法见官方文档。", 17),
    "RAMMap": ("memory", ["Windows"], "物理内存使用分析工具，按进程、文件缓存、驱动等类别展示内存占用，并提供清理选项。", "运行后切换 `Use Counts`、`Processes`、`File Summary` 等标签定位内存占用；`Empty` 菜单可清理待机列表或工作集（谨慎操作）。", 19),
    "RDCMan": ("remote", ["Windows"], "远程桌面连接管理器，可集中管理多台服务器的 RDP 连接、分组与凭据。", "添加服务器或分组并配置登录凭据，双击即可建立远程桌面连接；建议妥善保护保存的凭据。", 29),
    "RegDelNull": ("security", ["Windows"], "扫描并删除包含嵌入空字符的注册表键，这类键通常无法用常规注册表编辑器删除。", "以管理员身份运行 `regdelnull -s` 扫描，确认目标后使用删除选项处理；操作前建议备份注册表。", 191),
    "Registry Usage (RU)": ("process", ["Windows"], "查看指定注册表键占用的存储空间，帮助分析注册表膨胀或异常项。", "运行 `ru <注册表路径>` 统计该键及其子键的注册表空间占用。", 192),
    "RegJump": ("desktop", ["Windows"], "根据指定的注册表路径快速打开 Regedit 并定位到对应键。", "运行 `regjump <注册表路径>`，即可在 Regedit 中直接跳转到目标键。", 193),
    "SDelete": ("disk", ["Windows"], "安全删除文件并清除磁盘空闲空间中的已删除数据，可用于敏感数据清理。", "运行 `sdelete <文件>` 安全覆盖删除文件，或使用 `-z`/`-c` 清理磁盘空闲空间；操作不可恢复，请确认目标路径。", 194),
    "ShareEnum": ("security", ["Windows"], "扫描网络中的文件共享，查看共享权限与安全设置，发现潜在暴露面。", "运行后选择域、计算机或网络范围扫描共享及其 ACL；需要相应网络访问权限，扫描结果可保存。", 195),
    "ShellRunas": ("remote", ["Windows"], "通过资源管理器右键菜单以其他用户身份启动程序。", "运行 `shellrunas /reg` 注册右键菜单后，在文件或程序上右键选择以其他用户运行。", 196),
    "Sigcheck": ("security", ["Windows"], "查看文件版本信息并验证数字签名，还可查询在线信誉结果。", "常用 `sigcheck -a <文件或目录>` 输出详细版本与签名信息；使用 `-h` 可计算哈希，`-v` 可查询 VirusTotal。", 197),
    "Streams": ("disk", ["Windows"], "查看或删除 NTFS 备用数据流（ADS）。", "运行 `streams <路径>` 扫描备用数据流，确认后用 `-d` 删除；注意部分系统文件依赖数据流。", 198),
    "Strings": ("security", ["Windows"], "在二进制文件中搜索 ANSI/Unicode 字符串，辅助分析程序与恶意样本。", "运行 `strings <文件>` 输出可读字符串，可配合 `-n`、`-u` 等选项调整长度和编码筛选。", 199),
    "Sync": ("disk", ["Windows"], "将文件系统缓存数据立即刷写到磁盘。", "运行 `sync` 强制刷新缓存，适合在关机、迁移或测试磁盘写入前使用。", 200),
    "Sysmon": ("monitor", ["Windows", "Linux"], "系统监控服务，通过 Windows 事件日志记录进程创建、网络连接、文件变化等关键活动，常与 SIEM 配合做日志分析。", "安装服务时加载 XML 配置文件（如 `sysmon -accepteula -i sysmonconfig.xml`），更新配置使用 `sysmon -c <配置>`；推荐使用官方或社区维护的配置模板。", 13),
    "TCPView": ("network", ["Windows"], "实时查看当前 TCP/UDP 端点、监听端口及对应进程，可快速定位异常网络连接。", "运行后查看连接列表，点击列头排序或按进程筛选；可关闭连接、结束进程或保存快照。", 14),
    "VMMap": ("memory", ["Windows"], "分析进程的虚拟地址空间与物理内存使用，展示堆、栈、映像和共享内存等分布。", "启动后选择目标进程查看内存映射；先记录基线，再在操作前后对比内存类型变化以定位泄漏。", 31),
    "VolumeId": ("disk", ["Windows"], "设置 FAT 或 NTFS 驱动器的卷 ID（卷序列号）。", "运行 `volumeid <盘符> <新卷ID>` 修改卷序列号；操作前确认软件许可与依赖关系。", 201),
    "Whois": ("network", ["Windows"], "查询 Internet 地址或域名的注册与归属信息。", "运行 `whois <域名或 IP>`，输出对应注册信息与网络归属。", 202),
    "WinObj": ("process", ["Windows"], "查看 Windows 对象管理器命名空间，包括设备、驱动、符号链接和会话对象。", "以管理员身份运行可查看更完整内容；在树形目录中展开对象类型，双击对象查看属性。", 32),
    "ZoomIt": ("desktop", ["Windows", "macOS"], "演示辅助工具，支持屏幕缩放、实时标注、截图与倒计时，适合演示和技术讲解。", "运行后通过默认快捷键（如 `Ctrl+1` 缩放、`Ctrl+2` 标注、`Ctrl+4` 倒计时）使用，可在托盘菜单中自定义快捷键。", 20),
}

GROUPS = {
    "process": "进程与系统",
    "startup": "启动项与登录",
    "disk": "文件与磁盘",
    "memory": "内存分析",
    "network": "网络诊断",
    "security": "安全与审计",
    "ad": "活动目录",
    "remote": "远程管理",
    "monitor": "监控与调试",
    "desktop": "桌面与效率",
}

MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August",
     "September", "October", "November", "December"], 1)}


def fetch(url: str) -> str:
    last = None
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8", "ignore")
        except Exception as exc:  # noqa: BLE001
            last = exc
    raise RuntimeError(f"fetch failed: {url}: {last}")


def parse_index(page: str):
    entries = []
    for m in re.finditer(
        r'<p><a href="([^"]+)"[^>]*>([^<]+)</a>\s*(?:<br>\s*)?(?:<em>([^<]+)</em>\)?)?\s*<br>\s*(.*?)</p>',
        page, re.S,
    ):
        slug, name, ver, desc = m.groups()
        if slug.startswith("http"):
            continue  # 跳过 Suite / Microsoft Store 入口
        name = html.unescape(name).strip()
        desc = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", desc))).strip()
        ver = html.unescape(ver or "").strip()
        entries.append({"slug": slug, "name": name, "version": ver, "desc": desc})
    return entries


def parse_date(text: str) -> str:
    text = text.replace("(", " ").replace(")", " ")
    m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),?\s+(\d{4})", text)
    if not m:
        return ""
    return datetime(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2))).strftime("%Y-%m-%d")


def format_version(ver_text: str) -> tuple[str, str]:
    """返回 (版本号, 官方更新日期)。"""
    date = parse_date(ver_text)
    nums = re.findall(r"v?\d+(?:\.\d+)+", ver_text)
    version = " / ".join(dict.fromkeys(nums))
    if version and not version.startswith("v"):
        version = "v" + version
    return version, date


def extract_downloads(content: str, name: str):
    found = {}
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', content, re.S):
        url, inner = m.group(1), m.group(2)
        text = html.unescape(re.sub(r"<[^>]+>", " ", inner))
        text = re.sub(r"\s+", " ", text).strip()
        if url.startswith("//"):
            url = "https:" + url
        kind = None
        if "download.sysinternals.com/" in url:
            kind = "direct"
        elif "live.sysinternals.com/" in url:
            kind = "live"
        elif url.startswith("https://github.com/microsoft/") and text.startswith("Download"):
            kind = "github"
        if not kind:
            continue
        if kind == "live" and text != "Sysinternals Live":
            continue
        if kind == "direct" and not text.startswith("Download"):
            continue
        if url in found:
            if len(text) > len(found[url]["raw"]):
                found[url].update({"raw": text, "kind": kind})
            continue
        size = ""
        if kind == "direct":
            after = html.unescape(re.sub(r"<[^>]+>", " ", content[m.end():m.end() + 200]))
            sm = re.search(r"\((\d+(?:\.\d+)?\s*(?:KB|MB|GB))\)", after)
            if sm:
                size = sm.group(1)
        found[url] = {"raw": text, "kind": kind, "size": size}

    downloads = []
    for url, item in found.items():
        raw = item["raw"]
        kind = item["kind"]
        if name in ("jcd", "listent") and kind == "github":
            label = f"下载 {name}（GitHub）"
        elif kind == "direct":
            label = re.sub(r"^Download\s+", "下载 ", raw)
            if item["size"] and item["size"] not in label:
                label = f"{label}（{item['size']}）"
        elif kind == "live":
            label = "Sysinternals Live 直接运行"
        else:
            label = re.sub(r"^Download\s+(?:from\s+)?", "下载 ", raw)
            label = re.sub(r"\(GitHub\)$", "（GitHub）", label)
        downloads.append({"label": label, "url": url, "kind": kind})
    priority = {"direct": 0, "github": 1, "live": 2}
    downloads.sort(key=lambda d: priority[d["kind"]])
    if downloads:
        downloads[0]["primary"] = True
    return downloads


def yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def yaml_list(values) -> str:
    return "[" + ", ".join(yaml_str(v) for v in values) + "]"


def build_frontmatter(tool, meta, downloads, version, date, slug):
    group, platforms, summary, usage, weight = meta
    tags = [GROUPS[group], "微软官方"]
    if weight < 40:
        tags.append("常用工具")
    lines = [
        "---",
        f"title: {yaml_str(tool['name'])}",
        'layout: "tool"',
        f"slug: {yaml_str(slug)}",
        'category: "windows"',  # 后续会被 replace 为跨平台/其他分类
        f"group: {yaml_str(group)}",
        f"platforms: {yaml_list(platforms)}",
        f"tool_tags: {yaml_list(tags)}",
        f"version: {yaml_str(version)}",
        f"official_updated: {yaml_str(date)}",
        f"featured: {'true' if weight < 40 else 'false'}",
        f"weight: {weight}",
        f"tool_summary: {yaml_str(summary)}",
        f"usage: {yaml_str(usage)}",
        f"docs_url: {yaml_str(BASE + tool['slug'])}",
        f"official_url: {yaml_str(INDEX_URL)}",
        f"license: {yaml_str('免费 · 微软官方')}",
        f"checked_at: {yaml_str(CHECKED_AT)}",
        "downloads:",
    ]
    for d in downloads:
        lines += [
            f"  - label: {yaml_str(d['label'])}",
            f"    url: {yaml_str(d['url'])}",
            f"    kind: {yaml_str(d['kind'])}",
        ]
        if d.get("primary"):
            lines.append("    primary: true")
    lines.append("---")
    return "\n".join(lines)


def render_body(tool, meta, docs_url, filename):
    *_, summary, usage, weight = meta
    return f"""## 工具简介

{summary}

## 使用说明

{usage}

## 官方使用说明

完整参数、示例、更新记录与注意事项请以微软官方文档为准：

- [查看 {tool['name']} 官方文档]({docs_url})
- [Sysinternals 官方工具目录]({INDEX_URL})

> 本页仅索引官方下载地址，不托管安装包。部分工具需要管理员权限或会修改系统配置，请先在测试环境验证。
"""


def main():
    print("Fetching Sysinternals directory...")
    index_html = fetch(INDEX_URL)
    entries = parse_index(index_html)
    missing_meta = [e["name"] for e in entries if e["name"] not in META]
    if missing_meta:
        print("Missing META entries:", missing_meta)
        sys.exit(1)
    names = [e["name"] for e in entries]
    if len(names) != len(set(names)):
        print("Duplicate tool names found")
        sys.exit(1)

    unique_slugs = sorted({e["slug"] for e in entries})
    print(f"Fetching {len(unique_slugs)} detail pages...")

    def _fetch(slug):
        return slug, fetch(BASE + slug)

    pages = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        for slug, page in pool.map(_fetch, unique_slugs):
            pages[slug] = page
    print(f"Fetched {len(pages)} pages.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # 清理旧的 Sysinternals Suite 单条数据页（若存在）
    for old in ("sysinternals-suite.md",):
        p = OUT_DIR / old
        if p.exists():
            p.unlink()

    used_filenames = set()
    for tool in entries:
        name = tool["name"]
        meta = META[name]
        slug = tool["slug"]
        # MoveFile 与 PendMoves 共用 pendmoves 页面，需拆分为两个独立页面
        filename = "movefile" if name == "MoveFile" else slug
        if filename in used_filenames:
            filename = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        used_filenames.add(filename)
        page_html = pages[slug]
        m = re.search(r'<div class="content">(.*?)</div>\s*(?:<div class="metadata|<div class="feedback|</main>)', page_html, re.S)
        content = m.group(1) if m else page_html
        downloads = extract_downloads(content, name)
        if not downloads:
            print(f"WARN: no downloads found for {name} ({slug})")
        version, date = format_version(tool["version"])
        if not version:
            hm = re.search(r"<h1[^>]*>(.*?)</h1>", page_html, re.S)
            if hm:
                version, date = format_version(html.unescape(re.sub(r"<[^>]+>", " ", hm.group(1))))
        front = build_frontmatter(tool, meta, downloads, version, date, filename)
        if name in ("jcd", "listent"):
            front = front.replace('category: "windows"', 'category: "crossplatform"', 1)
        body = render_body(tool, meta, BASE + slug, filename)
        (OUT_DIR / f"{filename}.md").write_text(front + "\n" + body, encoding="utf-8")
    print(f"Generated {len(entries)} tool pages in {OUT_DIR}")


if __name__ == "__main__":
    main()
