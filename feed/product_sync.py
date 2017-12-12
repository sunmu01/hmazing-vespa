from decimal import Decimal
import random
import json
import requests
from requests.auth import HTTPBasicAuth
from pydash import find

class DataParser:

	basic_url = 'https://akcy.myshopify.com/admin/'
	basic_auth = ('f3a40b28e31d2191884e5a251ee2dd70', 'a38fc90b6236e0b6d30bb01669018409')

	def main(self):
		self.parseData()


	def parseData(self):

		collects = self.getCollects()

		locmaps = self.getLocMaps()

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

				origin_place = None
				produce_place = None
				origin = None
				produce = None
				tags = data["tags"].split(', ')
				for tag in tags:
					o_flag = tag.find('origin@')
					if o_flag == 0:
						origin_place = tag[7:]
					p_flag = tag.find('produce@')
					if p_flag == 0:
						produce_place = tag[8:]

				if origin_place is not None:
					origin_res = self.findInArr(origin_place, locmaps)
					if origin_res is not None:
						origin = origin_res["ll"]

				if produce_place is not None:
					produce_res = self.findInArr(produce_place, locmaps)
					if produce_res is not None:
						produce = produce_res["ll"]

				if origin is None:
					origin = 'N34.090364;W117.940314'
					produce_place = 'Hmazing'

				# if origin_place is None:
					# origin_place = 'Hmazing'

				if produce is None:
					produce = 'N34.090364;W117.940314'
					produce_place = 'Hmazing'

				# if produce_place is None:
					# produce_place = 'Hmazing'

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
						"origin_place": origin_place,
						"produce_place": produce_place,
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


	def getLocMaps(self):
		json_data = requests.get('https://sea.hmazing.com/trees/locmap.json')
		res = json_data.json()
		return res


	def findInArr(self, name, arr):
		for a in arr:
			if a["name"] == name:
				return a
		return None


	def fixImg(self, image):
		if image is not None:
			image = image["src"]
			if image is not None:
				pos = image.index('?v=')
				if (pos > 0):
					image = image[0:pos]
		return image


if __name__ == '__main__':
	DataParser().main()
