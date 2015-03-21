Develop distribution is recommended ,for it is more convenient for you to update.

Installation steps:

1. Download leanote binary distribution.
2. Install mongodb
3. Import initial data
4. Configure leanote
5. Run leanote

## Download leanote binary distribution
Please download [leanote 1.0-beta.3](https://github.com/leanote/leanote/releases/tag/1.0-beta.3) binary distribution, only 64-bit is available, 32-bit and windows distribution are not available now.

If you download the file to /home/user1 folder, you need to extract the file, the command is as follows:
```
$> cd /home/user1
$> tar -xvzf leanote-linux-x86_64.v1.0-beta.3.bin.tar.gz
```

After extracting the file, you will see leanote directory under /home/user1 directory， 
You can change the directory to leanote:
```
$> cd leanote
$> ls
app  bin  conf  messages  mongodb_backup  public
```

Now step1 is done, let's go to step2.


## Install mongodb

Download address:  http://www.mongodb.org/downloads 

Fast download:
* 64-bit linux mongodb 2.6.4: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download
* 64-bit linux mongodb 3.0.1: https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-3.0.1.tgz

Download the file to /home/user1, extract the file.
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

### Test mongodb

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

## Import initial leanote data

Leanote's initial data is in /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data

Open terminal and type the following the following command to import initial data.

The import data cmd in mognodb v2 and mongodb v3 is different.

For mongodb v2:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data/
```
For mongodb v3:
```
mongorestore -h localhost -d leanote --dir /home/user1/leanote/mongodb_backup/leanote_install_data/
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
...
```

The initial users table has two accounts:
```
user1 username: admin, password: abc123 (administrator who can manage background system)
user2 username: demo@leanote.com, password: demo@leanote.com (just for experiencing)
```

## Configure leanote

Edit /home/user1/leanote/conf/app.conf, You need to modify `app.secret`, please change it to a different value, if not, there will be secure problem.

## Run leanote

```
$> cd /home/user1/leanote/bin
$> sudo sh run.sh
# if the terminal print the following message, it means success.
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/user1/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :80...
```
Congratulations, open you browser and enter localhost as the address, just enjoy it.

## Trouble shooting

### Issue: Cannot running
```
Go to /@tests to run the tests.
panic: auth fails

goroutine 1 [running]:
github.com/leanote/leanote/app/db.Init()
	/home/life/gopackage1/src/github.com/leanote/leanote/app/db/Mgo.go:64 +0x356
gi
```
answer: the database configuration is not correct, please check if the username and password in conf/app.conf is correct.

### Issue: How to modify the default port 80 ?

Modify the file: conf/app.conf. Update port to 9000:
```
http.port=9000

site.url=http://localhost:9000
```

### Issue: How to add database administrator ?

OK, the data has been imported. Now you need to add a new user to leanote database, like root account in mysql. Mongodb initially doesn't have any account, which is not secure, so you need to add a new user to connect to leanoate database(note: the account here is not the user in user table but the account which is used to connect to leanote database).

The add user cmd in mongodb v2 and mongodb v3 is different:

For mongodb v2:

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

For mongodb v3:
```
> use leanote;
# # add a new user, root, pasword is abc123
> db.createUser({
    user: 'root',
    pwd: 'abc123',
    roles: [{role: 'userAdmin', db: 'leanote'}]
});
# test if correct
> db.auth("root", "abc123");
1 #return 1 means success 
```

You must modify db.username and db.password on the configuration of mongodb. 

Modify file: `conf/app.conf`
```
# mongdb
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```

After you have added the root user, you can re-run mongod, and open access authentication. You can enter ctrl+c to exit mongodb.

Start mongodb with authorization:

```
$> mongod --dbpath /home/user1/data --auth
```

Restart leanote.
