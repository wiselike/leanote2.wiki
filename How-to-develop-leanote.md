## Install golang

Install golang and set the `GOPATH` environment variable

## Install revel
```
$> go get github.com/revel/revel
$> go get github.com/revel/cmd/revel
```

## Get leanote
```
$> go get github.com/leanote/leanote/app
```

## Build/Run leanote via revel

Firstly, you should rename app.conf-default and routes-default.
```
$> cd PATH_TO_LEANOTE
$> cp conf/app.conf-default conf/app.conf
$> cp conf/routes-default conf/routes
```

Now you can modify the leanote source and build/run using `revel`

```
$> revel run github.com/leanote/leanote
```

## Develop leanote with eclipse

Firstly, you should install `goclipse plugin`.

Leanote is already a eclipse project, just import it to eclipse to modify it.

Tips: you may make a link leanote/src to leanote/app. The folder src is goclipse's default source code directory. 