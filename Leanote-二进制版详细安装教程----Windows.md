# 本教程适合 Windows 用户的**二进制版**安装。

- Mac, Linux 用户的源码版安装，参见[这里]()。
- Windows 用户的二进制版安装，参见[这里]()。
- Windows 用户的源码版安装，参见[这里]()。




安装步骤:

1. 下载leanote二进制版
2. 安装mongodb
3. 导入初始数据
4. 配置leanote
5. 运行leanote

## 下载leanote二进制版

下载 [leanote 最新二进制版](http://leanote.org/#download), 请根据系统选择相应文件.

假设将文件下载到 C:\user1下并解压, 现在应该有 C:\users1\leanote

## 安装mongodb

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image006.png)

与Golang一样一直点击下一步默认安装。如需自定义设置，在第二部如下图选择：

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image008.png)
![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image009.png)
![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image010.png)

点击 **Finish** 安装完毕!

在C盘根目录下建立`dbanote`目录用于放置笔记的数据文件

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image011.png)

直接按WinKey+R 输入cmd 打开命令行，输入
```
C:\>mongod --dbpath C:\dbanote 
```
启动数据库，界面如下：

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image012.png)

####**★注意:此时这个命令行窗口最小化，不要关闭！切记！！！** 
重新打开一个终端, 使用下mongodb（直接按WinKey+R 输入cmd 打开命令行）
输入:
```
C:\> mongo
C:\> show dbs
...数据库列表
```
如下图：

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image014.png)

MongoDB 到此安装完成！

## 导入初始数据

按win+R，输入`cmd`，回车，打开新的命令行

注意你安装的mongdb的版本

mongodb v2的导入命令为:
```
mongorestore  -h localhost -d leanote  --directoryperdb C:\user1\leanote\mongodb_backup\leanote_install_data
```

mongodb v3的导入命令为:
```
mongorestore -h localhost -d leanote --dir C:\user1\leanote\mongodb_backup\leanote_install_data
```

完成数据导入，如下图：

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image017.png)

测试导入数据：
继续在导入数据的命令行输入：
```
C:\> mongo
> show dbs          # 查看数据库
admin    (empty)
leanote  0.078GB        # Leanote 导入成功的数据库
local    0.078GB 
```

**注意：导入成功的数据已经包含2个用户**
```
user1 username: admin, password: abc123 (管理员, 只有该用户可以管理后台)  
user2 username: demo@leanote.com, password: demo@leanote.com (仅供体验使用)
```

## 配置leanote
文件: conf/app.conf

请修改要修改app.secret, 请随意修改一个值, 若不修改, 会有安全问题!

其它的配置请保持不变, 若需要配置数据库信息, 请查看下文 "问题3"

## 运行leanote

以 **管理员权限** 打开cmd
```
$> cd C:\users\leanote\bin
$> run.bat
# 最后出现以下信息证明运行成功
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/life/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :9000...
```
恭喜你, 打开浏览器输入: `http://localhost:9000` 体验leanote吧!

如果运行有问题或想要进一步配置Leanote, 请参照 [Leanote问题汇总](https://github.com/leanote/leanote/wiki/QA).
