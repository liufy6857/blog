#!/usr/bin/env python3
"""修复 WordPress 迁移导致的行内错乱代码围栏(Phase 2)。

模式: 整行是 ```内容```(开闭围栏+内容粘成一行),导致内容进入 info string 而丢失。
修复: 拆成规范的三行代码块(```bash 或 ```text)。

语言判定: 首个词是已知命令或绝对路径 → bash,否则 text。

用法: python3 scripts/format_fences.py
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CMD_FIRST = {
    'pktcap-uw', 'esxcli', 'vim-cmd', 'kill', 'lsof', 'net-stats',
    'ls', 'unzip', 'cd', 'vi', 'vim', 'grep', 'cat', 'curl', 'wget',
    'ssh', 'scp', 'docker', 'kubectl', 'esxcfg-nics', 'esxcfg-scsidevs',
    'esxcfg-vmknic', 'localcli', 'esxtop', 'nc', 'df', 'du', 'mkdir',
    'cp', 'mv', 'rm', 'chmod', 'chown', 'find', 'sed', 'awk', 'tar',
    'systemctl', 'powercli', 'pmutil', 'tpconfig',
}

# 整行 ```内容```(开闭+内容一行),内容非空
pat = re.compile(r'^(`{3})(.+?)(`{3})\s*$')


def classify(inner: str) -> str:
    s = inner.strip()
    if not s:
        return 'text'
    first = s.split()[0]
    base = first.split('/')[-1]
    if first.startswith('/') or base in CMD_FIRST or first in CMD_FIRST:
        return 'bash'
    return 'text'


def main():
    changed_files = 0
    changed_lines = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'posts', '*', 'index.md'))):
        lines = open(f, encoding='utf-8').read().split('\n')
        out = []
        n = 0
        for ln in lines:
            m = pat.match(ln)
            if m:
                inner = m.group(2).lstrip(' -').strip()
                lang = classify(inner)
                out.append('```' + lang)
                out.append(inner)
                out.append('```')
                n += 1
            else:
                out.append(ln)
        if n:
            open(f, 'w', encoding='utf-8').write('\n'.join(out))
            changed_files += 1
            changed_lines += n
            print(f'  {os.path.relpath(f, ROOT)}: {n} 处')
    print(f'完成: {changed_files} 文件 / {changed_lines} 处错乱围栏')


if __name__ == '__main__':
    main()