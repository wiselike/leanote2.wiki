## Install Leanote
See [Install Leanote](https://github.com/leanote/leanote/wiki/leanote-develop-distribution-installation-tutorial)

## Develop leanote with eclipse

Firstly, you should install `goclipse plugin`.

Leanote is already a eclipse project, just import it to eclipse to modify it.

Tips: you may make a link leanote/src to leanote/app. The folder src is goclipse's default source code directory.

------------------------------------------
## 安装Leanote

参考 [Leanote开发版安装教程](https://github.com/leanote/leanote/wiki/leanote%E5%BC%80%E5%8F%91%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B)

## 运行Leanote
以开发模式运行Leanote:
```
revel run github.com/leanote/leanote dev [port]
如:
revel run github.com/leanote/leanote dev 9000
```
以生产模式运行Leanote:

```
revel run github.com/leanote/leanote prod [port]
如
revel run github.com/leanote/leanote prod 8080
```
## 使用eclipse开发leanote

首先确保你的eclipse已安装`goclipse`插件, 然后直接将leanote导入到eclipse中(leanote已是一个eclipse项目, 直接导入即可)

为了确保eclipse能自动编译leanote, 你可以建一个symlink src 指向app(src是goclipse默认的源码路径)

## Build Leanote 静态文件
以开发模式启动Leanote时, 使用的是note-dev.html, 发布Leanote时需要合并js, note-dev.html转成note.html.

Leanote前端通过gulp编译, 请在leanote根目录下执行:
```
npm install
gulp
```
在此之前你可能需要安装nodejs, gulp.