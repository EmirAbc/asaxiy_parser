import config
import json
from pprint import pprint
from site_parser.category import CategoryParser
from site_parser.detail import DetailParser

def main():
    category_parser = CategoryParser()
    detail_parser = DetailParser(category_parser)

    product = detail_parser.get_category_products()
    pprint(product)
    # categories = category_parser.get_categories()
    # pprint(categories)
    #
    # with open('categories.json', mode='w', encoding='utf-8') as file:
    #     json.dump(categories, file, ensure_ascii=False, indent=4)


main()

