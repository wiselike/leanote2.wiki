**Leanote source distribution is suitable for developers or those who need to use the new features sooner.**

**Installation overview:**

1. Install the execution environment -- `golang`
2. Fetch the `leanote` source code
3. Install the database -- `mongodb`
4. Import initial data of `leanote`
5. Use `revel` to run `leanote`


## 1. Install `golang`

Go to http://golang.org and download the newest golang(1.3.1+) corresponding to your OS.

Suppose you downloaded the .tar.gz file to your HOME directory (e.g. /home/user1), extract the file there:
```
$> cd /home/user1
$> tar -xzvf go1.3.1.linux-amd64.tar.gz
```

Make a new directory `gopackage` under `/home/user1`, to store the `go` packages and the compiled files:
```
$> mkdir /home/user1/gopackage
```

Edit `/etc/profile` to configure some environment variables:
```
$> sudo vim /etc/profile
```

Here I'm using the `vim` editor. Feel free to use whatever editor you prefer (e.g. `nano`).
Add the following lines to your `/etc/profile` file, and remember to replace "user1" with your own username:
```
export GOROOT=/home/user1/go
export GOPATH=/home/user1/gopackage
export PATH=$PATH:$GOROOT/bin:$GOPATH/bin
```

To make the changes take effect:
```
$> source /etc/profile
```

Now check whether `go` is installed successfully:
```
$> go version
```

If the terminal prints a message similar to the following, the installation is successful:
```
go version go1.3.1 linux/amd64
```

## 2. Fetch `leanote`


### 2.1 Method 1 (**Recommend**): 

Download [leante-all-master.zip](https://github.com/leanote/leanote-all/archive/master.zip). Extract it to any folder and move the `src` directory to `/home/user1/gopackage/`:

```
$> wget https://github.com/leanote/leanote-all/archive/master.zip
$> unzip master.zip
$> cp -r ./master/src /home/user1/gopackage
```

Then use the following command to generate `revel` which will be used to run `leanote`:
```
$> go install github.com/revel/cmd/revel
```

### 2.2 Method 2

Alternatively, you could also use `go get`to download the `leanote` package. As `go get` will call the `git` and `mercurial` commands, you need to install them first.

To Install `git`:

```
$> sudo apt-get install git-core mercurial openssh-server openssh-client
```

Then Fetch `revel`, `leanote` and related dependencies:
```
$> go get github.com/revel/cmd/revel
$> go get github.com/leanote/leanote/app
```

It may take a while to download these files, please be patient.
The source code of `leanote` is stored in `/home/user1/gopackage/src/github.com/leanote/leanote`.

## 3. Install `mongodb`

### 3.1 Download `mongodb` and configure

You could download a more up-to-date version from the official site of [mongodb](http://www.mongodb.org/downloads).
Or, you could use the following links to get the versions that are validated to be working by the developers.
Note that there will be slight differences in the following steps between version 2 and 3 of `mongodb`.

Fast download:
* 64-bit linux mongodb 2.6.4: http://www.mongodb.org/dr//fastdl.mongodb.org/linux/mongodb-linux-x86_64-2.6.4.tgz/download
* 64-bit linux mongodb 3.0.1: https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-3.0.1.tgz

Save the file to `/home/user1`, then extract it:
```
$> cd /home/user1
$> tar -xzvf mongodb-linux-x86_64-2.6.4.tgz/
```

To make sure that you can reference the `mongodb` command from anywhere, configure its environment variable by
adding the following line to your `~/bash_profile` or `/etc/profile` (make sure you type in the correct username and version strings): 
```
export PATH=$PATH:/home/user1/mongodb-linux-x86_64-2.6.4/bin
```

Again to make your modification take effect:
```
$> source /etc/profile
```

### 3.2 Test `mongodb` installation

To verify the installation of `mongodb`, make a new folder (e.g. `data`) under `/home/user1` to store data:
```
$> mkdir /home/user1/data
```

Then start the `mongodb` database server. You might want it to run in the background, so append `$` to the end: 
```
$> mongod --dbpath /home/user1/data &
```

Now `mongodb` is up and running, you can open a new terminal (or in the same terminal session if you have `mongod` run in the background) and launch it:
```
$> mongo
> show dbs
```

Should no error pops up, your `mongodb` installation is complete, let's import initial data to `mongodb`.

## 4. Import initial `leanote` data

Leanote's initial data is stored in `/home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data`

Open a terminal and type in the following command to import initial data. Note the difference between the version 2 and 3 of `mongodb`:

- For mongodb v2:
```
$> mongorestore -h localhost -d leanote --directoryperdb /home/$USER/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data/
```

- For mongodb v3:
```
$> mongorestore -h localhost -d leanote --dir /home/$USER/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data/
```

Now `mongodb` has created a `leanote` database, you can have a peek into it, for instance query how many tables `leanote` database has:
```
$> mongo
> show dbs 
leanote	0.203125GB
local	0.078125GB
```

Tell `mongodb` to use our newly created `leanote` database:
```
> use leanote 
switched to db leanote
```

Bit more playing around:
```
> show collections # a collection in mongodb is a table in mysql
files
has_share_notes
note_content_histories
note_contents
notebooks
...
```

The initial `users` table has two accounts:
```
user1 username: admin, password: abc123 (administrator who can manage background system)
user2 username: demo@leanote.com, password: demo@leanote.com (just for demostration)
```

## 5. Configure `leanote`

The configuration of `leanote` is controlled by this file: `/home/user1/gopackage/src/github.com/leanote/leanote/conf/app.conf`.

One setting that you are **strongly suggested** to modify is `app.secret`, please change arbitrary number of digits of the string to something different, but keeping the string length unchanged. This is to avoid potential security issues.

Other optional changes you can make includes `db.username`, `db.password` (more on these in the Trouble Shooting section) and etc..

## 6.  Run `leanote`

If you have successfully come to this stage, there is just one more step to go. 

**Make sure the `mongodb` is still up and running**, and your `9000` port (the default port, which can be changed later) is open. Then run:
```
$> revel run github.com/leanote/leanote
```

Note that if you are using revel 0.12 or above, please refer to [this post](https://github.com/leanote/leanote/pull/98)

Congratulations, now fire up you browser and enter `http://localhost:9000` (or `http://IP_ADDRESS_OF_SERVER:9000`) into the address bar. Voilà! Welcome to `leanote` and happy note-taking!


## 7. Trouble shooting

### Issue: Cannot run -- `panic: auth fails`:
```
Go to /@tests to run the tests.
panic: auth fails

goroutine 1 [running]:
github.com/leanote/leanote/app/db.Init()
	/home/life/gopackage1/src/github.com/leanote/leanote/app/db/Mgo.go:64 +0x356
gi
```

**Fix**: the database configuration might be wrong, please check if the `username` and `password` in `conf/app.conf` are correct.

### Issue: How to modify the default port to 80 ?

**Fix**: Modify the file: `conf/app.conf`, and change the line:
```
http.port=80

site.url=http://localhost:80
```

### Issue: How to add database administrator?

`Mongodb` by default doesn't create any account, which is considered insecure. Therefore, after you have imported the initial data, you need to add a new user to the `leanote` database, just like the `root` account in `mysql`. Note that the "account" here is distinct from the "user" in the "user" table: it is the account used to connect to `leanote` database.

The "add user" command in `mongodb v2` and `mongodb v3` are different:

- For mongodb v2:

```
$> mongo
> use leanote;
# add a new user, root, password is abc123
> db.addUser("root", "abc123");
{
    "_id" : ObjectId("53688d1950cc1813efb9564c (Wtf is this developer!?)"),
    "user" : "root",
    "readOnly" : false,
    "pwd" : "e014bfea4a9c3c27ab34e50bd1ef0955 (Wtf is this developer!?)"
}
# test if correct
> db.auth("root", "abc123");
1 #return 1 means success 
```

- For mongodb v3:
```
$> mongo
> use leanote;
# # add a new user, root, password is abc123
> db.createUser({
    user: 'root',
    pwd: 'abc123',
    roles: [{role: 'dbOwner', db: 'leanote'}]
});
# test if correct
> db.auth("root", "abc123");
1 #return 1 means success 
```

You also need to modify `db.username` and `db.password` in the configuration file of `mongodb`. 

Edit the file `/home/user1/gopackage/src/github.com/leanote/leanote/conf/app.conf`:
```
# mongdb
db.host=localhost
db.port=27017
db.dbname=leanote # required
db.username=root # if not exists, please leave blank
db.password=abc123 # if not exists, please leave blank
```

After you have added a root user, you can re-run `mongod` with authentication. 
(Use Ctrl+c to exit `mongodb`.)

Start `mongodb` with authorization:

```
$> mongod --dbpath /home/user1/data --auth
```

Restart `leanote`:
```
revel run github.com/leanote/leanote
```


### Issue: How to update `leanote`?

You can use git pull to fetch the newest version of `leanote`. If you have modified `leanote`, you can fetch(
fetch is recommended) the newest `leanote` to local and merge with your local version.
e.g.
```
git fetch origin master:tmp # fetch the newest version leanote ,alias tmp 
git diff tmp # compare and diff
git merge tmp # merge the newest leanote with your local version
```