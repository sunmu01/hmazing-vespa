#!/usr/bin/env python
import web
import requests
import subprocess
import json
from pydash import find
import md5

urls = (
	"/websh/login", "Login",
	"/websh/refeed", "Refeed",
	"/websh/locmap", "LocMap",
	"/websh/vendors", "Vendors",
)
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()


class Login:
	def POST(self):
		# web.header('Access-Control-Allow-Origin', '*')
		# web.header('Access-Control-Allow-Methods', 'POST')
		# web.header('Access-Control-Allow-Credentials', 'true')
		user = json.loads(web.data())
		if user['username'] != 'hmazing':
			return None
		if user['password'] != 'hmazing':
			return None
		token = md5.new(user['username'] + user['password']).hexdigest()
		return token


class Refeed:
	def GET(self):
		query = web.input(t=None)
		t = query.t
		if t is None:
			return None
		shCmd = './' + str(query.t) + '_sync_feed.sh'
		output = subprocess.call(shCmd, shell=True)
		return output


class LocMap:
	def GET(self):
		arr = None
		with open('/www/html/trees/locmap.json', "r") as f:
			arr = json.load(f)
		f.close()
		if arr is None:
			return None
		query = web.input(name=None)
		if query.name is None:
			return json.dumps(arr)
		res = find(arr, { "name": str(query.name) })
		return json.dumps(res)

	def POST(self):
		arr = json.loads(web.data())
		with open('/www/html/trees/locmap.json', "w") as f:
			json.dump(arr, f)
		f.close()
		return json.dumps(arr)


class Vendors:
	def GET(self):
		arr = None
		with open('/www/html/trees/vendors.json', "r") as f:
			arr = json.load(f)
		f.close()
		if arr is None:
			return None
		query = web.input(title=None)
		if query.title is None:
			return json.dumps(arr)
		res = find(arr, { "title": str(query.title) })
		return json.dumps(res)

	def POST(self):
		arr = json.loads(web.data())
		with open('/www/html/trees/vendors.json', "w") as f:
			json.dump(arr, f)
		f.close()
		return json.dumps(arr)

