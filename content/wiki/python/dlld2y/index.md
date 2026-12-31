---
title: "03-5-内置函数"
date: 2019-11-09T14:03:13+00:00
lastmod: 2019-11-09T14:03:13+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "dlld2y"
yuque_url: "https://www.yuque.com/duduniao/python/dlld2y"
weight: 6
---
## 1. 内置函数

在 Python 解释器启动时自动导入内存中的函数，不需要而外导入模块或者自定义的函数称之为内置函数，目前截至 Python 3.6.5 版本，内置函数一共68个：

![image.png](img_001.webp)

此学习笔记只展示常用的一些内置函数，各种数据类型相关的如 str()，list() 等不介绍。

---

## 2. 和数字相关

### 2.1. 进制转换相关

#### 2.1.1. bin/oct/int/hex

```
1.	bin()
		format: bin(number) --> str
    man:		将整数表示为二进制格式，以 0b 开头
2.	oct()
		format: oct(number) --> str
    man:		将整数表示为八进制格式，以 0o 开头
3.	hex()
		format: hex(number) --> str
    man:		将整数表示为十六进制格式，以 0x 开头
4.	int()
		format: int(x) --> int
    				int('str', base=10) --> int
		man:		将指定的数字(二进制、八进制等)转为整数，或者将指定格式的字符串转为整数
```

```python
# 十进制转其他进制
print(bin(18))  # 10-->2
print(oct(18))  # 10-->8
print(hex(18))  # 10-->16

# 其他进制转换为十进制
print(int(0b10010), int('10010', 2))  # 2-->10
print(int(0o22), int('22', 8))      # 8-->10
print(int(0x12), int('12', 16))     # 16-->10
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```python
0b10010
0o22
0x12
18 18
18 18
18 18
```

### 2.2. 运算相关

#### 2.2.1. abs/divmod/round

```
1.	abs
		format:	abs(number) -> number
    man:		返回指定数字的绝对值
2.	divmod
		format:	divmod(x, y) -> (quotient, remainder)
    man:		返回商和余数的元祖
3.	round
		format:	round(number[, ndigits]) -> floating point number
    man:		对指定数字进行四舍五入，可以指定保留的小数位
```

```python
print('取绝对值:', abs(10), abs(-10.24))
print('取商余数:', divmod(10, 3), divmod(-10, 4))  # 除不尽时向下取整得商，然后被除数-商x除数
print('保留小数:', round(3.141592, 2), round(3.141592, 3))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```
取绝对值: 10 10.24
取商余数: (3, 1) (-3, 2)
保留小数: 3.14 3.142
```

#### 2.2.2. sum/min/max

```
1.	sum
		format:	sum(sequence[, start]) -> value
    man:		对序列求和，并和start相加，默认start为0
2.	min
		format:	min(iterable[, key=func]) -> value
    				min(a, b, c, ...[, key=func]) -> value
    man:		在不指定 func 情况下，返回可迭代对象中最小数字或者返回参数中最小数字
    				在指定 func 情况下，先将所有需要比较的对象通过 func 处理，然后再比较大小
3.	max
		format:	max(iterable[, key=func]) -> value
    				max(a, b, c, ...[, key=func]) -> value
    man:		在不指定 func 情况下，返回可迭代对象中最大数字或者返回参数中最小数字
    				在指定 func 情况下，先将所有需要比较的对象通过 func 处理，然后再比较大小
```

```python
print('序列:', sum(range(101)))
print('列表求和:', sum([x for x in range(0, 101, 3) if x % 5 == 0]))
print('生成器求和:', sum((x for x in range(0, 101, 3) if x % 5 == 0), 10000))

print('求最小值:', min((x if x % 2 == 0 else -x for x in range(10))))
print('求最小值:', min((x if x % 2 == 0 else -x for x in range(10)), key=abs))
print('求最小值:', min((x if x % 2 == 0 else -x for x in range(10)), key=lambda x: -x))

print('求最大值:', max((x if x % 2 == 0 else -x for x in range(10))))
print('求最大值:', max((x if x % 2 == 0 else -x for x in range(10)), key=abs))
print('求最大值:', max((x if x % 2 == 0 else -x for x in range(10)), key=lambda x: -x))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```
序列: 5050
列表求和: 315
生成器求和: 10315
求最小值: -9
求最小值: 0
求最小值: 8
求最大值: 8
求最大值: -9
求最大值: -9
```

---

## 3. 作用域相关

### 3.1. globals/locals

```
1.	globals
		format:	globals() -> dictionary
    man:		返回当前名称空间的全局变量(普通变量、函数名等)信息
2.	locals
		format:	locals() -> dictionary
    man:		返回当前名称空间的局部变量(普通变量、函数名等)信息
```

```python
def func01():
    a, b = 1, 3
    def func02(): pass
    print("局部变量信息:", locals())


var = 1
print("全局变量信息:", globals())
func01()
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```
全局变量信息: {'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': <_frozen_importlib_external.SourceFileLoader object at 0x0000021AE1DDF748>, '__spec__': None, '__annotations__': {}, '__builtins__': <module 'builtins' (built-in)>, '__file__': 'E:/App_data/pycharm/learn/day05/func-01.py', '__cached__': None, 'func01': <function func01 at 0x0000021AE22C8318>, 'var': 1}
局部变量信息: {'a': 1, 'b': 3, 'func02': <function func01.<locals>.func02 at 0x0000021AE22C84C8>}
```

---

## 4. 数据结构相关的

### 4.1. ord/chr/repr

```
1.	ord
		format:	ord(c)  --> int
    man:		返回 unicode 字符的编码
2.	chr
		format:	chr(n)  --> char
    man:		返回 unicode 编码对于的字符，可用于生产随机的字符串
3.	repr
		format: repr(obj)
    man:		在打印时，更加清晰的显示字符串和其它数据类型的区别    
```

```python
print(ord('a'))
print(chr(97))

var1, var2 = [1], '[1]'
print(var1, var2)               # 无法区分 var1 和 var2 的数据类型
print(repr(var1), repr(var2))   # 字符串 var2 带有 ' '
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```python
97
a
[1] [1]
[1] '[1]'
```

### 4.2. zip/reversed/sorted/filter/map

```
1.	zip
		format:	zip(iter1 [,iter2 [...]]) --> zip itertor
    man:		接收可迭代对象，生成按顺序同时对每一个对象中的元素取值的迭代器
2.	reversed
		format:	reversed(sequence) --> reversed itertor
    man:		接收序列，生产反转后的迭代器
3.	sorted
		format:	sorted(iterable, key=None, reverse=False) --> list
    man:		接收可迭代对象，按照 key 指定的函数进行排序，并返回排序后的列表
4.	filter
		format:	filter(function or None, iterable) --> filter itertor
    man:		将所有可迭代对象中的元素传递给function处理，将function处理结果为True的元素以迭代器方式返回
5.	map
		format:	map(func, iterables) --> map itertor
    man:		将所有可迭代对象中的元素传递给function处理，将function处理结果作为迭代器返回
```

```python
ret = zip(range(1, 5), range(10, 50, 10), range(100, 500, 100))
print('zip对象 可迭代') if '__iter__' in dir(ret) else print('zip对象 不可迭代')
print('zip对象 是迭代器') if '__iter__' in dir(ret) and '__next__' in dir(ret) else print('zip对象 不是迭代器')
print(list(ret))
print('------------------------------------------------------')

var = [1, 3, 9, 4, 2, 0, -5, -1]
ret = reversed(var)
print('reversed对象 可迭代') if '__iter__' in dir(ret) else print('reversed对象 不可迭代')
print('reversed对象 是迭代器') if '__iter__' in dir(ret) and '__next__' in dir(ret) else print('reversed对象 不是迭代器')
print(list(ret))
print('------------------------------------------------------')

var = [1, 3, 9, 4, 2, 0, -5, -1]
print(sorted(var))
print(sorted(var, key=abs))
print(sorted(var, key=abs, reverse=True))
print('------------------------------------------------------')

ret = filter(lambda x: x % 10 == 0, range(100))
print('filter对象 可迭代') if '__iter__' in dir(ret) else print('filter对象 不可迭代')
print('filter对象 是迭代器') if '__iter__' in dir(ret) and '__next__' in dir(ret) else print('filter对象 不是迭代器')
print(list(ret))
print('------------------------------------------------------')

ret = map(lambda x: x//5, range(0, 101, 10))
print('map对象 可迭代') if '__iter__' in dir(ret) else print('map对象 不可迭代')
print('map对象 是迭代器') if '__iter__' in dir(ret) and '__next__' in dir(ret) else print('map对象 不是迭代器')
print(list(ret))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```
zip对象 可迭代
zip对象 是迭代器
[(1, 10, 100), (2, 20, 200), (3, 30, 300), (4, 40, 400)]
------------------------------------------------------
reversed对象 可迭代
reversed对象 是迭代器
[-1, -5, 0, 2, 4, 9, 3, 1]
------------------------------------------------------
[-5, -1, 0, 1, 2, 3, 4, 9]
[0, 1, -1, 2, 3, 4, -5, 9]
[9, -5, 4, 3, 2, 1, -1, 0]
------------------------------------------------------
filter对象 可迭代
filter对象 是迭代器
[0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
------------------------------------------------------
map对象 可迭代
map对象 是迭代器
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
```

---

## 5. 其他类型

### 5.1. input/print

```
1.	input
		format:	input(prompt=None) --> str
    man:	接收标准输入的内容，并将其作为字符串保存。使用 EOF(*nix: Ctrl-D, Windows: Ctrl-Z+Return) 强制结束
2.	print
		format:	print(value, ..., sep=' ', end='\n', file=sys.stdout, flush=False)
    man:		写指定内容到指定文件。
    				file:  a file-like object (stream); defaults to the current sys.stdout.
						sep:   string inserted between values, default a space.
						end:   string appended after the last value, default a newline.
						flush: whether to forcibly flush the stream.
```

### 5.2. eval/exec

```
1.	eval
		format:	eval(source, globals=None, locals=None)
    man:	将字符串格式的代码执行，并返回结果
2.	exec
		format:	exec(source, globals=None, locals=None)
    man:	将字符串格式的代码执行，不返回结果
######################################################
eval/exec 两个内置函数属于非常危险的操作，一定要确认来源可靠：
		* 从文件读取的内容不可以使用eval/exec
    * 用户传递的内容不可以使用eval/exec
    * 从互联网上下载的内容不可以使用eval/exec
```

```python
exp = 'sum(range(1,101))'
func01 = lambda x : x ** 5
func02 = lambda x : print(x ** 5)

ret1 = eval(exp)
ret2 = eval('func01(2)')
ret3 = eval('func02(2)')
print('eval:', ret1, ret2, ret3)

ret1 = exec(exp)
ret2 = exec('func01(2)')
ret3 = exec('func02(2)')
print('exec:', ret1, ret2, ret3)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/func-01.py

```
32
eval: 5050 32 None
32
exec: None None None
```

### 5.3. dir/help

```
1.	dir
		format:	dir([object]) -> list of strings
    man:	当前对象可调用的方法
2.	help
		format:	help(object) -> document
    man:	当前对象的帮助文档
```

### 5.4. id

```
1.	id
		format:	id(obj) --> int
    man:	返回变量的内存地址，如果a,b两个变量内存地址相同，那么 a is b --> True
```

### 5.5. callable

```
1.	callable
		format:	callable(obj)  --> True/False
    man:		判断一个对象是否可以被调用，如函数就是可调用的
```

---

## 6. 反射

链接：[https://www.yuque.com/heyingsheng/xum17d/xr42k4#jYUwJ](https://www.yuque.com/heyingsheng/xum17d/xr42k4#jYUwJ)
