const express = require('express')
const request = require('request')
const cors = require('cors')
const app = express()

app.use(cors())

app.get('/', function (req, res) {
	var pos = {
		ll: 'N37.819616;W144.968119',
		radius: '19970km'
	}
	var uri = 'http://localhost:8080/search/?query=A&pos.ll='+pos.ll+'&pos.radius='+pos.radius
	request(uri, function (error, response, body) {
		res.send(JSON.parse(body))
	})
})

app.get('/search', function (req, res) {
	console.log(req.originalUrl) // '/admin/new'
	console.log(req.baseUrl) // '/admin'
	console.log(req.path) // '/new'
	var uri = 'http://localhost:8080' + req.originalUrl
	request(uri, function (error, response, body) {
		res.send(JSON.parse(body))
	})
})

app.listen(3000, function () {
  console.log('Listening at http://localhost:3000')
})