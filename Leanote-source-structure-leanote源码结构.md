## 源码结构
```
leanote/app/
    controllers 控制器
    db mongodb通用数据库访问方法
    info 数据表的模型和其它数据结构
    lea 通用方法
    service 服务
    view 视图
```

## 控制器
```
init.go 初始化方法, 注入service

BaseController.go 基控制器, 所有控制器都继承自它

IndexController.go leanote首页
MobileController.go 移动端页面

AuthController.go 用户登录/注销/找回密码
OauthController.go 第三方登录验证, 现只有github
UserController.go 用户, 修改密码, 用户名

NotebookController.go 笔记本
NoteController.go 笔记
NoteContentHistoryController.go 笔记历史记录

BlogController.go 博客
FileController.go 文件上传, 现只有图片上传
ShareController.go 共享
```