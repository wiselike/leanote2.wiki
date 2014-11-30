leanote develop distribution is suitable for developer or those who need to use the new feature quickly.

installation steps:

1. install golang
2. fetch revel and leanote source code
3. install mongodb
4. import initial data
5. use revel to run leanote


## install golang

Go to golang.org to download the newest golang corresponding to your os.

fast download:

* linux 64-bit: http://www.golangtc.com/static/go/go1.3.1.linux-amd64.tar.gz
* linux 32-bit: http://www.golangtc.com/static/go/go1.3.1.linux-386.tar.gz

If you download the file to /home/user1, extract the file
```
$> cd /home/user1
$> tar -xzvf go1.3.1.linux-amd64.tar.gz
```
Make a new directory gopackage under /home/user1 directory (gopackage will store go package and the compiled file)

```
$> mkdir /home/user1/gopackage
```

Configure environment variable and edit /etc/profile:
```
export GOROOT=/home/user1/go
export GOPATH=/home/user1/gopackage
export PATH=$PATH:$GOROOT/bin:$GOPATH/bin
```
To make the environment variable take effect
```
$> source /etc/profile
```

Check if go has installed successfully.
```
$> go version
# if the terminal print the following message, it means success.
go version go1.3.1 linux/amd64
```

## fetch revel and leanote

You can use 「go get」 to download package. As 「go get」 will call git and mercurial, so you need to install them first.

### install git

under ubuntu
```
$> sudo apt-get install git-core openssh-server openssh-client
```

under centos please reference http://www.ccvita.com/370.html

### fetch revel and leanote

#### method 1
1) download leanote dependent packages

http://pan.baidu.com/s/1mguVPhu contains all the dependent packages,download and extract,move the three folders(github.com, code.google.com, gopkg.in) to `/home/user1/gopackage/src`.

then you need to generate revel binary command:
```
$> go get github.com/revel/cmd/revel
```

2) download leanote

You can either downlaod zip package from github.com or use `git clone git@github.com:leanote/leanote.git` to download. Then extract zip package and move leanote to `/home/user1/gopackage/src/github.com/leanote/`

You had better execute the following command to avoid some dependent packages doesn't not exist.
```
$> go get github.com/leanote/leanote/app
```

#### method2

Open the terminal, type the following command to download revel , leanote and related dependent packages.
It may take long time to download these files, please wait patiently.
```
$> go get github.com/revel/cmd/revel
$> go get github.com/leanote/leanote/app
```
Source code of leanote is under /home/user1/gopackage/src/github.com/leanote/leanote directory.

### the problems you may encounter about method 2
```
$> go get github.com/revel/cmd/revel
package code.google.com/p/go.net/websocket: Get https://code.google.com/p/go/source/checkout?repo=net: dial tcp 74.125.235.102:443: i/o timeout
```

reason: for google is blocked in China, so if you are in China, please [click here to download google package: code.google.com.tar.gz](http://leanote.com/attach/download?attachId=54202c824fadc0115d000001) to download.

extract it and move the folder(code.google.com) to /home/user1/gopackage/src/.


## install mongodb

download address:  http://www.mongodb.org/downloads 

fast download:
64-bit linux mongodb: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download

download the file to /home/user1, extract the file.
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```

To guarantee you can reference mongodb command from anywhere, you can configure environment variable.
Edit ~/bash_profile or /etc/profile and add mongodb path to PATH. 

```
$> sudo vim /etc/profile
```
add:
```
export PATH=$PATH:/home/user1/mongodb-linux-x86_64-2.6.4/bin
```
To make your modification take effect
```
$> source /etc/profile
```

### Test using mongodb

Make a new folder data under /home/user1 to store data.
```
mkdir /home/user1/data
```

```
# start mongod (mongodb server part)
mongod --dbpath /home/user1/data
```

Now mongod has started, you can open terminal and test using mongodb.
```
$> mongo
> show dbs
```

Now your mongodb installation is complete, let's import initial data for mongodb.


## import initial data

leanote's initial data is in /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data

Open terminal and type the following the following command to import initial data:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data/
```

Now mongodb has created leanote database, you can query how many tables leanote database has.
```
$> mongo
> show dbs 
leanote	0.203125GB
local	0.078125GB
> use leanote 
switched to db leanote
> show collections # a collection in mongodb is a table in mysql
files
has_share_notes
note_content_histories
note_contents
notebooks
notes
share_notebooks
share_notes
system.indexes
system.users
tags
tokens
user_blogs
users
```

the initial users table has two accounts:
```
user1 username: admin, password: abc123 (administrator who can manage background system)
user2 username: demo@leanote.com, password: demo@leanote.com (just for experiencing)
```

OK, the data has been imported. Now you need to add a new user to leanote database, like root account in mysql. Mongodb initially doesn't have any account, which is not secure, so you need to add a new user to connect to leanoate database(note: the account here is not the user in user table but the account which is used to connect to leanote database).

```
> use leanote;
# add a new user, root, pasword is abc123
> db.addUser("root", "abc123");
{
    "_id" : ObjectId("53688d1950cc1813efb9564c"),
    "user" : "root",
    "readOnly" : false,
    "pwd" : "e014bfea4a9c3c27ab34e50bd1ef0955"
}
# test if correct
> db.auth("root", "abc123");
1 #return 1 means success 
```

After you have inserted the root user, you can re-run mongod, and open access authentication. You can enter ctrl+c to exit mongodb.

start mongod:

```
$> mongod --dbpath /home/user1/data --auth
```

## configure leanote
* copy leanote/conf/app.conf-default to leanote/conf/app.conf
* copy leanote/conf/routes-default to leanote/conf/routes
* edit /home/user1/leanote/conf/app.conf, you usually only need to modify db.username and db.password on the configuration of mongodb.

```
# mongdb
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```
NOTE!! You need to modify app.secret, please change it to a different value, if not, there will be secure problem.

## run leanote

```
$> revel run github.com/leanote/leanote
```
Congratulations, open you browser and enter localhost as the address, you just need to experience leanote.

## how to update leanote?

You can use git pull to fetch the newest version of leanote. If you have modified leanote, you can fetch(
fetch is recommended) the newest leanote to local and merge with your local version.
e.g.
```
git fetch origin master:tmp # fetch the newest version leanote ,alias tmp 
git diff tmp # compare and diff
git merge tmp # merge the newest leanote with your local version
```

## trouble shooting
### issue1: 
```
Go to /@tests to run the tests.
panic: auth fails

goroutine 1 [running]:
github.com/leanote/leanote/app/db.Init()
	/home/life/gopackage1/src/github.com/leanote/leanote/app/db/Mgo.go:64 +0x356
gi
```
answer: the database configuration is not correct, please check if the username and password in leanote/conf/app.conf is correct.