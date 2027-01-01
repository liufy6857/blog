---
title: "OpenStack - Keystone"
date: 2021-04-25T19:49:00+08:00
lastmod: 2021-07-01T22:55:00+08:00
categories:
  - "virtualization"
tags: ["OpenStack", "Keystone", "认证", "云计算"]
series: ["OpenStack 核心组件"]
series_order: 1
source_name: "博客园 · SkyBiuBiu"
source_url: "https://www.cnblogs.com/Skybiubiu/p/14701775.html"
---
## Keystone 在 OpenStack 中的位置

![图片](img_001.webp)
keystone 作为 openstack 的 Identity Service，提供了用户信息管理和完成各个模块认证服务。
用户确认身份->角色->请求->指引（服务的链接）->服务
认证鉴权、服务目录

## Keystone 对象模型

- Domain：域，keystone 中资源（project、user、group）的持有者
- Project：租户，其他组件中资源（计算|存储|网络资源）的持有者
  - 华为的区别：
    - 6.3 以前，domain=组织，project=vdc、租户；
    - 6.3 以后，domain=区域，project=vdc，最多可以有五级的 VDC
- User：用户，云系统的使用者
- Group：用户组，可以把多个用户作为一个整体进行角色管理
- Role：角色，基于角色进行访问的控制
- Trust：委托，把自己拥有的角色临时授权给别人
- Service：服务，一组相关功能的集合，比如计算|网络|镜像|存储服务等
- Endpoint：必须和一个服务关联，代表这个服务器的访问地址，一般一个服务需要提供三种类型的访问地址：public、internal、admin
- Region：区域，在 Keystone 里基本代表一个数据中心
- Policy：访问控制策略，定义接口访问控制规则
- Assignment：一个（actor，target，role）三元组叫一个 assignment，其中 actor 包括 user、group；target 包括 domain、project。每个 assignment 代表一次赋权操作
- Token：令牌，用户访问服务的凭证，代表着用户的账户信息，一般需要包含 user 信息、scope 信息（project、domain 或者 trust）、role 信息。分别为 PKI、UUID、PKIZ、Fernet 几种类型。

### Keystone 对象模型 - user|project|domain|role|assignment

![图片](img_002.webp)

### Keystone 对象模型 - Assignment

- user, group, project, domain, role 绑定关系

![图片](img_003.webp)

### Keystone 对象模型 - Region|service|endpoint

![图片](img_004.webp)

### Keystone 对象模型 - Region|service|endpoint 关系

![图片](img_005.webp)

## Token 的概念

- Token 是什么？
  - 用户向 Keystone 提供一组有效的用户信息，Keystone 向用户返回一个 token。
  - token 包含这个用户的信息，用户的角色信息（role），token 的作用域（scope），token 的有效期（expiration）。
  - 使用这个 token 可以访问其他的 openstack 服务。
- 为什么使用 Token？
  - 使用 token 访问 api 服务比用户名+密码访问更方便。
  - Token 具有有效期，在客户端缓存 token 比缓存用户名密码更安全。

### Token 在 Openstack 中的应用

1. USER 向 Keystone 组件申请 Token。
2. USER 创建虚拟机（找 nova-api 创建），Head 中携带 Token。
3. nova-api 检验 Token 是否有效（找 Keystone 校验）。
4. Token 通过接口透传，进入到 nova-compute（？horizen 中携带 token 的 vnc 界面）。
5. nova-compute 进行网口相关操作（找 neutron-server），Head 中携带 Token。
6. 校验 Token 是否有效（找 Keystone）。

### 创建 Token

​

![img](img_006.webp)

### Token 交互

​

![img](img_007.webp)

1. 用户从 Keystone 申请 token
2. 用户使用 token 访问服务
3. 被访问组件验证 token
4. 用户得到返回消息

### Token 的生成和验证

- UUID Token：每次验证需要访问 Keyston 服务端。
- PKI Token：Token 验证在客户端即可完成。

### Token 的验证流程

​

![img](img_008.webp)

## RBAC：基于角色的访问控制

### RBAC 原理

​

![img](img_009.webp)

- /etc/keystone/policy.json

![img](img_010.webp)

Policy 模块在检测时需要三方面的数据：

1. policy.json 策略配置文件；
2. auth_token 添加到 http 头部的 token 数据；
3. 用户的请求数据。

Keystone 通过检测上述三方面的数据，来判断权限是否满足操作的要求。

![img](img_011.webp)

- Token 认证只认证 token 的有效性，权限控制是在各个组件代码内部做的。
- Keystone 提供统一的 Policy 模块供其他组件进行访问控制检测。
- Policy 模块在检测时需要三方面的数据：

1. policy.json 策略配置文件；
2. auth_token 添加到 http 头部的 token 数据；
3. 用户的请求数。

- policy.json 的修改实时生效，不需要重启服务。

### policy.json

- 格式：
  - <strong>:或者</strong>
- 两种写法：
  - <strong>"identity:get_user":"role:admin or user_id:%(user_id)s"</strong>
  - <strong>"identity:get_user":"role:admin and user_id:%(user_id)s"</strong>
  - <strong>"identity:get_user":"role:admin not user_id:%(user_id)s"</strong>

或者（逗号隔开的为或，一括号内为与）：

- <strong>"identity:get_user":[["role:admin"],["user_id":"%(user_id)s"]]</strong>
- <strong>"identity:get_user":[["role:admin","user_id:%(user_id)s"]]</strong>
- Match statement 规则：
  - :or
  - "user_id:$user_id"
    - token 中用户 id 为$user_id。
  - "user_id":%(user_id)s"
    - token 中用户 id 与 url 中的 user_id 匹配 如： GET /v3/users/$user_id。
  - "domain_id:%(user.domain_id)s"
    - token 的 domain 与请求 body 体中用户 domain_id 匹配，创建某个 domain 下的用户必须使用该 domain 的管理员。
  - “user_id:%(target.credential.user_id)s”
    - token 的用户与要操作的数据库中对象的 user_id 匹配，用户只能查询属于自己的 credential。

## Keystone 对接 AD

### Keystone 对接 AD - 前后区别

​

![img](img_012.webp)

### Keystone 对接 AD - 配置

| 配置项 | 说明 |
| --- | --- |
| ldap_domain | 对接 LDAP 的 domain 名称 |
| ldap_url | LDAP 服务器 url |
| ldap_user | 连接 LDAP 服务器所使用的用户 |
| ldap_password | 连接 LDAP 服务器所使用的密码 |
| ldap_suffix | LDAP 域名 |
| ldap_user_tree_dn | LDAP 上用户所在的路径 |
| ldap_group_tree_dn | LDAP 上用户组所在的路径 |
| ldap_dumb_member | 创建 LDAP 用户组时的默认成员用户 |
| ldap_user_objectclass | 用户对应的 LDAP 对象类，keystone 只会认为包含该属性的对象为用户 |
| ldap_user_id_attribute | 映射到 keystone 用户 id 的 LDAP 用户属性 |
| ldap_user_name_attribute | 映射到 keystone 用户名的 LDAP 用户属性 |
| ldap_user_pass_attribute | 映射到 keystone 用户密码的 LDAP 用户属性 |

| <strong>配置项</strong> | <strong>说明</strong> |
| --- | --- |
| ldap_user_mail_attribute | 映射到 keystone 用户邮箱的 LDAP 用户属性 |
| ldap_user_enabled_attribute | 映射到 keystone 用户 enable 的 LDAP 用户属性 |
| ldap_user_enabled_mask | 当 ldap_user_enabled_attribute 配置为 userAccountControl 时需要指定，两者共同确定用户是否启用 |
| ldap_user_enabled_default | 默认的用户是否可用的值，默认为 512 |
| ldap_user_allow_create | 是否允许 keystone 在 LDAP 上创建用户 |
| ldap_user_allow_update | 是否允许 keystone 在 LDAP 上更新用户 |
| ldap_user_allow_delete | 是否允许 keystone 删除 LDAP 上的用户 |

| <strong>配置项</strong> | <strong>说明</strong> |
| --- | --- |
| ldap_group_objectclass | 用户组对应的 LDAP 对象类 |
| ldap_group_id_attribute | 映射到 keystone 用户组 id 的 LDAP 用户组属性 |
| ldap_group_name_attribute | 映射到 keystone 用户组名的 LDAP 用户组属性 |
| ldap_group_member_attribute | 映射到 keystone 用户组成员的 LDAP 用户组属性 |
| ldap_group_desc_attribute | 映射到 keystone 用户组描述的 LDAP 用户组属性 |
| ldap_group_allow_create | 是否允许 keystone 在 LDAP 上创建用户组 |
| ldap_group_allow_update | 是否允许 keystone 在 LDAP 上更新用户组 |
| ldap_group_allow_delete | 是否允许 keystone 在 LDAP 上删除用户组 |
| ldap_use_dumb_member | 在 LDAP 上创建用户组时是否需要加默认成员，当这个配置项为 true 时，需要配置 ldap_dumb_member |

配置需要通过 CPS 配置命令来完成：
cps template-params-update --parameter ldap_domain=*** ldap_url=*** …… --service keystone keystone

<strong>LDAP：轻量目录访问协议,英文全称是 Lightweight Directory Access Protocol</strong>
