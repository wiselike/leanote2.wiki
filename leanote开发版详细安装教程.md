leanote开发版适合开发人员 或 需要快速更新功能的朋友.

Windows朋友请查看: [Windows下安装Leanote方法](https://github.com/leanote/leanote/wiki/Leanote-for-Windows-Setup)

安装步骤:

1. 安装golang
2. 获取revel和leanote源码
3. 安装mongodb
4. 导入初始数据
5. 使用revel运行leanote

##安装golang

去golang.org上下载最新版golang (1.3.1+) 如果被墙, 可以在 http://golangtc.com/download 下载.

快速下载:

* linux 64位: http://www.golangtc.com/static/go/go1.3.1.linux-amd64.tar.gz
* linux 32位: http://www.golangtc.com/static/go/go1.3.1.linux-386.tar.gz

假设将文件下载到 /home/user1下, 解压文件

```
$> cd /home/user1
$> tar -xzvf go1.3.1.linux-amd64.tar.gz
```

在/home/user1下新建一个目录gopackage (这里面会放go的包和编译后的文件)

```
$> mkdir /home/user1/gopackage
```

配置环境变量, 编辑/etc/profile文件
```
export GOROOT=/home/user1/go
export GOPATH=/home/user1/gopackage
export PATH=$PATH:$GOROOT/bin:$GOPATH/bin
```
使环境变量生效:
```
$> source /etc/profile
```
查看go是否安装成功
```
$> go version
# 若出现类似以下信息证明安装成功
go version go1.3.1 linux/amd64
```

## 获取revel和leanote

### **推荐** 方法1: 直接从[leante-all](https://github.com/leanote/leanote-all)仓库下载leanote源码及依赖包

请下载 [leante-all-master.zip](https://github.com/leanote/leanote-all/archive/master.zip). 解压后将src内的文件夹放至 `/home/user1/gopackage/src/下`

使用如下命令生成revel二进制命令, 稍后运行leanote需要用到
```
$> go install github.com/revel/cmd/revel
```

### 方法2

该方法使用golang的 `go get` 来下载包, 这个命令会调用git, 所以必须先安装git

#### 安装git

ubuntu下安装git
```
$> sudo apt-get install git-core openssh-server openssh-client
```

centos下安装git 请参考: http://www.ccvita.com/370.html

#### 获取revel和leanote

打开终端, 以下命令会下载revel和leanote及依赖包, 时间可能会有点久, 请耐心等待.
```
$> go get github.com/revel/cmd/revel
$> go get github.com/leanote/leanote/app
```
leanote的源码在/home/user1/gopackage/src/github.com/leanote/leanote下

## 安装mongodb

到 http://www.mongodb.org/downloads 去下载

传送门: 
* 64位linux mongodb 2.6.4下载链接 http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download
* 64位linux mongodb 3.0.1下载链接 https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-3.0.1.tgz

下载到/home/user1下, 直接解压即可
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```

为了快速使用mongodb的命令, 可以配置环境变量,

编辑 ~/.profile或/etc/profile 将mongodb bin路径加入即可.
```
$> sudo vim /etc/profile
```
添加:
```
export PATH=$PATH:/home/user1/mongodb-linux-x86_64-2.6.4/bin
```
使环境变量生效:
```
$> source /etc/profile
```
### 简单使用mongodb

先在/home/user1下新建一个目录data存放mongodb数据
```
mkdir /home/user1/data
```

```
# 开启mongodb
mongod --dbpath /home/user1/data
```

这时mongod已经启动了

重新打开一个终端, 使用下mongodb
```
$> mongo
> show dbs
...数据库列表
```

mongodb安装到此为止, 下面为mongodb导入数据leanote初始数据

## 导入初始数据

leanote初始数据在/home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data中

mongodb v2 与 v3 版本导入数据会有所不同

mongodb v2 导入数据命令:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/user1/leanote/mongodb_backup/leanote_install_data/
```
mongodb v3 导入数据命令:
```
mongorestore -h localhost -d leanote --dir /home/user1/leanote/mongodb_backup/leanote_install_data/
```

现在在mongodb中已经新建了leanote数据库, 可用命令查看下leanote有多少张表
```
$> mongo
> show dbs #　查看数据库
leanote	0.203125GB
local	0.078125GB
> use leanote # 切换到leanote
switched to db leanote
> show collections # 查看表
files
has_share_notes
note_content_histories
note_contents
....
```

初始数据users表中已有2个用户:
```
user1 username: admin, password: abc123 (管理员, 只有该用户可以管理后台)
user2 username: demo@leanote.com, password: demo@leanote.com (仅共体验使用)
```

## 配置leanote
文件: leanote/conf/app.conf

请修改要修改app.secret, 请随意修改一个值, 若不修改, 会有安全问题!

其它的配置请保持不变, 若需要配置数据库信息, 请查看下文 "问题3"

## 运行leanote

**注意** 请确保mongodb已在运行!

新开一个窗口, 运行如下命令:

```
$> revel run github.com/leanote/leanote
```
恭喜你, 打开浏览器输入: `http://localhost:9000` 体验leanote吧!

如果运行有问题, 请参照以下的问题汇总, 如果还不能解决, 请加Leanote QQ群 **256076853** 或联系 leanote@leanote.com.

## 问题汇总

### 问题1: 运行出错
```
Go to /@tests to run the tests.
panic: auth fails

goroutine 1 [running]:
github.com/leanote/leanote/app/db.Init()
	/home/life/gopackage1/src/github.com/leanote/leanote/app/db/Mgo.go:64 +0x356
```
解答:

数据库配置有问题, 请修改leanote/conf/app.conf文件, 是否用户名和密码配置有误?

### 问题2: 修改默认端口为80?
修改leanote/conf/app.conf, 比如改成80
```
http.port=80

site.url=http://localhost:80
```

### 问题3: 为数据库添加用户

像mysql一样有root用户, mongodb初始是没有用户的, 这样很不安全, 所以要为leanote数据库新建一个用户来连接leanote数据库(注意, 并不是为leanote的表users里新建用户, 而是新建一个连接leanote数据库的用户, 类似mysql的root用户).

mognodb v2与v3创建用户命令有所不同

mongodb v2 创建用户如下:
```
# 首先切换到leanote数据库下
> use leanote;
# 添加一个用户root, 密码是abc123
> db.addUser("root", "abc123");
{
	"_id" : ObjectId("53688d1950cc1813efb9564c"),
	"user" : "root",
	"readOnly" : false,
	"pwd" : "e014bfea4a9c3c27ab34e50bd1ef0955"
}
# 测试下是否正确
> db.auth("root", "abc123");
1 # 返回1表示正确
```
mongodb v3 创建用户如下:
```
# 首先切换到leanote数据库下
> use leanote;
# 添加一个用户root, 密码是abc123
> db.createUser({
    user: 'root',
    pwd: 'abc123',
    roles: [{role: 'dbOwner', db: 'leanote'}]
});
# 测试下是否正确
> db.auth("root", "abc123");
1 # 返回1表示正确
```

用户添加好后重新运行下mongodb, 并开启权限验证. 在mongod的终端按ctrl+c即可退出mongodb.

启动mongodb:
```
$> mongod --dbpath /home/user1/data --auth
```

**还要修改配置文件** : 修改 leanote/conf/app.conf:

````
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```

### 问题4: 如何更新leanote?

可以使用git pull得到leanote上最新版本, 如果你已修改了leanote, 可以先fetch(推荐使用fetch的方式)最新到本地, 再与本地的合并. 如:
```
git fetch origin master:tmp # 得到远程最新版本, 别名为tmp
git diff tmp # 查看tmp与本地的不同
git merge tmp # 合并到本地
```

### 问题5: 如何绑定域名?
比如想绑定域名a.com到你运行Leanote服务器, 你需要将leanote以80端口运行, 请修改conf/app.conf的如下配置:
```
http.port=80
site.url=http://a.com
```
然后启动leanote.
当然你还需要将a.com绑定ip到leanote服务器.