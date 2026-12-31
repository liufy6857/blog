---
title: "09-1-HTML基础"
date: 2019-12-07T12:09:23+00:00
lastmod: 2019-12-07T12:09:23+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "ikxhx5"
yuque_url: "https://www.yuque.com/duduniao/python/ikxhx5"
weight: 28
---
## 1. HTML 编写规范

### 1.1. html规范

html全称HyperText Markup Language，翻译为超文本标记语言，它不是一种编程语言，是一种描述性的标记语言，用于描述超文本内容的显示方式。HTML语言不是一个编程语言(有编译过程)，而是一个标记语言(没有编译过程)，HTML页面直接由浏览器解析执行。

```
1.	html语言不区分大小写，但是约定使用小写，后缀名是html或者htm；
2.	所有标记元素都要正确的嵌套，不能交叉嵌套。正确写法举例：<h1><font></font></h1>；
3.	所有的标记都必须小写；
4.	所有的标记都必须关闭，单边标记自动闭合，双边标记成对出现；
5.	所有的属性必须有值，值必须加引号，一般用双引号
6.	换行符、空格、tab会被折叠为一个空格
```

### 1.2. html页面结构

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>

</body>
</html>
```

```
1.  <!doctype html>
    文档声明头，其中 <!doctype html> 表示以html5标准来解析，其它标准可以google查询
    
2.  <html lang="en"> </html>
    网页中的所有内容都写在这对标签中。
    lang指定当前的页面语言，浏览器可以根据语言提示用户是否需要翻译
    
3.  <head> </head>
    此处存放头部信息，该信息不会直接在页面中展示
    (1) <meta>
        自闭合标签，用于声明当前html页面的属性，常用属性如下： 
        (a) http-equiv属性
            <!--重定向 2秒后跳转到对应的网址，注意分号-->
            <meta http-equiv="refresh" content="2;URL=http://www.luffycity.com">
            <!--指定文档的内容类型和编码类型 -->
            <meta http-equiv="Content-Type" content="text/html;charset=utf-8" />
            <!--告诉IE浏览器以最高级模式渲染当前网页-->
            <meta http-equiv="x-ua-compatible" content="IE=edge">
        (b) name属性
            一般用于给搜索引擎提供关键词和网页描述，提高搜索命中率
            <meta name="Keywords" content="网易,邮箱,游戏,新闻,体育,..." />           # 网页关键词
            <meta name="Description" content="网易是中国领先的互联网技术公司，xxx" />   # 网页描述 
            <meta name=viewport content="width=device-width, initial-scale=1">      # 移动设备优先
    (2) <title> </title>
        指定整个网页的标题，在浏览器最上方显示
    (3) <link>
        定义文档与外部资源的关系
    (4) <script> </script>
        定义js脚本
 
4.  <body> </body>
    定义网页内容
```

---

## 2. HTML标签

### 2.1. 内联标签

#### 2.1.1. 标签

```html
1.  <span></span>
    span 没有固定的格式表现。当对它应用样式时，它才会产生视觉上的变化。
    
2.  <a></a>
    (a) herf="URL"
        目标链接地址。当URL为 #id 时，指向链接指向对应 id 的标签，常用在【回到顶部】功能
    (b) target=""
        指定网页打开方式，_blank表示在新的页面打开, _self表示在当前页面打开(默认值)
    (c) title=""
        是鼠标悬浮的时候显示提示内容
    (d) 链接文字
        放在<a>和</a>中间，用于指定在那个内容上放链接
        
3.  <img />
    (1) src="PATH"
        可以使用本地的路径,也可以使用网络地址
    (2) alt=""
        在图片加载失败的时候显示概要信息
    (3) height="",width=""
        一般两者只用其一，避免出现变形
        height="400px"  图片的高
        width="481px"   图片的宽
4.  <br/>
    换行符
```

#### 2.1.2. 案例

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>内联标签</title>
</head>
<body>
    <img src="http://pic1.win4000.com/wallpaper/2018-07-19/5b502dc22d60c.jpg" alt="xxx图片" width="200"><br/>
    <span>这是一个span标签</span><br>
    <a href="http://www.baidu.com" title="baidu.com" target="_blank">百度一下</a>
</body>
</html>
```

![image.png](img_001.webp)

### 2.2. 块级标签

每个标签独占一个块，如果没有额外样式，则一行一个块级标签。主要分为以下几类：

#### 2.2.1. 标题类标签

```
1.  <h1></h1>
    从h1到h6，一次从大到小排列
    
2.  <p></p>
    段落标签，每一对<p>标签表示一个段落
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>标题标签</title>
</head>
<body>
    <h1>这是h1标题</h1>
    <h2>这是h2标题</h2>
    <h3>这是h3标题</h3>
    <h4>这是h4标题</h4>
    <h5>这是h5标题</h5>
    <h6>这是h6标题</h6>
    <p>这是p标签</p>
    <p>这是p标签</p>
    <p>这是p标签</p>
</body>
</html>
```

![image.png](img_002.webp)

#### 2.2.2. 列表类标签

```html
1.  无序列表
    (1) 格式
        <ul type="disc">
            <li>xxx</li>
            ......
        </ul>
    (2) 说明
        (a) <ul> </ul>
            定义无序列表，其中type表示每一行前面的符号，有以下几种：
            disc 默认实心圆，square 实心方，circle 空心圆，none无符号
        (b) <li></li>
            表示列表中每一项的值

2.  有序列表
    (1) 格式
        <ol type="1" start="2">
            <li>xxx</li>
            ......
        </ol>
    (2) 说明
        (a) <ol> </ol>
            定义有序列表，其中start表示起始序号，type表示每一行前面的符号，type有以下几种：
            1:数字； A:大写字母， a:小写字母， i:小写罗马字符，I:大写罗马字符
        (b) <li></li>
            表示列表中每一项的值

3.  带缩进的列表
    (1) 格式
        <dl>
            <dt>标题</dt>
            <dd>子项<dd>
        </dl>
    (2) 说明
        (a) <dl></dl>
            定义一个带缩进的列表
        (b) <dt></dt>
            定义一个顶级项目
        (c) <dd></dd>
            定义一个子项
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>List</title>
</head>
<body>
    <ul>
        <li>aaa</li>
        <li>bbb</li>
        <li>
            <ul type="circle">
                <li>c11</li>
                <li>c22</li>
            </ul>
        </li>
    </ul>

    <ol start="2" type="I">
        <li>第一项</li>
        <li>第二项</li>
        <li>第三项</li>
    </ol>

    <dl>
        <dt>姓名</dt>
        <dd>张三</dd>
        <dd>李四</dd>
        <dt>年龄</dt>
        <dd>18</dd>
        <dd>24</dd>
        <dd>30</dd>
    </dl>
</body>
</html>
```

![image.png](img_003.webp)

#### 2.2.3. 表格标签

```html
1.  <table></table>
    定义表格标签，常用以下几个属性
    (1) border
        边框宽度，默认不显示边框
    (2) cellpadding
        单元格距离内容之间的边距
    (3) cellspacing
        单元格之间的间距
        
2.  <thead></thead>
    表头，可选项，可选。
    (1) <th> </th>
        表格中每个列的标题，默认加粗且居中

3.  <tbody><tbody>
    (1) <tr></tr>
        表格中每一行的内容，其中内部的 <td></td> 表示每个单元格内容
    (2) <td></td>
        单元格中的内容
    (3) 合并两个列
        去掉第二列，将第一列的colspan设置为2        
    (4) 横向单元格合并
        去掉第二行，将第一行的rowspan设置为2
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>表格标签</title>
</head>
<body>
    <table border="1px" cellpadding="2px" cellspacing="5px">
        <thead>
            <th>表头1</th>
            <th>表头2</th>
            <th>表头3</th>
        </thead>
        <tbody>
            <tr>
                <td>a1</td>
                <td colspan="2">a2</td>
<!--                <td>a3</td>-->
            </tr>
            <tr>
                <td rowspan="2">b1</td>
                <td>b2</td>
                <td>b3</td>
            </tr>
            <tr>
<!--                <td>c1</td>-->
                <td>c2</td>
                <td>c3</td>
            </tr>
        </tbody>
    </table>
</body>
</html>
```

![image.png](img_004.webp)

#### 2.3.4. 表单

```html
1.  <form></form>
    定义from表单，其中action属性表示接收表单信息的服务器地址

2.  <input>
    该标签的内容非常丰富，支持以下几种属性：
    (1) type
        输入框的类型，支持：
        text: 文本框，用于输入普通文本内容，用于用户名、手机号等输入
        password: 密码框，输入的内容会被隐藏
        radio: 单选框，针对同一个 name 限制为单选
        checkbox: 多选框
        file: 文件上传按钮
        date: 日期选择按钮
        submit: 提交按钮
        reset: 重置按钮，将所有输入的内容清空
        button: 普通按钮，没有特殊功能
        hidden: 隐藏按钮
    (2) name
        为选项或输入的内容提供变量名，表单中的内容是以 name=value 进行提交，此处的name可以看做变量名来理解
    (3) value
        用户选择或者输入的值以value属性为依据，如多选框中，每个选项设置成不同的value，这样才知道用户选择的是哪个数据
    (4) placeholder
        给text或者password框添加提示,当输入框获取到焦点时提示自动消失
    (5) 不需要赋值的属性
        readonly: 给text和password框设置readonly 数据会提交但是不能修改
        disable: 给所有的input框都可以设置disable 表示不能修改数据也不提交
        checked: 默认选项

3.  <button></button>
    在form标签内部，具备提交功能，在form外部不具备任何功能
    
4.  <textarea></textarea>
    文本域，输入长文本内容。
    具备name属性，另外可指定宽度 cols 和高度 rows,默认可以随意拉伸
    
5.  <select></select>
    选择框，用于设定单选或者多选的一种实现方式：
    具备name属性，默认为下拉单选框，增加 multiple 可以实现多选(ctrl+鼠标左键)
    (1) <option></option>
        设置选项，需要对各个选项设置对于的value，可以使用selected指定默认选中的内容
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Form表单</title>
</head>
<body>
<form action="http://127.0.0.1:10001">
    <div>
        <span>用户名：</span><input type="text" name="username" placeholder="邮箱或手机号"><br>
        <span>密码：</span><input type="password" name="password"><br>
        <span>上传头像：</span><input type="file"><span>选择生日：</span><input type="date">
    </div>
    <div>
        <span>性别：</span>
        <input type="radio" name="gender" value="0"><span>男</span>
        <input type="radio" name="gender" value="1"><span>女</span>
    </div>
    <div>
        <span>技能：</span>
        <input type="checkbox" name="skill" value="0"><span>Linux</span>
        <input type="checkbox" name="skill" value="1"><span>Python</span>
        <input type="checkbox" name="skill" value="2"><span>C++</span>
        <input type="checkbox" name="skill" value="2"><span>PHP</span>
    </div>
    <div>
        <span>地域：</span>
        <select name="area">
            <option value="0">大陆</option>
            <option value="1">台湾</option>
            <option value="2">香港</option>
            <option value="3">澳门</option>
        </select>
    </div>
    <div>
        <span>自我介绍</span><br>
        <textarea name="description" cols="50" rows="10"></textarea>
    </div>
    <div>
        <input type="submit"><input type="reset"><input type="button" value="摆设按钮"><button>提交按钮2</button>
    </div>
</form>
<button>摆设按钮2</button>
</body>
</html>
```

![image.png](img_005.webp)

```python
# Author: 轻课-何应生
# 使用一个server端接收消息
import socket
server_socket = socket.socket()
server_socket.bind(('127.0.0.1', 10001))
server_socket.listen()

while True:
    conn, addr = server_socket.accept()
    ret = conn.recv(1024)
    print(ret.decode('utf-8'))
    msg = 'HTTP/1.1 200 OK \r\n\r\n<h1>Submit Success!</h1>'
    conn.send(msg.encode('utf-8'))
    conn.close()
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day12-html_css/练习/server.py

```http
GET /?username=hys123%40123.com&password=&gender=0&skill=0&skill=1&area=1&description=%E5%88%9D%E5%85%A5%E6%B1%9F%E6%B9%96%E7%9A%84%E8%BF%90%E7%BB%B4%EF%BC%8C%E7%AC%94%E8%AE%B0%E6%AD%A3%E5%9C%A8%E8%BF%81%E7%A7%BB%E4%B8%AD%EF%BC%9Aonenote--%3E%E8%AF%AD%E9%9B%80 HTTP/1.1
Host: 127.0.0.1:10001
Connection: keep-alive
Upgrade-Insecure-Requests: 1
DNT: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.36 Safari/537.36 Edg/79.0.309.25
Sec-Fetch-User: ?1
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: navigate
Referer: http://localhost:63342/learn/day12-html_css/%E7%BB%83%E4%B9%A0/form.html?_ijt=6fcujljor1agi86dtu26k2ki0c
Accept-Encoding: gzip, deflate, br
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
```

```http
GET /favicon.ico HTTP/1.1
Host: 127.0.0.1:10001
Connection: keep-alive
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.36 Safari/537.36 Edg/79.0.309.25
DNT: 1
Accept: image/webp,image/apng,image/*,*/*;q=0.8
Sec-Fetch-Site: same-origin
Sec-Fetch-Mode: no-cors
Referer: http://127.0.0.1:10001/?username=hys123%40123.com&password=&gender=0&skill=0&skill=1&area=1&description=%E5%88%9D%E5%85%A5%E6%B1%9F%E6%B9%96%E7%9A%84%E8%BF%90%E7%BB%B4%EF%BC%8C%E7%AC%94%E8%AE%B0%E6%AD%A3%E5%9C%A8%E8%BF%81%E7%A7%BB%E4%B8%AD%EF%BC%9Aonenote--%3E%E8%AF%AD%E9%9B%80
Accept-Encoding: gzip, deflate, br
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
```
