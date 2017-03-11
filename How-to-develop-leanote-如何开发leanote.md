## Technologies and Architecture Overview
Leanote is a web application written in Google's [Go](https://golang.org/) language using the [revel](https://github.com/revel/revel) framework. Desktop apps are written in [Electron](https://electron.atom.io/) with the XX JavaScript framework. (XX=placeholder) These apps communicate with the `revel` server via REST requests in JSON format.

The database system used is MongoDB. [How to install MongoDB and Go](https://github.com/leanote/leanote/wiki/How-to-install-leanote-on-Ubuntu%3F)

## Dependencies
Leanote relied on the `npm` package manager as well as `nodejs` and `gulp`. Install these dependencies using the commands below:

```
sudo apt install nodejs nodejs-legacy
npm install gulp -g
```

You can confirm your environment is setup correctly by running the following commands, which should output the version numbers of node and npm.
```
node -v
npm -v
```
## Install Leanote
See [Install Leanote](https://github.com/leanote/leanote/wiki/leanote-develop-distribution-installation-tutorial)

## Run Leanote
Go to the applications `/app` folder and run `go get` to install dependencies. Then you should be able to run Leanote with dev mode or production mode.

Dev mode:
```
$> revel run github.com/leanote/leanote dev [port]
eg:
$> revel run github.com/leanote/leanote dev 9000
```

Production mode:
```
$> revel run github.com/leanote/leanote prod [port]
eg:
$> revel run github.com/leanote/leanote prod 8080
```

Please note that, for dev mode, Leanote use "note-dev.html" as the note view, and for product mode, Leanote use "note.html" as the note view.

## Develop Leanote with Eclipse

Firstly, you should install `goclipse plugin`.

Leanote is already a Eclipse project, just import it to Eclipse to modify it.

Tips: you may make a link `leanote/src` to `leanote/app`. The folder `src` is `goclipse`'s default source code directory.

Of course, you can use Sublime to develop Leanote.

## Build Leanote static file
Leanote use "Gulp" to build Leanote static file (js and note-dev.html -> note.html). You should install nodejs, gulp firstly.

On Leanote home, please run:
```
$> npm install
$> gulp
```

------------------------------------------
## 安装Leanote

参考 [Leanote开发版安装教程](https://github.com/leanote/leanote/wiki/leanote%E5%BC%80%E5%8F%91%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B)

## 运行Leanote
以开发模式运行Leanote:
```
$> revel run github.com/leanote/leanote dev [port]
如:
$> revel run github.com/leanote/leanote dev 9000
```

以生产模式运行Leanote:

```
$> revel run github.com/leanote/leanote prod [port]
如:
$> revel run github.com/leanote/leanote prod 8080
```

注意, 以开发模式运行Leanote笔记主页使用的view是note-dev.html, 以生产模式运行Leanote笔记主页使用的view是note.html.

## 使用eclipse开发Leanote

首先确保你的eclipse已安装`goclipse`插件, 然后直接将leanote导入到eclipse中(leanote已是一个eclipse项目, 直接导入即可)

为了确保eclipse能自动编译leanote, 你可以建一个symlink src 指向app(src是goclipse默认的源码路径)

当然, 你还可以用Sublime开发Leanote.

## 构建 Leanote 静态文件
以开发模式启动Leanote时, 使用的是note-dev.html, 发布Leanote时需要合并js, note-dev.html转成note.html.

Leanote前端通过gulp编译, 请在leanote根目录下执行:
```
$> npm install
$> gulp
```
在此之前你可能需要安装nodejs, gulp.