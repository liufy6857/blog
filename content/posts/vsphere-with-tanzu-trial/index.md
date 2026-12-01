---
title: "如何申请 vSphere with Tanzu 试用"
date: 2021-11-04T10:42:13
categories:
  - "cloud-native"
tags: ["虚拟化", "K8S", "Kubernetes", "Tanzu", "VMware", "vsphere"]
params:
  original_url: "https://blog.virtualvmw.com:9043/?p=2095"
aliases:
  - "/posts/如何申请-vsphere-with-tanzu-试用/"
---
VSphere 7 中内置了 Kubernetes 平台，这一功能使得 vSphere 具有了原生支持容器的能力，vSphere 平台上可以同时运行传统的虚机应用和现代的容器应用。这一功能最早是在 2019年 VMworld 上宣布的 Project Pacific，现在正式发布后它被命名为 vSphere with Tanzu (以前也曾经叫过 vSphere with Kubernetes)。

# vSphere 内置的试用申请
从 vSphere 7 Update 1 开始，内置了 vSphere with Tanzu 的试用申请功能，你可以申请为期 60 天的试用。在 vSphere Client 中点击 “Workload Management (工作负载管理)” (如下）。
![tanzu](/blog/images/2021/11/04/Workload-Management-Menu-554x1024af895eb250ab3eba.png)
然后就会弹出以下的申请表格，填入你的联系方法和其他信息并提交。
![tanzu](/blog/images/2021/11/04/Workload-Management-In-product-evaluation-768x798.png)
一旦激活，你就可以在接下来的 60 天里评估 vSphere with Tanzu 的全部功能，就这么简单。 在评估期结束之后，你在评估期内创建的工作负载（K8s 集群、容器 Pod 等）还可以继续正常运行，但无法再创建新的工作负载或对现有的工作负载进行修改。

# 从 VMware 官网申请
另一种申请方法是从 VMware 官网上的 Tanzu Basic 页面提交试用申请。这里跟大家解释一下，VMware 把 Tanzu 家族的产品按功能进行了打包，分为 Tanzu Basic、Standard、Advanced、Enterprise 等几个版本 (edition)，最基础的 Tanzu Basic 包含的就是 vSphere with Tanzu，它们是同一个东西。

# vSphere with Tanzu 参考资料
建议大家去操作一下相关的两个 HOL (Hands On Lab)，体验一下 vShpere with Tanzu 的基本功能和操作，然后就可以在你自己的试用环境里实践了。

[HOL-2113-91-ISM vSphere with Tanzu – Lightning Lab](https://labs.hol.vmware.com/HOL/catalogs/lab/8897 "HOL-2113-91-ISM vSphere with Tanzu – Lightning Lab")
[HOL-2113-01-SDC – vSphere with Tanzu](https://labs.hol.vmware.com/HOL/catalogs/lab/7811)
其他的参考资料：

“[vSphere with Tanzu 配置和管理](https://docs.vmware.com/cn/VMware-vSphere/7.0/vmware-vsphere-with-tanzu/GUID-152BE7D2-E227-4DAA-B527-557B564D9718.html)” 在线文档
VMware 应用现代化[系列博客](https://blogs.vmware.com/china/app_modernization/)
