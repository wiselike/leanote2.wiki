推荐安装开发版, 这样方便更新.

Leanote已支持[Windows二进制版](http://leanote.org/#download), Windows朋友也可参考该教程安装.

安装步骤:

1. 下载leanote二进制版
2. 安装mongodb
3. 导入初始数据
4. 配置leanote
5. 运行leanote

## 下载leanote二进制版

下载 [leanote 最新二进制版](http://leanote.org/#download)

假设将文件下载到 /home/user1下, 解压文件 
```
$> cd /home/user1
$> unzip master.zip
```
此时在/home/user1目录下有leanote目录, 可以看看里面有什么:
```
$> cd leanote
$> ls
app  bin  conf  messages  mongodb_backup  public
```
leanote暂时到这里, 下面安装数据库mongodb

## 安装mongodb
到 http://www.mongodb.org/downloads 去下载

* 64位linux mongodb下载链接: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download
* 64位linux mongodb 3.0.1下载链接: https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-3.0.1.tgz

下载到/home/user1下, 直接解压即可
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```
为了快速使用mongodb的命令, 可以配置环境变量,

编辑 ~/.profile或/etc/profile 将mongodb bin路径加入即可.
```
$> sudo vim /etc/profile
添加:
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
leanote初始数据在 /home/user1/leanote/mongodb_backup/leanote_install_data中

打开终端, 输入以下命令导入数据.

mongodb v2 与 v3 版本导入数据会有些区别.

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
user1 username: admin, password: abc123 (管理员, 只有该用户才有权管理后台, 请及时修改密码)
user2 username: demo@leanote.com, password: demo@leanote.com (仅供体验使用)
```

## 配置leanote
文件: conf/app.conf

请修改要修改app.secret, 请随意修改一个值, 若不修改, 会有安全问题!

其它的配置请保持不变, 若需要配置数据库信息, 请查看下文 "问题3"

## 运行leanote

**注意** 在此之前请确保mongodb已在运行!

新开一个窗口, 运行:

```
$> cd /home/user1/leanote/bin
$> bash run.sh (或 sh run.sh)
# 最后出现以下信息证明运行成功
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/life/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :9000...
```
恭喜你, 打开浏览器输入: `http://localhost:9000` 体验leanote吧!

如果运行有问题, 请参照以下的问题汇总, 如果还不能解决, 请加Leanote QQ群 **256076853** 或 联系 leanote@leanote.com.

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

数据库配置有问题, 请修改conf/app.conf文件, 是否用户名和密码配置有误?

### 问题2: 修改默认端口为80?
修改leanote/conf/app.conf, 比如改成80
```
http.port=80

site.url=http://localhost:80
```
80端口运行需要root权限, 此时运行leanote: `sudo bash run.sh`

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

**还要修改配置文件** : 修改 conf/app.conf:

````
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```

### 问题4: 如何绑定域名?
比如想绑定域名a.com到你运行Leanote服务器, 你需要将leanote以80端口运行, 请修改conf/app.conf的如下配置:
```
http.port=80
site.url=http://a.com
```
然后启动leanote.
当然你还需要将a.com绑定ip到leanote服务器.
