## 本教程适合 Mac 及 linux 用户的**源码版**安装。

`leanote` 开发版(源码)适合开发人员，或需要快速更新功能的朋友。

- Mac, Linux 用户的二进制版安装，参见[这里](https://github.com/leanote/leanote/wiki/Leanote-%E4%BA%8C%E8%BF%9B%E5%88%B6%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B----Mac-and-Linux)。
- Windows 用户的源码版安装，参见[这里](https://github.com/leanote/leanote/wiki/Leanote-%E6%BA%90%E7%A0%81%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B----Windows)。
- Windows 用户的二进制安装，参见[这里](https://github.com/leanote/leanote/wiki/Leanote-%E4%BA%8C%E8%BF%9B%E5%88%B6%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B----Windows)。

-----------------------------
# 安装步骤:

1. 安装`golang`。
2. 获取`revel`和`leanote`的源码。
3. 安装`mongodb`。
4. 导入初始数据。
5. 使用`revel`运行`leanote`。


---------------------------------
## 1. 安装 `golang`

到 `golang.org` 官网下载最新版的`golang`, Leanote至少需要golang 1.4。如果被墙, 可以在 `http://golangtc.com/download` 下载。

以下为 1.6 版本的快速下载链接:

* linux 64位: http://www.golangtc.com/static/go/1.6/go1.6.linux-amd64.tar.gz
* linux 32位: http://www.golangtc.com/static/go/1.6/go1.6.linux-386.tar.gz

假设将文件下载到 `/home/user1` 下, 解压文件：

```
$> cd /home/user1
$> tar -xzvf go1.6.linux-amd64.tar.gz
```

在 `/home/user1` 下新建一个目录`gopackage`, 这里面会放`go`的包和编译后的文件：

```
$> mkdir /home/user1/gopackage
```

配置环境变量, 编辑`/etc/profile`文件：
```
$> sudo vim /etc/profile
```

此处使用了`vim`文字编辑器，你可以使用自己喜欢的其他编辑器。在 `/etc/profile` 中添加以下几行：
```
export GOROOT=/home/user1/go
export GOPATH=/home/user1/gopackage
export PATH=$PATH:$GOROOT/bin:$GOPATH/bin
```

保存修改后，在终端运行以下命令使环境变量生效:
```
$> source /etc/profile
```

查看`go`是否安装成功:
```
$> go version
```
若出现类似以下信息证明安装成功
```
go version go1.6 linux/amd64
```

----------------------------
## 2. 获取`revel`和 `leanote` 的源码

### 2.1 方法1 （**推荐方法**）:

请下载 [leante-all-master.zip](https://github.com/leanote/leanote-all/archive/master.zip)。解压后，将`src`文件夹复制到 `/home/user1/gopackage/`

使用如下命令生成`revel`二进制命令, 稍后运行`leanote`需要用到：
```
$> go install github.com/revel/cmd/revel
```

### 2.2 方法2

该方法使用`golang`的 `go get` 来下载包, 这个命令会调用`git`, 所以必须先安装`git`。

- `ubuntu`下安装`git`:
```
$> sudo apt-get install git-core openssh-server openssh-client
```

- `centos`下安装`git`: 请参考: http://www.ccvita.com/370.html

获取`revel`和`leanote`:

打开终端, 以下命令会下载`revel`和`leanote`及依赖包, 时间可能会有点久, 请耐心等待。
```
$> go get github.com/revel/cmd/revel
$> go get github.com/leanote/leanote/app
```

下载完成后，`leanote`的源码在`/home/user1/gopackage/src/github.com/leanote/leanote`下。

## 3. 安装`mongodb`

### 3.1 安装`mongodb`

到 [mongodb 官网](http://www.mongodb.org/downloads) 下载相应系统的最新版安装包，或者从以下链接下载旧版本：

* 64位 linux mongodb 3.0.1 下载链接(推荐): https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-3.0.1.tgz
* 64位 linux mongodb 2.6.4 下载链接: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download

下载到 `/home/user1`下, 直接解压即可:
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```

为了快速使用`mongodb`命令, 可以配置环境变量。编辑 `~/.profile`或`/etc/profile` 文件， 将`mongodb/bin`路径加入即可:
```
$> sudo vim /etc/profile
```
此处实例使用了`vim`文本编辑器，你可以使用自己熟悉的编辑器。

在`/etc/profile`中添加以下行，注意把用户名（`user1`）和相应的文件目录名（`mongodb-linux-x86_64-2.6.4`）替换成自己系统中的名称：
```
export PATH=$PATH:/home/user1/mongodb-linux-x86_64-2.6.4/bin
```

保存修改后，在终端运行以下命令使环境变量生效:
```
$> source /etc/profile
```


### 3.2 测试`mongodb`安装

先在`/home/user1`下新建一个目录`data`存放`mongodb`数据:
```
mkdir /home/user1/data
```

用以下命令启动`mongod`:
```
mongod --dbpath /home/user1/data
```

这时`mongod`已经启动，重新打开一个终端, 键入`mongo`进入交互程序：
```
$> mongo
> show dbs
...数据库列表
```

`mongodb`安装到此为止, 下面为`mongodb`导入`leanote`初始数据。


-------------------------------------
## 4. 导入初始数据

`leanote` 初始数据在`/home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data`中。

打开终端， 输入以下命令导入数据。注意`mongodb v2` 与 `v3` 版本导入数据的区别：

- mongodb v2 导入数据命令:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data
```
- mongodb v3 导入数据命令:
```
$> mongorestore -h localhost -d leanote --dir /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data
```

现在在`mongodb`中已经新建了`leanote`数据库, 可用命令查看下`leanote`有多少张"表":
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

初始数据的`users`表中已有2个用户:
```
user1 username: admin, password: abc123 (管理员, 只有该用户才有权管理后台, 请及时修改密码)
user2 username: demo@leanote.com, password: demo@leanote.com (仅供体验使用)
```

-----------------------------------
## 5. 配置`leanote`

`leanote`的配置存储在文件 `conf/app.conf` 中。

请务必修改`app.secret`一项, 在若干个随机位置处，将字符修改成一个其他的值, 否则会有安全隐患!

其它的配置可暂时保持不变, 若需要配置数据库信息, 请参照 [leanote问题汇总](https://github.com/leanote/leanote/wiki/QA)。


---------------------------------
## 6. 运行`leanote`

**注意:** 在此之前请确保`mongodb`已在运行!

新开一个窗口, 运行:
```
$> revel run github.com/leanote/leanote
```

恭喜你, 打开浏览器输入: `http://localhost:9000` 体验leanote吧!


-----------------------------------
# `leanote` 安装/配置问题汇总

如果运行有问题或想要进一步配置`leanote`, 请参照 [leanote问题汇总](https://github.com/leanote/leanote/wiki/QA)。
