import json
import requests

class DataSyncer:

	def main(self):
		self.syncData()

	def syncData(self):
		try:
			vendors = self.getVendors()
			uri = 'http://localhost:8080/search/?hits=0&yql=select%20*from%20sources%20product%20where%20price_min>-1|all(group(vendor)each(output(count())));'
			res = requests.get(uri)
			jsons = res.json()
			arr = []
			unparsed_data = jsons["root"]["children"][0]["children"][0]["children"]
			for d in unparsed_data:
				count = d["fields"]["count()"]
				title = str(d["value"])
				parsed_data = {
					"put": "id:hmazing:vendor::" + title,
					"fields": {
						"id": title,
						"title": title,
						"description": None,
						"image": None,
						"products_count": count
					}

				}
				if title not in vendors:
					arr.append(parsed_data)
			print(json.dumps(arr))
			pass
		except Exception as e:
			raise
			# pass
		else:
			pass
		finally:
			pass

	def getVendors(self):
		uri = 'http://localhost:8080/search/?yql=select%20*from%20sources%20vendor%20where%20products_count>-1|all(group(id)each(output(count())));&hits=0'
		res = requests.get(uri)
		datas = res.json()
		vendors = []
		try:
			for item in datas["root"]["children"][0]["children"][0]["children"]:
				vendors.append(item["value"])
			pass
		except Exception as e:
			# raise
			pass
		else:
			pass
		finally:
			pass
		return vendors

if __name__ == '__main__':
	DataSyncer().main()
