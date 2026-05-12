# amd64/arm64 架构docker中编译leanote2环境的搭建方法

### 第一步：docker pull

```sh
docker pull wiselike2/build_leanote2:latest
```

### 第二步：运行leanote2的编译容器，并进入容器

```sh
docker run -it wiselike2/build_leanote2  bash
```

### 第四步：开始重新构建程序

（在容器内，执行如下命令）  

```sh
cd /root/leanote2/;
# 仅编译尝试
make build;
# 仅重新编译js文件
make gulp;
# 重新编译，并更新到运行容器(需要提前修改Makefile，配置好运行容器IP)
make release;
```

### (可选)第五步：如果需在容器里运行起来

（在容器内，执行如下命令）  

```sh
# 安装数据服务
apt update; apt install mongodb;
# 启动数据库
service mongodb start;
# 安装默认数据
cd /root/leanote2/mongodb_backup/leanote_install_data;
mongorestore -h 127.0.0.1 -d leanote --dir .
# 启动leanote2服务端
/root/leanote2; ./tmp/run.sh;

# 用浏览器访问web页面 http://${IP}:9000
# user1 username: admin, password: abc123 (管理员, 只有该用户才有权管理后台)
# user2 username: demo, password: abc123 (仅供体验使用)
```

## 其他补充：上面下载的编译镜像包的手动制作方法
（可以在运行起来的容器中执行history命令，可以看到镜像的制作命令）  
1. 创建，并进入容器
```sh
# 创建容器
docker run -itd --name build_leanote2 ubuntu:18.04 bash
# 进入容器
docker exec -it build_leanote2 bash
```
2. 进入容器后，开始构建环境
```sh
sed -i 's|ports.ubuntu.com|mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list
sed -i 's|archive.ubuntu.com|mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list
apt update
apt install vim wget curl less tzdata  net-tools iproute2 iputils-ping locales git make -y
curl -fsSL https://deb.nodesource.com/setup_8.x |  bash -
apt-get install -y nodejs
cd /root;
git clone https://github.com/wiselike/leanote2.git
cd /root/leanote2
export PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
npm install
npm install --global gulp@2.3.0
npm install --global grunt@1.5.3
make gulp
cd /root;
wget https://golang.google.cn/dl/go1.19.13.linux-amd64.tar.gz
# (arm64的设备需下载: wget https://golang.google.cn/dl/go1.19.13.linux-arm64.tar.gz)
tar xf go1.19.13.linux-*.tar.gz
ln -sf /root/go/bin/go /usr/bin/go
go env -w GOPROXY="https://goproxy.cn,direct"
rm go1.19.13.linux-*.tar.gz
git clone https://github.com/wiselike/revel-cmd.git
cd /root/revel-cmd;
make;
cp ~/bin/revel /bin/
cd /root/leanote2;
make build
```


