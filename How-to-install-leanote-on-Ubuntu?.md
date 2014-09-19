# 1. Install Golang and revel
```bash
cd /tmp
if [ $(arch) = 'x86_64']
    wget https://storage.googleapis.com/golang/go1.3.1.linux-amd64.tar.gz
else
    wget https://storage.googleapis.com/golang/go1.3.1.linux-386.tar.gz
endif
sudo tar -C /usr/local -xzf go*.tar.gz
```

# 2. [Install MongoDB on Ubuntu](http://docs.mongodb.org/manual/tutorial/install-mongodb-on-ubuntu/)
```bash
# 
sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv 7F0CEB10
echo 'deb http://downloads-distro.mongodb.org/repo/ubuntu-upstart dist 10gen' | sudo tee /etc/apt/sources.list.d/mongodb.list
sudo apt-get update
sudo apt-get install -y mongodb-org
```