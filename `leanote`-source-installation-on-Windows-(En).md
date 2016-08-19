This tutorial explains doing a **source code** installation on Windows systems.

- For **source code** installation on Mac and Linux, see [here](https://github.com/leanote/leanote/wiki/Leanote-source-installation-tutorial).
- For **binary** installation on Windows, see here.
- For **binary** installation on Mac and Linux, see [here](https://github.com/leanote/leanote/wiki/leanote-binary-distribution-installation-tutorial). 

-------
# Installation overview:

1. Download the binary file of `leanote`.
2. Install the database -- `mongodb`.
3. Import initial data to `mongodb`.
4. Configure `leanote`.
5. Run `leanote`.

---------
## 1. Download the binary file of `leanote`

Choose and download the binary file corresponding to your system from [here](http://leanote.org/#download).

Suppose it is saved in `C:\user1`, extract it there to get the installation folder `C:\users1\leanote`.

## 2. Install the database -- `mongodb`

### 2.1 Install `mongodb`

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image006.png)

Download the Windows installer of `mongodb` from the official site of [mongo](https://www.mongodb.com/download-center#community). Launch the installer and follow through the process. Choose default or customize your setups. (See following screenshots.)

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image008.png)
![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image009.png)
![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image010.png)

Click "Finish" to complete the installation.

Create a new folder `dbanote` in your `C` drive to store `leanote`'s data.

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image011.png)

### 2.2 Test the installation of `mongodb`

Press `Win + R`, enter `cmd` to open a command line session, type in the following (NOT including `C:\>`):
```
C:\>mongod --dbpath C:\dbanote 
```
to start the database, see the screenshot below.

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image012.png)

####**★NOTE: you can minimize this window for now, but DO NOT CLOSE IT!** 
Now open up another command line window （WinKey+R, then `cmd`）, type in `mongo` to enter the interactive session of `mongo` (NOT including `C:\>`):
```
C:\> mongo
```
A leading `>` indicates you are in the `mongo` interactive mode. How type in `show dbs` to show the databases on system:
```
> show dbs
```

If you see something like the screenshot below, the installation of `mongodb` is successful：

![enter image description here](http://7xi5m5.com1.z0.glb.clouddn.com/leanote/image/image014.png)



## 3. Import initial data into `mongodb`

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
