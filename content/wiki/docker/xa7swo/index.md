---
title: "03-Dockerfile"
date: 2024-03-30T09:45:47+00:00
lastmod: 2024-03-30T09:45:47+00:00
layout: "wiki-doc"
book: "docker"
yuque_slug: "xa7swo"
yuque_url: "https://www.yuque.com/duduniao/docker/xa7swo"
weight: 3
---
# 语法

## 语法要求

- 执行docker build的目录为镜像创建的工作目录，所有被Dockerfile引用的文件都必须在此目录或者其子目录中，不可超出工作目录的边界
- Dockerfile可以引用文件也可以引用目录，支持通配符，对于引用的目录中个别不需要的文件可以将路径写入.dockerignore文件中，该文件同样支持通配符
- 注释以 # 开头，类似于shell 脚本
- 非注释的非空行是指令行，指令不区分大小写，但是约定都是大写，一个指令是镜像的一个层，因此需要合理编排，尽可能减少层级
- Dockerfile支持变量的引用，引用时与shell脚本一致: $var , ${var} ,      ${var:-default} , ${var:+word}

## 指令

Dockerfile 指令非常多，以下介绍常用的一些，其它可参考官方文档

[Dockerfile reference](https://docs.docker.com/reference/dockerfile/)

### FROM

```yaml
FROM [--platform=<platform>] <image> [AS <name>]
FROM [--platform=<platform>] <image>[:<tag>] [AS <name>]       # 这种格式比较常用
FROM [--platform=<platform>] <image>[@<digest>] [AS <name>]
```

指定基础镜像，可以在一个Dockerfile中多次使用，如果是在多阶段构建中，会出现多个FROM，并指定别名

### COPY vs ADD

```yaml
# COPY
COPY [OPTIONS] <src> ... <dest>
COPY [OPTIONS] ["<src>", ... "<dest>"]   # 包含空白符的路径必须使用这种

# ADD
ADD [OPTIONS] <src> ... <dest>
ADD [OPTIONS] ["<src>", ... "<dest>"]    # 包含空白符的路径必须使用这种
```

#### COPY

COPY 可以拷贝文件、目录拷贝到容器中的目标目录下。

- 拷贝本地文件时，src 必须是在docker build目录下，不能使用../xxx 指定父目录
- dest 如果是以/开头则表示绝对路径，否则为workdir为起始目录
- 如果(期望)dest是目录，请使用/结尾，dest不存在则创建，比如COPY a.txt b.txt /tmp/aaa/
- 如果使用通配符，则需要符合 filepath.Match 格式，比如COPY a?.txt b*.jpg res/
- --from=<name>可以从其它镜像或者中间容器中拷贝文件，可以参考多阶段构建案例
- --chown和--chmod可修改权限，这样不需要再使用RUN修改权限了，如COPY --chmod=755 excute /usr/local/bin/
- --parents可以在dest中创建文件的src的父目录再拷贝src
- --exclude可以排除一些文件，这个可以多次指定，比如COPY --exclude=*.txt --exclude=*.md hom* /mydir/

#### ADD

ADD 是添加文件到目标容器中，和COPY有一些区别：

- 拷贝本地文件时，src 必须是在docker build目录下，不能使用../xxx 指定父目录
- dest 如果是以/开头则表示绝对路径，否则为workdir为起始目录
- 如果(期望)dest是目录，请使用/结尾，dest不存在则创建，比如ADD a.txt b.txt /tmp/aaa/
- 如果使用通配符，则需要符合 filepath.Match 格式，比如ADD a?.txt b*.jpg res/
- 如果src是一个URL，dest是目录，那么ADD会下载这个文件并拷贝到容器中
- 如果src是一个本地tar压缩包(tar.gz,tar.bz,tar.xz)，会解压到dest目录下
- --chown--chmod--exclude和COPY一致

### RUN

```yaml
# Shell form:
RUN [OPTIONS] <command> ...
# Exec form:
RUN [OPTIONS] [ "<command>", ... ]
```

RUN 指定在构建镜像的容器中指定命令，比如下载文件、编译二进制、安装依赖包等等，通常会将需要执行的命令使用`&&`连接成单条命令，比如：

```dockerfile
RUN dnf install -y python3-pip openssh-clients rsync unzip pigz && \
    python3 -m pip install --upgrade pip && \
    pip3 install ansible-core==2.13.13 requests==2.31.0 kubernetes==28.1.0 netaddr==0.9.0 IPy==1.1 python-jenkins==1.8.2 jsonschema==4.19.1 jmespath==1.0.1 && \
    ansible-galaxy collection install ansible.posix community.docker kubernetes.core ansible.utils community.general
```

### CMD vs ENTRYPOINT

```dockerfile
# CMD
CMD command param1 param2              # shell 格式
CMD ["executable","param1","param2"]   # exec  格式
CMD ["param1","param2"]

# ENTRYPOINT
ENTRYPOINT command param1 param2             # shell 格式
ENTRYPOINT ["executable","param1","param2"]  # exec  格式
```

CMD 和 ENTRYPOINT 都是指定容器默认运行指令，两者的组合关系如下表格所示。需要注意，shell 格式是使用`sh -c xxx `启动进程，因此PID=1的进程是sh，这影响业务进程接受退出信号、OOM状态记录等。非必要情况下都建议使用 exec 格式

|  | No ENTRYPOINT | ENTRYPION e_cmd e_arg | ENTRYPOIN["e_cmd","e_arg"] |
| --- | --- | --- | --- |
| No CMD | Error | /bin/sh -c e_cmd e_arg | E_cmd e_arg |
| CMD c_cmd c_arg | /bin/sh -c c_cmd c_arg | /bin/sh -c e_cmd e_arg | E_cmd e_arg /bin/sh -c c_cmd c_arg |
| CMD ["c_cmd","c_arg"] | C_cmd c_arg | /bin/sh -c e_cmd e_arg | E_cmd e_arg c_cmd c_arg |
| CMD ["c_arg"] | C_arg | /bin/sh -c e_cmd e_arg | E_cmd e_arg c_arg |

### 其它常用指令

#### ENV

指定环境变量，用的最多的就是指定时区

```dockerfile
ENV <key>=<value> ...

# example
ENV TZ="Asia/Shanghai"
```

#### USER

指定用户，默认用户是基础镜像用户，很多基础镜像的默认用户是 root，这个通常并不安全

```dockerfile
USER <user>[:<group>]
USER <UID>[:<GID>]
```

#### WORKDIR

指定工作目录，是COPY和ADD指定默认起始目标目录，也是程序运行的工作目录

```dockerfile
WORKDIR /path/to/workdir
```

#### EXPOSE

指定需要暴露的端口，这个更多是镜像制作人告知镜像运行者需要监听的端口和协议，类似于一种文档约定，即使你构建时不指定也不影响。

```dockerfile
EXPOSE <port> [<port>/<protocol>...]  # 默认TCP
```

---

# 案例

## 常用的指令使用案例

### LABEL & COPY

```
[root@centos-82 test-01]# cp -r /etc/yum.repos.d/ ./
[root@centos-82 test-01]# cp /etc/passwd ./
[root@centos-82 test-01]# head -100 Dockerfile .dockerignore
==> Dockerfile <==
# Test FROM directive
FROM busybox:latest
LABEL author="heyingsheng <hys_1992@outlook.com>" version="test-image-v1.0.1" baseimage="busybox:latest"
COPY yum.repos.d passwd /tmp/
==> .dockerignore <== ## 需要忽略的文件
yum.repos.d/CentOS-*

[root@centos-82 ~]# docker container run --name c1 --rm test-image:v1.0.2 ls /tmp/
docker-ce.repo
passwd
[root@centos-82 ~]# docker image inspect -f {{.ContainerConfig.Labels}} test-image:v1.0.2
map[author:heyingsheng <hys_1992@outlook.com> baseimage:busybox:latest version:test-image-v1.0.1]
```

### ADD

[root@centos-82 test-01]# cat Dockerfile

```dockerfile
# Test FROM directive
FROM busybox:latest
LABEL author="heyingsheng <hys_1992@outlook.com>" version="test-image-v1.0.1" baseimage="busybox:latest"
# URL 格式的文件不会解压，而直接 ADD 进去的本地 .tar[.xx] 格式文件会解压
ADD http://nginx.org/download/nginx-1.14.2.tar.gz /tmp/url_tar/ 
ADD nginx-1.14.2.tar.gz /tmp/local_tar/
```

[root@centos-82 test-01]# docker build -t test-image:v1.0.3 ./

[root@centos-82 ~]# docker container run --name c1 --rm test-image:v1.0.3 ls /tmp/url_tar /tmp/local_tar/

```
/tmp/local_tar/:
nginx-1.14.2
/tmp/url_tar:
nginx-1.14.2.tar.gz
```

### VOLUME

[root@centos-82 test-01]# cat Dockerfile

```dockerfile
# Test FROM directive
FROM busybox:latest
LABEL author="heyingsheng <hys_1992@outlook.com>" version="test-image-v1.0.1" baseimage="busybox:latest"
# COPY yum.repos.d passwd /tmp/
ADD nginx-1.14.2.tar.gz /tmp/local_tar/
## 只能指定容器中的挂载点，而不能指定宿主机上的目录
VOLUME /tmp/
ADD passwd yum.repos.d /tmp/
RUN mv /tmp/local_tar/nginx-1.14.2 /tmp/local_tar/nginx_src
```

[root@centos-82 test-01]# docker build -t test-image:v1.0.6 ./

[root@centos-82 ~]# docker container run --name c1 --rm test-image:v1.0.6 sh -c "ls /tmp/ /tmp/local_tar ;sleep 60 "

```
/tmp/:
docker-ce.repo
local_tar
passwd

/tmp/local_tar:
nginx-1.14.2
#### 此处最后的RUN并没有修改声明volume之前创建的文件
```

[root@centos-82 test-01]# docker container inspect -f {{.Mounts}} c1

```
[{volume fb376e4f9dd94ec8b4e8a2778bd15b405dda653f3773ca4cb53fd120170eb6f4 /var/lib/docker/volumes/fb376e4f9dd94ec8b4e8a2778bd15b405dda653f3773ca4cb53fd120170eb6f4/_data /tmp local  true }]
```

### EXPOSE

[root@centos-82 test-01]# cat Dockerfile

```dockerfile
# Test FROM directive
FROM busybox:latest
LABEL author="heyingsheng <hys_1992@outlook.com>" version="test-image-v1.0.1" baseimage="busybox:latest"
COPY index.html /data/web/html/
EXPOSE 80/tcp
```

[root@centos-82 test-01]# docker build -t test-image:v1.0.8 ./

[root@centos-82 ~]# docker container run --name c1 --rm test-image:v1.0.8 /bin/httpd -f -h /data/web/html/

[root@centos-82 test-01]# docker container port c1 ## Default case doesn't expose 80 prot.

[root@centos-82 ~]# docker container run --name c1 -P --rm test-image:v1.0.8 /bin/httpd -f -h /data/web/html/

[root@centos-82 test-01]# docker container port c1 ## When you specify "-P",it will expose 80

```
80/tcp -> 0.0.0.0:32769
```

[root@centos-82 test-01]# curl 192.168.1.82:32769

```
<h1>Httpd Server</h1>
```

### CMD & ENTRYPOINT

#### exec-form CMD

[root@centos-82 test-02]# vim Dockerfile

```dockerfile
FROM busybox:latest AS baseimage
LABEL Author="heyingsheng <123@qq.com>"
ENV WEB_ROOT="/data/html/www"
RUN mkdir -p $WEB_ROOT && \
    echo "Test index!" > $WEB_ROOT/index.html
# CMD ["/bin/httpd","-f","-h","$WEB_ROOT"]    ## The exec format can't referer shell variable.
CMD ["/bin/httpd","-f","-h","/data/html/www"]
```

[root@centos-82 test-02]# docker build -t test-image:v2.0.2 ./

[root@centos-82 ~]# docker image inspect -f {{.Config.Cmd}} test-image:v2.0.2

```dockerfile
[/bin/httpd -f -h /data/html/www]
```

[root@centos-82 ~]# docker run --name c2 --rm -d test-image:v2.0.2

[root@centos-82 ~]# docker container inspect -f {{.NetworkSettings.IPAddress}} c2

```
172.17.0.2
```

[root@centos-82 ~]# curl 172.17.0.2

```
Test index!
```

#### Shell-form CMD

[root@centos-82 test-02]# cat Dockerfile

```dockerfile
FROM busybox:latest AS baseimage
LABEL Author="heyingsheng <123@qq.com>"
ENV WEB_ROOT="/data/html/www"
RUN mkdir -p $WEB_ROOT && \
    echo "Test index!" > $WEB_ROOT/index.html
# CMD ["/bin/httpd","-f","-h","$WEB_ROOT"]
# CMD ["/bin/httpd","-f","-h","/data/html/www"]
CMD /bin/httpd -f -h /data/html/www
```

[root@centos-82 test-02]# docker build -t test-image:v2.0.3 ./

[root@centos-82 ~]# docker image inspect -f {{.Config.Cmd}} test-image:v2.0.3

```
[/bin/sh -c /bin/httpd -f -h /data/html/www]
```

[root@centos-82 ~]# docker container run --name c1 --rm -d test-image:v2.0.3

[root@centos-82 ~]# docker container inspect -f {{.NetworkSettings.IPAddress}} c1

```
172.17.0.2
```

[root@centos-82 ~]# curl 172.17.0.2 ## Upper success.

```
Test index!
```

[root@centos-82 ~]# docker container inspect -f {{.Config.Cmd}} c1 ## The container first process is /bin/sh.

```
[/bin/sh -c /bin/httpd -f -h /data/html/www]
```

[root@centos-82 ~]# docker container exec c1 ps ## The PID 1 process is replaced!

```
PID   USER     TIME  COMMAND
    1 root      0:00 /bin/httpd -f -h /data/html/www
```

#### exec-form ENTRYPOINT

[root@centos-82 test-02]# cat Dockerfile

```dockerfile
FROM busybox:latest
LABEL Author="heyingsheng <123@qq.com>"
RUN mkdir -p /data/web/html && \
    echo "Test index!" > /data/web/html/index.html
CMD ["-h","/data/web/html"]
ENTRYPOINT ["/bin/httpd","-f"]
```

[root@centos-82 test-02]# docker build -t test-image:v2.0.6 ./

[root@centos-82 ~]# docker container run --name c1 --rm -d test-image:v2.0.7

[root@centos-82 ~]# docker container exec c1 ps uax ## The CMD arguments will append to ENTRYPOINT.

```
PID   USER     TIME  COMMAND
    1 root      0:00 /bin/httpd -f -h /data/web/html
    6 root      0:00 ps uax
```

2.1.6.2. shell-form ENTRYPOINT

[root@centos-82 test-02]# cat Dockerfile

```dockerfile
FROM busybox:latest
LABEL Author="heyingsheng <123@qq.com>"
RUN mkdir -p /data/web/html && \
    echo "Test index!" > /data/web/html/index.html
CMD ["-h","/data/web/html"]
# ENTRYPOINT ["/bin/httpd","-f"]
ENTRYPOINT /bin/httpd -f
```

[root@centos-82 test-02]# docker build -t test-image:v2.0.7 ./

[root@centos-82 ~]# docker container run --name c1 --rm -d test-image:v2.0.7

[root@centos-82 ~]# docker container exec c1 ps uax ## The CMD directive is ignored.

```
PID   USER     TIME  COMMAND
    1 root      0:00 /bin/httpd -f
    6 root      0:00 ps uax
```

#### configuration & ENTRYPOINT

[root@centos-82 test-02]# cat Dockerfile

```dockerfile
FROM centos:centos7
LABEL Author="heyingsheng <123@qq.com>"
ADD http://nginx.org/download/nginx-1.14.2.tar.gz /usr/local/src/
RUN yum install -y gcc gcc-c++ pcre pcre-devel zlib zlib-devel openssl openssl-devel && \
    useradd -M -s /sbin/nologin nginx && \
    tar -xf /usr/local/src/nginx-1.14.2.tar.gz -C /usr/local/src/ && \
    cd /usr/local/src/nginx-1.14.2 && \
    ./configure --user=nginx --group=nginx && \
    make -j 4 && make install && \
    mkdir -p /data/web/html/ && \
    echo "Vhost Test!" > /data/web/html/index.html && \
    yum clean all && \
    cd / && \
    rm -fr /var/cache/yum /usr/local/src/*
EXPOSE 80/tcp
ADD nginx_start.sh /bin/
ENV SERVER_NAME="www.heyang.com" \
    PORT=8080
CMD ["/usr/local/nginx/sbin/nginx"]
ENTRYPOINT ["/bin/nginx_start.sh"]
```

[root@centos-82 test-02]# cat nginx_start.sh

```nginx
#!/bin/sh
cat <<EOF >/usr/local/nginx/conf/nginx.conf
user  nginx;
worker_processes  1;
events {
    worker_connections  1024;
}
daemon off;

http {
    include       mime.types;
    default_type  application/octet-stream;
    sendfile        on;
    keepalive_timeout  65;
    server {
        listen       ${IP:-0.0.0.0}:${PORT:-80};
        server_name  ${SERVER_NAME:localhost};
        location / {
            root   /data/web/html/;
            index  index.html index.htm;
        }
        error_page   500 502 503 504  /50x.html;
        location = /50x.html {
            root   html;
        }
    }
}
EOF
exec $@
```

[root@centos-82 ~]# docker container run --name c1 --rm --env PORT=8081 -d test-image:v2.0.11

[root@centos-82 ~]# docker container exec c1 ps uax

```
USER        PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root          1  0.0  0.0  20548  1448 ?        Ss   23:31   0:00 nginx: master process /usr/local/nginx/sbin/nginx
```

[root@centos-82 ~]# curl 172.17.0.2:8081

```
Vhost Test!
```

## 完整Dockerfile示例

个人建议，尽量每次构建将 Dockefile 拷贝到镜像里面，方便后续维护

```dockerfile
FROM rockylinux:9
RUN dnf install -y python3-pip openssh-clients rsync unzip pigz && \
    python3 -m pip install --upgrade pip && \
    pip3 install ansible-core==2.13.13 requests==2.31.0 kubernetes==28.1.0 netaddr==0.9.0 IPy==1.1 python-jenkins==1.8.2 jsonschema==4.19.1 jmespath==1.0.1 && \
    ansible-galaxy collection install ansible.posix community.docker kubernetes.core ansible.utils community.general && \
    curl -sSL -o /usr/local/bin/kubectl https://dl.k8s.io/release/v1.28.2/bin/linux/amd64/kubectl && chmod +x /usr/local/bin/kubectl && \
    curl -sSL -o /usr/local/bin/mc https://dl.min.io/client/mc/release/linux-amd64/mc && chmod +x /usr/local/bin/mc && \
    curl -sSL -o awscliv2.zip https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip && unzip awscliv2.zip && ./aws/install && \
    dnf clean all && pip cache purge && rm -fr aws awscliv2.zip
RUN [ -d /root/.ssh ] || mkdir /root/.ssh ; echo -e "GSSAPIAuthentication no\nCheckHostIP no\nStrictHostKeyChecking no\nServerAliveInterval 60\nConnectTimeout 30s\n" > /root/.ssh/config && \
    chmod 700 /root/.ssh && chmod 600 /root/.ssh/config 
COPY Dockerfile /
```

## 多阶段构建

在学习go语言过程中，存在一个镜像制作的场景：

1. 下载 golang 官方镜像，使用Dockerfile将go代码进行编译，编译结果为一个二进制文件
2. 下载 业务容器基础镜像(比如centos)，将编译好的二进制文件通过Dockerfile拷贝到业务容器基础镜像中

为了实现上述的需求，以前仅有两种方式：分两个Dockerfile进行镜像的制作，使用shell脚本将两个制作流程合并。在 Docker 17.05 之后，Dockerfile 支持多阶段构建镜像，方式如下：

```dockerfile
FROM golang:1.13 as builder  # 编译代码的基础镜像
WORKDIR /workspace
COPY ./ .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 GO111MODULE=on GOPROXY=https://goproxy.cn go build -a -o test-project main.go

FROM centos:7
COPY --from=builder /workspace/test-project .
RUN chmod +x test-project
CMD ["/test-project"]
COPY Dockerfile /
```

## 跨平台构建

随着现在arm平台的服务器越来越稳定，不少企业为了降本增效，将应用开始向arm平台迁移，此时有两种场景：

- 同时构建arm和x86架构镜像，且使用同一个镜像仓库和tag
- 仅构建arm镜像

如果是后者，建议直接使用arm服务器构建，速度也会快很多。如果是前者，可以使用跨平台构建方式：

```dockerfile
# docker run --privileged --rm tonistiigi/binfmt --install all
# docker buildx create --use multiple-platforms 
# docker buildx build --push --platform linux/amd64,linux/arm64 -t demo:v0.0.1 .
```
