from .category import CategoryParser
from .base import BaseParser
from config import BASE_URL

class DetailParser(BaseParser):
    def __init__(self, category_parser: CategoryParser):
        self.category_parser = category_parser

    def get_category_products(self):
        categories = self.category_parser.get_categories()
        result = {}

        for category_name, category_data in categories.items():
            result[category_name] = {'products': []}
            print(f'[CATEGORY] - {category_name}')

            category_url = BASE_URL + category_data['url']
            category_url = category_url.replace('/ru', '', 1)

            category_soup = self.get_soup(category_url)

            products = category_soup.find('div',
                                          class_='loading-more-product-list').find_all('div', class_='product__item')
            for product in products[:2]:
                title = product.find('p', class_='title__link').get_text(strip=True)
                print(f'\t[TITLE] - {title}')
                href = product.find('div', class_='product__item-img').parent.get('href')
                total_comments = product.find('div', class_='product__item-info--comments').get_text(strip=True)
                price = product.find('span', class_='product__item-price').get_text(strip=True)
                installment_price = product.find('div', class_='installment__price').get_text(strip=True)
                img = product.find('img', class_='img-fluid lazyload')['data-src']

                href = (BASE_URL + href).replace('/ru', '', 1)
                product_soup = self.get_soup(href)

                chars_content = product_soup.find('div', id='characteristics-content')

                chars = {}
                if chars_content is not None:
                    chars_content = chars_content.find_all('tr')
                else:
                    chars_content = []


                for i in chars_content:
                    key, value = [item.get_text(strip=True) for item in i.find_all('td')]
                    chars[key] = value

                result[category_name]['products'].append({
                    'title': title,
                    'href': href,
                    'total_comments': total_comments,
                    'price': price,
                    'installment_price': installment_price,
                    'img': img,
                    'characteristics': chars
                })
        return result