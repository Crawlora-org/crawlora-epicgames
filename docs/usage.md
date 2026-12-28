# Epic Games Store API endpoint reference and client usage

This reference lists all 23 public Epic Games Store API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/epicgames`, `crawlora-epicgames`, and `crawlora-epicgames` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Epic Games Store locally; Crawlora is independent from and not endorsed by Epic Games Store or its owners.

The package tracks the public API contract revision `6173d79ccc431ffcfb76db944da2003093bd9899` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `epicgames`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `achievements` | `achievements` | `epicgames.achievements` | `GET /epicgames/achievements` | `namespace` (query, required), `locale` (query, optional) | List a product's Epic Games Store achievements |
| `addons` | `addons` | `epicgames.addons` | `GET /epicgames/addons` | `namespace` (query, required), `categories` (query, optional), `sortBy` (query, optional; values: `releaseDate`, `title`, `currentPrice`, `creationDate`, `effectiveDate`, `viewableDate`, `lastModifiedDate`), `sortDir` (query, optional; values: `ASC`, `DESC`), `count` (query, optional), `country` (query, optional), `locale` (query, optional) | List the add-ons and digital extras of an Epic Games Store namespace |
| `bundle` | `bundle` | `epicgames.bundle` | `GET /epicgames/bundle/{slug}` | `slug` (path, required), `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | Get an Epic Games Store bundle page |
| `bundles` | `bundles` | `epicgames.bundles` | `GET /epicgames/bundles` | `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | List Epic Games Store bundle pages |
| `catalogItem` | `catalog_item` | `epicgames.catalog_item` | `GET /epicgames/catalog-item` | `namespace` (query, required), `id` (query, required), `locale` (query, optional) | Get an Epic Games Store catalogue item |
| `categories` | `categories` | `epicgames.categories` | `GET /epicgames/categories` | `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | List the Epic Games Store genre category pages |
| `category` | `category` | `epicgames.category` | `GET /epicgames/category/{slug}` | `slug` (path, required), `locale` (query, optional) | Get an Epic Games Store category page |
| `country` | `country` | `epicgames.country` | `GET /epicgames/country` | `country` (query, required), `currency` (query, optional) | Get an Epic Games Store storefront country |
| `event` | `event` | `epicgames.event` | `GET /epicgames/event/{slug}` | `slug` (path, required), `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | Get an Epic Games Store event page |
| `events` | `events` | `epicgames.events` | `GET /epicgames/events` | `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | List Epic Games Store event pages |
| `externalSearch` | `external_search` | `epicgames.external_search` | `GET /epicgames/external-search` | `keyword` (query, required), `start` (query, optional), `count` (query, optional) | Search the Epic Games Store external game catalogue |
| `freePromotions` | `free_promotions` | `epicgames.free_promotions` | `GET /epicgames/free-promotions` | `locale` (query, optional), `country` (query, optional) | Get Epic Games Store free promotions |
| `namespace` | `namespace` | `epicgames.namespace` | `GET /epicgames/namespace` | `namespace` (query, required) | Get an Epic Games Store catalogue namespace |
| `news` | `news` | `epicgames.news` | `GET /epicgames/news` | `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`), `category` (query, optional; values: `Launcher`, `News`, `fortnite`), `count` (query, optional), `start` (query, optional) | List Epic Games Store news posts |
| `offer` | `offer` | `epicgames.offer` | `GET /epicgames/offer` | `namespace` (query, required), `id` (query, required), `country` (query, optional), `locale` (query, optional) | Get one Epic Games Store catalogue offer |
| `product` | `product` | `epicgames.product` | `GET /epicgames/product/{slug}` | `slug` (path, required), `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | Get an Epic Games Store product page definition |
| `productConfig` | `product_config` | `epicgames.product_config` | `GET /epicgames/product-config` | `namespace` (query, required), `locale` (query, optional) | Get an Epic Games Store product page configuration |
| `ratings` | `ratings` | `epicgames.ratings` | `GET /epicgames/ratings` | `namespace` (query, required), `locale` (query, optional) | Get a product's Epic Games Store player ratings |
| `sale` | `sale` | `epicgames.sale` | `GET /epicgames/sale/{slug}` | `slug` (path, required), `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | Get an Epic Games Store sale page |
| `sales` | `sales` | `epicgames.sales` | `GET /epicgames/sales` | `locale` (query, optional; values: `ar`, `de`, `en-US`, `es-ES`, `es-MX`, `fr`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `zh-CN`, `zh-Hant`) | Get the Epic Games Store sales and specials page |
| `search` | `search` | `epicgames.search` | `GET /epicgames/search` | `keywords` (query, optional), `category` (query, optional), `tag` (query, optional), `namespace` (query, optional), `sortBy` (query, optional; values: `releaseDate`, `title`, `currentPrice`, `creationDate`, `effectiveDate`, `viewableDate`, `lastModifiedDate`), `sortDir` (query, optional; values: `ASC`, `DESC`), `onSale` (query, optional), `freeGame` (query, optional), `count` (query, optional), `start` (query, optional), `country` (query, optional), `allowCountries` (query, optional), `locale` (query, optional), `offerType` (query, optional; values: `BASE_GAME`, `ADD_ON`, `DLC`, `EDITION`, `BUNDLE`, `DYNAMIC_BUNDLE`, `VIRTUAL_CURRENCY`, `OTHERS`), `comingSoon` (query, optional), `priceRange` (query, optional), `itemNs` (query, optional), `releaseDate` (query, optional), `effectiveDate` (query, optional) | Search the Epic Games Store catalogue |
| `subItems` | `sub_items` | `epicgames.sub_items` | `GET /epicgames/sub-items` | `namespace` (query, required), `id` (query, required), `locale` (query, optional) | List the sub-items of an Epic Games Store offer |
| `tags` | `tags` | `epicgames.tags` | `GET /epicgames/tags` | `group` (query, optional), `namespace` (query, optional), `locale` (query, optional), `sortBy` (query, optional; values: `referenceCount`, `name`), `sortDir` (query, optional; values: `ASC`, `DESC`), `start` (query, optional), `count` (query, optional) | List Epic Games Store tags |

## Client forms

- JavaScript: import `EpicGamesClient` (also exported as `Client`) from `@crawlora-org/epicgames`; use `new EpicGamesClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `EpicGamesClient` (also exported as `Client`) from `crawlora_epicgames`; use `with EpicGamesClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncEpicGamesClient`, used with `async with` and `await`.
- Rust: add `crawlora-epicgames` with Cargo; import `Client` and the generated operation parameter struct, then call `client.epicgames.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
