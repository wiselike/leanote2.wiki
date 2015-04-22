# Leanote同步机制

Leanote同步机制参考Evernote的机制, 关于Evernote的同步机制参考: http://dev.evernote.com/media/pdf/edam-sync.pdf

## 前言
Leanote主要由Notebook, Note, Tag, File(图片/附件)组成. File依附于Note存在. 当Note删除时, 其包含的File也会删除.

每个帐户(User), Notebook, Note, Tag都含有一个相同的字段 Usn(Update Sequence Number), 它是整个同步系统中最重要的字段, 用于标识账户中的每一次修改. 每次修改Notebook, Note, Tag后账户的Usn就会+1. 而Noteboo, Note, Tag的Usn标识着一个对象最后一次被修改时的账户Usn.

举个例子, 在某一个时刻账户的Usn是100. 我添加一个笔记Note1, 那么账户的USN会变成101, 此时该Note1的USN也是101. 然后我再添加一个笔记Note2，这时账户的Usn会变成102，Nnote2的Usn也是102，Note1的还是101. 这样一来我们每次同步后记录一下当时账户的Usn保存为LastUSN, 下次同步的时候如果账户的Usn > LastUsn，说明账户中有东西被修改了, 此时需要先将服务器端的修改同步到本地.

当帐户第一次登录时, 此时需要进行一次全量同步, 即将服务器上所有和数据都同步到本地. 而之后用户在本地操作后, 就需要每次同步所修改的数据.

同步基本的步骤如下:

1. 判断服务端是否有新数据, 即 通过 本地LastSyncUsn 和 服务器端Usn对比, 如果本地LoastSyncUsn < 服务器端Usn, 表示服务端有修改, 此时需要同步服务器上的数据到本地. 详情请见 "同步数据".
2. 将本地修改的数据发送到服务器端. 详情请见 "发送改变".
3. 保存服务器端最新的Usn为本地LastSyncUsn.

## 同步数据
从服务器端同步数据到本地.

先判断服务端是否有新数据, 即 通过 本地LastSyncUsn 和 服务器端Usn对比, 如果本地LoastSyncUsn < 服务器端Usn, 表示服务端有修改, 此时需要同步服务器上的数据到本地.

同步数据步骤:

1. 同步Notebook
2. 同步Note
3. 同步Tag

同步Notebook, Note, Tag的步骤基本一致, 现拿同步Notebook作为示例, 伪代码为:

```
var lastSyncUsn = getLastSyncUsn(); // 本地保存的上次同步的Usn
function syncNotebook(lastSyncUsn) {
	var afterUsn = lastSyncUsn; // 表示取lastSyncUsn之后的notebook
	while(true) {
		// 调用api, 取afterUsn的10个笔记本
		var notebooks = api.call('/api/notebook/getSyncNotebooks?afterUsn=afterUsn&maxEntry=10');
		// 将获取到的notebooks存到本地
		updateNotebookToLocal(notebooks);

		// 如果取过的notebook == 10, 表示可能还有要同步的notebook
		if(notebooks.length == 10) {
			afterUsn = notebooks[notebooks.length-1].Usn; // 取最大的Usn作为下一个标准
		} else {
			break;
		}
	}
}
```



## 发送改变
将本地修改的数据发送到服务器端.

发送改变步骤:

1. 发送修改的Notebook
2. 发送修改的Note
3. 发送修改的Tag





 