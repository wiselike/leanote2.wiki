## 全新安装

在 [Releases 页面](https://github.com/ctaoist/leanote/releases)下载最新版参考 [官方Wiki](https://github.com/leanote/leanote/wiki/Leanote-%E4%BA%8C%E8%BF%9B%E5%88%B6%E7%89%88%E8%AF%A6%E7%BB%86%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B----Mac-and-Linux) 进行安装。

## 从 2.6 升级

由于略微调整了数据库，升级先需要先运行 [leanote_2.6.1_to_2.7.0.py](https://github.com/wiselike/leanote2/wiki/leanote-of-ctaoist/leanote_2.6.1_to_2.7.0.py) 更新数据库。

>建议升级前先**备份数据库**，以防万一

```py
python3 leanote_2.6.1_to_2.7.0.py dbhost dbname dbuser dbpasswd
```

## 只升级二进制文件

1. 先运行 [leanote_2.6.1_to_2.7.0.py](https://github.com/wiselike/leanote2/wiki/leanote-of-ctaoist/leanote_2.6.1_to_2.7.0.py) 更新数据库

2. 在 [Releases 页面](https://github.com/ctaoist/leanote/releases)下载最新版解压，然后：

    1. 将 `leanote/bin/` 目录下的 `leanote-linux-amd64` 和 `run.sh` 覆盖原来的
    2. 将 `leanote/conf/` 目录下的 `routes` 覆盖原来的

>覆盖前建议备份

只升级二进制如果需要Emoji, Mermaid，Charjs等功能可以手动添加，参考[Leanote 支持 Mermaid，Chartjs](https://blog.ctaoist.cn/blog/post/ctaoist/Leanote%E6%94%AF%E6%8C%81Mermaid-Chartjs%E5%8F%8A%E4%BF%AE%E5%A4%8DBug)。