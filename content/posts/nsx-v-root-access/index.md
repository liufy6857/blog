---
title: "如何完全（root）访问NSX-v设备（Manager和Edge）和NSX Intelligence"
date: 2021-01-18T17:27:13
categories:
  - "network"
tags: ["虚拟化", "NSX", "VMware", "故障排除"]
params:
aliases:
  - "/posts/如何完全-root-访问nsx-v设备-manager和edge-和nsx-intelligence/"
---
如果您曾经尝试对 NSX-v 管理设备或 Edge 进行故障排除，则可能会注意到控制的执行受到很大限制。这是因为在 NSX-v 中，即使在以 admin 身份登录的情况下，大多数情况下您通常只能使用 esxcli 进行限制。

    要超越此限制，您需要进入工程模式。

但是，这对于 Manager 很简单，但是对于 Edge 则更加困难。

    让我们看看如何进入两个系统的“root 模式”。

## 预防

**

```
**如果您完全知道自己在做什么，请仅执行以下过程。以下过程实际上仅适用于已经获得GSS支持的情况。不小心更改NSX-v OS可能会使整个系统无法修复。请确保您也有备份，以防出现问题。**

**因此，可以在此[kb中](https://kb.vmware.com/s/article/2149630)** 找到该过程的很大一部分**。**

```

```
****

```

## 进入 NSX-v Manager 的工程模式

    **首次身份验证：从 vSphere 控制台或 SSH 客户端，使用您在安装时提供的管理员用户名和密码，或使用最新的凭据（如果自安装以来已更改）登录到 NSX Manager。

然后，我们需要进行第二次身份验证。

在 NSX Manager CLI 中，键入 en 或**

```
**enable**
```

**

    然后按回车。使用与安装时相同的密码。如果正确，则您处于“启用模式”。

将启用模式视为“根访问”的版本。

    在经过双重身份验证的启用模式提示下，通过键入 st eng 进入工程模式。

    注意**：从适用于 vSphere 6.3.2 的 NSX 开始，您现在必须确认以下警告：

    *root 模式：NSX Manager 授权系统管理员正在请求一个 Shell，该 Shell 能够执行较低级别的 Unix 命令/诊断并更改设备。VMware 要求您仅与支持电话一起这样做，以防止破坏您的虚拟基础架构。在继续操作之前，请输入 Shell 诊断字符串。键入 Exit 返回到 NSX Shell。输入 y 继续：y*

*密码：*

    要继续，请输入 Y

    然后输入密码：

```
IAmOnThePhoneWithTechSupport

```

    此时，您将处于提示状态。

    ***注意：**如果收到错误消息“错误：已禁用工程模式”，则可以使用以下命令启用它：

```
debug engineeringmode enable

```

    边缘通常需要哪个。

    输入密码后，您应进入工程模式并显示 bash 提示。

## 为 NSX-v Edge 进入工程模式

**因此，除了一件事情外，Edge 中的工程模式的过程几乎完全相同。需要为“启用”模式输入的密码是不同的。

    您的环境中的 Edge 很可能没有标准密码或您在部署期间输入的密码。要获取 Edge 的密码，我们首先需要做一件事。我们将通过在管理边缘的 NSX Manager 中执行命令来查找密码。为此，您需要在 NSX Manager 处于工程模式下

    在此示例中，我想获取 ID 为“ edge-5”的 Edge 的密码。您可以在 vSphere Client 中的“ NSX Edge”选项卡/视图中找到它。

    获取命令类型



```
/home/secureall/secureall/sem/WEB-INF/classes/GetSpockEdgePassword.sh边缘编号

```

```
**就我而言，这是：**

****

```

```
**/home/secureall/secureall/sem/WEB-INF/classes/GetSpockEdgePassword.sh edge-5**
```

** **

```

```

**

```

```

**

```


获得密码后，请在要进行故障排除的边缘将其用于启用模式。

```

其余过程与之前相同。

```

```

## 进入 NSX Intelligence 的工程模式

    进入 NSX Intelligence 的工程模式非常简单。

您只需以管理员身份登录并输入

```
st eng
```

    然后，您将在部署期间放弃根密码，该密码很可能与 admin 相同，因为如果您选择了该密码（在部署期间），则可以保持相同。

    之后，您将登录。

无需启用模式，无需输入“ IAmOnThePhoneWithTechSupport”密码或进行调试。

```

就是这样

```
