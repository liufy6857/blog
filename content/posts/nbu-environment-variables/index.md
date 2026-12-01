---
title: "NBU环境变量"
date: 2025-09-05T15:34:05
categories:
  - "storage"
tags: ["备份", "NBU"]
params:
  original_url: "https://omom.cc:4433/?p=4219"
aliases:
  - "/posts/nbu环境变量/"
---
```bash
cat&lt;&lt;EOF&gt;&gt;/root/.bash_profile
export NBU_HOME=/usr/openv/netbackup
export PATH=\$NBU_HOME/bin:\$PATH
export PS1=&quot;[\&#x60;whoami\&#x60;@\&#x60;hostname\&#x60;:&quot;&#039;\w]# &#039;
EOF
```
