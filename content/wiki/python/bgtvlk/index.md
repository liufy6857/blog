---
title: "05-5-sys模块"
date: 2020-02-19T07:08:04+00:00
lastmod: 2020-02-19T07:08:04+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "bgtvlk"
yuque_url: "https://www.yuque.com/duduniao/python/bgtvlk"
weight: 14
---
## 1. 属性和方法

```
1.	sys.modules
    format: sys.modules --> dict
    man:	截至当前代码处，python解释器一共导入的模块数量
    
2.	sys.path
    format:	sys.path  --> list
    man:	当前解释器中的环境变量，如导入模块时就是从环境变量中寻找路径。从左到右寻找，找到即停止
    
3.	sys.argv
    format:	sys.argv  --> list
    man:	当前脚本执行时的参数列表，第一个元素是脚本名称。这个在自动化脚本中非常有用。 
```

---

## 2. 案例

```python
# Author: 轻课-何应生
import sys
import time

ret = sys.modules
print(ret['time'].time(), time.time())  # sys.modules 返回的列表的key是模块名，value是模块对应的内存地址

print(sys.path)

print(sys.argv)  # 可以从 sys.argv[1] 开始取传递给当前 python 脚本的参数
```

E:\App_data\pycharm\learn\day06>python E:\App_data\pycharm\learn\day06\03-sys.py a b c

```
1570955012.720597 1570955012.720597
['E:\\App_data\\pycharm\\learn\\day06', 'C:\\Program Files\\Python3\\python37.zip', 'C:\\Program Files\\Python3\\DLLs', 'C:\\Program Files\\Python3\\lib', 'C:\\Program Files\\Python3',
 'E:\\App_data\\pycharm\\learn\\venv', 'E:\\App_data\\pycharm\\learn\\venv\\lib\\site-packages', 'E:\\App_data\\pycharm\\learn\\venv\\lib\\site-packages\\setuptools-40.8.0-py3.7.egg',
'E:\\App_data\\pycharm\\learn\\venv\\lib\\site-packages\\pip-19.0.3-py3.7.egg']
['E:\\App_data\\pycharm\\learn\\day06\\03-sys.py', 'a', 'b', 'c']
```
