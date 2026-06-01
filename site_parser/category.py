import config
from .base import BaseParser
import bs4
from config import BASE_URL

class CategoryParser(BaseParser):
    def get_categories(self):
        result = {}

        soup = self.get_soup(BASE_URL)

        wrapper = soup.find('div', class_='mega__menu')
        main_menu_items = wrapper.find('ul', class_='mega__menu-list').find_all('a')

        for main_item in main_menu_items:
            main_name = main_item.get_text(strip=True)
            main_href = main_item.get('href')
            main_data_id = main_item.get('data-id')

            result[main_name] = {
                'url': main_href,
                'items': {}
            }

            item_subcategories = wrapper.find('div', {'data-id': main_data_id}).find_all('div', class_='mega__menu-item')
            for subcategory in item_subcategories:
                subcategory_name = subcategory.find('a', class_='menu__item-title').get_text(strip=True)
                subcategory_url = subcategory.find('a', class_='menu__item-title').get('href')

                result[main_name]['items'][subcategory_name] = {
                    'url': subcategory_url,
                    'items': []
                }

                subcategory_items = subcategory.find('div', class_='mega__menu-item-inner').find_all('a')
                for item in subcategory_items:
                    if item.attrs['href'] == 'javascript:void(0)':
                        continue
                    result[main_name]['items'][subcategory_name]['items'].append({
                        'name': item.get_text(strip=True),
                        'url': item.get('href')
                    })

        return result