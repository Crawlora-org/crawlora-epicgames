import os

from crawlora_epicgames import EpicGamesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with EpicGamesClient(api_key=api_key) as client:
    search = client.search(keywords='Hades', count=5)
    print('search', search)
    categories = client.categories(locale='en-US')
    print('categories', categories)
