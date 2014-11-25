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

