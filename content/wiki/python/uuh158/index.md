---
title: "03-3-迭代器和生成器"
date: 2021-01-10T01:10:14+00:00
lastmod: 2021-01-10T01:10:14+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "uuh158"
yuque_url: "https://www.yuque.com/duduniao/python/uuh158"
weight: 4
---
## 1. 迭代器

### 1.1. 迭代器和可迭代类型

可迭代类型：如果一个数据类型中有 iter方法 ,那么这个数据类型就是可迭代类型

迭代器类型：如果一个数据类型中有iter和next方法,那么这个数据类型就是一个迭代器类型

```python
def is_iter(var):
    if '__iter__' in list(dir(var)) and '__next__' in list(dir(var)):
        print("%s 是迭代器类型" % type(var))
    elif '__iter__' in list(dir(var)):
        print("%s 是可迭代类型" % type(var))
    else:
        print("%s 不是可迭代类型" % type(var))


fp = open(r'E:\App_data\pycharm\learn\day04\test.txt', 'r')
for i in [123, 0.123, True, [1], (1,), {1: 'a'}, {}, range(10), fp]:
    is_iter(i)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/06-iter.py

```
<class 'int'> 不是可迭代类型
<class 'float'> 不是可迭代类型
<class 'bool'> 不是可迭代类型
<class 'list'> 是可迭代类型
<class 'tuple'> 是可迭代类型
<class 'dict'> 是可迭代类型
<class 'dict'> 是可迭代类型
<class 'range'> 是可迭代类型
<class '_io.TextIOWrapper'> 是迭代器类型
```

### 1.2. 手动构造迭代器

```python
ran = range(5)        # range 类型的可迭代对象
ret = ran.__iter__()  # 使用__iter__()方法将其转为迭代器
print(type(ret))      # type -> range_iterator
print('__next__' in list(dir(ret)))  # 此时ret存在 __next__() 方法
print(ret.__next__())  # 使用 __next__() 可以依次取值，取到所有值后报错: StopIteration
print(ret.__next__())
print(ret.__next__())
print(ret.__next__())
print(ret.__next__())
print(ret.__next__())
```

for 循环的本质就是通过 __iter__() 方法构造一个迭代器, 然后通过 __next__() 方法取值, 直到出现 StopIteration 停止, 如下代码所示:

```python
lst = [1, 2, 3, 4]

ret = lst.__iter__()
while True:
    try:
        print(ret.__next__())
    except StopIteration:
        break
```

### 1.3. 迭代器的调用方式

迭代器的调用方式有三种:

- 使用 for 循环遍历所有迭代器中的元素
- 使用 __next__() 方法获取迭代器中指定数量的元素, 通常也是配合 for 循环和 while 循环来使用
- 使用 列表或者元组等构造方式, 将迭代器中所有元素实例化成列表或者元组中的元素

```python
import time


def read_file(file_path, mode='r', encode='UTF-8', key_word='', sleep=0.01):
    with open(file_path, mode=mode, encoding=encode) as fp:
        while True:
            line = fp.readline().strip('\n')
            if (key_word != '' and key_word in line) or key_word == '':
                yield line
            else:
                time.sleep(sleep)


iter1 = read_file(r'E:\App_data\pycharm\learn\day04\files\interface.log', key_word='ERROR')
iter2 = read_file(r'E:\App_data\pycharm\learn\day04\files\interface.log', key_word='WARN')
iter3 = read_file(r'E:\App_data\pycharm\learn\day04\files\interface.log', key_word='INFO')

for info in iter1:
    pass

iter2.__next__()

list(iter3)
```

### 1.4. 迭代器的特点和优势

1. 迭代器的特点:

- 一个一个的取值，而不是一次性把所有数据都创建出来,迭代器中的数据不取不创建
- 只能按照顺序取，不能跳过也不能回头
- 一个迭代器中的数据只能从头到尾取一次
- 使用for循环可以取可迭代类型中的值, 原理是生成迭代器,再通过 __next__() 方法循环取值

2. 迭代器的优势:

- 迭代器并不是一次性生成所有数据, 而是每次取值根据 __next__() 方法来生成需要取的值, 因此可以节省内存

---

## 2. 生成器

生成器类似于迭代器, 符合迭代器的所有特点, 通过指定的规则来生成需要的值, 并且每次只生成一个值. 这种方式的好处就是节约内存, 只在需要的时候取合适的值, 避免了一次性取过多的值消耗内存.

### 2.1. 生成器函数

使用函数来实现一个生成器, 在函数中使用 yield 返回函数的返回值, 而不是使用 return. 这样可以每次只取一个值, 而不是取出所有值. 使用生成器的时候, 一般根据需要使用 __next__() 方法取出需要的值.

需要注意的是, 一个生成器 ret 符合迭代器的特点, 只能按顺序依次取值.

```python
def gen(n):
    for i in range(n):
        yield i**2

ret = gen(100)
for i in range(3):
    print('===>>', ret.__next__())
for i in range(3):
    print('===<<', ret.__next__())
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/07-gen.py

```
===>> 0
===>> 1
===>> 4
===<< 9
===<< 16
===<< 25
```

日志文件监听案例

```python
# Author: 轻课-何应生
import time


def read_file(file_path, key_word=''):
    with open(file_path, 'r', encoding='UTF-8') as fp:
        while True:
            line = fp.readline().strip('\n')
            if key_word != '' and key_word in line:
                yield line
            else:
                time.sleep(0.005)  # 避免死循环导致异常


for i in read_file(r'E:\App_data\pycharm\learn\day04\files\interface.log', key_word='ERROR'):
    print(i)
```

通常的文件读取会作为一个独立的功能模块, 读取文件的函数通常使用 生成器来做, 调用方可以根据实际情况取得需要的内容, 而不是一次性把所有内容返回

### 2.2. 生成器表达式

生成器表达式语法和列表推导式一致, 只需要将列表推导式中的 [ ] 改为 ( )即可.

生成器表达式用于逻辑简单且不需要重复生产的生产器，生成器函数用于定义比较复杂的生成器生成方式，且具备很好的再利用性.

```python
g = (x**2 for x in range(100) if x % 2 == 0)

for i in range(5):
    print(g.__next__(), end='\t')  # 0	4	16	36	64
```

### 2.3. 生成器的面试题

生成器/迭代器相关的面试题需要注意两点:

- 生成器，迭代器是都只能取一次数据,
- 需要判断清楚哪些是生成迭代器的代码, 哪些是调用的代码, 生成的时候各个变量不会被赋值执行
- 在分析时, 需要将嵌套的迭代器拆分开来, 然后从内到外依次推导

1. 面试题1

```python
def demo():
    for i in range(4):
        yield i


g = demo()
g1 = (i for i in g)
g2 = (i for i in g1)

print(list(g1))  # g1 = (i for i in g) = (i for i in demo())--> [0, 1, 2, 3]
print(list(g2))  # g2 = (i for i in g1), 由于g1已经被取完值，所以 g1 为空
"""
    假设 不调用 list(g1)，那么 g2 的推导过程如下:
    g2 = (i for i in g1) = (i for i in (i for i in g)) = (i for i in (i for i in demo)) = (i for i in (0,1,2,3)) --> [0, 1, 2, 3]
"""
```

2. 面试题2

```python
def add(n, i):
    return n + i

def test():
    for i in range(4):
        yield i

g = test()
for n in [1, 10]:
    g = (add(n, i) for i in g)

print(list(g))
"""
    for n in [1, 10]:
        g = (add(n, i) for i in g)
    拆分如下:
    n = 1 ; g = (add(n, i) for i in g)  # 注意此时 n 不会被赋值到生成器中
    n = 10 ; g = (add(n, i) for i in g) = (add(n, i) for i in (add(n, i) for i in test()))
        --> 带入 n = 10后 --> g = (add(10, i) for i in (add(10, i) for i in test()))
        = (add(10, i) for i in (add(10, i) for i in (0,1,2,3)))
        = (add(10, i) for i in (10, 11, 12, 13))
        = (20, 21, 22, 23)
    list(g) = [20, 21, 22, 23]
"""
```
