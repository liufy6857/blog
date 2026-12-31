---
title: "05-10-hashlib模块"
date: 2019-10-29T11:52:28+00:00
lastmod: 2019-10-29T11:52:28+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "wf85rd"
yuque_url: "https://www.yuque.com/duduniao/python/wf85rd"
weight: 19
---
## 1. 常用方法

```
1.  hashlib.md5()
    format: hashlib.md5([salt]) --> md5 obj
    man:    创建一个取md5的对象,salt为salt,要求必须是字节串
            如: md5 = hashlib.md5(),以下为md5对象的方法

2.  md5.update()
    format: md5.update(b'str')
    man:    将字节串内容添加至 md5 对象中,每次调用就是追加一次,对文件内容的md5分段添加
    
3.  md5.hexdigest()
    format: md5.hexdigest()  --> str
    man:    返回md5对象的摘要信息的字符串
    
4.  hashlib.sha256()
    format: hashlib.sha256([salt]) --> sha256 obj
    man:    创建一个取sha256的对象,salt为salt,要求必须是字节串,与md5类一致,只是加密方法不同
    
5.  hashlib.sha1()
    format: hashlib.sha1([salt]) --> sha1 obj
    man:    创建一个取sha1的对象,salt为salt,要求必须是字节串,与md5类一致,只是加密方法不同    
```

---

## 2. hashlib应用场景

### 2.1. 文件比对

#### 2.1.1. 字符串比对

```python
# Author: 轻课-何应生
import hashlib


def str_md5(data, code='utf-8'):
    md5 = hashlib.md5()
    ret = str(data).encode(code)
    md5.update(ret)
    return md5.hexdigest()


for i in [123456, 'abcdef', '渡渡鸟']:
    print("%s --> %s" % (i, str_md5(i)))
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/hash/01-md5.py

```
123456 --> e10adc3949ba59abbe56e057f20f883e
abcdef --> e80b5017098950fc58aad83c8c14978e
渡渡鸟 --> 549fabc6e508069195b3b0136e8144ee
```

#### 2.1.2. 文件对比

```python
# Author: 轻课-何应生
import hashlib
import os


def get_md5(obj, file=False, code='utf-8'):
    """
    对指定对象进行md5摘要计算
    :param obj: 需要进行md5摘要计算的对象,支持各种数据类型或者文件
    :param file: 是否为文件, 默认为False
    :param code: 如果file为False时, 该code为字符串转字节串的编码,默认utf-8
    :return: 返回md5摘要字符串, 仅当file=True且文件不存在时返回None
    """
    if file:
        if not os.path.isfile(obj): return None
        size = os.path.getsize(obj)
        md5 = hashlib.md5()
        with open(obj, 'rb') as f_rb:
            while size > 0:
                content = f_rb.read(1024)
                md5.update(content)
                size -= len(content)
    else:
        md5 = hashlib.md5()
        ret = str(obj).encode(code)
        md5.update(ret)
    return md5.hexdigest()
```

#### 2.1.2. 与md5sum命令对比

在Linux对字符串进行md5摘要信息计算时,常用:  echo string|md5sum. 但是在实际计算中发现和Python中md5获取的摘要信息不同, 其原因是 echo 命令默认在 string 之后增加了一换行符 \n. 针对文件则不存在问题.

测试如下:

```python
>>> md5=hashlib.md5()
>>> md5.update(b'123456')
>>> md5.hexdigest()
'e10adc3949ba59abbe56e057f20f883e'
>>> os.system('echo "123456"|md5sum')  # echo 默认自带了换行符,因此与Python中结果不一致
f447b20a7fcbf53a5d5be013ea0b15af  -
0
>>> os.system('echo -n "123456"|md5sum') # 去掉 echo 的换行符之后,与Python结果一致
e10adc3949ba59abbe56e057f20f883e  -
0
```

### 2.2. 密码加密

在注册和登陆验证的时候，常常用md5摘要作为密码校验，但是传统的md5加密方式容易被md5字典库撞库破解，因此考虑使用添加盐值。如果盐值固定不变，那么两个相同密码加密后得到md5摘要一致，无法确保可靠性，因此采用动态盐值，确保相同密码的用户的密码摘要不同。

```python
# Author: 轻课-何应生
import hashlib


def hash_password(salt, user_name, password):
    md5 = hashlib.md5((salt + user_name).encode('utf-8'))
    md5.update(password.encode('utf-8'))
    return md5.hexdigest()


print(hash_password('test', 'zhangsan', '123456'))
print(hash_password('test', 'list', '123456'))
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/hash/03-md5-password.py

```python
3f5925f4b28c7123dda67ff2958ba382
478b48917d477ff28c218873bf90242f
```

### 2.3. 简单的登陆和注册函数

```python
# Author: 轻课-何应生
import hashlib

user_info = r'user_info.text'


def str_hash(username, password, salt='!QAZxsw2'):
    md5 = hashlib.md5((salt + username).encode('utf-8'))
    md5.update(password.encode('utf-8'))
    return md5.hexdigest()


def read_file():
    with open(user_info, 'r', encoding='utf-8') as f_read:
        for line in f_read:
            yield line.strip('\n').split('|')


def write_file(user_name, shadow_password):
    with open(user_info, 'a', encoding='utf-8') as f_write:
        f_write.write(user_name + '|' + shadow_password + '\n')


def login():
    input_username = input('请输入用户名:').strip()
    input_password = input('请输入密码:').strip()

    for username, password in read_file():
        if username == input_username:
            password_shadow = str_hash(input_username, input_password)
            if password_shadow == password:
                print('%s login success!' % input_username)
                return True

    print('%s login failed!' % input_username)
    return False


def registry():
    input_username = input('请输入用户名:').strip()
    input_password = input('请输入密码:').strip()
    input_password_ = input('请再次输入密码:').strip()

    if input_password_ != input_password:
        print('两次输入密码不一致，轻重试！')
        return False

    for username, password in read_file():
        if username == input_username:
            print('该用户名已经被注册，请更换用户名！')
            return False

    password_shadow = str_hash(input_username, input_password)
    write_file(input_username, password_shadow)
    print('恭喜 %s 注册成功！' % input_username)
    return True


while True:
    for no, action in enumerate(['登陆', '注册'], start=1):
        print(no, action)
    choice = input('>>>').strip()
    if choice == '1':
        login()
    elif choice == '2':
        registry()
    else:
        print('输入有误，请重新输入')
```
