from decimal import Decimal
import random
import json
import requests
from requests.auth import HTTPBasicAuth

class DataParser:

	basic_url = 'https://akcy.myshopify.com/admin/'
	basic_auth = ('f3a40b28e31d2191884e5a251ee2dd70', 'a38fc90b6236e0b6d30bb01669018409')

	def main(self):
		self.parseData()


	def parseData(self):

		products = self.getProducts()

		collects = self.getCollects()

		res = self.fetchData('products/count.json')
		json_count = json.loads(res.text)
		count = json_count["count"]

		limit = 250
		l = str(limit)
		pages = count / limit + 1

		arr = []

		for page in range(pages):

			p = str(page + 1)
			r = self.fetchData('products.json?limit=' + l + '&page=' + p)
			json_data = json.loads(r.text)
			unparsed_json = json_data["products"]

			for data in unparsed_json:

				inventory = 0
				specification = []
				price = []
				price_min = 0
				price_max = 0

				for item in data["variants"]:
					inventory += int(item["inventory_quantity"])
					spec = str(item["title"])
					if spec != "Default Title":
						specification.append(spec)
					price.append(int(float(item["price"]) * 100))

				price_min = min(price)
				price_max = max(price)

				origin = ''
				produce = ''
				tags = data["tags"].split(', ')
				for tag in tags:
					if (tag.find('origin@') == 0):
						origin = tag[7:]
					if (tag.find('produce@') == 0):
						produce = tag[8:]
				if origin == '':
					origin = 'N39.804172;E116.511881'
				if produce == '':
					produce = 'N39.804172;E116.511881'
				origin = self.genRandomLL()
				produce = self.genRandomLL()

				image = self.fixImg(data["image"])
				images = []
				for img in data["images"]:
					img = self.fixImg(img)
					images.append(img)

				collections_id = []
				if data["id"] in collects:
					collections_id = collects[data["id"]]

				pid = str(data["id"])

				method = "put"
				if pid in products:
					method = "update"
				if data["published_at"] is None:
					method = "remove"

				parsed_data = {
					method: "id:hmazing:product::" + pid,
					"fields": {
						"id": pid,
						"title": data["title"],
						"vendor": data["vendor"],
						"product_type": data["product_type"],
						"handle": data["handle"],
						"collections_id": collections_id,
						"tags": tags,
						"origin": origin,
						"produce": produce,
						"inventory": inventory,
						"specification": specification,
						"price": price,
						"price_min": price_min,
						"price_max": price_max,
						"updated_at": data["updated_at"],
						"created_at": data["created_at"],
						"published_at": data["published_at"],
						"image": image,
						"images": images
					}
				}

				arr.append(parsed_data)

		print(json.dumps(arr))


	def getCollects(self):
		
		unions = {}

		res = self.fetchData('collects/count.json')
		json_count = json.loads(res.text)
		count = json_count["count"]

		limit = 250
		l = str(limit)
		pages = count / limit + 1

		for page in range(pages):

			p = str(page + 1)
			resp = self.fetchData('collects.json?limit=' + l + '&page=' + p)
			collects = json.loads(resp.text)

			for col in collects["collects"]:
				cpid = col["product_id"]
				if cpid not in unions:
					unions[cpid] = []
				else:
					unions[cpid].append(col["collection_id"])

		return unions


	def fetchData(self, uri):
		res = requests.get(self.basic_url + str(uri), auth=self.basic_auth)
		return res


	def getProducts(self):
		uri = 'http://localhost:8080/search/?yql=select%20*from%20sources%20product%20where%20price_min>-1|all(group(id)each(output(count())));&hits=0'
		res = requests.get(uri)
		datas = json.loads(res.text)
		products = []
		try:
			for item in datas["root"]["children"][0]["children"][0]["children"]:
				products.append(item["value"])
			pass
		except Exception as e:
			# raise
			pass
		else:
			pass
		finally:
			pass
		return products


	def fixImg(self, image):
		if image is not None:
			image = image["src"]
			if image is not None:
				pos = image.index('?v=')
				if (pos > 0):
					image = image[0:pos]
		return image


	def genRandomLL(self):
		ns = random.choice(['N','S'])
		ew = random.choice(['E','W'])
		lng = Decimal(random.uniform(0,80)).quantize(Decimal('0.000000'))
		lat = Decimal(random.uniform(0,180)).quantize(Decimal('0.000000'))
		ll = str(ns) + str(lng) + ';' + str(ew) + str(lat)
		return ll


if __name__ == '__main__':
	DataParser().main()
