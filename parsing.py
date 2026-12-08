import requests
from bs4 import BeautifulSoup as BS

URL = 'https://quotes.toscrape.com/'
HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}


def get_html(url, params=None):
    return requests.get(url, headers=HEADERS, params=params)


def get_data(html):
    bs = BS(html, features='html.parser')
    items = bs.find_all('span', class_='text')
    quotes_list = []

    for item in items:
        quote = item.get_text(strip=True)
        if quote:
            quotes_list.append({
                'quote': quote,
            })

    return quotes_list


def parsing_quotes():
    response = get_html(URL)
    if response.status_code == 200:
        return get_data(response.text)

if __name__ == '__main__':
    print(parsing_quotes())
    