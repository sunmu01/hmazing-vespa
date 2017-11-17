import tornado.ioloop
import tornado.web
import requests

class MainHandler(tornado.web.RequestHandler):
    def get(self):
		r = requests.get('http://localhost:8080' + web.ctx.fullpath)
        self.write(r.text)

def make_app():
    return tornado.web.Application([
        (r"/", MainHandler),
    ])

if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    tornado.ioloop.IOLoop.current().start()