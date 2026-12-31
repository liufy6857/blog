---
title: "05-1-random模块"
date: 2019-10-09T08:15:02+00:00
lastmod: 2019-10-09T08:15:02+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "zocb7k"
yuque_url: "https://www.yuque.com/duduniao/python/zocb7k"
weight: 10
---
## 1. random 常用方法

```
1. 	random.randrange()   ---> int
		Format: random.randrange(start, stop=None, step=1)
		Man: 返回指定范围区间内的随机整数， start ≤ N < stop
2. 	random.randint()
		Format: random.randint(start,end)   ---> int
		Man: 返回 start ≤ N ≤ end 的随机整数，效果与 random.randrange(start,end+1) 一致
3. 	random.choice()
		Format: random.choice(seq)   ---> ele
		Man: 返回序列中的一个元素，不支持字典
4. 	random.choices()
		Format: random.choices(population, weights=None, *, cum_weights=None, k=1)   ---> list
		Man: 从 population 序列中返回 k 个元组组成的列表，元素可能会重复
5. 	random.sample()
		Format: random.sample(population,k)   ---> list
		Man: 从 population 序列中返回 k 个元组组成的列表，每个索引的元素最多出现一次
6. 	random.shuffle()
		Format: random.shuffle(x)   ---> None
		Man: 对序列x(x必须支持索引)中的元素进行随机排序,常用于洗牌中
7. 	random.random()
		Format: random.random()   ---> float
		Man: 返回 0 ≤ N < 1 中的任意浮点数
8. 	random.uniform()
		Format: random.uniform(a,b)   ---> float
		Man: 返回 a ≤ N ≤ b 的随机浮点数
```

## 2. 案例

### 2.1. 基本功能

#### 2.1.1. 取整数

```python
import random
# 从 [100-200] 闭区间任意取10个整数，可以重复取值
for i in range(10):
    print(random.randint(100, 200), end=' ')
print('\n----------------------------------------')

for i in range(10):
    print(random.randrange(100, 201), end=' ')
print('\n----------------------------------------')

for i in random.choices(range(100, 201), k=10):
    print(i, end=' ')
print('\n----------------------------------------')

# 从 [100-200] 闭区间任意取10个整数，且不可重复
for i in random.sample(range(100, 201), k=10):
    print(i, end=' ')
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/random_module.py

```
125 158 193 108 101 101 175 139 105 199 
----------------------------------------
156 152 122 178 114 128 108 176 187 165 
----------------------------------------
118 100 169 102 192 174 188 172 153 150 
----------------------------------------
128 131 148 168 107 155 183 172 122 143
```

#### 2.1.2. 取浮点数

```python
import random
# 取 (1-2) 开区间的浮点数
print([round(random.random() + 1, 2) for i in range(10)])
print([round(random.uniform(1, 2), 2) for j in range(10)])
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/random_module.py

```
[1.87, 1.22, 1.42, 1.26, 1.14, 1.71, 1.23, 1.11, 1.54, 1.1]
[1.96, 1.54, 1.48, 1.94, 1.17, 1.1, 1.81, 1.49, 1.82, 1.49]
```

#### 2.1.3. 抽签

```python
import random
var = ['a', 'b', 'c', 'd', 'e', 'f']
# 从var中随机抽五个元素组成新的列表
print([var[random.randint(0, len(var))] for i in range(5)])   # 可重复
print([random.choice(var) for i in range(5)])                 # 可重复
print(random.choices(var, k=5))                               # 可重复
print(random.sample(var, k=5))                                # 不可重复
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/random_module.py

```
['c', 'e', 'b', 'b', 'a']
['a', 'c', 'a', 'd', 'b']
['f', 'a', 'a', 'b', 'a']
['e', 'c', 'd', 'f', 'a']
```

#### 2.1.4. 洗牌

```python
import random
var = ['a', 'b', 'c', 'd', 'e', 'f']
# 打乱 var 顺序
for i in range(5):
    random.shuffle(var)
    print(var)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day05/random_module.py

```
['a', 'c', 'e', 'b', 'f', 'd']
['f', 'c', 'd', 'e', 'a', 'b']
['f', 'a', 'd', 'e', 'b', 'c']
['f', 'e', 'b', 'a', 'c', 'd']
['b', 'f', 'c', 'd', 'e', 'a']
```

#### 2.1.6. 生成验证码

```python
# Author: 轻课-何应生
"""
    1. 实现纯数字的验证码
    2. 实现数字+小写字母的验证码
"""
import random


def verify_code(length=4, num_type=True):
    """
    根据传入的整数生产指定长度的验证码字符串
    :param num_type: 是否为纯数字验证码。True: 纯数字验证码，False: 数字+小写字母验证码
    :param length: 指定验证码的长度，int 类型参数，默认为 4
    :return: 返回验证码字符串
    """
    ret = ''
    if num_type:
        char_pool = [x for x in range(48, 58)]
    else:
        char_pool = [x for x in range(48, 58)] + [y for y in range(97, 122)]
    for i in range(length):
        ret += chr(random.choice(char_pool))
    return ret


print(verify_code(6))
print(verify_code(6, False))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe homewrok-1.py

```
870802
caqk93
```
