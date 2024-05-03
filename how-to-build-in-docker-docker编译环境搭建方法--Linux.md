# arm64 架构docker中编译leanote环境的搭建方法

## 第一步：下载arm64的编译镜像包

下载leanote_arm64_build.tar.xz文件到arm64设备上  
[leanote_arm64_build.tar.xz.00](https://github.com/wiselike/leanote-of-unofficial-nolicensed/wiki/leanote_arm64_build.tar.xz.00)  
[leanote_arm64_build.tar.xz.01](https://github.com/wiselike/leanote-of-unofficial-nolicensed/wiki/leanote_arm64_build.tar.xz.01)  
[leanote_arm64_build.tar.xz.02](https://github.com/wiselike/leanote-of-unofficial-nolicensed/wiki/leanote_arm64_build.tar.xz.02)  
[leanote_arm64_build.tar.xz.03](https://github.com/wiselike/leanote-of-unofficial-nolicensed/wiki/leanote_arm64_build.tar.xz.03)  
```sh
# 文件拼接
cat leanote_arm64_build.tar.xz.00 leanote_arm64_build.tar.xz.01 leanote_arm64_build.tar.xz.02 leanote_arm64_build.tar.xz.03 > leanote_arm64_build.tar.xz;

# md5sum leanote_arm64_build.*
7eb9f7f0a10c17821a2a5566b9c28e81  leanote_arm64_build.tar.xz
7de79847e14b392ce628e8dab3681cbe  leanote_arm64_build.tar.xz.00
26ce7a59277666687525959639df92fe  leanote_arm64_build.tar.xz.01
397fcedd62460dd12fdf412ceeae4f64  leanote_arm64_build.tar.xz.02
6cf98997152c592fe1b69ebaedc098fd  leanote_arm64_build.tar.xz.03
```

## 第二步：导入docker镜像包

```sh
docker import leanote_arm64_build.tar.xz  leanote_build
```

## 第三步：运行leanote的编译容器，并进入容器

```sh
docker run -it leanote_build  bash
```

## 第四步：开始重新构建程序

（请在容器中执行如下命令）  

```sh
cd /root/leanote-of-unofficial/;
# 仅编译尝试
make build;
# 仅重新编译js文件
make gulp;
# 重新编译，并更新到运行容器(需要提前修改Makefile，配置好运行容器IP)
make release;
```

## 其他事项说明
### 编译镜像包制作方法
（可以在容器中执行history命令，可以看到镜像的制作方法）  
1. 创建，并进入容器
```sh
# 创建容器
docker run -itd --name leanote_build ubuntu:18.04 bash
# 进入容器
docker exec -it leanote_build bash
```
2. 进入容器后，开始构建环境
```sh
sed -i 's|ports.ubuntu.com|mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list
apt update
apt install vim wget curl
curl -fsSL https://deb.nodesource.com/setup_8.x |  bash -
apt-get install -y nodejs
apt install vim wget curl less tzdata  net-tools iproute2 iputils-ping locales git make
cd /root;
wget https://golang.google.cn/dl/go1.19.13.linux-arm64.tar.gz
tar xf go1.19.13.linux-*.tar.gz
ln -sf /root/go/bin/go /usr/bin/go
go env -w GOPROXY="https://goproxy.cn,direct"
rm go1.19.13.linux-*.tar.gz
git clone https://github.com/wiselike/leanote-of-unofficial.git
cd /root/leanote-of-unofficial
export PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
npm install
npm install --global gulp@2.3.0
npm install --global grunt@1.5.3
make gulp
```
3. 打包镜像
```sh
docker export leanote_build | xz > leanote_build.tar.xz
```



