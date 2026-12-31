---
title: "06-2-MySQL"
date: 2019-11-20T13:48:49+00:00
lastmod: 2019-11-20T13:48:49+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "yeg62n"
yuque_url: "https://www.yuque.com/duduniao/python/yeg62n"
weight: 21
---
## 1. 模块

对于操作MySQL数据库的模块有两个: pymysql、mysql-connector-python，两者都需要安装，并且都支持DB API 2.0规范，操作几乎一毛一样。

```
# Author: 轻课-何应生
import pymysql
import mysql.connector as mysql

print('pymysql:', pymysql.apilevel, pymysql.threadsafety, pymysql.paramstyle)
print('mysql-connector-python:', mysql.apilevel, mysql.threadsafety, mysql.paramstyle)
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day11/练习/01-pymysql.py

```
pymysql: 2.0 1 pyformat
mysql-connector-python: 2.0 1 pyformat
```

---

## 2. 操作数据库

### 2.1. 连接MySQL

```python
# Author: 轻课-何应生
import pymysql
import mysql.connector as mysql

# 因为MySQL连接时传递的信息比较多，因此可使用字典将信息直接传递给 connect() 函数，也可以直接在 connect() 中写参数
db_info = {'host': '172.16.24.80', 'user': 'python', 'password': "Python.1992!@#", 'database': 'db_03', 'port': 3306,
           'charset': 'utf8'}
connection = pymysql.connect(**db_info)
print('连接成功')
connection.close()

connection = mysql.connect(host='172.16.24.80', user='python', password="Python.1992!@#", database='db_03',
                           port=3306, charset='utf8')
print('连接成功')
connection.close()
```

### 2.2. 执行insert语句

```python
# Author: 轻课-何应生
import pymysql
# import mysql.connector as mysql

db_info = {'host': '172.16.24.80', 'user': 'python', 'password': "Python.1992!@#", 'database': 'db_03', 'port': 3306,
           'charset': 'utf8'}
connection = pymysql.connect(**db_info)
cursor = connection.cursor()
cursor.execute('insert into salgrade values (10,0,5000),(20,5001,10000),(30,10001,15000);')
# 外部参数必须要通过cursor.execute()中arg传递，而不能使用python自带的字符串拼接！以防SQL注入！
cursor.execute('insert into salgrade values (%s,%s,%s)', (40, 15001, 20000))
connection.commit() 
cursor.close()
connection.close()
```

```
# 如果注释上述代码中 line 12: connection.commit()，插入的数据将自动回滚
# 外部参数必须要通过cursor.execute()中arg传递，而不能使用python自带的字符串拼接！以防SQL注入！
mysql> select * from salgrade;
+-------+-------+-------+
| grade | losal | hisal |
+-------+-------+-------+
|    10 |     0 |  5000 |
|    20 |  5001 | 10000 |
|    30 | 10001 | 15000 |
|    40 | 15001 | 20000 |
+-------+-------+-------+
```

### 2.3. 执行update语句

```python
# Author: 轻课-何应生
import pymysql

db_info = {'host': '172.16.24.80', 'user': 'python', 'password': "Python.1992!@#", 'database': 'db_03', 'port': 3306,
           'charset': 'utf8'}
connection = pymysql.connect(**db_info)
cursor = connection.cursor()

grade = input('grade:').strip()
losal = input('losal:').strip()
hisal = input('hisal:').strip()
# 外部参数必须要通过cursor.execute()中arg传递，而不能使用python自带的字符串拼接！以防SQL注入！
cursor.execute('update salgrade set losal=%s where grade=%s ;', (losal, grade))
cursor.execute('update salgrade set hisal=%s where grade=%s ;', (hisal, grade))
connection.commit()
cursor.close()
connection.close()
```

```
# 对于数据类型，mysql会自动识别。上例中传入的是 str 类型，但是mysql自动按照 int 处理了
mysql> select * from salgrade;
+-------+-------+--------+
| grade | losal | hisal  |
+-------+-------+--------+
|    10 |     0 |   5000 |
|    20 |  5001 |  10000 |
|    30 |     0 | 100000 |
+-------+-------+--------+
```

### 2.4. 执行delete语句

```python
import pymysql

db_info = {'host': '172.16.24.80', 'user': 'python', 'password': "Python.1992!@#", 'database': 'db_03', 'port': 3306,
           'charset': 'utf8'}
connection = pymysql.connect(**db_info)
cursor = connection.cursor()

grade = input('grade:').strip()

# 外部参数必须要通过cursor.execute()中arg传递，而不能使用python自带的字符串拼接！以防SQL注入！
cursor.execute('delete from salgrade where grade=%s ;', (grade, ))

connection.commit()
cursor.close()
connection.close()
```

### 2.5. 执行selete语句

```python
# Author: 轻课-何应生
import pymysql

db_info = {'host': '172.16.24.80', 'user': 'python', 'password': "Python.1992!@#", 'database': 'db_03', 'port': 3306,
           'charset': 'utf8'}
connection = pymysql.connect(**db_info)
cursor = connection.cursor()

grade = input('grade:').strip()

# 外部参数必须要通过cursor.execute()中arg传递，而不能使用python自带的字符串拼接！以防SQL注入！
cursor.execute('select * from salgrade where grade > %s', (grade, ))

# 获取结果表头：
for hd in cursor.description:
    print('%-12s' % hd[0], end='')
print()

# 逐行获取结果
while True:
    line = cursor.fetchone()
    # print(line) # line为当前行每列组成的元组 (20, 5001, 10000)
    if line:
        for col in line:
            print('%-12s' % col, end='')
        print()
    else:
        break
cursor.close()
connection.close()
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day11/练习/01-pymysql.py

```python
grade:0
grade       losal       hisal       
20          5001        10000       
30          0           100000 
```
