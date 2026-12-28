# @crawlora-org/epicgames — Epic Games Store API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Epic Games Store API.
It exposes 23 API endpoints for store catalog search, offers, editions, add-ons and achievements through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-homepage). It does not run a browser or scrape Epic Games Store locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Epic Games Store or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-pricing)

## Install

```sh
npm install @crawlora-org/epicgames
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { EpicGamesClient } from "@crawlora-org/epicgames";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new EpicGamesClient({ apiKey });
const result1 = await client.search({ keywords: "Hades", count: 5 });
console.log(result1);
const result2 = await client.categories({ locale: "en-US" });
console.log(result2);
```

The client also exports `Client` as an alias for `EpicGamesClient`. Operation
methods are available directly in camelCase and through the `epicgames`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Epic Games Store API endpoints

This package exposes each route below as a direct method and through the `epicgames` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
