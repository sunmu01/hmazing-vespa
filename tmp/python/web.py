#!/usr/bin/env python
import web
import requests

urls = ("/.*", "server")
app = web.application(urls, globals())

class server:
	def GET(self):
		web.header('Access-Control-Allow-Origin', '*')
		web.header('Access-Control-Allow-Credentials', 'true')
		r = requests.get('http://localhost:8080' + web.ctx.fullpath)
		return r.text

if __name__ == "__main__":
	web.wsgi.runwsgi = lambda func,addr=None: web.wsgi.runfcgi(func, addr)
	app.run()
