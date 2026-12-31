---
title: "09-5-BOM&DOM"
date: 2019-12-08T15:08:32+00:00
lastmod: 2019-12-08T15:08:32+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "czt7mg"
yuque_url: "https://www.yuque.com/duduniao/python/czt7mg"
weight: 32
---
## 1. BOM

BOM: Browser Object Model，浏览器对象模型。结构图如下：

![](img_001.webp)

### 1.1. windows对象

window对象是JavaScript中的顶级对象。全局变量、自定义函数也是window对象的属性和方法，window对象下的属性和方法调用时，可以省略window。

#### 1.1.1. 弹窗

```
alert()  		// 弹窗警告框
confirm()  	// 弹窗确认框，点击【确定】返回true，反之返回false
prompt()		// 弹窗提示框，可输入文本，返回输入的文本内容。用于引导用户添加指定文本内容
```

![image.png](img_002.webp)

![image.png](img_003.webp)

![image.png](img_004.webp)

#### 1.1.2. 打开和关闭窗口

```
1.	open()
		format: open(url,target)
    man:    打开地址为url的窗口，空白页为'about:blank';target支持'_self'和'_blank'，默认为'_blank'
    
2.	close()
		format: close()
    man:		关闭当前页面
```

#### 1.1.3. 获取窗口的宽高

```
innerWidth()  	// 窗口内的宽度
innerHeight()		// 窗口内的高度
```

![image.png](img_005.webp)

#### 1.1.4. 定时器

```
1.  setTimeout()
    format: setTimeout(fn, t)
    man:    fn 为函数名。t 为整数，单位毫秒

2.  clearTimeout()
    format: clearTimeout(tobj)
    man:    清除定时器, tobj 为setTimeout设置的定时器对象

3.  setInterval()
    format: setInterval(fn,t)
    man:    周期性的执行fn。t 为整数，单位毫秒
    
4.  clearInterval()
    format: clearInterval(tobj)
    man:    清除定时器, tobj 为setInterval设置的定时器对象

----
在调用函数时，有两种方式：
1.  当不带参数时，使用函数名
    setTimeout(fn,t);setInterval(fn,t)
2.  当带参数时，使用字符串
    setTimeout('fn("arg")',t);setInterval('fn("arg")',t)
```

```javascript
function fn(a,b) {
    console.log(a,b);
}
let t1=setTimeout('fn("setTimeout", 1000)', 1000)
let t2=setTimeout('fn("setTimeout", 2000)', 2000)
let t3=setTimeout('fn("setTimeout", 3000)', 3000)
clearTimeout(t2)
//
function f1() {
    console.log('这是function f1')
}
setTimeout(f1, 5000)
```

![image.png](img_006.webp)

```javascript
function fn(a,b) {
    console.log(a,b);
}
let t1=setInterval('fn("setTimeout", 1000)', 1000)
let t2=setInterval('fn("setTimeout", 2000)', 2000)
let t3=setInterval('fn("setTimeout", 3000)', 3000)
clearTimeout(t2)
//
function f1() {
    console.log('这是function f1')
}
setInterval(f1, 5000)
```

![image.png](img_007.webp)

### 1.2. location对象

```
1.  href()
    format: location.href(url,target)
    man:    挑战到指定页面，与 open() 功能一致

2.  reload()
    format: location.reload()
    man:    刷新页面

3.  hash
    format: location.hash
    man:    返回url中 # 号后面的内容,包含 #
    
4.  host
    format: location.host
    man:    返回主机名+端口
    
5.  hostname
    format: location.hostname
    man:    返回主机名
    
6.  pathname
    format: location.pathname
    man:    返回url中路径部分
```

### 1.3. navigator对象

```
1.  navigator.userAgent
    format: navigator.userAgent
    man:    返回User-Agent信息
    
2.  navigator.platform
    format: navigator.platform
    man:    返回软件平台信息
```

![image.png](img_008.webp)

### 1.4. history对象

```
1.  history.back()
    format: history.back()
    man:    返回上一个页面，浏览器后退按钮
    
2.  history.forward()
    format: history.forward()
    man:    进行下一个页面，浏览器前进按钮
    
3.  history.go()
    format: history.go(n)
    man:    n = 0 表示刷新
            n = 1 表示前进
            n = -1 表示后退
```

---

## 2. DOM

DOM: Document Object Model,文档对象模型。DOM 为文档提供了结构化表示，并定义了如何通过脚本来访问文档结构。目的其实就是为了能让js操作html元素而制定的一个规范。

DOM就是由节点组成的：HTML加载完毕，渲染引擎会在内存中把HTML文档，生成一个DOM树。

![](img_009.gif)

DOM能实现的功能有：

- JavaScript 能改变页面中的所有 HTML 元素
- JavaScript 能改变页面中的所有 HTML 属性
- JavaScript 能改变页面中的所有 CSS 样式
- JavaScript 能删除已有的 HTML 元素和属性
- JavaScript 能添加新的 HTML 元素和属性
- JavaScript 能对页面中所有已有的 HTML 事件作出反应
- JavaScript 能在页面中创建新的 HTML 事件

![](img_010.webp)

### 2.1. 节点查找

在js中，html中的标签组成了一个个的树状结构的节点，每个节点就是一个对象，一个对象维护着其子节点、父节点、哥哥节点和弟弟节点信息：

![](img_011.webp)

```
1.  直接查找节点
    var div1 = document.getElementById("box1");         # 通过id获取单个标签
    var arr1 = document.getElementsByTagName("div1");   # 通过tag获得标签数组
    var arr2 = document.getElementsByClassName("hehe"); # 通过class获得标签数组
    ---
    由于根据标签名和类名称查找到的是数组，因此可以使用索引获取值，如 arr1[0],arr2[2]
    
2.  间接查找
    obj.parentElement           # 父节点
    obj.children                # 子节点 
    obj.firstElementChild       # 第一个子节点 
    obj.lastElementChile        # 最后一个子节点 
    obj.previousElementSibling  # 哥哥节点 
    obj.nextElementSibling      # 弟弟节点
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <div>
        <p></p>
        <div class="sub-0">
            <a href=""></a>
            <img src="" alt="">
            <input type="text" name="">
        </div>
        <h1></h1>
    </div>
</body>
<script>
    let node = document.getElementsByClassName('sub-0')[0];
    console.log('当前节点', node);
    console.log('父节点', node.parentElement);
    console.log('子节点', node.children);
    console.log('第一个子节点', node.firstElementChild);
    console.log('最后一个子节点', node.lastElementChild);
    console.log('哥哥节点', node.previousElementSibling);
    console.log('弟弟节点', node.nextElementSibling);
</script>
</html>
```

![image.png](img_012.webp)

### 2.2. 节点操作

#### 2.2.1. 节点标签操作

```html
节点操作都是函数，节点属性的访问和设置是属性！

1.  创建节点
    format: document.createElement(tag);
    man:    返回一个节点对象 obj，使用 obj.innderText='xxx' 可以为标签填充内容

2.  追加子节点
    format: node.appendChild(new_node);
    man:    在node中插入new_node作为最后一个子节点
            此处需要先使用createElement()创建一个 new_node 标签对象

3.  插入子节点
    format: node.insertBefore(t1,t2);
    man:    在子节点t2前面插入标签t1
    
4.  删除子节点
    format: node.removeChild(obj);
    man:    删除子节点 obj
    
5.  克隆节点
    format: node.cloneNode([true]);
    man:    默认仅克隆当前节点，使用 true 克隆所有子节点
    
6.  替换子节点
    format: node.replaceChild(new_node,old_node);
    man:    将旧的子节点替换为新的子节点
```

```javascript
// 创建新标签
let new_tag=document.createElement('h2');  // 创建标签
console.log(new_tag);
new_tag.innerText='这是h2标签';  // 向标签中插入内容
```

```javascript
// 追加子节点
let node=document.getElementById('second');
let new_node=document.createElement('li');
new_node.innerText='新添加的标签';
node.parentElement.appendChild(new_node);
```

![image.png](img_013.webp)

```javascript
// 在指定位置插入子节点
let node=document.getElementById('second');
let new_node=document.createElement('li');
new_node.innerText='新添加的标签';
node.parentElement.insertBefore(new_node,node);
```

![image.png](img_014.webp)

```javascript
// 删除子节点
let node=document.getElementById('second');
let new_node=document.createElement('li');
new_node.innerText='新添加的标签';
node.parentElement.removeChild(node);
```

![image.png](img_015.webp)

```javascript
// 克隆节点
let node=document.getElementById('second');
let child_clone_1 = node.parentElement.cloneNode();
let child_clone_2 = node.parentElement.cloneNode(true);
console.log(child_clone_1);
console.log(child_clone_2);
```

![image.png](img_016.webp)

```javascript
// 替换节点
let node=document.getElementById('second');
let new_node=document.createElement('li');
new_node.innerText='新添加的标签';
node.parentElement.replaceChild(new_node,node);
```

![image.png](img_017.webp)

#### 2.2.2. 节点文本操作

```
1.  obj.innerText
    format: obj.innerText;
    man:    获取标签内部的文本内容和子节点中的文本内容
            使用 obj.innerText='str'; 可以设置标签中文本内容,引号内部的标签不会被解释成html标签
            
2.  obj.innerHTML
    format: obj.innerHTML;
    man:    获取标签内容和所有子标签(标签名+文本内容)
            使用 obj.innerHTML='str'; 可以设置标签中文本内容,引号内部的标签会被解释成html标签
```

- innerText的使用

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <ul>
        这是一个ul标签
        <li>第一项</li>
        <li id="second">第二项</li>
        <li>第三项</li>
    </ul>
</body>
<script>
    let node=document.getElementsByTagName('ul')[0];
    console.log(node.innerText);
    console.log(node.innerHTML);
    node.innerText='<h2>这是h2标签</h2>';
    // node.innerHTML='<h3>这是h3标签</h3>';
</script>
</html>
```

![image.png](img_018.webp)

![image.png](img_019.webp)

- innerHTML的使用

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <ul>
        这是一个ul标签
        <li>第一项</li>
        <li id="second">第二项</li>
        <li>第三项</li>
    </ul>
</body>
<script>
    let node=document.getElementsByTagName('ul')[0];
    console.log(node.innerText);
    console.log(node.innerHTML);
    // node.innerText='<h2>这是h2标签</h2>';
    node.innerHTML='<h3>这是h3标签</h3>';
</script>
</html>
```

![image.png](img_020.webp)

#### 2.2.3. 节点属性操作

```html
1.  获取节点属性
    (1) obj.attr
        format: obj.attr;
        man:    使用对象.属性名的方式获取，如 obj.src，obj.title等
        
    (2) obj[attr]
        format: obj[attr];
        man:    使用对象[属性名]的方式获取，如 obj['src'],obj['title']等
        
    (3) obj.getAttribute()
        format: obj.getAttribute(attr);
        man:    使用 对象.getAttribute(属性名)方式获取，如 obj.getAttribute('src'),obj.getAttribute('title')等
        
2.  设置节点属性
    (1) obj.attr
        format: obj.attr='str';
        man:    使用对象.属性名的方式设置，如 obj.src='bg.jpg'，obj.title='标题'等
        
    (2) obj[attr]
        format: obj[attr]='str';
        man:    使用对象[属性名]的方式设置，如 obj['src']='bg.jpg',obj['title']='标题'等
        
    (3) obj.setAttribute()
        format: obj.setAttribute(attr,'str');
        man:    使用 对象.setAttribute(属性名)方式设置，如 obj.getAttribute('src','bg.jpg'),obj.getAttribute('title','标题')等
        
3.  删除节点属性
    format: obj.removeAttritube(attr);
    man:    删除指定的属性。
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <a href="http://www.baidu.com" class="href_baidu" id="baidu" title="百度">百度一下</a>
    <a href="http://www.bilibli.com" class="href_bilibili" id="bilibili" title="B站">B站</a>
    <a href="http://www.taobao.com" class="href_taobao" id="taobao" title="淘宝">淘宝</a>
</body>
<script>
    // 获取属性
    let node1=document.getElementById('baidu');
    console.log(node1.href);
    console.log(node1['href']);
    console.log(node1.getAttribute('href'));
    // 设置属性
    let node2=document.getElementById('bilibili');
    node2.href='http://www.google.com';
    node2['title']='href_google';
    node2.setAttribute('id','google');
    // 删除节点
    let node3=document.getElementById('taobao');
    node3.removeAttribute('class');
</script>
</html>
```

![image.png](img_021.webp)

![image.png](img_022.webp)

#### 2.2.4. 节点类操作

```html
1.  obj.className
    format: obj.className;
    man:    获取所有样式
    
2.  obj.classList()
    format: obj.classList.remove(cls);
    man:    删除指定类
    
3.  obj.classList.add()
    format: obj.classList.add(cls);
    man:    增加指定类
    
4.  obj.contains()
    format: obj.contains(cls);
    man:    判断是否存在指定类，存在返回true,否则返回false
    
5.  obj.classList.toggle()
    format: obj.classList.toggle(cls)
    man:    存在则删除，不存在则添加
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <a href="http://www.baidu.com" class="baidu atag" id="baidu">百度一下</a><br>
</body>
<script>
    let node=document.getElementById('baidu');  //  获取所有类
    console.log(node.classList);
    node.classList.remove('baidu');             //  删除指定类
    node.classList.add('link');                 //  添加指定类
    let stat1=node.classList.contains('atag');  //  判断是否存在指定类
    let stat2=node.classList.contains('xxx');   //  判断是否存在指定类
    console.log(stat1,stat2);                   //  
    node.classList.toggle('atag');              //  存在atag则删除，不存在则添加
    node.classList.toggle('website');            //  存在atag则删除，不存在则添加
</script>
</html>
```

![image.png](img_023.webp)

![image.png](img_024.webp)

#### 2.2.5. 操作CSS样式

```html
format: node.style.attr='str';
man:    设置css样式的值，js中使用驼峰命名法替代css中'-'
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .baidu {
            display: inline-block;
            width: 200px;
            height: 50px;
            text-decoration: none;
            text-align: center;
            line-height: 50px;
            font-size: 20px;
            background-color: tomato;
        }
    </style>
</head>
<body>
    <a href="http://www.baidu.com" class="baidu" id="baidu">百度一下</a><br>
</body>
<script>
    let node=document.getElementById('baidu');
    node.style.color='white';
    node.style.borderLeftColor='black';
    node.style.borderLeftStyle='solid';
    node.style.borderLeftWidth='15px';
</script>
</html>
```

![image.png](img_025.webp)

### 2.3. 事件

#### 2.3.1. 事件的触发

```
1.  事件三要素
    事件源：引发后续事件的html标签
    事件：js中事件的类型有很多
    事件驱动程序：对样式和html的操作，一般多为函数
    
2.  事件的类型
    onclick         鼠标点击事件，当鼠标左键点击时候会触发，常用
    onmouseenter    鼠标移入事件，当鼠标悬停到目标元素上就会触发，子元素不会继承父元素的事件，常用
    onmouseleave    鼠标移除事件，当鼠标离开到目标元素上就会触发，子元素不会继承父元素的事件，常用    
    onfocus         当有焦点的元素获取到焦点时候触发（用tab键也会触发这个事件），常用
    onblur          当有焦点的元素失去焦点时候触发，常用
    onchange        文本内容或下拉菜单中的选项发生变化时，常用在select框中
    onload          网页文件加载事件，当在head中使用js时，需要将js写在onload事件中，常用
    onscroll        监听滚动事件,常用，主要属性:
                    document.documentElement.scrollTop: 距离顶部距离;
                    document.documentElement.scrollLeft: 距离左边距离
    
    ondbclick       当鼠标双击时候会触发，并有一个时间间隔，但不能太大

    onmouseover     鼠标移入事件，当鼠标悬停到目标元素上就会触发，子元素会继承父元素的事件，用的少
    onmouseout      鼠标移除事件，当鼠标离开到目标元素上就会触发，子元素会继承父元素的事件，用的少
    
    onunload        网页文档加载事件
    
    onsubmit        表达提交事件
    onrest          重置表单事件
    
    onmousedown     鼠标按下事件，当鼠标按下（按下没有抬起）的时候触发
    onmouseup       鼠标抬起事件，当鼠标左中右键抬起时候触发
    onmousemove     鼠标移动事件，当鼠标移动到目标元素上就会触发，并会按照一定频率去触发

3.  事件绑定方式
    (1) 在js中先定义函数，然后在绑定函数名
    (2) 在js中直接绑定匿名函数
    (3) 在标签中指定 onclick="func()" 属性
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        #box {
            width: 400px;
            height: 100px;
            text-align: center;
        }
    </style>
</head>
<body>
    <div id="box">这是一个div标签</div>
    <div class="d1">
        <button id="button_1">按钮一</button>
        <button id="button_2">按钮二</button>
        <button id="button_3" onclick="fn3()">按钮三</button>
    </div>
</body>
<script>
    let node=document.getElementById('box');
    // 方式一
    function fn1(){
        node.style.backgroundColor='tomato';
    }
    let node1=document.getElementById('button_1');
    node1.onclick=fn1;
    // 方式二
    let node2=document.getElementById('button_2');
    node2.onclick=function () {
        node.style.color='white';
        node.style.lineHeight='100px';
    };
    // 方式三
    function fn3() {
        node.style.fontSize='30px';
    }
</script>
</html>
```

![image.png](img_026.webp)

#### 2.3.2. 案例一：字体随机变色

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        p {
            font-size: 25px;
            text-align: center;
            width: 400px;
            height: 100px;
            line-height: 100px;
            padding: 0;
        }
    </style>
</head>
<body>
    <p>这是一个会变色的p标签</p>
</body>
<script>
    // 定时器+随机颜色
    let node=document.getElementsByTagName('p')[0];
    function fn() {
        node.style.color='#' + parseInt(Math.ceil(Math.random()*16777216),16);
    }
    setInterval('fn()', 1000);
</script>
</html>
```

#### 2.3.3. 案例二：动态显示时间

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        #time { width: 200px; height: 20px; text-align: center; line-height: 20px}
    </style>
</head>
<body>
    <div id="time"></div>
</body>
<script>
    let node=document.getElementById('time');
    function f() {
        let t=new Date();
        node.innerText=t.toLocaleString();
    }
    setInterval("f()",1000);
</script>
</html>
```

#### 2.3.3. 案例三：tab选项卡

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        * { margin: 0; padding: 0 }
        .clearfix { content: ''; clear: both; display: block}
        .head,.content{
            width: 612px;
            margin: 0 auto;
        }
        .head div {
            font-size: 24px;
            width: 200px;
            height: 50px;
            text-align: center;
            line-height: 50px;
            background-color: lightseagreen;
            float: left;
            border: lightslategrey solid 2px;
            color: white;
            cursor: pointer; /* 鼠标悬浮时显示小手图标 */
        }
        .content div {
            width: 612px;
            height: 400px;
            background-color: tomato;
            display: none;
        }
        .head .active {
            background-color: lightgreen;
        }
        .content .active {
            display: block;
        }
    </style>
</head>
<body>
    <div class="head clearfix">
        <div class="active">选项卡一</div>
        <div>选项卡二</div>
        <div>选项卡三</div>
    </div>
    <div class="content">
        <div class="active">选项卡一正文</div>
        <div>选项卡二正文</div>
        <div>选项卡三正文</div>
    </div>
</body>
<script>
    // 获取head和content中所有子标签的列表
    let head_nodes=document.getElementsByClassName("head")[0].children;
    let nodes=document.getElementsByClassName("content")[0].children;

    for(i=0;i<head_nodes.length;i++){
        // 添加一个属性作为索引，方便根据当 head 中子节点 查找对应的 content 中子节点
        head_nodes[i].setAttribute("index",i);
        // 批量给每个head绑定onclick事件
        head_nodes[i].onclick=function () {
            // 先移除掉所有属性
            for(j=0;j<nodes.length;j++){
                nodes[j].classList.remove('active');
                head_nodes[j].classList.remove('active');
            }
            // 给需要点亮的标签添加 active 类
            let index=this.getAttribute("index");
            this.classList.add('active');
            nodes[index].classList.add('active');
        }
    }
</script>
</html>
```

#### 2.3.4. 案例四：滚动搜索框

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        body {margin: 0; padding: 0;height: 2500px;}
        div {width: 80%;background-color: tomato;display: none;position: fixed;top: 0;left:10%}
        span {display: block; font-size: 20px;color: white;line-height: 50px; height: 50px;text-align: center}
    </style>
    <script>
        // 仅当向下滑动超过500px时才会出现div框
        window.onload=function () {
            let node=document.getElementById("search");
            window.onscroll=function () {
                console.log(document.documentElement.scrollTop)
                if (document.documentElement.scrollTop>500){
                    node.style.display="block";
                } else {
                    node.style.display="none";
                }
            }
        }
    </script>
</head>
<body>
    <div id="search"><span>这是一个搜索框，当页面向下滚动一定长度后出现</span></div>
</body>
</html>
```

#### 2.3.5. 案例五：模态框

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>模态框</title>
    <style type="text/css">
        * { margin: 0;padding: 0;font-size: 14px}
        .clearfix:after{
            content: '';
            clear: both;
            display: block;
        }
        .notice-container-bgc {
            width: 100%;
            height: 100%;
            position: fixed;
            top:0;
            background-color: rgba(191, 191, 191,0.5);
            display: none;
        }
        .notice-container {
            border: #b0b0b0 1px solid;
            width: 500px;
            margin: 200px auto;
        }
        .title {
            background-color: #f5f5f5;
            padding: 8px 20px;
        }
        .declare {
            float: left;
            font-size: 20px;
            height: 38px;
            line-height: 38px;
        }
        #close-ico {
            float: right;
            font-size: 25px;
            line-height: 38px;
            border: #f5f5f5 solid 2px;
        }
        p {
            font-size: 14px;
            text-indent: 2em;
            padding: 5px 10px;
        }
        .bottom {
            background-color: #f5f5f5;
            padding: 10px 100px;
        }
        .bottom button {
            width: 100px;
            text-align: center;
            font-size: 16px;
            line-height: 20px;
        }
        #agree {
            float: left;
        }
        #refuse {
            float: right;
        }
        .close:hover {
            background-color: tomato;
            color: white;
            border: #ff6700 solid 2px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <button id="show_windows">模态框按钮</button>
    <div class="notice-container-bgc">
        <div class="notice-container">
            <div class="title clearfix">
                <span class="declare">协议声明</span>
                <span id="close-ico" class="close">×</span>
            </div>
            <div>
                <p class="content">《小米商城用户协议》（以下简称“本协议”）是您（或称“用户”，指注册、登录、使用、浏览小米商城的个人或组织）与小米科技有限责任公司（平台运营主体）及其关联公司（包括但不限于小米通讯技术有限公司，以下简称“小米”）及其合作单位（包括但不限于第三方商家）之间关于小米商城网站（域名为www.mi.com，简称本网站）与小米产品、程序及服务所订立的协议。小米和合作单位分别就您在本网站接受服务的过程中享受的权利和承担的义务，与您签订本协议，并独立向您承担责任，互不承担保证、连带或共同责任等。</p>
            </div>
            <div class="bottom clearfix">
                <button id="agree" class="close">同意</button>
                <button id="refuse" class="close">不同意</button>
            </div>
        </div>
    </div>
</body>
<script>
    let show_node=document.getElementById("show_windows");
    let nodes=document.getElementsByClassName("close");
    let node_windows=document.getElementsByClassName("notice-container-bgc")[0];
    show_node.onclick=function() {
        node_windows.style.display="block";
    };

    for(let i=0;i<nodes.length;i++){
        nodes[i].onclick=function () {
            nodes[i].onclick=function () {
                node_windows.style.display="none";
            }
        }
    }
</script>
</html>
```

![image.png](img_027.webp)

#### 2.3.5. 案例六：select框联动效果

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">

    </style>
</head>
<body>
    <select name="area" id="select_province">
        <option value="0">请选择省份</option>
    </select>
    <select name="area" id="select_city">
        <option value="0">请选择省份</option>
    </select>
</body>
<script>
    let data = {"河北": ["廊坊", "邯郸"], "北京": ["朝阳区", "海淀区"], "山东": ["威海市", "烟台市"]};
    let province=document.getElementById("select_province");
    let city=document.getElementById("select_city");

    for(i in data){
        if(! num){
            var num=1;
        }
        let node=document.createElement("option");
        node.setAttribute("value",num);
        node.innerText=i;
        province.appendChild(node);
        var num=num+1;
    }
    province.onchange=function () {
        city.innerHTML="";
        let city_arry=data[province.options[this.options.selectedIndex].innerText];
        for(i=0;i<city_arry.length;i++){
            if(! num){
                var num=1;
            }
            let node=document.createElement("option");
            node.setAttribute("value",num);
            node.innerText=city_arry[i];
            city.appendChild(node);
            var num=num+1;
        }
    }
</script>
</html>
```

![image.png](img_028.webp)

#### 2.3.6. 案例七：留言板

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        * { margin: 0; padding: 0}
        p { font-size: 24px; font-weight: bold}
        textarea {width: 400px; height: 100px; resize: none;display: block}
        .button {font-size: 16px; width: 120px; height:40px; line-height:20px; text-align: center; cursor: pointer; border-width: 1px}
        li {width: 600px; border-bottom: #adadad solid 1px; margin-bottom: 2px}
        li .floor {font-size: 14px}
        .delete,.reply {border: none; float: right; padding:0 5px; font-size: 14px; cursor: pointer; }
        .msg {display: block;word-wrap:break-word;}
    </style>
</head>
<body>
    <div class="message-container">
        <p>留言板</p>
        <ul id="class_list">

        </ul>
        <textarea name="message" id="message"></textarea>
        <button class="button" id="add_message">留言</button>
        <button class="button" id="sum_message">统计</button>
    </div>
</body>
<script>
    // 定义删除留言的函数
    function fn() {
        let node=this.parentElement;
        node.parentElement.removeChild(node);
    }
    let add_message=document.getElementById("add_message");
    // 添加新的留言
    add_message.onclick=function () {
        let msg_node=document.getElementById("message");
        let msg=msg_node.value; // 获取留言内容
        let ul_node=document.getElementById("class_list"); // 取得ul标签dom对象
        let num=ul_node.children.length+1; // 取得留言的楼层，从1楼开始
        let li_obj=document.createElement("li");
        let value="<span class='floor'>"+num+"F:</span>"+'<span class="delete">删除</span><span class="reply">回复</span>' +
            '<span class="msg">'+msg+'</span>';
        msg_node.value='';
        li_obj.innerHTML=value;
        ul_node.appendChild(li_obj);
        li_obj.children[1].onclick=fn;
    };
    // 绑定统计留言数量事件
    let sum_message=document.getElementById("sum_message");
    sum_message.onclick=function () {
        let num=document.getElementById("class_list").children.length;
        let sum_meg="共有留言"+num+"条";
        alert(sum_meg)
    };
</script>
</html>
```

![image.png](img_029.webp)
