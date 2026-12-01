---
title: "K8s高频命令"
date: 2025-11-21T09:57:24
lastmod: 2025-11-21T09:57:25
categories:
  - "cloud-native"
tags: ["kubernetes", "Docker", "K8S", "命令", "容器"]
params:
  original_url: "https://omom.cc:4433/?p=4404"
aliases:
  - "/posts/k8s高频命令-4404/"
---
# 1. 查看资源 - 看东西
```bash
# 查Pod，带IP和节点信息，这个最常用
kubectl get pod -o wide -n opsnot

# 看所有命名空间的Pod
kubectl get pod -A

# 筛选某个节点上的Pod - opsnot.com
kubectl get pod -A --field-selector spec.nodeName=node-01

# 查看Pod详情，排查问题必备
kubectl describe pod &lt;pod-name&gt; -n &lt;namespace&gt;

# 看Pod日志，加-f实时刷新
kubectl logs &lt;pod-name&gt; -n opsnot -f

# 多容器Pod看指定容器日志
kubectl logs &lt;pod-name&gt; -c &lt;container-name&gt; -n &lt;namespace&gt;

# 看之前挂掉的容器日志
kubectl logs &lt;pod-name&gt; --previous
```
# 2. 进容器 - 调试
```bash
# 进Pod执行命令，最常用sh或bash
kubectl exec -it &lt;pod-name&gt; -n opsnot -- /bin/sh

# 多容器指定进哪个 - opsnot.com
kubectl exec -it &lt;pod-name&gt; -c &lt;container-name&gt; -n &lt;namespace&gt; -- /bin/bash

# 不进容器直接执行命令
kubectl exec &lt;pod-name&gt; -n &lt;namespace&gt; -- ls -la /app
```
# 3. 删除重建 - 常规操作
```bash
# 删Pod，ReplicaSet会自动重建
kubectl delete pod &lt;pod-name&gt; -n opsnot

# 强制删除卡住的Pod
kubectl delete pod &lt;pod-name&gt; -n &lt;namespace&gt; --force --grace-period=0

# 删除deployment（慎用）- opsnot.com
kubectl delete deployment &lt;deployment-name&gt; -n &lt;namespace&gt;

# 批量删除某个标签的Pod
kubectl delete pod -l app=opsnot -n &lt;namespace&gt;
```
# 4. 扩缩容 - 调资源
```bash
# 手动扩容到3个副本
kubectl scale deployment opsnot-app --replicas=3 -n &lt;namespace&gt;

# 缩到0，相当于停服务 - opsnot.com
kubectl scale deployment &lt;deployment-name&gt; --replicas=0 -n &lt;namespace&gt;
```
# 5. 滚动更新 - 发版
```bash
# 更新镜像版本
kubectl set image deployment/&lt;deployment-name&gt; &lt;container-name&gt;=&lt;new-image&gt; -n opsnot

# 例子
kubectl set image deployment/opsnot-app nginx=nginx:1.21 -n prod

# 查看发布状态 - opsnot.com
kubectl rollout status deployment/&lt;deployment-name&gt; -n &lt;namespace&gt;

# 看发布历史
kubectl rollout history deployment/&lt;deployment-name&gt; -n &lt;namespace&gt;

# 回滚到上一版本
kubectl rollout undo deployment/opsnot-app -n &lt;namespace&gt;

# 回滚到指定版本
kubectl rollout undo deployment/&lt;deployment-name&gt; --to-revision=2 -n &lt;namespace&gt;

# 暂停发布
kubectl rollout pause deployment/&lt;deployment-name&gt; -n &lt;namespace&gt;

# 恢复发布
kubectl rollout resume deployment/&lt;deployment-name&gt; -n &lt;namespace&gt;
```
# 6. 配置管理 - 改配置
```bash
# 编辑deployment配置
kubectl edit deployment opsnot-app -n &lt;namespace&gt;

# 查看ConfigMap - opsnot.com
kubectl get cm -n &lt;namespace&gt;
kubectl describe cm opsnot-config -n &lt;namespace&gt;

# 查看Secret（base64编码的）
kubectl get secret -n &lt;namespace&gt;
kubectl get secret &lt;secret-name&gt; -n &lt;namespace&gt; -o yaml
```
# 7. 资源导出 - 备份配置
```bash
# 导出yaml，方便备份或迁移
kubectl get deployment opsnot-app -n &lt;namespace&gt; -o yaml &gt; backup.yaml

# 导出所有deployment - opsnot.com
kubectl get deployment -n &lt;namespace&gt; -o yaml &gt; all-deployments.yaml

# 不要status和一些无用信息
kubectl get deployment &lt;deployment-name&gt; -n &lt;namespace&gt; -o yaml --export &gt; clean.yaml
```
# 8. 应用配置 - 部署
```bash
# 从yaml创建资源
kubectl apply -f deployment.yaml

# 从目录批量创建
kubectl apply -f ./opsnot-configs/

# 从URL直接部署 - opsnot.com
kubectl apply -f https://xxx.com/deploy.yaml

# 删除yaml定义的资源
kubectl delete -f deployment.yaml
```
# 9. 端口转发 - 本地调试
```bash
# 把Pod端口转发到本地，调试神器
kubectl port-forward opsnot-pod-xxx 8080:80 -n &lt;namespace&gt;

# 转发Service
kubectl port-forward service/opsnot-svc 8080:80 -n &lt;namespace&gt;

# 监听所有网卡（可以让局域网其他机器访问）- opsnot.com
kubectl port-forward --address 0.0.0.0 &lt;pod-name&gt; 8080:80 -n &lt;namespace&gt;
```
# 10. 复制文件 - 传文件
```bash
# 从Pod复制文件到本地
kubectl cp opsnot/&lt;pod-name&gt;:/path/to/file ./local-file

# 从本地复制到Pod - opsnot.com
kubectl cp ./local-file &lt;namespace&gt;/&lt;pod-name&gt;:/path/to/file

# 多容器指定容器
kubectl cp &lt;namespace&gt;/&lt;pod-name&gt;:/path/to/file ./local-file -c &lt;container-name&gt;
```
# 11. 节点操作 - 维护
```bash
# 查看节点
kubectl get nodes -o wide

# 查看节点详情（能看到资源使用）
kubectl describe node opsnot-node-01

# 标记节点不可调度，要维护时用 - opsnot.com
kubectl cordon &lt;node-name&gt;

# 恢复节点调度
kubectl uncordon &lt;node-name&gt;

# 驱逐节点上的Pod（维护前操作）
kubectl drain &lt;node-name&gt; --ignore-daemonsets --delete-emptydir-data
```
# 12. 资源使用 - 看监控
```bash
# 看Pod资源占用（需要metrics-server）
kubectl top pod -n opsnot

# 看所有命名空间
kubectl top pod -A

# 看节点资源 - opsnot.com
kubectl top node

# 按CPU排序
kubectl top pod -n &lt;namespace&gt; --sort-by=cpu

# 按内存排序
kubectl top pod -n &lt;namespace&gt; --sort-by=memory
```
# 13. 标签操作 - 打标签
```bash
# 给Pod打标签
kubectl label pod &lt;pod-name&gt; env=opsnot -n &lt;namespace&gt;

# 修改标签（覆盖）- opsnot.com
kubectl label pod &lt;pod-name&gt; env=test --overwrite -n &lt;namespace&gt;

# 删除标签
kubectl label pod &lt;pod-name&gt; env- -n &lt;namespace&gt;

# 查询带标签的资源
kubectl get pod -l env=prod -n &lt;namespace&gt;

# 多个标签条件
kubectl get pod -l &#039;env=prod,app=opsnot&#039; -n &lt;namespace&gt;
```
# 14. 事件查看 - 排查问题
```bash
# 查看命名空间事件，找问题先看这个
kubectl get events -n opsnot --sort-by=&#039;.lastTimestamp&#039;

# 看所有命名空间事件 - opsnot.com
kubectl get events -A --sort-by=&#039;.lastTimestamp&#039;

# 监控事件（实时）
kubectl get events -n &lt;namespace&gt; -w
```
# 15. 常用组合技 - 实战
```bash
# 批量重启某个deployment的所有Pod
kubectl rollout restart deployment/opsnot-app -n &lt;namespace&gt;

# 找出不在Running状态的Pod - opsnot.com
kubectl get pod -A --field-selector=status.phase!=Running

# 找出重启次数多的Pod（可能有问题）
kubectl get pod -A --sort-by=&#039;.status.containerStatuses[0].restartCount&#039;

# 看某个Pod的完整yaml（调试配置问题）
kubectl get pod &lt;pod-name&gt; -n &lt;namespace&gt; -o yaml | less

# 临时起个Pod测试网络（用完自动删）- opsnot.com
kubectl run opsnot-test --rm -i --tty --image=nicolaka/netshoot -- /bin/bash

# 查看集群信息
kubectl cluster-info

# 查看API资源类型
kubectl api-resources
```
# 16. 命名空间操作
```bash
# 列出所有命名空间
kubectl get ns

# 创建命名空间 - opsnot.com
kubectl create ns opsnot

# 删除命名空间（小心，会删里面所有东西）
kubectl delete ns &lt;namespace&gt;

# 切换默认命名空间（需要kubens工具）
kubens opsnot
```
# 17. 小技巧
## 设置别名，省时间：
```bash
# 加到 ~/.bashrc 或 ~/.zshrc
alias k=&#039;kubectl&#039;
alias kgp=&#039;kubectl get pod&#039;
alias kgpa=&#039;kubectl get pod -A&#039;
alias kd=&#039;kubectl describe&#039;
alias ke=&#039;kubectl edit&#039;
alias kdel=&#039;kubectl delete&#039;
alias kl=&#039;kubectl logs&#039;
alias kx=&#039;kubectl exec -it&#039;
```

## 自动补全（强烈推荐）：
```bash
# Bash
source &lt;(kubectl completion bash)
echo &quot;source &lt;(kubectl completion bash)&quot; &gt;&gt; ~/.bashrc

# Zsh - opsnot.com
source &lt;(kubectl completion zsh)
echo &quot;source &lt;(kubectl completion zsh)&quot; &gt;&gt; ~/.zshrc
```
## 切换上下文：
```bash
# 查看所有集群上下文
kubectl config get-contexts

# 切换集群 - opsnot.com
kubectl config use-context &lt;context-name&gt;

# 切换集群
kubectx prod-cluster

# 查看当前上下文
kubectl config current-context17. 小技巧
设置别名，省时间：
```
>记住：生产环境删东西前一定要确认命名空间！！！
