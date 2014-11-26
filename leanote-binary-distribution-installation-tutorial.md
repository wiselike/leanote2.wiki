develop distribution is recommended ,for it is more convenient for you to update.
installation steps:

1. download leanote binary distribution.
2. install mongodb
3. import initial data
4. configure leanote
5. run leanote

## download leanote binary distribution
please download leanote binary distribution, only 64-bit is available, 32-bit and windows distribution are not available now.

* Linux: [leanote-linux-x86_64.v1.0-beta.bin.tar.gz](https://github.com/leanote/leanote/releases/download/1.0-beta/leanote-linux-x86_64.v1.0-beta.bin.tar.gz)
* MacOS X: [leanote-mac-x86_64.v1.0-beta.bin.tar.gz](https://github.com/leanote/leanote/releases/download/1.0-beta/leanote-mac-x86_64.v1.0-beta.bin.tar.gz)


if you download the file to /home/user1 folder, you need to extract the file, the command is as follows:
```
$> cd /home/user1
$> tar -xvzf leanote-linux-x86_64.v1.0-beta.bin.tar.gz
```

after extracting the file, you will see leanote directory under /home/user1 directory， 
you can change the directory to leanote:
```
$> cd leanote
$> ls
app  bin  conf  messages  mongodb_backup  public
```

now step1 is done, let's go to step2.

## install mongodb
download address is http://www.mongodb.org/downloads, 

64-bit linux distribution download address is : http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download

you can download it to /home/user1 directory and extract it directly:
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```
in order to use mongodb command more convenient, you can configure environment variable.
edit ~/bash_profile or /etc/profile and add mongodb bin directory to it.
```
$> sudo vim /etc/profile
export MONGO_HOME=/home/user1/mongodb-linux-x86_64-2.6.4/bin
export PATH=$PATH:${MONGO_HOME}
```
to make the environment variable take effect:
```
$> source /etc/profile
```


### use mongodb
you can make a new directory to save mongodb data, e.g. you can mkdir /home/user1/data directory:
```
mkdir /home/user1/data
```
```
# start mongodb 
mongod --dbpath /home/user1/data
```
now mongod which is mongodb server has started.
you can open the terminal and use mongodb.
```
$> mongo
> show dbs
...show db list
```
the step of installing mongodb is done, now you can import leanote initial data to mongodb.

## import initial data 
leanote initial data is under /home/user1/leanote/mongodb_backup/leanote_install_data directory,
open the terminal and enter the following commands to import data:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/user1/leanote/mongodb_backup/leanote_install_data/
```

the leanote database has been created in mongodb, you can query how many tables leanote has.
```
$> mongo
> show dbs #
leanote	0.203125GB
local	0.078125GB
> use leanote #
switched to db leanote
> show collections # a collection is like a table in mysql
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

The initial users table has two accounts
```
user1 username: admin, password: abc123 (administrator who have permission to operate on background system)
user2 username: demo@leanote.com, password: demo@leanote.com (just for experiencing)
```
OK, the data has been imported. Now you need to insert a new user to leanote database, like root account in mysql. Mongodb initially doesn't have any account, which is not secure, so you need to insert a new user to connect to leanoate database(note: the account here is not the user in user table but the account which is used to connect to leanote database).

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
After you have inserted the root user, you can re-run mongod, and open access authentication.
You can enter ctrl+c to exit mongodb. 


start mongod:
```
$> mongod --dbpath /home/user1/data --auth
```


## configure leanote

edit /home/user1/leanote/conf/app.conf, you usually only need to modify db.username and db.password on the configuration of mongodb.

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
$> cd /home/user1/leanote/bin
$> sudo sh run.sh
# if the terminal print the following message, it means success.
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/user1/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :80...
```
Congratulations, open you browser and enter localhost as the address, you just need to experience leanote.
恭喜你, 打开浏览器输入: localhost体验leanote吧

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

