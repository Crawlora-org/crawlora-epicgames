# Crawlora Epic Games Store API client for Ruby (`crawlora-epicgames`)

This Ruby gem calls Crawlora's hosted Epic Games Store API at `https://api.crawlora.net/api/v1`. It exposes 23 endpoints covering store catalog search, offers, editions, add-ons and achievements; it does not call or scrape Epic Games Store directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-pricing)

## Install

```ruby
gem "crawlora-epicgames"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/epicgames"

client = Crawlora::Epicgames::Client.new
result = client.request("epicgames-search", JSON.parse("{\"keywords\": \"Hades\", \"count\": 5}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 23 API operations.

```ruby
client = Crawlora::Epicgames::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Epic Games Store API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-epicgames) for account setup, the API operation reference, and release history.
