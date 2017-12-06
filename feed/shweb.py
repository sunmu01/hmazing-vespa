#!/usr/bin/env python
import web
import requests
import subprocess
import json

urls = (
	"/shweb/refeed", "Refeed",
	"/shweb/getlocmap", "GetLocMap",
	"/shweb/uplocmap", "UpLocMap"
)
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()

class Refeed:
	def GET(self):
		# web.header('Access-Control-Allow-Origin', '*')
		# web.header('Access-Control-Allow-Credentials', 'true')
		query = web.input()
		shCmd = './' + str(query.t) + '_sync_feed.sh'
		output = subprocess.call(shCmd, shell=True)
		return output

class GetLocMap:
	def GET(self):
		data = None
		with open('/www/html/trees/locmap.json', "r") as f:
			data = json.load(f)
		f.close()
		return json.dumps(data)

class UpLocMap:
	def POST(self):
		query = web.input()
		data = query.datas
		with open('/www/html/trees/locmap.json', "w") as f:
			json.dumps(data, f)
		f.close()
		return 0

