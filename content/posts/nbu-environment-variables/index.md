---
title: "NBU环境变量"
date: 2025-09-05T15:34:05
categories:
  - "storage"
tags: ["备份", "NBU"]
params:
aliases:
  - "/posts/nbu环境变量/"
---
```bash
cat<<EOF>>/root/.bash_profile
export NBU_HOME=/usr/openv/netbackup
export PATH=\$NBU_HOME/bin:\$PATH
export PS1="[\`whoami\`@\`hostname\`:"'\w]# '
EOF
```
