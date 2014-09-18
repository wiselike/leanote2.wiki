## Install golang

Install golang 1.3.1( or later ) and set the `GOPATH` environment variable

## Install revel
```
$> go get github.com/revel/revel
$> go get github.com/revel/cmd/revel
```

## Get leanote
```
$> go get github.com/leanote/leanote/app
```

## Install MongoDB & Import Data

Please see: https://github.com/leanote/leanote/wiki/Install-Mongodb

## Build/Run leanote via revel

Firstly, you should rename app.conf-default and routes-default.
```
$> cd PATH_TO_LEANOTE
$> cp conf/app.conf-default conf/app.conf
$> cp conf/routes-default conf/routes
```

Now you can modify the leanote source and build/run using `revel`

```
$> revel run github.com/leanote/leanote
```

## Develop leanote with eclipse

Firstly, you should install `goclipse plugin`.

Leanote is already a eclipse project, just import it to eclipse to modify it.

Tips: you may make a link leanote/src to leanote/app. The folder src is goclipse's default source code directory.

------------------------------------------

## 安装golang

安装golang并配置好`GOPATH`环境变量

## 安装revel
```
$> go get github.com/revel/revel
$> go get github.com/revel/cmd/revel
```

## 获取leanote
```
$> go get github.com/leanote/leanote/app
```

## 安装MongoDB和导入数据

请查看: https://github.com/leanote/leanote/wiki/Install-Mongodb

## 通过revel来编译并运行leanote

首先, 你需要重命名app.conf-default 和 routes-default.
```
$> cd PATH_TO_LEANOTE
$> cp conf/app.conf-default conf/app.conf
$> cp conf/routes-default conf/routes
```

现在, 你就可以修改leanote源码了, 修改完后通过revel run来运行leanote

```
$> revel run github.com/leanote/leanote
```

## 使用eclipse开发leanote

首先确保你的eclipse已安装`goclipse`插件, 然后直接将leanote导入到eclipse中(leanote已是一个eclipse项目, 直接导入即可)

为了确保eclipse能自动编译leanote, 你可以建一个symlink src 指向app(src是goclipse默认的源码路径)