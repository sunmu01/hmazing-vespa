#!/usr/bin/env python
import web
import requests
import subprocess
import json
from pydash import find

urls = (
	"/websh/refeed", "Refeed",
	"/websh/getlocmap", "GetLocMap",
	"/websh/uplocmap", "UpLocMap"
)
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()

class Refeed:
	def GET(self):
		query = web.input()
		shCmd = './' + str(query.t) + '_sync_feed.sh'
		output = subprocess.call(shCmd, shell=True)
		return output

class GetLocMap:
	def GET(self):
		web.header('Content-Type', 'application/json')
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

class UpLocMap:
	def POST(self):
		# web.header('Access-Control-Allow-Origin', '*')
		# web.header('Access-Control-Allow-Methods', 'POST')
		# web.header('Access-Control-Allow-Credentials', 'true')
		web.header('Content-Type', 'application/json')
		arr = json.loads(web.data())
		with open('/www/html/trees/locmap.json', "w") as f:
			json.dump(arr, f)
		f.close()
		return json.dumps(arr)

