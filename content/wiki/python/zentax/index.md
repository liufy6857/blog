---
title: "08-1-Socket"
date: 2019-11-05T13:57:56+00:00
lastmod: 2019-11-05T13:57:56+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "zentax"
yuque_url: "https://www.yuque.com/duduniao/python/zentax"
weight: 24
---
## 1. socket 常用方法

### 1.1. TCP socket 常用方法

```
1.  TCP下服务端套接字
    (1) socket.socket()
        format: server_socket = socket.socket([family,type])  --> socket obj
        man:    创建服务端套接字对象。
                family: socket.AF_INET:IPv4，socket.AF_INET6:IPv6，默认IPv4
                type: socket.SOCK_STREAM:TCP，socket.SOCK_DGRAM:UDP，默认TCP
    
    (2) server_socket.bind()
        fromat: server_socket.bind((ip, port)) 
        man:    绑定当前机器的ip地址和端口，0.0.0.0 表示所有IP
    
    (3) server_socket.listen()
        format: server_socket.listen()
        man:    开始监听
    
    (4) server_socket.accept()
        format: conn, addr = server_socket.accept()
        man:    开始接收客户端的连接，其中conn为客户端socket对象，addr为客户端地址和端口组成的二元组
    
    (5) conn.send()
        format: conn.send(byte_str) 
        man:    对客户端套接字发送信息，被发送的内容必须是字节串
    
    (6) conn.recv()
        format: conn.recv(num)  --> byte_str
        man:    从套接字缓冲区取数据，num为取出的数据长度，通常使用1024
    
    (7) conn.close()
        format: conn.close()
        man:    关闭与客户端的连接
    
    (8) server_socket.close()
        format: server_socket.close()
        man:    关闭服务端套接字

2.  TCP下客户端套接字
    (1) socket.socket()
        format: client_socket = socket.socket([family,type])  --> socket obj
        man:    创建客户端套接字对象。
                family: socket.AF_INET:IPv4，socket.AF_INET6:IPv6，默认IPv4
                type: socket.SOCK_STREAM:TCP，socket.SOCK_DGRAM:UDP，默认TCP
                
    (2) client_socket.connect()
        format: client_socket.connect((server_ip, server_port))
        man:    与服务端建立TCP连接
        
    (3) client_socket.send()
        format: client_socket.send(byte_str)
        man:    对服务端套接字发送信息，被发送的内容必须是字节串
        
    (4) client_socket.recv()
        format: client_socket.recv(num)  --> byte_str
        man:    从套接字缓冲区取数据，num为取出的数据长度，通常使用1024
        
    (5) client_socket.close()
        format: client_socket.close()
        man:    关闭客户端套接字
```

### 1.2. UPD sokcet 常用方法

```
1.  UDP 服务端
    (1) socket.socket(type=socket.SOCK_DGRAM)
        format: server_socket = socket.socket(type=socket.SOCK_DGRAM)
        man:    创建套接字
    (2) server_socket.bind()
        format: server_socket.bind((ip, port))
        man:    绑定到指定端口
        
    (3) server_socket.recvfrom()
        format: server_socket.recvfrom(num)  --> msg, (client_ip, client_port)
        man:    从socket缓冲区获取消息，num 通常为 1024
                返回结果为字节串 msg 和 二元组(client_ip, client_port)
                
    (4) server_socket.sendto()
        format: server_socket.sendto(msg, addr)
        man:    发送消息给对端，msg 为字节串，addr 为二元组(client_ip, client_port)
        
    (5) server_socket.close()
        format: server_socket.close()
        man:    关闭套接字
        
2.  UDP 客户端
    (1) socket.socket(type=socket.SOCK_DGRAM)
        format: client_socket = socket.socket(type=socket.SOCK_DGRAM)
        man:    创建套接字
        
    (2) client_socket.recvfrom()
        format: client_socket.recvfrom(num)  --> msg, (server_ip, server_port)
        man:    从socket缓冲区获取消息，num 通常为 1024
                返回结果为字节串 msg 和 二元组(server_ip, server_port)
                
    (3) client_socket.sendto()
        format: client_socket.sendto(msg, addr)
        man:    发送消息给对端，msg 为字节串，addr 为二元组(server_ip, server_port)
        
    (4) client_socket.close()
        format: client_socket.close()
        man:    关闭套接字
        
3.  Notice:
    UDP的客户端和服务端在方法上没啥区别，客户端也可以使用 client_socket.bind() 绑定固定端口进行通信
```

## 2. socket用法

### 2.1. TCP

#### 2.1.1. TCP中常用方法

通过下面的案例可以知道：

- server端收到的 conn 是一个包含客户端和服务端地址的socket类型对象
- server端收到的 addr 是包含客户端 IP 地址和端口的二元组
- socket.accept() 和 conn.recv()  以及 client_socket.recv 是一个阻塞函数
- 无论是 send() 还是 recv() 收发的都是字节串

```python
# server.py
# Author: 轻课-何应生
import socket

server_socket = socket.socket()
server_socket.bind(('127.0.0.1', 10000))
server_socket.listen()
conn, addr = server_socket.accept()
print(conn, type(conn))
print(addr, type(addr))
content = conn.recv(1024).decode('utf-8')
print(content)
conn.send('有什么事情吗？'.encode('utf-8'))
conn.close()
server_socket.close()

#####################
# client.py
# Author: 轻课-何应生
import socket

client_socket = socket.socket()
client_socket.connect(('127.0.0.1', 10000))
client_socket.send('你好'.encode('utf-8'))
content = client_socket.recv(1024).decode('utf-8')
print(content)
client_socket.close()
```

```
# 先执行 server.py，再执行client.py
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/socket_connect/tcp/tcp-server.py
<socket.socket fd=432, family=AddressFamily.AF_INET, type=SocketKind.SOCK_STREAM, proto=0, laddr=('127.0.0.1', 10000), raddr=('127.0.0.1', 10333)> <class 'socket.socket'>
('127.0.0.1', 10333) <class 'tuple'>
你好

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/socket_connect/tcp/tcp-client.py
有什么事情吗？
```

#### 2.2.2. 傻瓜式聊天代码

下面这种案例中，可以实现简单的 client 和 server 之间的通信，但是也存在一些问题：

- 不能同时连接多个客户端
- 当server.py退出后，之前被占用的端口 10000 可能进入TIMEWAIT阶段，立马启动可能存在问题

```python
# server.py
# Author: 轻课-何应生
import socket

server_socket = socket.socket()
server_socket.bind(('192.168.1.20', 10000))
server_socket.listen()

while True:
    conn, addr = server_socket.accept()
    client = '[client-%s]' % addr[1]

    while True:
        msg_send = input('>>>')
        conn.send(msg_send.encode('utf-8'))
        if msg_send.upper() == 'Q': break

        msg_recv = conn.recv(1024).decode('utf-8')
        if msg_recv.upper() == 'Q': break
        print(client, msg_recv)
    conn.close()
```

```python
# client.py
# Author: 轻课-何应生
import socket

client_socket = socket.socket()

client_socket.connect(('192.168.1.20', 10000))
server = '[server-%s]' % 10000

while True:
    msg_recv = client_socket.recv(1024).decode('utf-8')
    if msg_recv.upper() == 'Q': break
    print(server, msg_recv)

    msg_send = input('>>>')
    client_socket.send(msg_send.encode('utf-8'))
    if msg_send.upper() == 'Q': break

client_socket.close()
```

![image.png](img_001.webp)

### 2.2. UDP

#### 2.2.1. UDP的连接问题

```python
# server.py
# Author: 轻课-何应生
import socket
server_socket = socket.socket(type=socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 10000))

while True:
    content = server_socket.recvfrom(1024)
    print(content)
    
#############
# client.py
# Author: 轻课-何应生
import socket
client_socket = socket.socket(type=socket.SOCK_DGRAM)
send_msg = '123456ab'
client_socket.sendto(send_msg.encode('utf-8'), ('127.0.0.1', 10000))
```

![image.png](img_002.webp)

#### 2.2.2. UDP的常用方法

相对于TCP而言，UDP的连接就简单多了：

- server和client都只是在系统中打开了一个upd端口套接字
- server和client直接并没有建立稳定的连接，只是朝着对方的套接字发消息而已
- 甚至只要当前client运行时，其它upd客户端都可朝着这个client发消息

```python
# server.py
# Author: 轻课-何应生
import socket
server_socket = socket.socket(type=socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 10000))

msg_recv, addr = server_socket.recvfrom(1024)
print('msg_recv(decode): %s --> type:%s' % (msg_recv.decode('utf-8'), type(msg_recv)))
print('addr: %s --> type:%s' % (addr, type(addr)))

msg_send = '晚上好！'
server_socket.sendto(msg_send.encode('utf-8'), addr)

server_socket.close()
```

```python
# client.py
# Author: 轻课-何应生
import socket
client_socket = socket.socket(type=socket.SOCK_DGRAM)
server_addr = ('127.0.0.1', 10000)

msg_send = 'hello!'
client_socket.sendto(msg_send.encode('utf-8'), server_addr)

msg_recv, addr = client_socket.recvfrom(1024)
print('msg_recv(decode): %s --> type:%s' % (msg_recv.decode('utf-8'), type(msg_recv)))
print('addr: %s --> type:%s' % (addr, type(addr)))

client_socket.close()
```

```
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/socket_connect/03-udp/udp-server.py
msg_recv(decode): hello! --> type:<class 'bytes'>
addr: ('127.0.0.1', 50104) --> type:<class 'tuple'>
###########
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/socket_connect/03-udp/udp-client.py
msg_recv(decode): 晚上好！ --> type:<class 'bytes'>
addr: ('127.0.0.1', 10000) --> type:<class 'tuple'>
```

#### 2.2.3. 固定客户端端口

从下面的代码可以看出，UDP的方法在服务端和客户端没啥区别，甚至没啥严格的客户端和服务端，只是两个端口互传数据而已！

```python
# server1.py
# Author: 轻课-何应生
import socket

server_socket = socket.socket(type=socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 10000))

while True:
    msg_recv, addr = server_socket.recvfrom(1024)
    print('[host-%s]: %s' % (addr[1], msg_recv.decode('utf-8')))

    msg_send = input('>>>')
    server_socket.sendto(msg_send.encode('utf-8'), ('127.0.0.1', 10001))
    
########
# server2.py
# Author: 轻课-何应生
import socket

server_socket = socket.socket(type=socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 10001))

while True:
    msg_send = input('>>>')
    server_socket.sendto(msg_send.encode('utf-8'), ('127.0.0.1', 10000))

    msg_recv, addr = server_socket.recvfrom(1024)
    print('[host-%s]: %s' % (addr[1], msg_recv.decode('utf-8')))
```

---

## 3. 案例

### 3.1. 粘包问题

#### 3.1.1. 粘包原因

1. 发送端粘包

在TCP协议传递数据过程中，发送端会将待发送的数据先放入socket缓冲区，然后再交给传输层处理，在这个过程中为了优化TCP的大量小数据包带来的性能损耗，会将间隔较短的数据包放到一个TCP报文中发出去，导致了发送端数据粘包，在Nginx上就是 tcp_nodelay/tcp_nopush 指令功能体现。

2. 接收端粘包

接收端的内核线程会在数据包解除TCP报文头信息后，将主体内容放入socket缓存中，如果客户端取数据不及时，会导致一次取了多次报文中的数据造成客户端粘包。

3. 解决粘包问题

以定长报文告知对端需要接收的数据长度，然后对端收取指定长度的数据即可。通常做法如下：

```
1.  如果是限制长度的文本信息：
    (1) 发送端将文本消息转为字节串，并获取字节串长度
    (2)	发送端使用struct.pack('i', num)打包长度数字为固定的4为字节串，支持10亿字节长度，大约1.7G
    (3) 发送端先发消息长度，再发消息体
    (4) 接收端接收4个字节长度的信息，并使用struct.unpack('i', msg)[0]取出消息长度
    (5) 接收端每次接收1024长度数据，直到将num长度的数据全部接收完毕

2.  如果是较大的文件时：
    (1) 发送端将文件元数据信息，如name,md5,size等元数据信息格式化成字典，然后再转为json，最后转为字节串
    (2) 发送端计算文件元数据信息的长度，并利用struct.pack将长度转为固定四字节
    (3) 发送端先发元数据信息长度，再发元数据，再分批发文件
    (4) 接收端先取四字节的元数据长度信息，再取指定长度的元数据信息
    (5) 接收端根据元数据中的信息，接收指定长度的文件
```

#### 3.1.2. 发送消息

```python
# tcp-server.py
# Author: 轻课-何应生
import socket
import struct

server_socket = socket.socket()
server_socket.bind(('127.0.0.1', 10000))
server_socket.listen()

while True:
    conn, addr = server_socket.accept()
    client = '[client-%s]' % addr[1]

    while True:
        msg_send = input('>>>')
        conn.send(struct.pack('i', len(msg_send.encode('utf-8'))))
        conn.send(msg_send.encode('utf-8'))
        if msg_send.upper() == 'Q': break

        msg_len = struct.unpack('i', conn.recv(4))[0]
        msg_recv = conn.recv(msg_len).decode('utf-8')
        if msg_recv.upper() == 'Q': break
        print(client, msg_recv)
    conn.close()
```

```python
# tcp-clent.py
# Author: 轻课-何应生
import socket
import struct

client_socket = socket.socket()

client_socket.connect(('127.0.0.1', 10000))
server = '[server-%s]' % 10000

while True:
    msg_len = struct.unpack('i', client_socket.recv(4))[0]
    msg_recv = client_socket.recv(msg_len).decode('utf-8')
    if msg_recv.upper() == 'Q': break
    print(server, msg_recv)

    msg_send = input('>>>')
    client_socket.send(struct.pack('i', len(msg_send.encode('utf-8'))))
    client_socket.send(msg_send.encode('utf-8'))
    if msg_send.upper() == 'Q': break

client_socket.close()
```

#### 3.1.3. 发送文件

```python
# sendfile-server.py
# Author: 轻课-何应生
import hashlib
import json
import os
import socket
import struct


def file_meta(path):
    """
    获取文将的元数据信息
    :param path: str，文件路径，不支持目录
    :return: dict，文件元数据信息
    """
    file_name = os.path.basename(path)
    file_size = os.path.getsize(path)

    md5 = hashlib.md5()
    with open(path, 'rb') as f:
        file_size_ = file_size
        while file_size_ > 0:
            md5.update(f.read(102400))
            file_size_ -= 102400
    file_md5 = md5.hexdigest()

    return {'file_name': file_name, 'file_size': file_size, 'file_md5': file_md5}


def server(ip, port, file):
    """
    发送指定文件，此处只是做个测试。实际场景应该是客户端指定要下载的文件，而不是服务端指定
    :param ip: str，监听的IP
    :param port: int，监听的端口
    :param file: str，待发送文件路径
    :return: None
    """
    server_socket = socket.socket()
    server_socket.bind((ip, port))
    server_socket.listen()
    while True:
        conn, addr = server_socket.accept()

        meta_info = file_meta(file)
        file_size = meta_info['file_size']
        meta_data = json.dumps(meta_info).encode('utf-8')
        meta_data_len = struct.pack('i', len(meta_data))

        conn.send(meta_data_len)
        conn.send(meta_data)
        with open(file, 'rb') as f_send:
            while file_size > 0:
                ret = f_send.read(1024)
                conn.send(ret)
                file_size -= 1024
        conn.close()


if __name__ == '__main__':
    listen_ip, listen_port = '127.0.0.1', 10000
    send_file = r'E:\App_data\download-tmp\Ansible权威指南.pdf'
    server(listen_ip, listen_port, send_file)
```

```python
# sendfile-client.py
# Author: 轻课-何应生
import hashlib
import json
import os
import socket
import struct


def progress_bar(current_value, max_value):
    """
    进度条，格式： [**]2%
    :param current_value: number/str，当前值
    :param max_value: number/str，最大值
    """
    percentage = int(current_value*100) // int(max_value)
    print('\r[%s]%s' % ('*' * percentage, str(percentage) + '%'), flush=True, end='')


def client(server_ip, server_port, save_dir=os.getcwd()):
    """
    从服务端下载文件
    :param server_ip: str，服务端 ip
    :param server_port: int，服务端监听端口
    :param save_dir: directory，文件存放的路径，仅支持目录
    :return: str，文件下载是否成功，源文件和本地已下载文件的 md5
    """
    client_socket = socket.socket()
    client_socket.connect((server_ip, server_port))

    meta_len = struct.unpack('i', client_socket.recv(4))[0]
    meta_info = json.loads(client_socket.recv(meta_len).decode('utf-8'))
    file_size = meta_info['file_size']

    with open(os.path.join(save_dir, meta_info['file_name']), 'wb') as f_recv:
        md5 = hashlib.md5()
        while file_size > 0:
            ret = client_socket.recv(1024)
            md5.update(ret)
            f_recv.write(ret)
            file_size -= 1024
            progress_bar(meta_info['file_size'] - file_size, meta_info['file_size'])
    client_socket.close()

    res_md5 = md5.hexdigest()
    if res_md5 == meta_info['file_md5']:
        return 'success', res_md5, meta_info['file_md5']
    else:
        return 'Failed', res_md5, meta_info['file_md5']


if __name__ == '__main__':
    remote_ip, remote_port = '127.0.0.1', 10000
    res, local_md5, remote_md5 = client(remote_ip, remote_port)
    print('\nDownload %s, local file md5 is %s, remote file md5 is %s' % (res, local_md5, remote_md5))
```

```
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day09/练习/socket_connect/04-sendfile/sendfile-client.py
[****************************************************************************************************]100%
Download success, local file md5 is e72ae0077e031a3debb6553aad6a7f2a, remote file md5 is e72ae0077e031a3debb6553aad6a7f2a
```

### 3.3. 实现文件服务器

[附件：ftp_code.zip](https://www.yuque.com/attachments/yuque/0/2019/zip/378176/1572962271407-c1294332-49cd-4ce3-a360-9c0fae887889.zip)
