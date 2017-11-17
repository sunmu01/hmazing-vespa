import json
import argparse

class KaggleRawDataParser:

    raw_data_file = None

    def __init__(self):
        parser = argparse.ArgumentParser()
        parser.add_argument("file", help="location of file to be parsed")
        args = parser.parse_args()

        self.raw_data_file = args.file

    def main(self):
        self.parse()

    def parse(self):
        with open(self.raw_data_file, "r") as f:
            unparsed_file = json.load(f)
            unparsed_json = unparsed_file["products"]

        for data in unparsed_json:
            parsed_data = {
                "put": "id:hmazing:product::" + str(data["id"]),
                "fields": {
                    "id": data["id"],
                    "title": data["title"],
                    # "body_html": data["body_html"],
                    "vendor": data["vendor"],
                    "product_type": data["product_type"],
                    "created_at": data["created_at"],
                    "handle": data["handle"],
                    "updated_at": data["updated_at"],
                    "published_at": data["published_at"],
                    "published_scope": data["published_scope"],
                    "tags": data["tags"],
                    "variants": data["variants"]
                }
            }

            print(json.dumps(parsed_data))

        f.close()

if __name__ == '__main__':
    KaggleRawDataParser().main()
