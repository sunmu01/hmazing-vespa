## installation

```
$ pip install web.py
$ pip install pydash
$ pip install gunicorn
$ pip install supervisor
```

## supervisor configuration

```
$ echo_supervisord_conf > /etc/supervisord.conf
$ vi /etc/supervisord.conf

------------------------------------------
# add to the end of /etc/supervisord.conf
[include]
files = /etc/supervisor/*.conf
------------------------------------------

$ cd /etc
$ mkdir supervisor
$ cp /home/hmazing/git-repos/hmazing-vespa/feed/websh.conf /etc/supervisor/websh.conf

$ cd /var/log
$ mkdir supervisor

$ supervisord -c /etc/supervisord.conf
$ supervisorctl reload
$ supervisorctl status
$ supervisorctl help
```

## nginx configuration

```
# add this to /etc/nginx/conf.d/vespa.conf
# 8000 port is defined in /etc/supervisor/websh.conf

--------------------------------------------------------------------
location /refeed/ {
	proxy_pass	http://localhost:8000;
	proxy_set_header	Host $host;
	proxy_set_header	X-Real-IP $remote_addr;
	proxy_set_header	X-Forwarded-For $proxy_add_x_forwarded_for;
}
--------------------------------------------------------------------

# now the full nginx server config is:

--------------------------------------------------------------------
server {
    listen      80;
    listen      443 ssl;
    server_name sea.hmazing.com;
    root        /www/html/;

    ssl on;
    ssl_certificate     /root/keys/private.crt;
    ssl_certificate_key /root/keys/private.key;

    location / {
        try_files       $uri $uri/ /index.html;
    }

    location /tools/ {
        try_files       $uri $uri/ /tools/;
    }

    location /websh/ {
        proxy_pass      http://localhost:8000;
        #proxy_set_header       Host $host;
        #proxy_set_header       X-Real-IP $remote_addr;
        #proxy_set_header       X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /trees/ {
        add_header      Access-Control-Allow-Origin *;
        add_header      Access-Control-Allow-Methods "POST, GET, OPTIONS";
        add_header      Access-Control-Allow-Headers "Origin, Authorization, Accept";
        add_header      Access-Control-Allow-Credentials true;
    }

    location /search/ {
        add_header      Access-Control-Allow-Origin *;
        add_header      Access-Control-Allow-Methods "POST, GET, OPTIONS";
        add_header      Access-Control-Allow-Headers "Origin, Authorization, Accept";
        add_header      Access-Control-Allow-Credentials true;
        proxy_pass      http://localhost:8080;
    }

    location /document/ {
        add_header      Access-Control-Allow-Origin *;
        add_header      Access-Control-Allow-Methods "POST, GET, OPTIONS";
        add_header      Access-Control-Allow-Headers "Origin, Authorization, Accept";
        add_header      Access-Control-Allow-Credentials true;
        proxy_pass      http://localhost:8080;
    }
}
--------------------------------------------------------------------
```