# Leanote同步机制

Leanote同步机制参考Evernote的机制, 关于Evernote的同步机制参考: http://dev.evernote.com/media/pdf/edam-sync.pdf

## 前言
Leanote主要由Notebook, Note, Tag, File(图片/附件)组成. File依附于Note存在. 当Note删除时, 其包含的File也会删除.

每个帐户(User), Notebook, Note, Tag都含有一个相同的字段 Usn(Update Sequence Number), 它是整个同步系统中最重要的字段, 用于标识账户中的每一次修改. 每次修改Notebook, Note, Tag后账户的Usn就会+1.每一个对象（笔记本，笔记，标签）都会有一个USN，标识着一个对象最后一次被修改时的账户USN.

举个例子, 在某一个时刻账户的Usn是100. 我添加一个笔记Note1, 那么账户的USN会变成101, 此时该Note1的USN也是101. 然后我再添加一个笔记Note2，这时账户的Usn会变成102，Nnote2的Usn也是102，Note1的还是101. 这样一来我们每次同步后记录一下当时账户的Usn保存为LastUSN, 下次同步的时候如果账户的Usn > LastUsn，说明账户中有东西被修改了, 此时需要先将服务器端的修改同步到本地.

## 全量同步

## 增量同步

## 发送改变

 