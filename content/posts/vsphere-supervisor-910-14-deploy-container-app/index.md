---
title: "VMware vSphere Supervisor 9.1.0 部署_14_部署容器应用"
date: 2026-10-25T20:30:10+08:00
categories:
  - "cloud-native"
tags: ["VMware", "Supervisor", "Kubernetes", "容器"]
series: ["VMware vSphere Supervisor 9.1.0 部署"]
series_order: 14
---
## 1.部署运行容器应用

### 1.1. 登录vrk集群

```bash
root@tanzu:/home/linux/Supervisor/nginx# kubectl get nodes
NAME                                         STATUS   ROLES           AGE   VERSION
vks1355-lab-68s8f-rfmcs                      Ready    control-plane   39m   v1.35.5+vmware.1
vks1355-lab-workers-node-d7qp9-8klxm-wjzgb   Ready    <none>          33m   v1.35.5+vmware.1
root@tanzu:/home/linux/Supervisor/nginx#
```

### 1.2.运行容器配置设置

> 不进行配置设置，运行容器时会出现如下报错
>
> ```bash
> root@tanzu:/home/linux/Supervisor/nginx# kubectl run nginx --image=nginx:latest
> Error from server (Forbidden): pods "nginx" is forbidden: violates PodSecurity "restricted:latest": allowPrivilegeEscalation != false (container "nginx" must set securityContext.allowPrivilegeEscalation=false), unrestricted capabilities (container "nginx" must set securityContext.capabilities.drop=["ALL"]), runAsNonRoot != true (pod or container "nginx" must set securityContext.runAsNonRoot=true), seccompProfile (pod or container "nginx" must set securityContext.seccompProfile.type to "RuntimeDefault" or "Localhost")
> root@tanzu:/home/linux/Supervisor/nginx# 
> ```

#### 1.2.1 pod security配置

```bash
root@tanzu:/home/linux/Supervisor/nginx#  kubectl get ns default --show-labels
NAME      STATUS   AGE   LABELS
default   Active   43m   kubernetes.io/metadata.name=default
root@tanzu:/home/linux/Supervisor/nginx# kubectl label ns default pod-security.kubernetes.io/enforce=privileged --overwrite
namespace/default labeled
root@tanzu:/home/linux/Supervisor/nginx# kubectl get ns default --show-labels
NAME      STATUS   AGE   LABELS
default   Active   44m   kubernetes.io/metadata.name=default,pod-security.kubernetes.io/enforce=privileged
root@tanzu:/home/linux/Supervisor/nginx#
```

### 1.3 运行容器

#### 1.3.1 nginx-dp配置

- nginx-deployment.yaml配置文件

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  # 定义部署名称
  name: nginx-deployment
  # 部署到defalut命名空间
  namespace: default
  # 定义标签
  labels:
    app: nginx
    # 定义前端标签
    tier: frontend
spec:
  # 定义副本数
  replicas: 2
  # 定义历史版本保留数量
  revisionHistoryLimit: 3
  # 定义滚动更新策略
  strategy:
    type: RollingUpdate
    rollingUpdate:
      # 定义最大surge数量
      maxSurge: 1
      # 定义最大unavailable数量
      maxUnavailable: 0
  # 定义选择器
  selector:
    matchLabels:
      app: nginx
  # 定义模板
  template:
    metadata:
      labels:
        app: nginx
        tier: frontend
    spec:
      containers:
        - name: nginx
          image: harbor.seclabs.top/library/nginx-slb:v3.1
          imagePullPolicy: IfNotPresent
          # 定义容器端口
          ports:
            - name: http
              containerPort: 80
          # 定义资源请求与限制
          resources:
          # 定义请求资源
            requests:
              cpu: 100m
              memory: 64Mi
          # 定义最大资源
            limits:
              cpu: 500m
              memory: 128Mi
          # 就绪探针
          readinessProbe:
            httpGet:
              path: /
              port: http
            initialDelaySeconds: 5
            periodSeconds: 10
          # 存活探针
          livenessProbe:
            httpGet:
              path: /
              port: http
            initialDelaySeconds: 10
            periodSeconds: 15
```

#### 1.3.2 nginx-dp部署

```bash
root@tanzu:/home/linux/Supervisor/nginx# kubectl apply -f nginx-deploy.yaml
deployment.apps/nginx-deployment created
root@tanzu:/home/linux/Supervisor/nginx# kubectl get deployments nginx-deployment
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment   0/2     2            0           14s
root@tanzu:/home/linux/Supervisor/nginx#
root@tanzu:/home/linux/Supervisor/nginx# kubectl get pods
NAME                                READY   STATUS    RESTARTS   AGE
nginx-deployment-58d757784c-7bhwc   1/1     Running   0          22s
nginx-deployment-58d757784c-k7crs   1/1     Running   0          22s
root@tanzu:/home/linux/Supervisor/nginx# kubectl get deployments nginx-deployment
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment   2/2     2            2           26s
root@tanzu:/home/linux/Supervisor/nginx#
```

#### 1.3.3 nginx对外服务配置

```yaml
root@tanzu:/home/linux/Supervisor/nginx# cat nginx-loadbalancer.yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx-service
  namespace: default
spec:
  selector:
    app: nginx
  ports:
    - protocol: TCP
      port: 80
      targetPort: 80
  type: LoadBalancer
root@tanzu:/home/linux/Supervisor/nginx#
```

#### 1.3.3 nginx对外服务发布

```
root@tanzu:/home/linux/Supervisor/nginx# kubectl apply -f nginx-loadbalancer.yaml
service/nginx-service created
root@tanzu:/home/linux/Supervisor/nginx#
root@tanzu:/home/linux/Supervisor/nginx# kubectl get svc
NAME            TYPE           CLUSTER-IP     EXTERNAL-IP    PORT(S)        AGE
kubernetes      ClusterIP      10.96.0.1      <none>         443/TCP        44m
nginx-service   LoadBalancer   10.97.12.125   10.22.41.132   80:30924/TCP   8s
supervisor      ClusterIP      None           <none>         6443/TCP       42m
root@tanzu:/home/linux/Supervisor/nginx#
```

![图片](img_001.webp)
