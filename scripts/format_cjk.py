#!/usr/bin/env python3
"""Phase3: 中英文/数字之间补空格(排版规范)。

规则:汉字(CJK)与半角字母/数字相邻时插入一个空格,已存在则跳过(幂等)。
跳过区域:front matter、``` 代码围栏、行内 `code`、URL、HTML 标签。

用法:
  python3 scripts/format_cjk.py --dry-run        # 只打印改动 diff,不写
  python3 scripts/format_cjk.py                  # 真正写回
"""
import glob, re, sys

CJK = r'[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff]'

# 保护区域占位
PLACEHOLDERS = []

def protect(line):
    """把行内 code / 行内 HTML 标签 / URL 换成占位符,返回 (处理后行, 占位列表)。"""
    out = []
    i = 0
    ph = []
    # 顺序扫描,优先 inguard 行内 code(可含任何字符)
    regex = re.compile(
        r'`[^`]+`'                 # 行内 code
        r'|<[^>]{1,200}>'          # HTML 标签
        r'|https?://[^\s)\]]+'     # URL
        r'|www\.[^\s)\]]+'         # www.
    )
    pos = 0
    for m in regex.finditer(line):
        out.append(line[pos:m.start()])
        ph.append(m.group(0))
        out.append('\x00%d\x00' % len(ph))
        pos = m.end()
    out.append(line[pos:])
    return ''.join(out), ph

def add_spaces(line):
    line = re.sub(r'(%s)([A-Za-z0-9])' % CJK, r'\1 \2', line)
    line = re.sub(r'([A-Za-z0-9])(%s)' % CJK, r'\1 \2', line)
    return line

def process(content):
    lines = content.split('\n')
    result = []
    in_fence = False
    in_front = False
    front_done = False
    f_seen = 0
    for ln in lines:
        stripped = ln.lstrip()
        # front matter 判定:前两个 ---
        if not front_done:
            if stripped.startswith('---'):
                f_seen += 1
                result.append(ln)
                if f_seen == 2:
                    front_done = True
                continue
            if f_seen == 1 and not front_done:
                result.append(ln)
                continue
        # 代码围栏
        if re.match(r'^ {0,3}(`{3,}|~{3,})', ln):
            if not in_fence:
                in_fence = True
            else:
                in_fence = False
            result.append(ln)
            continue
        if in_fence:
            result.append(ln)
            continue
        # 普通正文行
        pro, ph = protect(ln)
        pro = add_spaces(pro)
        for idx, p in enumerate(ph, 1):
            pro = pro.replace('\x00%d\x00' % idx, p)
        result.append(pro)
    return '\n'.join(result)

def main():
    dry = '--dry-run' in sys.argv
    files = sorted(glob.glob('content/posts/*/index.md'))
    changed_files = 0
    changed_lines = 0
    for f in files:
        src = open(f, encoding='utf-8').read()
        dst = process(src)
        if dst != src:
            changed_files += 1
            if dry:
                print('### %s' % f.split('content/posts/')[1])
            for a, b in zip(src.split('\n'), dst.split('\n')):
                if a != b:
                    changed_lines += 1
                    if dry:
                        print('  - %r' % (a[:80]))
                        print('  + %r' % (b[:80]))
            if not dry:
                open(f, 'w', encoding='utf-8').write(dst)
    print('\n%s 文件 %d 篇, 共 %d 行改动' % ('[dry-run] 将改动' if dry else '已写回', changed_files, changed_lines))

if __name__ == '__main__':
    main()