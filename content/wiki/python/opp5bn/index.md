---
title: "03-2-闭包和装饰器"
date: 2019-09-29T02:04:03+00:00
lastmod: 2019-09-29T02:04:03+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "opp5bn"
yuque_url: "https://www.yuque.com/duduniao/python/opp5bn"
weight: 3
---
## 1. 函数名

### 1.1. 函数名的本质

函数名和变量名类似，都是一个指向某个内存地址的指针。既然函数名是一个指向函数代码块的内存地址，那么只要具备同样指针的变量都可以执行函数的功能。

```python
def func01(n):
    return n**2


func02 = func01
print("func01: %s, value: %s" % (func01, func01(10)))
print("func02: %s, value: %s" % (func02, func02(10)))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/03-func.py

```
func01: <function func01 at 0x00000202707983A8>, value: 100
func02: <function func01 at 0x00000202707983A8>, value: 100
```

### 1.2. 函数作为参数和返回值

既然函数名只是一个内存地址段的指针,那么函数名就能作为一个形参或者返回值,这种场景常用于闭包和装饰器中.

```python
def func01(n):
    return n**2


def func02(func, var):
    ret = func(var)
    return "%s --> %s" % (var, ret)


def func03():
    def func04(n):
        return n + 100
    return func04


print(func02(func01, 10))
print(func03()(10))  # func03()(10) --> func04(10) --> 110
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/03-func.py

```
10 --> 100
110
```

---

## 2. 闭包

### 2.1. 闭包函数的定义

内层函数引用了外层函数中的变量就称为闭包函数.

```python
def func01():  # 闭包函数，因为 func02 引用了 外层函数的变量 a, b
    a = 1
    b = 2
    
    def func02():
        print(a, b)


def func01():  # 不是闭包函数，func02中的a,b是由实参赋值的属于func02的局部函数
    a = 1
    b = 2
    
    def func02(a, b):
        print(a, b)


def func01(a, b):  # 闭包函数，因为 func02 引用了 外层函数的变量 a, b
    def func02():
        print(a, b)


a, b = [1, 2]


def func01():  # 不是闭包函数，func02中的a,b是全局变量
    def func02():
        print(a, b)
```

### 2.2. 闭包的用途

在使用函数编程的代码中有这样两个建议:

- 尽可能的避免在函数内修改全局变量
- 尽可能的使用局部变量而非全局变量

在这个要求上有一个现实的问题,如果使用局部变量,那么函数每调用一次就会在新的名称空间中创建一个新的局部变量,而且这个局部变量在函数二次调用是无法被引用,举个栗子:

使用函数去计算一个复杂数学函数时，当输入一个 x，返回一个 y 。假设这个函数计算过程非常复杂，耗时很久，而且后面的代码还会频繁使用到这个之前的计算结果。此时如果使用局部变量，会导致结果无法被复用，每次调用函数都得重复计算一次，非常耗时，例如：

```python
# Author: 轻课-何应生
import time


def func01(x):
    y = 0
    for i in range(5):
        y += x ** i
        time.sleep(0.05)
    return y


def func02():
    map_x_y = {}

    def func03(x):
        if x in map_x_y:
            return map_x_y[x]
        else:
            ret = func01(x)
            map_x_y[x] = ret
        return map_x_y[x]
    return func03


def timer(func, num):
    start = time.time()
    for i in range(num):
        ret = func(i)
        # print('%s: %s --> %s' % (func.__name__, i, ret))
    stop = time.time()
    print('%s耗时: %s' % (func.__name__, stop - start))


func04 = func02()  # 将func03赋值给func04,会保存func02中的局部变量map_x_y，不仅提高的速度，而且不会污染全局变量
timer(func01, 10)  # 第一次调用耗时 3.13s
timer(func01, 10)  # 第二次调用耗时 3.12s
timer(func04, 10)  # 第一次调用耗时 3.13s
timer(func04, 10)  # 第二次调用耗时 0.0 s
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/04-python.py

```
func01耗时: 3.118197441101074
func01耗时: 3.1135804653167725
func03耗时: 3.0992133617401123
func03耗时: 0.0
```

又例如在处理网页内容时，会请求 URL ，请求一个新的URL过程是比较慢的，如果需要多次请求同一个URL，那么可以将这个URL对应的网页源代码保存起来，这样当下次再次请求时，直接调用即可。

```python
# Author: 轻课-何应生
import time
from urllib import request


def get_url_source():
    html_resource_dict = {}

    def get_html(url):
        if url in html_resource_dict:
            return html_resource_dict[url]
        else:
            ret = request.urlopen(url)
            html_resource_dict[url] = ret.read().decode('utf-8')
            return html_resource_dict[url]
    return get_html


get_url_source = get_url_source()
url = 'http://www.baidu.com'
start = time.time()
get_url_source('http://www.baidu.com')
print('第一次访问: %.5fs' % (time.time() - start))
start = time.time()
get_url_source('http://www.baidu.com')
print('第二次访问: %.5fs' % (time.time() - start))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/04-python.py

```
第一次访问: 0.18685s
第二次访问: 0.00000s
```

---

## 3. 装饰器

### 3.1. 引子

1. 假设需要统计多个函数的执行时间，为了能实现代码复用和简洁，将执行时间统计的代码块设计成一个新的函数

```python
import time
def timer(func):
    start = time.time()
    ret = func()
    end = time.time()
    print(end - start)
    return ret
# func01()     # 原来的调用方式
timer(func01)  # 新的调用方式
```

2. 为了能够让函数正常传参（通过位置传参或者关键词传参）,使用 *args和 **kwargs 接收参数

```python
import time
def timer(func, *args, **kwargs):
    start = time.time()
    ret = func(*args, **kwargs)
    end = time.time()
    print(end - start)
    return ret

def func01(a, b):
    return a+b

# func01()     # 原来的调用方式
timer(func01, 1, 2)  # 新的调用方式
```

3. 上述代码存在一个问题, 即函数的调用方式发生的变化, 即func01() --> timer(func01), 导致所有调用的地方可能都得修改, 很麻烦, 于是修改函数名指向的函数, 将 func01 直接指向到 时间统计函数.

```python
import time

def timer(func):
    def inner(*args, **kwargs):
        start = time.time()
        ret = func(*args, **kwargs)
        end = time.time()
        print(end - start)
        return ret
    return inner

def func01(a, b):
    return a+b

# func01()     # 原来的调用方式
func01 = timer(func01)  # 修改func01的指向
func01(1, 2)   # 直接调用func01(),相当于原来的代码增加了一个函数名重新赋值的步骤
```

4. 在使用上述装饰器时, 针对每个函数需要重新赋值函数名, 比较麻烦. Python中使用 @timer 可以替代重命名过程, 这样调用方式就不需要发生变化, 只需要在被装饰函数前使用 @指定装饰器函数即可.

```python
import time
def timer(func):
    def inner(*args, **kwargs):
        start = time.time()
        ret = func(*args, **kwargs)
        end = time.time()
        print(end - start)
        return ret
    return inner

@timer
def func01(a, b):
    return a+b

func01(1, 2)
```

5. 在使用中存在一问题, 如果在函数中获取了函数名, 那么由于执行了 func01=timer(func01) 导致赋值后 func01 的函数名字变成了 inner, 为了解决这个问题,引入新的装饰器

```python
import time
def timer(func):
    def inner(*args, **kwargs):
        start = time.time()
        ret = func(*args, **kwargs)
        end = time.time()
        print(end - start)
        return ret
    return inner

@timer
def func01(a, b):
    print(func01.__name__)  # --> inner
    return a+b

func01(1, 2) 
```

===>>>

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start = time.time()
        ret = func(*args, **kwargs)
        end = time.time()
        print(end - start)
        return ret
    return inner

@timer
def func01(a, b):
    print(func01.__name__)  # --> func01
    return a+b

func01(1, 2)
```

6. 上线前需要测试所有函数的执行时间, 采用timer装饰器实现, 上线后大概率需要撤掉所有时间统计的功能, 实现一个开关功能是有必要的:

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        if flag:
            start = time.time()
            ret = func(*args, **kwargs)
            end = time.time()
            print(end - start)
        else:
            ret = func(*args, **kwargs)
        return ret
    return inner

@timer
def func01(a, b):
    print(func01.__name__)
    return a+b

flag = False  # 当需要统计时间时, 设置flag为True, 否则为False
func01(1, 2)
```

### 3.2. Python装饰器

#### 3.2.1. Python装饰器格式

```python
# 装饰器定义
def func(func_name):
    @wraps(func_name)
    def inner(*args, **kwargs):
        pass  # 函数执行前代码
        ret = func_name()
        pass  # 函数执行后代码
        return ret
    return inner
# 装饰器调用
@func
func_name
```

装饰器的使用场景:

- 在项目编程中, 对于已经写好的函数是不能轻易修改的, 当需要在当前函数基础上增加新的功能时使用
- 有时也会写一些装饰器, 在需要的功能场景中直接使用, 如登陆和注册功能, 日志记录功能等

#### 3.2.2. 多个装饰器

```python
from functools import wraps

def wrapper1(func):
    @wraps(func)
    def inner1(*args, **kwargs):
        print('inner1 装饰前')
        ret = func(*args, **kwargs)
        print('inner1 装饰后')
        return ret
    return inner1

def wrapper2(func):
    @wraps(func)
    def inner2(*args, **kwargs):
        print('inner2 装饰前')
        ret = func(*args, **kwargs)
        print('inner2 装饰后')
        return ret
    return inner2

@wrapper1     # --> inner1()
@wrapper2     # --> inner2()
def test():
    pass

test()
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day04/05-func.py

```
inner1 装饰前
inner2 装饰前
inner2 装饰后
inner1 装饰后
```

当存在多个装饰器时, 装饰的顺序时从下到上嵌套, 即里被装饰函数最近的装饰器先装饰.

#### 3.2.3. 带参数的装饰器

装饰器本身也可以带参数, 如wraps装饰就可以携带函数名作为参数, 如[3.1. 引子](#2D9Dg)中的flag开关就可以用参数传递进去.

带参数的装饰器会先执行带参数的函数, 然后生成新的装饰器去装饰被装饰函数

```python
import time
from functools import wraps
flag = False


def timer(flag):
    def outer(func):
        @wraps(func)
        def inner(*args, **kwargs):
            if flag:
                start = time.time()
                ret = func(*args, **kwargs)
                end = time.time()
                print(end - start)
            else:
                ret = func(*args, **kwargs)
            return ret
        return inner
    return outer


@timer(flag)    # timer(flag) 会先执行,得到 @outer装饰器
def func01(a, b):
    print(func01.__name__)
    return a+b


func01(1, 2)
```
