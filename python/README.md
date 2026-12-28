# crawlora-epicgames — Epic Games Store API client for Python

Python client for Crawlora's hosted Epic Games Store API. It exposes 23 API endpoints covering store catalog search, offers, editions, add-ons and achievements. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-homepage); the package does not run a browser or scrape
Epic Games Store locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Epic Games Store or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-pricing)

## Install

```sh
python -m pip install crawlora-epicgames
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_epicgames import EpicGamesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with EpicGamesClient(api_key=api_key) as client:
    result_1 = client.search(keywords='Hades', count=5)
    print(result_1)
    result_2 = client.categories(locale='en-US')
    print(result_2)
```

The package also exports `Client` as an alias for `EpicGamesClient`. Operation
methods are available directly in snake_case and through the `epicgames`
group. The async package client is `AsyncEpicGamesClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_epicgames import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(keywords='Hades', count=5)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/examples/python.py) for a complete usage example.

## Supported Epic Games Store API endpoints

This package exposes every route below through direct snake_case methods and the `epicgames` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/epicgames/achievements` | `epicgames-achievements` | List a product's Epic Games Store achievements |
| `GET` | `/epicgames/addons` | `epicgames-addons` | List the add-ons and digital extras of an Epic Games Store namespace |
| `GET` | `/epicgames/bundle/{slug}` | `epicgames-bundle` | Get an Epic Games Store bundle page |
| `GET` | `/epicgames/bundles` | `epicgames-bundles` | List Epic Games Store bundle pages |
| `GET` | `/epicgames/catalog-item` | `epicgames-catalog-item` | Get an Epic Games Store catalogue item |
| `GET` | `/epicgames/categories` | `epicgames-categories` | List the Epic Games Store genre category pages |
| `GET` | `/epicgames/category/{slug}` | `epicgames-category` | Get an Epic Games Store category page |
| `GET` | `/epicgames/country` | `epicgames-country` | Get an Epic Games Store storefront country |
| `GET` | `/epicgames/event/{slug}` | `epicgames-event` | Get an Epic Games Store event page |
| `GET` | `/epicgames/events` | `epicgames-events` | List Epic Games Store event pages |
| `GET` | `/epicgames/external-search` | `epicgames-external-search` | Search the Epic Games Store external game catalogue |
| `GET` | `/epicgames/free-promotions` | `epicgames-free-promotions` | Get Epic Games Store free promotions |
| `GET` | `/epicgames/namespace` | `epicgames-namespace` | Get an Epic Games Store catalogue namespace |
| `GET` | `/epicgames/news` | `epicgames-news` | List Epic Games Store news posts |
| `GET` | `/epicgames/offer` | `epicgames-offer` | Get one Epic Games Store catalogue offer |
| `GET` | `/epicgames/product-config` | `epicgames-product-config` | Get an Epic Games Store product page configuration |
| `GET` | `/epicgames/product/{slug}` | `epicgames-product` | Get an Epic Games Store product page definition |
| `GET` | `/epicgames/ratings` | `epicgames-ratings` | Get a product's Epic Games Store player ratings |
| `GET` | `/epicgames/sale/{slug}` | `epicgames-sale` | Get an Epic Games Store sale page |
| `GET` | `/epicgames/sales` | `epicgames-sales` | Get the Epic Games Store sales and specials page |
| `GET` | `/epicgames/search` | `epicgames-search` | Search the Epic Games Store catalogue |
| `GET` | `/epicgames/sub-items` | `epicgames-sub-items` | List the sub-items of an Epic Games Store offer |
| `GET` | `/epicgames/tags` | `epicgames-tags` | List Epic Games Store tags |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
