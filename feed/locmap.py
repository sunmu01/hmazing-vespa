#!/usr/bin/env python
import web
import requests
import subprocess
import json

urls = (
	"/location-map/get", "ReadJson", 
	"/location-map/post", "WriteJson"
)
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()

class ReadJson:
	def GET(self):
		data = None
		with open('/www/html/trees/location_map.json', "r") as f:
			data = json.load(f)
		f.close()
		return data

class WriteJson:
	def POST(self):
		query = web.input()
		data = query.datas
		with open('/www/html/trees/location_map.json', "w") as f:
			json.dumps(data, f)
		f.close()
		return data

