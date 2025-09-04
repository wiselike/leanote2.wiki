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
user2 username: demo@leanote.com, password: demo@leanote.com (仅供体验使用)  
4. leanote2数据和配置  
leanote2的所有数据都在容器里的 /www/leanote 目录里，配置文件在 /www/leanote/src/github.com/wiselike/leanote2/conf/app.conf 中。  
5. 手动安装自行编译的leanote（编译方法详见[how-to-build-in-docker-docker编译环境搭建方法--Linux](https://github.com/wiselike/leanote2/wiki/how-to-build-in-docker-docker编译环境搭建方法--Linux)）  
方法：将编译后的leanote拷贝到运行容器的/www目录下，替换同名文件、文件夹，再重启容器即可。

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
