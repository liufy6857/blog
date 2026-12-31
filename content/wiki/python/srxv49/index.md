---
title: "05-2-re模块"
date: 2021-04-30T01:30:51+00:00
lastmod: 2021-04-30T01:30:51+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "srxv49"
yuque_url: "https://www.yuque.com/duduniao/python/srxv49"
weight: 11
---
## 1. 正则表达式基础

![未命名图片.png](img_001.webp)

![未命名图片.png](img_002.webp)

![未命名图片.png](img_003.webp)

---

## 2. re模块

### 2.1. 常用方法

```
1.  re.compile()
    Format: re.compile(pattern, flags=0)
    Man: 将正则表达式的字符串编译成一个内存中的对象，对于频繁重复使用的正则表达式字符串，可以提高性能
    
    >>> re_exp=re.compile('([a-z]{3}[0-9]+)|([0-9]+[a-z])')
    >>> print(re_exp,type(re_exp))
    re.compile('([a-z]{3}[0-9]+)|([0-9]+[a-z])') <class 're.Pattern'>
    
2.  re.match()
    Format: re.match(pattern, string, flags=0)
    Man: 匹配字符串的开头部分，如果开头匹配到则返回 Match 对象，否则返回 None
    
    >>> re.match(re_exp,'abc000abc')
    <re.Match object; span=(0, 6), match='abc000'>
    >>> re.match(re_exp,'abcd000abc')
    
3.  re.search()
    Format: re.search(pattern, string, flags=0)
    Man: 匹配字符串的任意一段，如果匹配成功返回 Match 对象，否则返回 None
    
    >>> re.search(re_exp,'abc000abc')
    <re.Match object; span=(0, 6), match='abc000'>
    >>> re.search(re_exp,'abcd000abc')
    <re.Match object; span=(1, 7), match='bcd000'>
    
4.  re.findall()
    Format: re.findall(pattern, string, flags=0)
    Man: 返回所有匹配到的(不交叉)字符串列表，如果没有匹配到则返回空列表
    
    >>> re.findall(re_exp,'abcd000a000bc')
    [('bcd000', ''), ('', '000b')]
    >>> re.findall('[a-z]+','abcd000a000bc')
    ['abcd', 'a', 'bc']
    
5.  re.finditer()
    Format: re.finditer(pattern, string, flags=0)
    Man: 返回所有匹配到的(不交叉)字符串组成的迭代器，迭代器中每个对象都是 Match 对象
    
    >>> for i in re.finditer(re_exp,'abcd000a000bc'): print(i,'-->',i.group())
    ...
    <re.Match object; span=(1, 7), match='bcd000'> --> bcd000
    <re.Match object; span=(8, 12), match='000b'> --> 000b
    >>> for i in re.finditer('[a-z]+','abcd000a000bc'): print(i,'-->',i.group())
    ...
    <re.Match object; span=(0, 4), match='abcd'> --> abcd
    <re.Match object; span=(7, 8), match='a'> --> a
    <re.Match object; span=(11, 13), match='bc'> --> bc
    
6.  re.fullmatch()
    Format: re.fullmatch(pattern, string, flags=0)
    Man: 匹配整个字符串，从开头到结尾。如果匹配成功返回 Match 对象，否则返回 None
    
    >>> re.fullmatch(re_exp,'abcd000a000bc')
    >>> re.fullmatch('.+','abcd000a000bc')
    <re.Match object; span=(0, 13), match='abcd000a000bc'>
    
7.  re.sub()
    Format: re.sub(pattern, repl, string, count=0, flags=0)
    Man: 使用 pattern 匹配 string，将匹配到的字符串替换为 repl 内容，repl 可以是字符串，也可以是可以调用的函数，count 控制匹配的次数。
    
    >>> re.sub('[a-z]+','xxx','abcd000a000bc',count=2)
    'xxx000xxx000bc'
    >>> re.sub('[a-z]+','xxx','abcd000a000bc',count=0)
    'xxx000xxx000xxx'
    >>> def repl(match): return 'xxx%sxxx' %match.group()
    ...
    >>>
    >>> re.sub('[a-z]+',repl,'abcd000a000bc',count=2)
    'xxxabcdxxx000xxxaxxx000bc'
    
8.  re.split()
    Format: re.split(pattern, string, maxsplit=0, flags=0)
    Man: 使用 pattern 对 string 进行切割，返回切割后的字符串列表， maxsplit 控制切割的次数
    
    >>> re.split('[a-z]+','abcd000a000bc')
    ['', '000', '000', '']
    
9.  re.escape()
    Format: re.escape(pattern)
    Man: 将 pattern 字符串转义，即对 ASCII 字符、数值、下划线之外的字符进行转义
    
10. re.purge()
    Format: re.purge()
    Man: 清除正则表达式的缓存
```

### 2.2. re模块的flags

```
re.A	re.ASCII	    可识别  \w,\W,\b,\B,\d,\D,\s,\S，其中 \s,\S 只匹配 ASCII 字符，而不能匹配所有的 Unicode 字符
      re.DEBUG	    显示编译正则表达式的 Debug 信息
re.I	re.IGNORECASE	不区分大小写
re.L	re.MULTILINE	根据当前区域设置使用正则表达式时不区分大小写，该标志只能对 bytes 模式起作用
re.M	re.MULTILINE	多行模式的标志
re.S	re.DOTALL	    让点 ( . ) 能匹配到任意字符，包括换行符。不加该标志，( . ) 不能匹配换行符
re.X	re.VERBOSE	  允许分行书写正则表达式，且可以使用 # 作为注释
```

### 2.3. Match Object的方法和属性

```
1.  match.group()
    Format: match.group([group1, ...]) -> str or tuple
    Man: 返回匹配正则匹配结果的字符串组。组编号从1开始，默认返回全部匹配结果。
    
    >>> match=re.search('([a-z]{1,3})([0-9]+)','abc021_994omd_aaz668')
    >>> match
    <_sre.SRE_Match object; span=(0, 6), match='abc021'>
    >>> match.group()
    'abc021'
    >>> match.group(1)
    'abc'
    >>> match.group(2)
    '021'
    
2.  match.groups()
    Format: match.groups(default=None)
    Man: 返回所有组匹配结果组成的元组。
    
    >>> match.groups()
    ('abc', '021')
    
3.  match.groupdict()
    Format: match.groupdict(default=None)
    Man: 返回 match 结果中所有组结果组成的字典。
    
4.  match.start()
    Format: match.start(group=0)
    Man: 返回 match 中匹配字符开头索引。
    
5.  match.end()
    Format: match.end(group=0)
    Man: 返回 match 中匹配的最后一个字符的索引 +1，左闭右开。
    
6.  match.span()
    Format: match.span(group=0)
    Man: 返回 match 中匹配结果的索引范围，左闭右开。
    
    >>> print('%s \n %s : %s --> %s' %(match,match.span(),match.start(),match.end()))
    <_sre.SRE_Match object; span=(0, 6), match='abc021'> 
     (0, 6) : 0 --> 6
    >>> print('%s \n %s : %s --> %s' %(match,match.span(1),match.start(1),match.end(1)))
    <_sre.SRE_Match object; span=(0, 6), match='abc021'> 
     (0, 3) : 0 --> 3
    >>> print('%s \n %s : %s --> %s' %(match,match.span(2),match.start(2),match.end(2)))
    <_sre.SRE_Match object; span=(0, 6), match='abc021'> 
     (3, 6) : 3 --> 6

7.  match.pos
    Format: match.pos
    Man: 传给 match 正则表达式的 pos 参数，即正则表达式的起始匹配位置。一般是从字符串开头处开始匹配正则表达式，所以通常这个值为 0。
    
8.  match.endpos
    Format: match.endpos
    Man: 传给 match 正则表达式的 endpos 参数，即正则表达式的起始匹配位置。一般是匹配到字符串末尾，所这个值通常是 len(var)。
```

### 2.4. 分组和命名

#### 2.4.1. 分组

在正则表达式中，常常用 (exp) 表示一个整体，这被称为分组。使用 match.groups() 或者 match.group(n) 可获取指定组的匹配结果。

```
>>> match=re.search('([a-z])([a-z])([0-9])','02aabd093')
>>> match
<_sre.SRE_Match object; span=(4, 7), match='bd0'>
>>> match.groups()
('b', 'd', '0')
>>> match.group(1)
'b'
>>> match.group(3)
'0'
```

#### 2.4.2. 命名和引用

每个分组默认可以用 \N 表示，第一个分组为 \1，第二个为 \2。与 sed 命令很类似, Nginx 使用 $N 。需要注意的是，引用的匹配字符和分组一致！也可以指定组名称，格式为: (?P<name>exp) 进行命名，使用 (?P=name) 进行引用。

```python
import re
var1=r'<li><a href="https://www.leakzero.com/blog">博客</a></li>'
var2=r'<li><a href="https://www.leakzero.com/blog">博客</a></ul>'
print(re.search(r'<(\w+>).+</\1',var1).group()) ## (\w+>) 的默认组名为 \1
print(re.search(r'<(\w+>).+</\1',var2)) ## (\w+>) 匹配到 li> , \1 被解释成 li> , 因此无法匹配 ul>
print(re.search(r'<(?P<tag>\w+>).+</\1',var1).group()) ## 即使指定了组名，当时 \1 还是可以使用的
print(re.search(r'<(?P<tag>\w+>).+</(?P=tag)',var1).group()) ## 指定 tag 为组名，使用 (?P=tag) 引用
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\03-re> python.exe .\01-re.py

```
<li><a href="https://www.leakzero.com/blog">博客</a></li>
None
<li><a href="https://www.leakzero.com/blog">博客</a></li>
<li><a href="https://www.leakzero.com/blog">博客</a></li>
```

### 2.5. 正则表达式断言

```
1.	(?:exp)
	exp会被匹配，但不捕获。因为无法使用  \1  这种组名来调用。

2.	(?<=exp)
	exp 必须出现在左侧，但是 exp 不出现在匹配结果中。

3.	(?=exp)
	exp 必须出现在右侧，但是 exp 不出现在匹配结果中。

4.	(?<!exp)
	exp 不能出现在左侧，与 (?<=exp) 相反

5.	(?!exp)
	exp 不能出现在右侧，与 (?=exp) 相反

6.	(?#comment)
	注释
```

```python
import re
var1=r'<li><a href="https://www.leakzero.com/blog">博客</a></li>'
var2=r'<li><a href="https://www.leakzero.com/blog">博客</a></ul>'
 
print(re.search(r'<(?:\w+>).+</',var1).group())
try:
    print(re.search(r'<(?:\w+>).+</\1',var1).group())
except Exception:
    print('raise error')
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\03-re> python.exe .\01-re.py

```
<li><a href="https://www.leakzero.com/blog">博客</a></
raise error
```

```python
import re
var1=r'<li><a href="https://www.leakzero.com/blog">博客</a></li>'
var2=r'''<li><a href='https://www.leakzero.com/blog'>博客</a></li>'''
print(re.search(r'(?<=href=")[^"]+(?=">)',var1).group()) ## 明确是双引号
print(re.search(r'''((?<=href=")|(?<=href='))([^']|[^"])+((?=">)|(?='>))''',var1).group())
print(re.search(r'''((?<=href=")|(?<=href='))([^']|[^"])+((?=">)|(?='>))''',var2).group())
'''((?<=href=")|(?<=href='))([^']|[^"])+((?=">)|(?='>))'''
## ((?<=href=")|(?<=href=')) 判断开头
## ([^']|[^"])+ 网址不包含引号
## ((?=">)|(?='>)) 以 '> 或 "> 结尾
## 针对断言中的正则表达式使用还是需要进一步确认
# print(re.search(r'(?<=([a-z]{3}))[0-9]+(?=[a-z])','ab00acdf994pew')) ## raise error
print(re.search(r'(?<=[a-z][a-z][a-z])[0-9]+(?=[a-z])','ab00acdf994pew')) ## OK
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\03-re> python.exe .\01-re.py

```
https://www.leakzero.com/blog
https://www.leakzero.com/blog
https://www.leakzero.com/blog
<re.Match object; span=(8, 11), match='994'>
```

```python
import re
var1='https://www.leakzero.com/a.html http://www.leakzero.org/b.html'
 
print(re.findall(r'(?<!https://)www\.[a-z.]+',var1))        ## 左侧不包含 https
print(re.findall(r'www\.[a-z]+\.[a-z]{3}(?!/b.html)',var1)) ## 右侧不包含 /b.html，com/org 部分需要匹配到准确的字符数，正则引擎避免吐出过多字符
print(re.findall(r'(?<!https://)www\.[a-z]+\.[a-z]{3}(?!/a.html)',var1)) ## 左侧不包含 https，右侧不包含 /a.html
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\03-re> python.exe .\01-re.py

```
['www.leakzero.org']
['www.leakzero.com']
['www.leakzero.org']
```

---

## 3. re模块案例

```python
# Author: 轻课-何应生
"""
设计支持 加减乘除和括号 的计算器
exp = '1 - 2 * ( (60-30 +(-40/5) * (9-2*5/3 + 7 /3*99/4*2998 +10 * 568/14 )) - (-4*3)/ (16-3*2) )'
---
1. 需要一个实现四则运算的方法，在循环计算前还需要把空格移除
2. 需要一个一层层的去除括号的方法
3. 需要考虑负数问题，如 -3+1，100*-3 等
"""
import re


def math_operation(sub_exp):
    """
    实现四则运算
    :param sub_exp: 不带括号的待计算表达式，str类型
    :return: 返回计算结果
    """
    re_exp_1 = re.compile('([0-9.]+)([*/])(-?[0-9.]+)')    # 匹配乘除法
    re_exp_2 = re.compile('^(-[0-9.]+)([+-])(-?[0-9.]+)')  # 该表达式用于匹配加减中负数加减法，将负数当成一个整体。
    re_exp_3 = re.compile('([0-9.]+)([+-])(-?[0-9.]+)')    # 匹配加减法

    math_symbol = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y
    }
    while True:
        if re.search(re_exp_1, sub_exp):
            x, s, y = re.search(re_exp_1, sub_exp).groups()
        elif re.search(re_exp_2, sub_exp):
            x, s, y = re.search(re_exp_2, sub_exp).groups()
        elif re.search(re_exp_3, sub_exp):
            x, s, y = re.search(re_exp_3, sub_exp).groups()
        else:
            sub_exp = sub_exp.replace('+', '').replace('--', '')
            break
        ret = math_symbol[s](float(x), float(y))
        sub_exp = sub_exp.replace(x+s+y, str(ret))
    return sub_exp


def cal(exp):
    """
    该函数用于去除括号并调用 math_operation() 完成计算
    :param exp: 待计算的表达式
    :return: 计算结果
    """
    re_exp = re.compile('\([^()]+\)')  # 匹配括号
    while True:
        if re.search(re_exp, exp):
            for sub_exp in re.findall(re_exp, exp):
                ret = math_operation(sub_exp.replace('(', '').replace(')', '').replace(' ', ''))
                exp = exp.replace(sub_exp, ret)
        else:
            exp = math_operation(exp.replace(' ', ''))
            break
    return exp


input_exp = '-1 - 2 * ( (60-30 +(-40/5) * (9-2*5/3 + 7 /3*99/4*2998 +10 * 568/14 )) - (-4*3)/ (16-3*2) )'
print('re:', input_exp, '=', cal(input_exp))
print('eval:', input_exp, '=', eval(input_exp))

while True:
    input_exp = input('>>>')
    if input_exp.strip().upper() == 'Q':
        break
    print(input_exp, '=', cal(input_exp),'\n---------------------------------------')
```
