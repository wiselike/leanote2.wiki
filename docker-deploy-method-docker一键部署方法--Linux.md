# amd64/arm64 架构docker运行环境搭建方法

### 第一步：docker pull

```sh
docker pull wiselike2/leanote2:latest
```
这里，docker会自动根据当前的架构amd64/arm64，拉取镜像。

### 第二步：运行leanote2容器

```sh
docker run -itd --init -p 9000:9000 --restart=always --name leanote2 -v /etc/localtime:/etc/localtime wiselike2/leanote2
```
### 其他运行事项说明

1. 默认端口使用9000  
2. leanote2容器运行起来后，可以使用地址进行访问（请将127.0.0.1替换为你的IP）：  
http://127.0.0.1:9000/
3. 默认账户：  
user1 username: admin, password: abc123 (管理员, 只有该用户才有权管理后台, 请及时修改密码)  
user2 username: demo, password: abc123 (仅供体验使用)  
4. leanote2数据和配置  
leanote2的所有数据都在容器里的 /www/leanote 目录里，配置文件在 /www/leanote/src/github.com/wiselike/leanote2/conf/app.conf 中。  
5. 手动安装自行编译的leanote（编译方法详见[how-to-build-in-docker-docker编译环境搭建方法--Linux](https://github.com/wiselike/leanote2/wiki/how-to-build-in-docker-docker编译环境搭建方法--Linux)）  
方法：将编译后的leanote拷贝到运行容器的/www目录下，替换同名文件、文件夹，再重启容器即可。

### 补充强烈建议：使用挂载/www的方式创建容器

使用上面第一步、第二步可以快速搭建服务，但是数据完全保存在容器内部的/www目录内。一旦重建容器，数据就会完全全部丢失。
为了不丢数据，强烈建议使用挂载/www的方式创建容器

```sh
# 将容器内的/www目录拷贝出来
docker cp leanote2:/www /data;

# 删除旧leanote2容器
docker rm -f leanote2;

# 重新使用挂载/www目录的方式创建新leanote2容器
docker run -itd --init -p 9000:9000 --restart=always --name leanote2 -v /data:/www -v /etc/localtime:/etc/localtime wiselike2/leanote2
```

#### 其他补充：上面下载的运行镜像包的手动制作方法

依赖压缩包：  
amd64架构：[leanote2-amd64-run.tar.xz](https://github.com/wiselike/leanote2/wiki/leanote2-amd64-run.tar.xz)  
arm64架构：[leanote2-arm64-run.tar.xz](https://github.com/wiselike/leanote2/wiki/leanote2-arm64-run.tar.xz)

手动制作的命令为：
```sh
tar xf leanote2-*-run.tar.xz;
cd leanote2-*-run;
docker build -t leanote2 .
```
