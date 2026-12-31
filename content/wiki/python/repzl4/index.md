---
title: "05-6-json/pickle模块"
date: 2020-02-20T04:24:20+00:00
lastmod: 2020-02-20T04:24:20+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "repzl4"
yuque_url: "https://www.yuque.com/duduniao/python/repzl4"
weight: 15
---
## 1. json 模块

在不同编程语言中进行数据传输时，常常需要使用一个约定俗成的独立数据类型。如使用 Python 调用 Java 语言编写的接口数据时，Java 需要将数据封装成指定的格式，然后转成字符串后经过磁盘或者网络进行传输到 Python 程序中，Python 使用指定的方式将数据转换为 Python 自己能识别的数据格式。目前最常用的是 JSON 数据格式和 YAML 格式。

### 1.1. json 数据类型

json 数据类型在 Python 中是一个字符串，并且 json 数据类型只支持 python 中的 字典、列表、字符串、数字、布尔值和None，其它的数据类型不支持。在 json 中，字符串是使用双引号表示，python 解释器中是单引号。

以下是 Python 和 Json 数据类型对应关系：

```
Python						Json
----------------
dict				-->		object
list,tuple	-->		array
str					-->		string
int,float		-->		number
True				-->		true
False				-->		false
None				-->		null
```

### 1.2. json 常用方法

```
1.	json.dumps()
	  fromat:	json.dumps(obj,ensure_ascii=True,indent=n,sort_keys=False)  --> json str
    man:	将Python对象转为json格式的字符串。indent为缩进值，默认不缩进，sort_key为是否按照key排序
    		  默认使用ascii编码来解析python对象，涉及到中文是使用ensure_ascii=False可以解决乱码问题

2.	json.loads()
	  format:	json.loads(obj,sort_keys=False)  --> Python data type
    man:	将json对象转为Python数据类型
    
3.	json.dump()
	  format:	json.dump(obj,fp,ensure_ascii=True, indent=n,sort_keys=False)
	  man:	将Python对象转为json格式后写入指定文件描述符中

4.	json.load()
	  format:	json.load(fp,sort_keys=False)
    man:	将文件中的json格式字符串转为python数据类型
```

### 1.3. 案例

#### 1.3.1. Python的字典和json对象的对比

```python
import json

my_dict = {
    'id': 123456,
    'name': 'zhangsan',
    'sex': 'man',
    'age': 18,
    'hobby': ['game', 'read book', 'talking'],
    'work': False,
    'student': True,
    'money': None,
    'like_food': ('apple', 'banana')
}

ret = json.dumps(my_dict)
print(my_dict)
print(ret)
print(type(my_dict), '--->', type(ret))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day07/01-json.py

```
{'id': 123456, 'name': 'zhangsan', 'sex': 'man', 'age': 18, 'hobby': ['game', 'read book', 'talking'], 'work': False, 'student': True, 'money': None, 'like_food': ('apple', 'banana')}
{"id": 123456, "name": "zhangsan", "sex": "man", "age": 18, "hobby": ["game", "read book", "talking"], "work": false, "student": true, "money": null, "like_food": ["apple", "banana"]}
<class 'dict'> ---> <class 'str'>
```

#### 1.3.2. 数据转换

```python
import json
dic = {'name': 'zhangsan', 'age': 18, 'hobby': ['game', 'read book', 'talking'], 'work': False, 'money': None}

ret_json = json.dumps(dic)
ret_dict = json.loads(ret_json)
print(type(ret_json), '\t', ret_json)
print(type(ret_dict), '\t', ret_dict)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day07/01-json.py

```
<class 'str'> 	 {"name": "zhangsan", "age": 18, "hobby": ["game", "read book", "talking"], "work": false, "money": null}
<class 'dict'> 	 {'name': 'zhangsan', 'age': 18, 'hobby': ['game', 'read book', 'talking'], 'work': False, 'money': None}
```

#### 1.3.3. 读写文件

```python
import json
dic = {'name': 'zhangsan', 'age': 18, 'hobby': ('game', 'read book', 'talking'), 'work': False, 'money': None}
with open('json.text', 'w+', encoding='utf-8') as f:
    json.dump(dic, indent=2, fp=f)
    f.seek(0, 0)
    print(f.read())

print('----------------------------')
with open('json.text', 'r', encoding='utf-8') as f:
    ret = json.load(fp=f)
    print(type(ret), ret)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day07/01-json.py

```
{
  "name": "zhangsan",
  "age": 18,
  "hobby": [
    "game",
    "read book",
    "talking"
  ],
  "work": false,
  "money": null
}
----------------------------
<class 'dict'> {'name': 'zhangsan', 'age': 18, 'hobby': ['game', 'read book', 'talking'], 'work': False, 'money': None}
```

---

## 2. pickle 模块

json 模块主要用于不同语言之间的信息传输时使用，且对数据类型有明确的要求。而pickle是专门为 Python 数据类型的序列化准备的，仅仅用于 Python 语言内部使用，不能作为与其它语言传输数据的方式。

### 2.1. pickle 方法

```
1.	pickle.dumps()
    format:	pickle.dumps(obj, protocol=None, fix_imports=True)
    man:	将python对象序列化成一个字节串。protocol和fix_imports在不同版本的python之间转换对象时使用

2.	pickle.loads()
    format:	loads(data, fix_imports=True, encoding='ASCII', errors='strict')
    man:	将pickle的字节串反序列化成一个Python数据类型

3.	pickle.dump()
	  format:	pickle.dump(obj, file, protocol=None, fix_imports=True)
    man:	将python对象序列化并写入文件，文件打开方式是 wb 或者 ab
    
4.	pickle.load()
	  format:	pickle.load(file, fix_imports=True, encoding='ASCII', errors='strict')
    man:	从文件中读取pickle并转为python数据类型
```

### 2.2. 案例

#### 2.2.1. dumps/loads

```python
import pickle
my_dict = {'name': 'zhangsan', 'age': 18, 'hobby': ('game', 'read book', 'talking'), 'work': False, 'money': None}
my_set = {'张三', '李四', '王五'}

ret_dict = pickle.dumps(my_dict)
ret_set = pickle.dumps(my_set)
print(ret_dict)  # 字节串
print(ret_set)   # 字节串，pickle可将集合序列化，而json不行
print('-------------------------------------')

res_dict = pickle.loads(ret_dict)
res_set = pickle.loads(ret_set)
print(res_dict)
print(res_set)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day07/02-pickle.py

```
b'\x80\x03}q\x00(X\x04\x00\x00\x00nameq\x01X\x08\x00\x00\x00zhangsanq\x02X\x03\x00\x00\x00ageq\x03K\x12X\x05\x00\x00\x00hobbyq\x04X\x04\x00\x00\x00gameq\x05X\t\x00\x00\x00read bookq\x06X\x07\x00\x00\x00talkingq\x07\x87q\x08X\x04\x00\x00\x00workq\t\x89X\x05\x00\x00\x00moneyq\nNu.'
b'\x80\x03cbuiltins\nset\nq\x00]q\x01(X\x06\x00\x00\x00\xe5\xbc\xa0\xe4\xb8\x89q\x02X\x06\x00\x00\x00\xe6\x9d\x8e\xe5\x9b\x9bq\x03X\x06\x00\x00\x00\xe7\x8e\x8b\xe4\xba\x94q\x04e\x85q\x05Rq\x06.'
-------------------------------------
{'name': 'zhangsan', 'age': 18, 'hobby': ('game', 'read book', 'talking'), 'work': False, 'money': None}
{'张三', '李四', '王五'}
```

#### 2.2.2. dump/load

```python
import pickle
my_dict = {'name': 'zhangsan', 'age': 18, 'hobby': ('game', 'read book', 'talking'), 'work': False, 'money': None}
my_set = {'张三', '李四', '王五'}

with open('pickle.text', mode='ab') as f:
    pickle.dump(my_dict, file=f)
    pickle.dump(my_set, file=f)

with open('pickle.text', mode='rb') as f:
    ret = pickle.load(file=f)  # 类似于readline(),一次读一行
    print('lin1:', ret)
    ret = pickle.load(file=f)
    print('lin2:', ret)
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day07/02-pickle.py

```
lin1: {'name': 'zhangsan', 'age': 18, 'hobby': ('game', 'read book', 'talking'), 'work': False, 'money': None}
lin2: {'李四', '王五', '张三'}
```
