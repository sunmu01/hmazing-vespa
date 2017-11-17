import json
import random
import requests
from requests.auth import HTTPBasicAuth

class DataParser:

	basic_url = 'https://akcy.myshopify.com/admin/'
	basic_auth = ('f3a40b28e31d2191884e5a251ee2dd70', 'a38fc90b6236e0b6d30bb01669018409')

	def main(self):
		self.parseData()


	def parseData(self):

		collects = self.getCollects()

		res = self.fetchData('products/count.json')
		json_count = json.loads(res.text)
		count = json_count["count"]

		limit = 250
		l = str(limit)
		pages = count / limit + 1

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
					specification.append(item["title"])
					price.append(int(float(item["price"]) * 100))

				price_min = min(price)
				price_max = max(price)

				origin = ''
				produce = ''
				tags = data["tags"].split(', ')

				for tag in tags:
					if (tag.find('origin@') == 0):
						origin = tag
					if (tag.find('produce@') == 0):
						produce = tag

				image = self.fixImg(data["image"])
				images = []
				for img in data["images"]:
					img = self.fixImg(img)
					images.append(img)

				collections_id = []
				if data["id"] in collects:
					collections_id = collects[data["id"]]

				pid = str(data["id"])

				lls = ['N31.563910;E147.154312','N33.718234;E150.363181','N33.727111;E150.371124','N33.848588;W151.209834','N33.851702;W151.216968','N34.671264;E150.863657','N35.304724;E148.662905','N36.817685;E175.699196','N36.828611;W175.790222','N37.750000;W145.116667',
				'N37.759859;E145.128708','N37.765015;E145.133858','N37.770104;E145.143299','N37.773700;W145.145187','N37.774785;W145.137978','N37.819616;E144.968119','N38.330766;E144.695692','N39.927193;E175.053218','N41.330162;W174.865694','N42.734358;W147.439506',
				'N42.734358;E147.501315','N42.735258;E147.438000','N43.999792;E170.463352','N33.999000;W172.463000','N37.401000;W121.996000','N32.734328;E117.501315','N40.735258;E104.438000','N37.999792;E109.463352','N39.999000;W112.463000','N41.401000;W121.006000']
				latlng = random.sample(lls, 2)
				origin = latlng[0]
				produce = latlng[1]

				parsed_data = {
					"put": "id:hmazing:product::" + pid,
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

				print(json.dumps(parsed_data))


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
