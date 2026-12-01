---
title: "用JavaScript实现动态打字机效果"
date: 2021-03-10T10:27:41
lastmod: 2023-06-26T09:35:16
categories:
  - "建站与工具"
tags: ["建站", "javascript", "代码", "效果"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=1876"
aliases:
  - "/posts/用javascript实现动态打字机效果/"
---
# 效果图
[![20200626173048](img_001.gif)
# 代码
```css
   &lt;div id=&quot;chakhsu&quot;&gt;
   &lt;/div&gt;
   &lt;script&gt;
       var chakhsu = function(r) {
           function t() {
               return b[Math.floor(Math.random() * b.length)]
           }
 
           function e() {
               return String.fromCharCode(94 * Math.random() + 33)
           }
 
           function n(r) {
               for (var n = document.createDocumentFragment(), i = 0; r &gt; i; i++) {
                   var l = document.createElement(&quot;span&quot;);
                   l.textContent = e(),
                       l.style.color = t(),
                       n.appendChild(l)
               }
               return n
           }
 
           function i() {
               var t = o[c.skillI];
               c.step ? c.step-- : (c.step = g, c.prefixP &lt; l.length ? (c.prefixP &gt;= 0 &amp;&amp; (c.text += l[c.prefixP]), c.prefixP++) : &quot;forward&quot; === c.direction ? c.skillP &lt; t.length ? (c.text += t[c.skillP], c.skillP++) : c.delay ? c.delay-- : (c.direction = &quot;backward&quot;, c.delay = a) : c.skillP &gt; 0 ? (c.text = c.text.slice(0, -1), c.skillP--) : (c.skillI = (c.skillI + 1) % o.length, c.direction = &quot;forward&quot;)),
                   r.textContent = c.text,
                   r.appendChild(n(c.prefixP &lt; l.length ? Math.min(s, s + c.prefixP) : Math.min(s, t.length - c.skillP))),
                   setTimeout(i, d)
           }
           var l = &quot;如果看不到02的笑脸，&quot;,
               o = [&quot;我和死了有什么分别。&quot;, ].map(function(r) {
                   return r + &quot;&quot;
               }),
               a = 2,
               g = 1,
               s = 5,
               d = 75,
               b = [&quot;rgb(110,64,170)&quot;, &quot;rgb(150,61,179)&quot;, &quot;rgb(191,60,175)&quot;, &quot;rgb(228,65,157)&quot;, &quot;rgb(254,75,131)&quot;, &quot;rgb(255,94,99)&quot;, &quot;rgb(255,120,71)&quot;, &quot;rgb(251,150,51)&quot;, &quot;rgb(226,183,47)&quot;, &quot;rgb(198,214,60)&quot;, &quot;rgb(175,240,91)&quot;, &quot;rgb(127,246,88)&quot;, &quot;rgb(82,246,103)&quot;, &quot;rgb(48,239,130)&quot;, &quot;rgb(29,223,163)&quot;, &quot;rgb(26,199,194)&quot;, &quot;rgb(35,171,216)&quot;, &quot;rgb(54,140,225)&quot;, &quot;rgb(76,110,219)&quot;, &quot;rgb(96,84,200)&quot;],
               c = {
                   text: &quot;&quot;,
                   prefixP: -s,
                   skillI: 0,
                   skillP: 0,
                   direction: &quot;forward&quot;,
                   delay: a,
                   step: g
               };
           i()
       };
       chakhsu(document.getElementById(&#039;chakhsu&#039;));
   &lt;/script&gt;
```
