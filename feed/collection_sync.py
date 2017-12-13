import json
import random
import requests
from requests.auth import HTTPBasicAuth

class DataParser:

	tree = {}

	def main(self):
		self.parseData()


	def parseData(self):

		collections = self.getCollections()

		basic_url = 'https://akcy.myshopify.com/admin/'
		basic_auth = ('f3a40b28e31d2191884e5a251ee2dd70', 'a38fc90b6236e0b6d30bb01669018409')

		page = 1
		limit = 250
		count = limit

		arr = []

		while limit <= count:

			p = str(page)
			r = requests.get(basic_url + 'collection_listings.json?limit=' + str(limit) + '&page=' + p, auth=basic_auth)
			json_data = json.loads(r.text)
			unparsed_json = json_data["collection_listings"]

			for data in unparsed_json:

				a = []
				a.append(data["title"])
				tags = a
				if (data["title"][0] == '>'):
					s = data["title"][1:]
					tags = s.split('>')

				img = self.fixImg(data["default_product_image"])
				image = self.fixImg(data["image"])

				sid = str(data["collection_id"])

				parsed_data = {
					"put": "id:hmazing:collection::" + sid,
					"fields": {
						"id": sid,
						"handle": data["handle"],
						"title": data["title"],
						"body_html": data["body_html"],
						"tags": tags,
						"sort_order": data["sort_order"],
						"updated_at": data["updated_at"],
						"published_at": data["published_at"],
						"default_product_image": img,
						"image": image,
						"memo": 0
					}
				}

				if sid in collections:
					collections.remove(sid)

				arr.append(parsed_data)

			count = len(unparsed_json)
			page += 1

		for col in collections:
			remove_data = { "remove": "id:hmazing:collection::" + col }
			arr.append(remove_data)

		print(json.dumps(arr))


	def getCollections(self):
		uri = 'http://localhost:8080/search/?yql=select%20*from%20sources%20collection%20where%20memo=0|all(group(id)each(output(count())));&hits=0'
		res = requests.get(uri)
		datas = res.json()
		collections = []
		try:
			for item in datas["root"]["children"][0]["children"][0]["children"]:
				collections.append(item["value"])
			pass
		except Exception as e:
			# raise
			pass
		else:
			pass
		finally:
			pass
		return collections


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
