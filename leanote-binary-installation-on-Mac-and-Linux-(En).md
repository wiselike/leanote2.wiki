**This tutorial explains doing a *binary* installation on Mac and Linux systems.**

If you wish to experience the new feature sooner or help develop `leanote`, please try using the source distribution. 

- For **source** installation on Mac and Linux, see [here](https://github.com/leanote/leanote/wiki/Leanote-source-installation-on-Mac-and-Linux-(En)).
- For **binary** installation on Windows, see [here](https://github.com/leanote/leanote/wiki/leanote-binary-installation-on-Windows-(En)).
- For **source** installation on Windows, see [here](https://github.com/leanote/leanote/wiki/leanote-source-installation-on-Windows-(En)).

----------------
# Installation Overiew:

1. Download the binary file of `leanote`.
2. Install the database -- `mongodb`.
3. Import initial data to `mongodb`.
4. Configure `leanote`.
5. Run `leanote`.

----------------------
## 1. Download the binary file of `leanote`

Choose and download the binary file corresponding to your system from [here](http://leanote.org/#download).

Suppose it is saved in the `/home/user1` folder, extract the `.zip` file there using:
```
$> cd /home/user1
$> unzip master.zip
```

This will create a `leanote` directory under `/home/user1`. 

---------------------
## 2. Install the database -- `mongodb`

### 2.1 Download `mongodb` and configure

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
editing your `~/bash_profile` or `/etc/profile`:
```
sudo vim /etc/profile
```

Here I'm using the `vim` editor, feel free to use whatever text editor you prefer (e.g. `nano`). Add the following line to the file, and remember to replace with you own username and version strings:
```
export PATH=$PATH:/home/user1/mongodb-linux-x86_64-2.6.4/bin
```

To make your modification take effect:
```
$> source /etc/profile
```

### 2.2 Test `mongodb` installation

To verify the installation of `mongodb`, make a new folder (e.g. `data`) under `/home/user1` to store data:
```
$> mkdir /home/user1/data
```

Then start the `mongodb` database server. You might want it to run in the background, so append `&` to the end: 
```
$> mongod --dbpath /home/user1/data &
```

Now `mongodb` is up and running, you can open a new terminal (or in the same terminal session if you have `mongod` run in the background) and launch it:
```
$> mongo
> show dbs
```

Should no error pops up, your `mongodb` installation is complete, let's import initial data to `mongodb`.

-------------
## 3. Import initial `leanote` data

`leanote`'s initial data is stored in `/home/user1/gopackage/src/github.com/leanote/leanote/mongodb_backup/leanote_install_data`

Open a terminal and paste in the following command to import initial data. Note the difference between the version 2 and 3 of `mongodb`:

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

-------------
## 4. Configure `leanote`

The configuration of `leanote` is controlled by this file: `/home/user1/gopackage/src/github.com/leanote/leanote/conf/app.conf`.

One setting that you are **strongly suggested** to modify is `app.secret`, please change arbitrary number of digits of the string to something different, but keeping the string length unchanged. This is to avoid potential security issues.

Other optional changes you can make includes `db.username`, `db.password` (more on these in the Trouble Shooting section) and etc..

-------------
## 5.  Run `leanote`

If you have successfully come to this stage, there is just one more step to go:

```
$> cd /home/user1/leanote/bin
$> bash run.sh
```

If you see a message similar to this, `leanote` has started successfully:
```
...
TRACE 2013/06/06 15:01:27 watcher.go:72: Watching: /home/user1/leanote/bin/src/github.com/leanote/leanote/conf/routes
Go to /@tests to run the tests.
Listening on :9000...
```

Congratulations, now fire up you browser and enter `http://localhost:9000` into the address bar. Voilà! Welcome to `leanote` and happy note-taking!


-------------
## 6. [Trouble shooting](https://github.com/leanote/leanote/wiki/Leanote-QA-English#here-is-a-list-of-faq-regarding-the-installationconfiguration-of-leanote-for-user-manual-please-go-to-leanote-usage-manual)

