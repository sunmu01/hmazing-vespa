#!/usr/bin/env python
import web
import requests
import subprocess
import json
from pydash import find
import md5

urls = (
	"/webjs/locmap", "LocMap",
	"/webjs/vendors", "Vendors",
)
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()


class LocMap:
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
		return json.dumps(res[0])


class Vendors:
	def GET(self):
		web.header('Content-Type', 'application/json')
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
		return json.dumps(res[0])

