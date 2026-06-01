import requests
import bs4

class BaseParser:
    @staticmethod
    def get_soup(url) -> bs4.BeautifulSoup:
        response = requests.get(url)
        response.raise_for_status()
        return bs4.BeautifulSoup(response.text, 'html.parser')
