---
title: "05-7-zipfile模块"
date: 2020-02-20T04:27:14+00:00
lastmod: 2020-02-20T04:27:14+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "tvvcsx"
yuque_url: "https://www.yuque.com/duduniao/python/tvvcsx"
weight: 16
---
## 1. 常用方法

zipfile 模块常用于 windows 操作系统上，涉及到的有：文件/目录的压缩，添加现有文件到压缩包，查看压缩包内容，解压压缩包等。

```
1.	zipfile.ZipFile()
	  format:	zipfile.ZipFile(file, mode='r', compression=0, allowZip64=True, compresslevel=None)  --> zip Object
    man:	读写zip压缩包文件，返回一个zip对象，和使用open()打开一个文件类似
    		  常用的是：zip=zipfile.ZipFile(path,'r')，以下函数都是基于zip对象进行的操作
            file            文件名。xxx.zip
            mode            权限。包含read(r),write(w),exclusive create(x),append(a)
            compression	    是否压缩。zipfile.ZIP_STORED(no compression), zipfile.ZIP_DEFLATED(requires zlib),zipfile.ZIP_BZIP2(requires bz2),zipfile.ZIP_LZMA(requires lzma)
            allowZip64      是否启用64位压缩。如果要操作的zip文件大小超过2G，应该将allowZip64设置为True
            compresslevel   压缩级别。ZIP_STORED,ZIP_LZMA 此参数无效；ZIP_DEFLATED支持0-9；ZIP_BZIP2支持1-9

2.	zip.close()
	  format:	zip.close()
    man:	关闭zip对象，和文件操作中的 fp.close() 类似

3.	zip.namelist()
	  format:	zip.namelist() --> list
    man:	返回被压缩文件中的所有文件对象，目录是以 '/' 结尾

4.	zip.read()
	  format:	zip.read(name, pwd=None) --> str
    man:	读取zip文件中的对象内容，返回的是二进制的字符串内容, pwd是密码

5.	zip.write()
	  format:	zip.write(filename, arcname=None, compress_type=None, compresslevel=None)
    man:	项zip文件中添加文件，一般只需要指定filename即可，其它属性在zipfile.ZipFile()中指定即可

6.	zip.extract()
	  format:	zip.extract(member, path=None, pwd=None)  --> str
    man:	解压指定文件到当前目录下，使用path可以指定解压到特定目录下。返回值是解压后的文件路径

7.	zip.extractall()
	  format:	zip.extractall(path=None, members=None, pwd=None)
    man:	解压多个文件到当前目录下。默认解压所有文件，members可以指定为带解压文件列表（通过zip.namelist()获取的元素），path表示目标目录

8.	zip.getinfo()
	  format:	zip.getinfo(name) --> <class 'zipfile.ZipInfo'>
    man:	获取被压缩文件的信息，返回的是一个类对象 ,可以通过属性来获取文件的详细信息

9.	zip.infolist()
	  format:	zip.infolist() --> list
    man:	返回zip包中所有文件的getinfo信息
```

---

## 2. 案例

### 2.1. 解压

#### 2.1.1. 获取压缩包中的文件信息

```python
import os,zipfile
os.chdir('E:\App_data\Python3')
 
#  分别获取文件和目录信息
#  使用zip.namelist()可获取到文件的类型，目录都是以'/'结尾，其它都是文件
with zipfile.ZipFile('python-01.zip','r') as zip:
    files,dirs=[],[]
    for ele in zip.namelist():
        if ele.endswith('/'):
            dirs.append(ele)
        else:
            files.append(ele)
 
print('文件: ',files)
print('目录: ',dirs)
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes> python.exe .\04-zip.py

```
文件:  ['╢±╚«.JPG', '01-text/01.txt', '01-text/02.txt', '01-text/03.txt', '02-pic/03.JPG', '02-pic/04.JPG', '02-pic/05.JPG', '02-pic/06.JPG', '03-vedio/0001.mp4', '89.png']
目录:  ['01-text/', '03-vedio/', '02-pic/']
```

#### 2.1.2. 解压特定文件到指定目录

```python
"""
    针对小文本文件，可以直接打开查看。在查看时需要指定文件字符集
    针对单个文件，可以使用zip.extract()解压到指定目录
    针对多个文件列表，则可以使用zip.extractall()解压到指定目录
    针对某个目录的解压无法直接实现，必须要将这个目录下所有的文件都解压出来才行
"""
with zipfile.ZipFile('python-01.zip','r') as zip:
    print(zip.read('01-text/02.txt').decode('UTF-8'))  ## 直接查看文件内容
    zip.extract(member='01-text/01.txt',path='newdir') ## 解压单个文件到指定目录
    zip.extractall(members=['02-pic/04.JPG', '02-pic/05.JPG', '02-pic/06.JPG'],path='newdir') ## 解压多个文件到指定目录
    for file in zip.namelist():
        if file.startswith('03-vedio/'): zip.extract(member=file,path='newdir') ## 解压所有03-vedio目录下的内容
 
    for root,dir,file in os.walk('newdir'):
        for i in file:
            print(os.path.join(root,i))
```

E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes> python.exe .\04-zip.py

```
zip压缩包测试文件
newdir\01-text\01.txt
newdir\02-pic\04.JPG
newdir\02-pic\05.JPG
newdir\02-pic\06.JPG
newdir\03-vedio\0001.mp4
newdir\03-vedio\0003.mp4
```

#### 2.1.3. 中文乱码问题

```python
# 在zip.namelist()中，默认以UTF-8字符集显示文件名，如果不能实现解析就以 cp437 字符集显示。当遇到GBK字符集就会出现乱码
with zipfile.ZipFile('python-01.zip','r') as zip:
    for file in zip.namelist():
        if file.find('/')==-1 and file.endswith('JPG'):
            print('默认字符集情况下: ',file)
            print('修改字符集后：',file.encode('cp437').decode('GBK'))
```

E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes> python.exe .\04-zip.py

```python
默认字符集情况下:  ╢±╚«.JPG
修改字符集后： 恶犬.JPG
```

#### 2.1.4. 加密的zip包

```python
# zip包的解压函数会涉及到解密的密码，需要注意的是解密的密码必须是字节串而不是字符串！
with zipfile.ZipFile('python-02.zip','r') as zip:
    zip.extractall(pwd=bytes('123456',encoding='UTF-8'),path='newdir')
    for root,dir,file in os.walk('newdir'):
        for ele in file:
            print(os.path.join(root,ele))
```

E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes> python.exe .\04-zip.py

```
newdir\01-text\01.txt
newdir\02-pic\04.JPG
newdir\02-pic\05.JPG
newdir\02-pic\06.JPG
```

### 2.2. 压缩

#### 2.2.1. 创建新的压缩包

```python
import os,zipfile
os.chdir(r'E:\App_data\Python3')
 
with zipfile.ZipFile('Python-01.zip','w',compression=zipfile.ZIP_DEFLATED,allowZip64=True, compresslevel=1) as zip:
    for root,dirs,files in os.walk(r'workshop-1559975778'):
        for file in files:
            zip.write(os.path.join(root,file))
 
with zipfile.ZipFile('Python-02.zip','w',compression=zipfile.ZIP_DEFLATED,allowZip64=True, compresslevel=9) as zip:
    for root,dirs,files in os.walk(r'workshop-1559975778'):
        for file in files:
            zip.write(os.path.join(root,file))
 
size=0
for root,dirs,files in os.walk(r'workshop-1559975778'):
    for file in files:
        size+=int(os.path.getsize(os.path.join(root,file)))
 
print('workshop-1559975778 --> Python-01.zip | %sk --> size: %sk' %(size/1024,os.path.getsize(r'Python-01.zip')/1024))
print('workshop-1559975778 --> Python-02.zip | %sk --> size: %sk' %(size/1024,os.path.getsize(r'Python-02.zip')/1024))
```

E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes>
python.exe .\04-compress.py

```
workshop-1559975778 --> Python-01.zip | 4557.7001953125k --> size: 1360.099609375k
workshop-1559975778 --> Python-02.zip | 4557.7001953125k --> size: 1255.4736328125k
```

#### 2.2.2. 添加文件到压缩包中

```python
# 添加新的文件到压缩包中的方式很简单，只需要设置为mode='a'即可
import os,zipfile
os.chdir(r'E:\App_data\Python3')
 
old_size=os.path.getsize('Python-01.zip')
with zipfile.ZipFile('Python-01.zip','a',compression=zipfile.ZIP_DEFLATED) as zip:
    zip.write('004.jpg')
new_size=os.path.getsize('Python-01.zip')
print('old: %s --> new: %s' %(old_size,new_size))
```

PS E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes> python.exe .\04-compress.py

```
old: 1392742 --> new: 6229536
```

### 2.3. 综合案例

```python
'''
    将压缩包中的文件解压到特定目录下，并按照0001.jpg的格式进行命名，去掉多重目录！
    1. 获取压缩包中的文件名信息(可能需要密码)
    2. 获取文件的后缀信息和当前的编号信息，拼凑出解压后的文件名
    3. 使用zip.read()将文件的信息读取并写入新的文件中
'''
import zipfile,os,time
# 定义解压函数:
def unzip(src_path,dst_path,passwd=''):
    start_time,start_local_time=time.time(),time.strftime('%T') ## 启动时间
    # 判断目标目录是否存在，不存在则创建，存在则获取当前最大的num值
    if not os.path.isdir(dst_path):
        os.makedirs(dst_path)
        num=1
    else:
        files=os.listdir(dst_path)
        if files:
            files.sort(key=lambda x:x.split('.')[0])
            num=int(files[-1].split('.')[0])+1
        else:
            num=1
    # 解压zip包
    with zipfile.ZipFile(src_path,'r') as zip:
        for file in zip.namelist():
            ## 如果不是目录则获取后缀名
            if not file.endswith('/'):
                suffix=file.split('.')[-1]
                new_name=str(num).zfill(4)+'.'+suffix ## 新文件名的格式: 0001.mp4
                with open(os.path.join(dst_path,new_name),'wb') as fp:
                    fp.write(zip.read(name=file,pwd=passwd))   ## 以二进制方式写入
                    print('%s|%s --> %s' %(time.strftime('%T'),file,new_name)) ## 打印信息
                num+=1
    finish_time,finish_local_time=time.time(),time.strftime('%T') ## 完成时间
    print('%s --> %s : %.4f' %(start_local_time,finish_local_time,finish_time-start_time))
 
src_path=r'E:\App_data\download-tmp\DLC.zip'
dst_path=r'E:\OneDrive\R18\yinhua'
passwd=bytes('123456',encoding='UTF-8')

unzip(src_path,dst_path,passwd)
```

E:\OneDrive\学习\计算机\01-Linux\07-Projects\02-Python3.6\01-DataTypes>
python.exe .\02-copy.py

```
16:08:29|DLC/DVA001.jpg --> 0001.jpg
......
16:14:18|DLC/DVA100.jpg --> 0097.jpg
16:08:26 --> 16:14:18 : 351.7151
```

---

```python
"""
		与上述方式不同,这个方法是先将文件全部解压到临时目录,然后再移动到目标目录
"""
import zipfile,os,time
# 定义解压函数:
def unzip(src_path,dst_path,passwd=''):
    start_time,start_local_time=time.time(),time.strftime('%T') ## 启动时间
    # 判断目标目录是否存在，不存在则创建，存在则获取当前最大的num值
    if not os.path.isdir(dst_path):
        os.makedirs(dst_path)
        num=1
    else:
        files=os.listdir(dst_path)
        if files:
            files.sort(key=lambda x:x.split('.')[0])
            num=int(files[-1].split('.')[0])+1
        else:
            num=1
    # 解压zip包
    with zipfile.ZipFile(src_path,'r') as zip:
        tmp_dir=os.path.join(os.path.dirname(src_path),'tmpdir')
        os.makedirs(tmp_dir)
        zip.extractall(path=tmp_dir,pwd=passwd)
    # 对解压出来的临时文件进行重命名
    for root,dir,files in os.walk(tmp_dir):
        for file in files:
            tmp_name=os.path.join(root,file)
            new_name=os.path.join(dst_path,str(num).zfill(4)+'.'+file.split('.')[-1])
            os.rename(tmp_name,new_name)
            # print('%s|%s --> %s' %(time.strftime('%T'),tmp_name,new_name))
            num+=1
    finish_time,finish_local_time=time.time(),time.strftime('%T') ## 完成时间
    print('%s --> %s : %.4f' %(start_local_time,finish_local_time,finish_time-start_time))
 
src_path=r'E:\App_data\download-tmp\DLC.zip'
dst_path=r'E:\OneDrive\R18\yinhua2'
passwd=bytes('123456',encoding='UTF-8')
 
unzip(src_path,dst_path,passwd)
```
