---
title: "09-6-jQuery"
date: 2019-12-10T12:33:27+00:00
lastmod: 2019-12-10T12:33:27+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "gim6ua"
yuque_url: "https://www.yuque.com/duduniao/python/gim6ua"
weight: 33
---
## 1. jQuery

### 1.1. jquery介绍

jQuery 是 js 的一个库，封装了我们开发过程中常用的一些功能，方便我们调用，提高开发效率。jQuery 的两大特点:

- 链式编程：比如.show()和.html()可以连写成.show().html()，类似于shell中的管道将多个命令连起来写
- 隐式迭代：隐式 对应的是 显式。隐式迭代的意思是：在方法的内部进行循环遍历，而不用我们自己再进行循环，简化我们的操作，方便我们调用

![](img_001.webp)

### 1.2. jquery引入

jquery有两个版本，一个是jquery-version.js(未压缩版)，一个是jquery-version.min.js(压缩版,推荐项目上线时使用)。导包的代码一定要放在其它js代码的最上面，一般作为 head 中引入的第一个js文件。

```html
<head>
    <meta charset="UTF-8">
    <title>Index</title>
    <script src="jquery-3.4.1.min.js"></script>
</head>
```

### 1.3. jquery入口函数

原生 js 的入口函数指的是：window.onload = function() {}; 要等文本加载完毕，而且要等图片也要加载完毕，才执行函数。jQuery的入口函数，有以下几种写法：

```html
<script>
  // 文档加载完毕，图片不加载的时候，就可以执行这个函数
  $(document).ready(coding);
  // 文档加载完毕，图片不加载的时候，就可以执行这个函数。
  $(function () {
    coding;
  });
  // 文档加载完毕，图片也加载完毕的时候，在执行这个函数
  $(window).ready(fn)
</script>
```

jQuery入口函数与js入口函数的区别：

1. 书写个数不同：

1. Js 的入口函数只能出现一次，出现多次会存在事件覆盖的问题。
2. jQuery 的入口函数，可以出现任意多次，并不存在事件覆盖问题。

2. 执行时机不同：

1. Js的入口函数是在所有的文件资源加载完成后，才执行。这些文件资源包括：页面文档、外部的js文件、外部的css文件、图片等。
2. jQuery的入口函数，是在文档加载完成后，就执行。文档加载完成指的是：DOM树加载完成后，就可以操作DOM了，不用等到所有的外部资源都加载完成。

---

## 2. jQuery节点查找

### 2.1. 选择器

```
jQuery 中选择器和css中选择器使用方法一致，可以直接套用

1.  基础标签选择器
    # $('tag_name')                 标签选择器
    # $('.class_name')              类选择器
    # $('#id_name')                 id选择器
    # $('*')                        通用选择器
    
2.  高级选择器
    # $('selector1.selector2')      交集选择器
    # $('selector1,selector2')      并集选择器

3.  层级选择器
    # $(selector1 selector2)    		后代选择器 : 找后代中符合条件的
    # $(selector1>selector2)    		子代选择器 : 找子代中符合条件的
    # $(selector1+selector2)    		毗邻选择器 : 找selector1后，同级中第一个符合条件的
    # $(selector1~selector2)    		弟弟选择器 : 找selector1后，同级中所有符合条件的

4.  属性选择器
    # $('[attribute]')              包含 attribute 属性的节点
    # $('[attribute='value']')      attribute 属性 值等于 value 的节点
    # $('[attribute^='value']')     attribute 属性 值以 value 结尾的节点
    # $('[attribute$='value']')     attribute 属性 值以 value 结尾的节点
    # $('[attribute*='value']')     attribute 属性 值包含 value 的节点
    # $('[attribute!='value']')     attribute 属性 值不等于 value 的节点
```

### 2.2. 筛选器

```
筛选器的使用格式: $([selector]:filter[:filter2:...])
如果 selector 为空，则等同于通用选择器；filter 可以一值以 :filter 的形式往后堆叠

1.  普通筛选器
    $(selector:first)           第一个
    $(selector:last)            最后一个
    $(selector:eq(index))       索引等于index的那个元素
    $(selector:gt(index))       匹配所有大于给定索引值的元素
    $(selector:lt(index))       匹配所有小于给定索引值的元素
    $(selector:not(selector2))  后代中不含有selector2的selector
    $(selector:has(selector2))  后代含有selector2的selector
    $(selector:even)            匹配所有索引值为偶数的元素,常用于隔行换色的表格
    $(selector:odd)             匹配所有索引值为奇数的元素,常用于隔行换色的表格
    
2.  表单筛选器(仅筛选表单中的内容)
    (1) type类型筛选器(不支持date类型)
        $(selector:text)        筛选 type="text" 类型的input标签 
        $(selector:password)    筛选 type="password" 类型的input标签 
        $(selector:file)        筛选 type="file" 类型的input标签 
        $(selector:radio)       筛选 type="radio" 类型的input标签 
        $(selector:checkbox)    筛选 type="checkbox" 类型的input标签 
        $(selector:submit)      筛选 type="submit" 类型的input标签 
        $(selector:reset)       筛选 type="reset" 类型的input标签 
        $(selector:button)      筛选 type="reset" 类型的input标签 
    (2) 其它筛选器
        $(selector:enabled)     
        $(selector:disabled)
        $(selector:checked)
        $(selector:selected)
```

### 2.3. 过滤方法

```
1.  标签层级关系过滤方法
    $(selector:filter).siblings()               找兄弟

    $(selector:filter).next()                   找下一个弟弟标签
    $(selector:filter).nextAll()                找所有的弟弟标签
    $(selector:filter).nextUntil(selector2)     找所有的弟弟标签,直到selector2停止，结果集不包括selector2

    $(selector:filter).prev()                   找下一个哥哥标签
    $(selector:filter).prevAll()                找所有的哥哥标签
    $(selector:filter).prevUntil(selector2)     找所有的哥哥标签,直到selector2停止，结果集不包括selector2

    $(selector:filter).parent()                 找父级标签
    $(selector:filter).parents()                找父类标签，结果集包含html标签
    $(selector:filter).parentsUntil(selector2)  找父类标签，直到selector2停止，结果集不包括selector2

    $(selector:filter).children()               找子标签，不会找多层，只找一层子标签

2.  其它过滤方法
    $(selector:filter).first()                  获取匹配的第一个元素
    $(selector:filter).last()                   获取匹配的最后一个元素
    $(selector:filter).eq(n)                    索引值等于指定值的元素，n是索引
    $(selector:filter).not(selector2)           从匹配元素的集合中删除匹配selector2的元素
    $(selector:filter).find(selector2)          后代选择器，在所有结果集中找后代的selector2标签
    $(selector:filter).filter(selector2)        交集选择器，从结果集中过滤出有selector2的元素
    $(selector:filter).has(selector2)           保留包含特定后代的元素，去掉那些不含有selector2后代的元素
```

---

## 3. jQuery操作标签

### 3.1. 操作标签

```
1.  操作标签中的文本
    j_obj.html()        设置指定标签中的内容，与dom对象的innerHTML属性类似
    j_obj.text()        设置指定标签中的内容，与dom对象的innerText属性类似
    
2.  操作文档标签
    obj可以是dom对象/jquery对象/字符串
    (1) 增加标签
        j_obj.append(obj)       在j_obj对象中添加子标签obj
        j_obj.appendTo(obj)     将j_obj对象作为子标签添加到obj中
        j_obj.prepend(obj)      在j_obj对象中添加子标签obj
        j_obj.prependTo(obj)    将j_obj对象作为子标签添加到obj中

        j_obj.after(obj)        在j_obj对象后添加弟弟标签obj
        j_obj.insertafter(obj)  将j_obj对象作为弟弟标签添加到obj之后
        j_obj.before(obj)       在j_obj对象前添加哥哥标签obj
        j_obj.insertbefore(obj) 将j_obj对象作为哥哥标签添加到obj之后
    (2) 删除标签
        j_obj.remove()          删除标签的同时删除事件，返回值为该标签的jquery对象
        j_obj.detach()          删除标签但是不删除事件，返回值为该标签的jquery对象
        j_obj.empty()           清空标签内的子标签
    (3) 修改标签
        old.replacewith(obj)    将old替换为obj
        new.replaceAll(obj)     将obj替换为new
    (4) 复制
        j_obj.clone()           克隆标签但是不克隆事件
        j_obj.clone(true)       克隆标签和对应的事件
        
3.  操作标签属性
    j_obj.attr(attribute)           获取当前attribute的值
    j_obj.attr(attribute,value)     设置attribute的值
    j_obj.removeAttr(attribute)     删除attribute属性
    j_obj.prop(attribute)           选中返回true 没选中返回false
    
4.  操作标签的类
    j_obj.attr("class",value)       直接设置class中内容，原有内容会被替换掉，不建议使用
    j_obj.addclass(class_name)      添加一个类
    j_obj.removeclass(class_name)   删除一个类
    j_obj.toggleclass(class_name)   有就删除 没有就添加
    
5.  设置表单的value
    j_obj.val(value)                如果不传参数表示获取value属性的值,如果传参数,表示设置value属性的值
    
    对于radio\checkbox\select标签,所有的修改选中的状况都需要把要选中的值放到数组中:
    如: $(':checkbox').val([2])
    
6.  操作样式
    j_obj.css(attribute)            获取样式的值
    j_obj.css(attribute,value)      设置样式attribute的值为value
    j_obj.css({attribute:value})    设置样式attribute的值为value
```

### 3.2. 操作事件

#### 3.2.1. 事件操作方法

```
1.  jquery中事件名和dom中的区别
    dom             jquery      描述
    onclick         click       鼠标点击事件，当鼠标左键点击时候会触发，常用
    onmouseenter    mouseenter  鼠标移入事件，当鼠标悬停到目标元素上就会触发，子元素不会继承父元素的事件，常用
    onmouseleave    mouseleave  鼠标移除事件，当鼠标离开到目标元素上就会触发，子元素不会继承父元素的事件，常用    
    onfocus         focus       当有焦点的元素获取到焦点时候触发（用tab键也会触发这个事件），常用
    onblur          blur        当有焦点的元素失去焦点时候触发，常用
    onchange        change      文本内容或下拉菜单中的选项发生变化时，常用在select框中
    onload          load        网页文件加载事件，当在head中使用js时，需要将js写在onload事件中，常用
    onscroll        scroll      监听滚动事件,常用，主要属性:
                                document.documentElement.scrollTop: 距离顶部距离;
                                document.documentElement.scrollLeft: 距离左边距离

2.  事件的绑定
    (1) j_obj.event(function)
        这种绑定方式和dom中操作类似
        
    (2) j_obj.bind(type,data,function)
        其中type只指事件名称，用字符串表示
        data指需要传递给function的参数
        function表示处理动作的函数,如果要接收参数则使用event作为形参，event.data获取data中参数

3.  事件的解绑
    j_obj.unbind(type,fn)
    其中type为事件名称的字符串，fn为事件的处理函数
    如果不传递type和fn则表示取消指定标签中所有的事件
    
4.  一次性事件
    j_obj.bind(type,fn)     绑定的是永久性事件，即可以多次触发
    j_obj.one(type,fn)      绑定的事件只执行一次，不会被多次触发
    
5.  事件冒泡
    内层元素的事件执行函数结束后，会继续向外冒泡，触发父节点对应事件，即由内而外触发相同事件
    阻止事件冒泡的方式有两种：
    (1) 在 function 中添加 return false;
    (2) 在 function 设置形参 event，并在函数中添加 event.stopPropergation();
    
6.  事件委托
    在一个元素还没有出现之前,就可以为它绑定一些事件，如通过js动态添加的<li>标签，让它自动绑定对应的事件
    格式: j_obj.on(type,child_element,function)
```

#### 3.2.2. 事件绑定的方式

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Index</title>
    <script src="jquery-3.4.1.min.js"></script>
    <style>
        div {width: 50px; height: 50px; border: #0f0f0f solid 2px}
        #d1 {background-color: lightblue}
        #d2 {background-color: tomato}
        #d3 {background-color: lawngreen}
    </style>
</head>
<body>
    <div id="d1"></div><div id="d2"></div><div id="d3"></div>
</body>
<script>
    let d1=$("#d1");
    let d2=$("#d2");
    let d3=$("#d3");
    d1.click(function () {
        d1.css("background-color","tomato")
    });
    d2.bind("click",function () {
        d2.css("background-color", "lightblue")
    });
    d3.bind("mouseenter", "mouseenter success", function () {
        d3.css("background-color","white");
    });
    d3.bind("mouseleave","mouseleave success", function (event) {
        d3.css("background-color","lawngreen");
        alert(event.data);
    })
</script>
</html>
```

![image.png](img_002.webp)

#### 3.2.3. 事件的冒泡

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Index</title>
    <script src="jquery-3.4.1.min.js"></script>
    <style>
        div {border: #0f0f0f solid 2px; margin: 0 auto}
        #d1 {background-color: lightblue; width: 200px; height: 200px;}
        #d2 {background-color: tomato; width: 100px; height: 100px; }
        #d3 {background-color: lawngreen; width: 50px; height: 50px; }
    </style>
</head>
<body>
    <div id="d1">
        <div id="d2">
            <div id="d3"></div>
        </div>
    </div>
</body>
<script>
    // 当前代码会出现冒泡问题，由于d1,d2,d3都绑定了click事件，导致d3触发click之后会继续触发d2和d1的click事件
    $("div").bind("click",function () {
        let time=new Date();
        console.log(time.toLocaleString(),this.getAttribute("id"));
        // return false;
    });
    // $("div").bind("click",function (event) {
    //     let time=new Date();
    //     console.log(time.toLocaleString(),this.getAttribute("id"));
    //     event.stopPropagation();
    // })
</script>
</html>
```

![image.png](img_003.webp)

![image.png](img_004.webp)

#### 3.2.4. 事件的委托

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Index</title>
    <script src="jquery-3.4.1.min.js"></script>
    <style>
        ul,li {margin: 0;padding: 0}
        li { width: 200px; height: 40px; font-size: 16px; text-indent: 2em; color: white;line-height: 40px}
        .even { background-color: tomato}
        .odd { background-color: lightgreen}
        .hover-list { background-color: blue}
    </style>
</head>
<body>
    <button>添加新列表</button>
    <ul id="u_list"></ul>
</body>
<script>
    $("button").bind("click",function () {
        let ul_obj=$("#u_list");
        let num = ul_obj.children().length;
        let li_obj=$(document.createElement("li"));
        li_obj.text(prompt());
        if (num % 2 === 0){
            li_obj.addClass("even");
        } else {
            li_obj.addClass("odd");
        }
        ul_obj.append(li_obj);
    });
    $("#u_list").on("mouseenter","li",function () {
        $(this).addClass("hover-list");
    });
    $("#u_list").on("mouseleave","li",function () {
        $(this).removeClass("hover-list");
    })
</script>
</html>
```

![image.png](img_005.webp)

### 3.3. 动画

```html
1.  左上 <--> 右下
    j_obj.show(num)         从左上角到右下角逐渐显示
    j_obj.hide(num)         从右下角到左上角逐渐消失
    j_obj.toggle(num)       已显示就消失，已消失就显示(左上<-->右下)

2.  上 <--> 下
    j_obj.slideDown(num)    从上到下显示 
    j_obj.slideUp(num)      从下到上消失
    j_obj.slideToggle(num)  已显示就消失，已消失就显示(上<-->下)

3.  淡入淡出
    j_obj.fadeIn(num)       淡入
    j_obj.fadeOut(num)      淡出
    j_obj.fadeToggle(num)   已显示就消失，已消失就显示(淡入淡出)
    
4.  停止动画
    j_obj.stop()            如果上个动画还未结束则立刻停止上个动画
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Index</title>
    <script src="jquery-3.4.1.min.js"></script>
    <style>
        div { width: 500px; height: 300px; background-color: tomato;display: none}
    </style>
</head>
<body>
    <button id="b1-1">左上-->右下</button><button id="b1-2">右下-->左上</button><button id="b1-3">右下<-->左上</button><br>
    <button id="b2-1">上-->下</button><button id="b2-2">>下-->上</button><button id="b2-3">下<-->上</button><br>
    <button id="b3-1">淡入</button><button id="b3-2">>淡出</button><button id="b3-3">淡入淡出</button><br>
    <div></div>
</body>
<script>
    let node=$("div");
    $("#b1-1").bind("click",function () {
        node.show(1000);
    });
    $("#b1-2").bind("click",function () {
        node.hide(1000);
    });
    $("#b1-3").bind("click",function () {
        node.stop();
        node.toggle(1000);
    });
    $("#b2-1").bind("click",function () {
        node.slideDown(1000);
    });
    $("#b2-2").bind("click",function () {
        node.slideUp(1000);
    });
    $("#b2-3").bind("click",function () {
        node.stop();
        node.slideToggle(1000);
    });
    $("#b3-1").bind("click",function () {
        node.fadeIn(1000);
    });
    $("#b3-2").bind("click",function () {
        node.fadeOut(1000);
    });
    $("#b3-3").bind("click",function () {
        node.stop();
        node.fadeToggle(1000);
    });
</script>
</html>
```

![image.png](img_006.webp)
