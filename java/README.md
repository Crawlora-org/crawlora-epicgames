# Crawlora Epic Games Store API client for Java

The official Java client for Crawlora's hosted Epic Games Store API. It exposes 23 endpoints covering store catalog search, offers, editions, add-ons and achievements. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-epicgames</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-console) to get an API key.

```java
import net.crawlora.epicgames.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("keywords", "Hades"), Map.entry("count", 5)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Epic Games Store API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-epicgames/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-epicgames)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-java-api-docs)
