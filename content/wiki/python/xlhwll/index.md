---
title: "05-3-OS模块"
date: 2021-02-20T07:56:43+00:00
lastmod: 2021-02-20T07:56:43+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "xlhwll"
yuque_url: "https://www.yuque.com/duduniao/python/xlhwll"
weight: 12
---
## 1. os 方法

### 1.1. 操作系统相关的

```
1.	os.name
		format:	os.name --> str
    man: 	os.name 是一个属性。返回的是当前平台类型：
    			posix: 类unix操作系统；nt: windows平台；mac: macOS
            
2.	os.system()
		format:	os.system(commad) --> int & print result
    man:	在子shell中执行命令，此函数能执行操作系统的shell命令，因此不同操作系统直接的命令可能不通用。
    			该命令会返回一个整数，在linux下命令执行成功返回0，否则为非0。执行的结果会直接打印出来，无法使用变量来接收。
 
3.	os.popen()
 		format:	os.open(commad) --> str
    man:	在子shell中执行操作系统命令，并返回执行结果。结果需要使用 .read() 读取

4.  os.getpid()
    format: os.getpid() --> int
    man:  返回当前程序的PID
    
5.  os.getppid()
    format: os.getppid() --> int
    man:  返回当前程序的父进程PID
```

### 1.2. 文件/目录相关

```
1.	os.getcwd()
		format:	os.getcwd() --> str
    man:	返回当前工作目录
    
2.	os.chdir()
		format:	os.chdir(path)
    man:  	切换工作目录
    
3.	os.listdir()
		format:	os.listdir([path]) --> list
    man:	返回指定目录中的文件和目录组成的列表，默认路径是当前工作目录，不显示 . 和 ..
    
4.	os.mkdir()
		format:	os.mkdir(dir_name)
    man:	创建一个目录，不能递归创建空目录。支持相对和绝对路径。
    
5.	os.makedirs()
		format:	os.makedirs(dir_name)
    man:	递归创建多级目录，类似于 mkdir -p dir_name
    
6.	os.rmdir()
		format:	os.rmdir(dir_name)
    man:	删除一个空目录，目录不为空则删除失败
    
7.	os.removedirs()
		format:	os.removedirs(dir_name)
    man:	递归删除多级空目录，当dir_name为空，删除dir_name。继续检查dir_name上级目录是否为空，为空则删除
    
9.	os.walk()
		format:	os.walk(path) --> (root,dirs,files)
    man:	遍历路径下所有的文件和目录，root为父目录，dirs为子目录，files为文件
     
10.	os.rename()
		format:	os.rename(old,new)
    man:   	重命名文件
     
11.	os.stat()
		format:	os.stat(path) --> os.stat obj
    man:	返回文件信息，使用属性来实现调用。
     
12.	os.access()
		format:	os.access(path,mode) --> True|Flase
    man:	实现文件权限测试，测试成功返回 True，否则返回 False
    		os.F_OK		file or directory exists.
            os.R_OK		file or directory has read permissions
            os.W_OK		file or directory has read permissions
            os.X_OK		file or directory has executable permissions
     
13.	os.chown()
		format:	os.chown(path,uid,gid)
    man:	修改文件所属用户和组
```

---

## 2. os.path 方法

```
1.	os.path.exists()
		format:	os.path.exists(path) --> True | False
    man:	测试文件或者路径是否存在

2.	os.path.isfile()
		format:	os.path.isfile(path) --> True | False
    man:	测试指定的路径是否为一个文件(包括软连接)，如果路径不存在或者不是文件，会返回False

3.	os.path.isdir()
		format:	os.path.isdir(path) --> True | False
    man:	测试指定的路径是否为一个目录。如果路径不存在或者不是目录，会返回False

4.	os.path.split()
		format:	os.path.split(path) --> tuple
    man:	切割路径中的最深层文件或目录名和父目录组成的二元组

5.	os.path.dirname()
		format:	os.path.dirname(path) --> str
    man:	指定路径中的父目录，等同于 os.path.split(path)[0]

6.	os.path.basename()
		format:	os.path.basename(path) --> str
    man:	指定路径中的最深层文件或目录，等同于 os.path.split(path)[1]

7.	os.path.join()
		format:	os.path.join('path1','path2','...') --> str
    man:	将多个路径连接起来，以/作为连接符
    		如果存在绝对路径，那么之前的路径将被抛弃，如果最末尾为空字符串，则路径以/结尾

8.	os.path.abspath()
		format:	os.path.abspath(path)  --> str
    man:	返回绝对路径

9.	os.path.getsize()
		format:	os.path.getsize(path) --> int
    man:	返回文件大小

10.	os.path.getatime()
		format:	os.path.getatime(name) --> float
    man:	返回 atime 的时间戳时间

11.	os.path.getmtime()
		format:	os.path.getmtime(name) --> float
    man:	返回 mtime 的时间戳时间

12.	os.path.getctime()
		format:	os.path.getctime(name) --> float
    man:	返回 ctime 的时间戳时间
```

---

## 3. 案例

### 3.1. 遍历文件

```python
def get_all_files_1(path):
    """
    使用递归的方式查找指定文件下所有文件的路径
    :param path: 指定目录
    :return: 返回所有文件路径组成的列表
    """
    files = []
    for file in os.listdir(path):
        file_path = os.path.join(path, file)
        if os.path.isfile(file_path):
            files = files + [file_path]
        else:
            files = files + get_all_files_1(file_path)
    return files


def get_all_files_2(path):
    """
    使用列表栈的方式来实现一个遍历目录中文件的生成器表达式
    :param path: 指定目录
    :yield: 文件路径 
    """
    dir_list = [path]
    while dir_list:
        tmp_dir = dir_list.pop()
        for file in os.listdir(tmp_dir):
            ret_path = os.path.join(tmp_dir, file)
            if os.path.isfile(ret_path):
                yield ret_path
            else:
                dir_list.append(ret_path)


def get_all_files_3(path):
    """
    使用os.walk() 的方式来实现一个遍历目录中文件的生成器表达式
    :param path: 指定目录
    :yield: 文件路径 
    """
    for root, dirs, files in os.walk(path):
        for i in files:
            yield os.path.join(root, i)
```

### 3.2. 统计文件大小

```python
def get_size(path):
    file_size = 0
    if os.path.isfile(path):
        file_size += os.path.getsize(path)
    elif os.path.isdir(path):
        for child_file in os.listdir(path):
            file_size += get_size(os.path.join(path, child_file))
    return file_size
```
