import json
import random
import requests
from requests.auth import HTTPBasicAuth

class DataParser:

	tree = {}

	def main(self):
		self.parseData()


	def parseData(self):

		basic_url = 'https://akcy.myshopify.com/admin/'
		basic_auth = ('f3a40b28e31d2191884e5a251ee2dd70', 'a38fc90b6236e0b6d30bb01669018409')

		page = 1
		limit = 250
		count = limit

		while limit <= count:

			p = str(page)
			r = requests.get(basic_url + 'collection_listings.json?limit=' + str(limit) + '&page=' + p, auth=basic_auth)
			json_data = json.loads(r.text)
			unparsed_json = json_data["collection_listings"]

			for data in unparsed_json:
				if (data["title"][0] == '>'):
					s = data["title"][1:]
					arrs = s.split('>')
					self.tree = self.dictParse(data["collection_id"], arrs, self.tree)

			count = len(unparsed_json)
			page += 1

		print(json.dumps(self.tree))


	def dictParse(self, cid, arrs, t):
		for a in arrs:
			i = str(a)
			if i not in t:
				t[i] = {}
				t[i]['id'] = cid
				t[i]['name'] = str(a)
				t[i]['children'] = {}
				t[i]['count'] = 0
				t[i]['len'] = 0
				t[i]['checked'] = False
			arrs.remove(a)
			self.dictParse(cid, arrs, t[i]['children'])
		return t


if __name__ == '__main__':
	DataParser().main()
