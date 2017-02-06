# Run leanote by docker
## Use binary installation
It is simple to use binary distribution to start leanote on a linux computer with docker installed.

Create a new folder called ```leanote``` and create two files as below; ```Dockerfile``` and ```docker-compose.yml```
- ```Dockerfile``` for the standalone leanote server
  ```yml
  FROM alpine:3.3
  RUN apk --update add curl && \
      curl -L http://sourceforge.net/projects/leanote-bin/files/2.3/leanote-linux-amd64-v2.3.bin.tar.gz/download >> \
      /usr/local/leanote-linux-amd64.bin.tar.gz && \
      apk del --purge curl && \
      rm -rf /var/cache/apk/*

  RUN tar -xzvf /usr/local/leanote-linux-amd64.bin.tar.gz -C /usr/local
  RUN chmod +x /usr/local/leanote/bin/run.sh
  RUN hash=$(< /dev/urandom tr -dc A-Za-z0-9 | head -c${1:-64};echo;); \
      sed -i "s/app.secret=.*$/app.secret=$hash #/" /usr/local/leanote/conf/app.conf; \
      sed -i "s/db.host=.*$/db.host=db/" /usr/local/leanote/conf/app.conf; \
      sed -i "s/site.url=.*$/site.url=\${SITE_URL} /" /usr/local/leanote/conf/app.conf;

  EXPOSE 9000
  WORKDIR  /usr/local/leanote/bin
  ENTRYPOINT ["sh", "run.sh"]
  ```
- ```docker-compose.yml``` file for leanote server and MongoDB
  ```yml
  version: '2'

  services:
    db:
      restart: always
      image: mongo:3.2.3
      volumes:
        - leanote_data:/data/db

    server:
      environment:
        - SITE_URL="http://localhost:9000"
      depends_on:
        - db
      restart: always
      build: .
      ports:
       - "localhost:9000:9000"
      links:
        - db:mongodb
  volumes:
      leanote_data:
  ```

Now from within that folder simply run:
```
docker-compose build
docker-compose up -d
```

Then browse to [http://localhost:9000](http://localhost:9000)

If you proxy leanote with nginx later, change ```SITE_URL="http://localhost:9000"``` to reflect your external url.

## Use source installation
TBD