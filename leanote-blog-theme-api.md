leanote博客模板的语法是`golang`模板语法, `golang`模板语法简洁, 很快就会上手, 大家可以参考leanote自带的主题模板.

一些最基本的用法:

* 输出: `{{$.blogInfo.UserId}}` 表示输出`blogInfo.UserId`变量, 比如 `<span>{{$.blogInfo.UserId}}</span>`
* 判断: `{{if $.blogInfo.OpendComment}} 为真的处理 {{else}} 为假为处理 {{end}}` 判断语句
* range循环: `{{range $.posts}} {{.Title}} {{end}}` range循环输出所有文章标题
* 调用函数: `{{$.post.CreatedTime|datetime}}` 使用datetime函数来模式化时间, 会输出类似 `2014-11-5 12:33:22` 的数据

关于golang模板更多信息请查看 "golang模板语法帮助"

## 模板组织结构

标准的leanote主题模板组织结构如下, 其中`header.html`, `footer.html`, `paging.html`, `comment.html`这些仅供其它模板引用, 可以不需要.

* theme.json 主题配置 [必须]
* header.html 头部模板, 供其它模板引用
* footer.html 底部模板, 供其它模板引用
* index.html 首页 [必须]
* cate.html 分类页 [必须]
* view.html 文章详情页 [必须]
* archive.html 归档页 [必须]
* single.html 单页 [必须]
* comment.html 评论页, 供view.html引用
* paging.html 分页, 供其它模板引用
* tags.html 标签列表页 [必须]
* tag_posts.html 标签文章页 [必须]
* 404.html 错误页 [必须]
* style.css 样式
* images/ 图片文件夹

## 公用变量
公用变量表示在每个页面都可以使用的变量.
包括一些公用的url, 页面判断变量, `$.cates` 分类列表信息, `$.singles` 单页面列表 `$.themeInfo` 主题信息, `$.blogInfo` 博客信息, 
### url 地址

因为leanote支持二级域名和自定义域名, 所以url会根据用户的定义而不同, 这里假设用户设置了`http://demo.leanote.com`二级域名, 和` http://demo.com` 自定义域名, 而leanote默认的博客域名为`http://blog.leanote.com`

| 变量        | 描述           | 
| ------------- |:-------------:|
| $.siteUrl      | 当前站点地址, 比如 `http://leanote.com`, `http://localhost:9000` |
| $.indexUrl     | 我的博客首页地址, 比如 `http://blog.leanote.com/用户名`, `http://demo.leanote.com`, `http://demo.com`, 优先级从低到高, 即如果你有自定义域名, 那么就是你的自定义域名 (下同) |
| $.cateUrl| 分类页url, 如 `http://blog.leanote.com/cate`, 或 `http://demo.leanote.com/cate` 或 `http://demo.com/cate`|
| $.viewUrl | 文章详情页url, 如 `http://blog.leanote.com/view`, 或 `http://demo.leanote.com/view` 或 `http://demo.com/view` |
| $.searchUrl| 搜索页url, 如 `http://blog.leanote.com/search/用户名` 或 `http://demo.leanote.com/search` 或 `http://demo.com/search` |
|$.singleUrl | 单面面url, 如 `http://blog.leanote.com/single` 或 `http://demo.leanote.com/single` 或 `http://demo.com/single` |
|$.archiveUrl | 归档页url, 如 `http://blog.leanote.com/archive/用户名` 或 `http://demo.leanote.com/archive` 或 `http://demo.com/archive` |
| $.tagsUrl | 标签列表页url,  如 `http://blog.leanote.com/tags/用户名` 或 `http://demo.leanote.com/tags` 或 `http://demo.com/tags` |
| $.tagPostsUrl | 标签文章页url,  如 `http://blog.leanote.com/tag/用户名/标签名` 或 `http://demo.leanote.com/tag/标签名` 或 `http://demo.com/tag/标签名` |
| $.themeBaseUrl | 主题路径, 用于加载图片, css, js, 如 `/public/upload/123232/themes/32323` |

leanote还定义了一些公用的静态文件url:

| 变量        | 描述           | 
| ------------- |:-------------:|
| $.jQueryUrl| jQuery路径|
| $.fontAwesomeUrl| font awsome 路径 |
| $.commentCssUrl | 博客的分享与评论css路径 |
| $.bootstrapCssUrl | bootstrap css 路径 |
| $.bootstrapJsUrl | bootstrap js 路径 |
 $.blogCommonJsUrl | blog common js 路径 |


在leanote的public/blog/js目录下含有以下js, 你可以使用`/public/blog/js/xx.js` 来加载, 如` <script src="/public/blog/js/jquery-cookie-min.js"></script>`

* bootstrap-dialog.min.js
* bootstrap-hover-dropdown.js
* jquery-cookie-min.js
* jquery.qrcode.min.js
* jsrender.js
* share_comment.js

若你还需要其它的js, css, 你可以在主题下新建js, css, 到时只需使用 `{{$.themeBaseUrl}}/你的.js或css` 来加载就行

### 页面判断
页面判断用于判断当前页是哪个页面, 比如是否在index,或cate页?

| 变量        | 描述           | 
| ------------- |:-------------:|
| $.curIsIndex| 是否在博客主页 |
| $.curIsCate | 是否在分类页|
| $.curIsView | 是否在文章详情页|
| $.curIsSearch | 是否在搜索页|
| $.curIsArchive | 是否在归档页|
| $.curIsSingle | 是否在单页|
| $.curIsTags | 是否在标签列表|
| $.curIsTagPosts | 是否在标签文章页|

比如, 你可以在`header.html`中通过判断页面来显示不同的标题:
```
<title>
{{if $.curIsIndex}}
    {{$.blogInfo.Title}}
{{else if $.curIsCate}}
    分类-{{$.curCateTitle}}
{{else if $.curIsView}}
    {{$.post.Title}}
{{else if $.curIsSearch}}
    搜索-{{$.keywords}}
{{else if $.curIsTags}}
    我的标签
{{else if $.curIsTagPosts}}
    标签-{{$.tag}}
{{else}}
    我的博客
{{end}}
</title>
```

### $.cates 分类列表

类型是  []Cate 

Cate数据结构请查看 下章内容

### $.singles 单页列表

类型是 []Single 

Single 数据结构请查看 下章内容 , *注意* 这里的Single没有Content

### $.blogInfo 博客信息

`$.blogInfo`结构请查看 "数组结构 BlogInfo". 即下章内容

### $.themeInfo 主题信息

`$.blogInfo`结构请查看 "数组结构 ThemeInfo". 即下章内容

## 数据结构

以下结构请注意首字大写!! 如你要在页面显示博客标题, 你需要这样:
`{{$.blogInfo.Title}}`

## BlogInfo 博客信息
```
{
    "UserId": "用户Id,即博客的作者的用户Id",
    "Username":    "用户名, "
    "UserLogo":    "用户的Logo, 包含http://",
    "Title":       "博客标题"
    "SubTitle":    "博客描述",
    "Logo":        "博客Logo, 包含http://",
    "OpenComment": true, // 是否开启评论
    "CommentType": "leanote" // 评论系统类型, 分为 leanote, or disqus
    "DisqusId": "leanote", // Disqus评论系统id
    "ThemeId":    "xxxxxxxx", // 主题Id
    "SubDomain":   "leanote的二级域名, 如demo",
    "Domain":     "http://demo.com 自定义域名"
}
```

### ThemeInfo 主题信息

以下包含最基本的, 是否还有其它字段, 这需要依据theme.json里的配置.
```
{
    "Name": "leanote-elegant-ing",
    "Version": "1.0",
    "Author": "leanote.com",
    "AuthorUrl": "http://leanote.com"
    // 可能还有其它配置...
|
```

### Cate 分类
```
{
    "CateId": "1232232",
    "Title": "分类标题"
}
```

### Post 文章
```
{
    "NoteId":      "1232323" // 一篇文件也是笔记, 所以使用NoteId作为主键
    "Title":      "标题",
    "CreatedTime": time.Now(), // golang时间类型 创建时间
    "UpdatedTime": time.Now(), // golang时间类型 更新时间
    "PublicTime":  time.Now(), // golang时间类型 发布时间
    "Desc":        "文章的描述, 纯Text",
    "Abstract":    "文章的摘要, 有HTML",
    "Content":     "文章内容",
    "Tags":        []string{"标签1", "标签2"}, // 数组, 元素是标签名
    "CommentNum":  1232, // 评论数量
    "ReadNum":     32, // 阅读量
    "LikeNum":     33, // 赞的量
    "IsMarkdown":  false, // bool类型, 是否是markdown文章, 如果是, 那么Conent就是markdown内容, 不是html内容
}
```

### Archive 归档, 按年分类的所有文章
```
{
    "Posts": []Post, // 文章列表, 数组, 每个元素是Post类型
    "Year": 2012 // 年
}
```

### Single 单页信息
```
{
    "SingleId":    "xxxxxxx", // id
    "Title":       "标签",
    "Content":     "内容",
    "CreatedTime": time.Now(), // golang时间类型 创建时间
    "UpdatedTime": time.Now(), // golang时间类型 更新时间
}
```

### TagCount 标签统计
```
{
    "Tag": "标签名", 
    Count: 32 // 文章数
}
```

## theme.json 主题配置

主题配置采用JSON格式

其中Name, Version, Author, AuthorUrl是必填项(注意首字大写)

你也可以定义其它的配置, 如FriendLinks, 在模板文件使用 $.themeInfo.FriendLinks来获取值

注意: 

1. JSON语法严格, 键必须用双引号, 最后不得有空','来结尾
2. 以下配置不能包含任何注释, 不然解析会出错!

```
{
    "Name": "leanote-elegant-ing",
    "Version": "1.0",
    "Author": "leanote.com",
    "AuthorUrl": "http://leanote.com",
    "FriendLinks": [ 
        {"Title": "leanote", "Url": "http://leanote.com"} 
    ]
}
```

下面分析每个页面的其它变量.

## index.html 首页

| 变量        | 描述           | 
| ------------- |:-------------:|
| $.posts| 类型是 []Post, 文章列表|
| $.pagingBaseUrl | 分页基本url, 比如 `http://demo.leanote.com`, $.pagingBaseUrl 在cate.html, search.html, tag_posts.html都有, 只是值不一样|

## cate.html 分类页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.curCateTitle | 当前分类标题 |
| $.curCateId| 当前分类id |
| $.pagingBaseUrl | 分页基本url|
| $.posts| 类型是 []Post, 当前分类下的文章列表|

## view.html 文章详情页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.post| 类型是Post, 当前文章信息 |
| $.prePost| 类型是Post, 上一篇文章, 无Content信息|
| $.nextPost| 类型是Post, 下一篇文章, 无Content信息|

## search.html 搜索页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.keywords | 搜索的关键字 |
| $.pagingBaseUrl | 分页基本url|
| $.posts| 类型是 []Post, 文章列表|

## archive.html 归档页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.archives | 类型是 []Archive |
| $.curCateTitle | 当前分类标题, 如果有传cateId, 那么可按分类来显示归档 |
| $.curCateId| 当前分类id, 如果有传cateId, 那么可按分类来显示归档|

## single.html 单页面
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.curSingleId | 当前单页id|
| $.single| 类型是 Single, 单页信息 |

## tags.html 标签列表页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.tags | 类型是[]TagCount|

## tag_posts.html 标签文章页
| 变量        | 描述           | 
| ------------- |:-------------:|
| $.curTag | 当前标签 |
| $.pagingBaseUrl | 分页基本url|
| $.posts| 类型是 []Post, 当前分类下的文章列表|

## 404.html 错误页
无特殊变量

## golang模板语法帮助

### 关于 `$` 和 `.`

### 模板引用

### 使用函数

### if else

### for, range
