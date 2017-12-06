#!/usr/bin/env python
import web
import requests
import subprocess

urls = ("/refeed/index", "refeed")
app = web.application(urls, globals())
wsgiapp = app.wsgifunc()

class refeed:
	def GET(self):
		# web.header('Access-Control-Allow-Origin', '*')
		# web.header('Access-Control-Allow-Credentials', 'true')
		query = web.input()
		shCmd = './' + str(query.t) + '_sync_feed.sh'
		output = subprocess.call(shCmd, shell=True)
		return output
