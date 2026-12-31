---
title: "06-1-DB API"
date: 2019-11-20T12:16:19+00:00
lastmod: 2019-11-20T12:16:19+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "ugvegw"
yuque_url: "https://www.yuque.com/duduniao/python/ugvegw"
weight: 20
---
## 1. DB API全局变量

Python 虽然在使用不同的模块来操作不同的数据库，但是这么模块的操作都有相同的规律性，他们都遵从 Python 制定的 DB API 协议，目前该协议的最新版本是 2.0。

Python 推荐支持的 DB API 2.0 的数据库模块都应该提供如下的3个全局变量：

```
1.  apilevel
    该全局变量显示数据库模块使用的 API 版本号。
    对于支持 DB API 2.0 版本的数据模块来说，这个变量的值通常就是2.0。
    如果这个变量不存在，则可能该模块并不遵循 DB API 2.0 协议，建议更换模块。

2.  threadsafety
    该全局变量指定数据库模块的线程安全等级，该等级的值为 0~3:
    0	线程不安全，线程不能共享模块
    1	线程可以共享模块，但是不能共享连接对象 (connection) 
    2	线程可以共享模块和连接对象
    3	线程安全，线程间可以共享模块、连接对象以及游标

3.  paramstyle
    该全局变量指定 SQL 语句中使用变量时的引用方式。常见的方式：
    format	    在需要变量的地方使用 %s
    pyformat		在需要变量的地方使用 %(name)
    qmark	    	在需要变量的地方使用 ?
    numeric	    在需要变量的地方使用 (:N)
    named	    	在需要变量的地方使用 (:name)
```

---

## 2. DB API的类

```
1.  连接对象
    connection()	        	用于建立数据库连接，并返回数据库连接对象
    close()	                关闭数据库连接
    cursor(factory=Cursor)	打开游标
    rollback()	            回滚事务
    commit()	            	提交事务
    isolation_level	        返回事务隔离级别
    in_transaction	        判断是否处于事务中
    
2.  游标对象
    close()	                            关闭游标
    execute(sql[,parameters])	        	执行 SQL 语句，paramters 指定 SQL 语句中的值
    executemany(sql,seq_of_paramters)		执行 SQL 语句，seq_of_parameters 为 SQL 语句提供多组参数，可以批量执行多条 SQL 语句
    executescript(sql_script)	        	不是 DB AIP 2.0 标准方法，但可以执行脚本中的 SQL 语句
    fetchone()	                        返回查询结果集的下一行，如果没有下一行则返回 None
    fetchmany()	                        返回查询结果集的下 N 行组成的列表，如果没有更多的数据则返回空列表
    fetchall()	                        返回查询结果集的全部行组成的列表
    rowcount	                        	返回受 SQL 语句影响的函数
    lastrowid	                        	返回最后修改行的 rowid
    arraysize	                        	用于设置或获取 fetchmany() 默认获取的记录条数，部分数据库模块没有该属性
    description	                        返回最后一次查询返回的所有列信息
    connection	                        返回创建游标的数据库连接对象，部分数据库模块没有该属性

3.  数据库操作流程
    使用 Python DB API 2.0 操作数据库的基本流程如下：
    (1) 使用 connect() 方法打开数据库连接，返回数据库连接对象
    (2) 通过数据库连接对象打开游标
    (3) 使用游标执行 SQL 语句( DDL,DML等)
    (4) 关闭游标
    (5) 关闭数据库连接
```
