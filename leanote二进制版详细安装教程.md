推荐安装开发版, 这样方便更新.

Windows朋友请查看: [Windows下安装Leanote方法](https://github.com/leanote/leanote/wiki/Leanote-for-Windows-Setup)

安装步骤:

1. 下载leanote二进制版
2. 安装mongodb
3. 导入初始数据
4. 配置leanote
5. 运行leanote

## 下载leanote二进制版
请下载二进制版(64位, 暂无32位, 暂无window版)

* Linux: [leanote-linux-x86_64.v1.0-beta.bin.tar.gz](https://github.com/leanote/leanote/releases/download/1.0-beta/leanote-linux-x86_64.v1.0-beta.bin.tar.gz)
* MacOS X: [leanote-mac-x86_64.v1.0-beta.bin.tar.gz](https://github.com/leanote/leanote/releases/download/1.0-beta/leanote-mac-x86_64.v1.0-beta.bin.tar.gz)

假设将文件下载到 /home/user1下, 解压文件 
```
$> cd /home/user1
$> tar -xvzf leanote-linux-x86_64.v1.0-beta.bin.tar.gz
```
此时在/home/user1目录下有leanote目录, 可以看看里面有什么:
```
$> cd leanote
$> ls
app  bin  conf  messages  mongodb_backup  public
```
leanote暂时到这里, 下面安装数据库mongodb

## 安装mongodb
到http://www.mongodb.org/downloads去下载

64位linux mongodb下载链接: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download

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

mongodb v2 与 v3 版本导入数据会有些区别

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
notebooks
notes
share_notebooks
share_notes
system.indexes
system.users
tags
tokens
user_blogs
users
```

初始数据users表中已有2个用户:
```
user1 username: admin, password: abc123 (管理员, 只有该用户才有权管理后台)
user2 username: demo@leanote.com, password: demo@leanote.com (仅共体验使用)
```

OK, 数据已导入, 下面要为leanote数据库新建一个用户, 像mysql一样有root用户, mongodb初始是没有用户的, 这样很不安全, 所以要为leanote数据库新建一个用户来连接leanote数据库(注意, 并不是为leanote的表users里新建用户, 而是新建一个连接leanote数据库的用户, 类似mysql的root用户).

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
    roles: [{role: 'userAdmin', db: 'leanote'}]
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

## 配置leanote

修改/home/user1/leanote/conf/app.conf, mongodb的配置一般只需要修改db.username和db.password就行了
```
# mongdb
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```
注意!! 还需要修改app.secret, 请随意修改一个值, 若不修改, 会有安全问题!

## 运行leanote

```
$> cd /home/user1/leanote/bin
$> sudo sh run.sh
# 最后出现以下信息证明运行成功
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/life/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :80...
```
恭喜你, 打开浏览器输入: localhost体验leanote吧

## 问题汇总
### 问题1: 
```
Go to /@tests to run the tests.
panic: auth fails

goroutine 1 [running]:
github.com/leanote/leanote/app/db.Init()
	/home/life/gopackage1/src/github.com/leanote/leanote/app/db/Mgo.go:64 +0x356
gi
```
解答: 数据库配置有问题, 请修改leanote/conf/app.conf文件, 是否用户名和密码配置有误?