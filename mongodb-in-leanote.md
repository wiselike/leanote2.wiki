# Install mongodb

see http://www.mongodb.org to install mongodb first.

# export initial data to mongodb

```
$> mongod

open another terminal and 

$> mongorestore -h localhost -d leanote --directoryperdb path_to_leante/mongodb_backup/leanote_install_data
```

# set user and password

```
$> mongo
> show dbs;
> use leanote;
> db.addUser("root", "root123");
> db.auth("root", "root123");
```

# config app/app.conf
put the mongodb configuration into app/app.conf