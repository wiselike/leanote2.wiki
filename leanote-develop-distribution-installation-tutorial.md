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

