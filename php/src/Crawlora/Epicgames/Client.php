<?php

declare(strict_types=1);

namespace Crawlora\Epicgames;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'epicgames';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 23;
    public const OPERATION_IDS = ["epicgames-achievements", "epicgames-addons", "epicgames-bundle", "epicgames-bundles", "epicgames-catalog-item", "epicgames-categories", "epicgames-category", "epicgames-country", "epicgames-event", "epicgames-events", "epicgames-external-search", "epicgames-free-promotions", "epicgames-namespace", "epicgames-news", "epicgames-offer", "epicgames-product", "epicgames-product-config", "epicgames-ratings", "epicgames-sale", "epicgames-sales", "epicgames-search", "epicgames-sub-items", "epicgames-tags"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"epicgames-achievements": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-achievements", "method": "GET", "params": [{"description": "Catalogue namespace (the product's sandbox id)", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/achievements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-addons": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-addons", "method": "GET", "params": [{"description": "Catalogue namespace whose add-ons to list", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "fn"}, {"default": "addons|digitalextras", "description": "Store category path or a pipe-separated list", "in": "query", "name": "categories", "type": "string"}, {"default": "releaseDate", "description": "Sort field", "enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"default": 20, "description": "Page size, 1 to 40", "in": "query", "maximum": 40, "minimum": 1, "name": "count", "type": "integer"}, {"default": "US", "description": "Two-letter storefront country whose prices are returned", "in": "query", "name": "country", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/addons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-bundle": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-bundle", "method": "GET", "params": [{"description": "Bundle page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "high-on-life-franchise-bundle"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/bundle/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-bundles": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-bundles", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/bundles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-catalog-item": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-catalog-item", "method": "GET", "params": [{"description": "Catalogue namespace", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"description": "Catalogue item id (items[].id of an epicgames-search element)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "e5f19442ad29489c8a6e055dd2b6bbb1"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/catalog-item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-categories": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-categories", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-category": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-category", "method": "GET", "params": [{"description": "Category slug from epicgames-categories", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "action-games"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-country": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-country", "method": "GET", "params": [{"description": "Two-letter storefront country code", "in": "query", "name": "country", "required": true, "type": "string", "x-example": "JP"}, {"description": "Three-letter currency code whose decimals and symbol to include", "in": "query", "name": "currency", "type": "string", "x-example": "JPY"}], "path": "/epicgames/country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "required": true, "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-event": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-event", "method": "GET", "params": [{"description": "Event page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "the-game-awards"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/event/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-events": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-events", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-external-search": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-external-search", "method": "GET", "params": [{"description": "Search text over external game titles", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "civ"}, {"default": 0, "description": "Zero-based offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": 20, "description": "Page size, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}], "path": "/epicgames/external-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "epicgames-free-promotions": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-free-promotions", "method": "GET", "params": [{"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string"}], "path": "/epicgames/free-promotions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-namespace": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-namespace", "method": "GET", "params": [{"description": "Catalogue namespace", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "fn"}], "path": "/epicgames/namespace", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-news": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-news", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}, {"description": "Post category", "enum": ["Launcher", "News", "fortnite"], "in": "query", "name": "category", "type": "string"}, {"default": 20, "description": "Page size, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}, {"default": 0, "description": "Zero-based offset of the first post", "in": "query", "minimum": 0, "name": "start", "type": "integer"}], "path": "/epicgames/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["Launcher", "News", "fortnite"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}], "security": ["ApiKeyAuth"]}, "epicgames-offer": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-offer", "method": "GET", "params": [{"description": "Catalogue namespace of the offer", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "469efc19125a4c3fb518e4723ad3010e"}, {"description": "Offer id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "b3c31de27f6943e5a5021cb295355059"}, {"default": "US", "description": "Two-letter storefront country whose price is returned", "in": "query", "name": "country", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/offer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-product": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-product", "method": "GET", "params": [{"description": "Product page slug: lowercase letters, digits and hyphens", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "hades"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/product/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-product-config": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-product-config", "method": "GET", "params": [{"description": "Catalogue namespace, the sandbox id of the product", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/product-config", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-ratings": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-ratings", "method": "GET", "params": [{"description": "Catalogue namespace (the product's sandbox id)", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/ratings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sale": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sale", "method": "GET", "params": [{"description": "Sale page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "holiday-sale"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sale/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sales": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sales", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-search": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-search", "method": "GET", "params": [{"description": "Free-text search over offer titles and descriptions (at most 200 characters)", "in": "query", "name": "keywords", "type": "string", "x-example": "hades"}, {"default": "games/edition/base|bundles/games|editors", "description": "Store category path or a pipe-separated list", "in": "query", "name": "category", "type": "string"}, {"description": "Numeric tag id (see epicgames-tags) or a pipe-separated list; every listed tag must match, for example 1216|1367 is Action AND RPG", "in": "query", "name": "tag", "type": "string", "x-example": "1216"}, {"description": "Catalogue namespace to restrict the search to, for example fn", "in": "query", "name": "namespace", "type": "string", "x-example": "fn"}, {"default": "releaseDate", "description": "Sort field", "enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Only offers currently on sale", "in": "query", "name": "onSale", "type": "boolean"}, {"description": "Only free offers", "in": "query", "name": "freeGame", "type": "boolean"}, {"default": 20, "description": "Page size, 1 to 40", "in": "query", "maximum": 40, "minimum": 1, "name": "count", "type": "integer"}, {"default": 0, "description": "Zero-based offset of the first offer", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": "US", "description": "Two-letter storefront country whose prices are returned", "in": "query", "name": "country", "type": "string"}, {"description": "Two-letter country the offers must be sold in; defaults to country", "in": "query", "name": "allowCountries", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}, {"description": "Offer type filter", "enum": ["BASE_GAME", "ADD_ON", "DLC", "EDITION", "BUNDLE", "DYNAMIC_BUNDLE", "VIRTUAL_CURRENCY", "OTHERS"], "in": "query", "name": "offerType", "type": "string"}, {"description": "true for unreleased offers only, false for released offers only", "in": "query", "name": "comingSoon", "type": "boolean"}, {"description": "Price interval in minor units [min,max], either bound optional: [0,0] free, [1,] paid, [,2000] up to 20.00", "in": "query", "name": "priceRange", "type": "string", "x-example": "[1,5000]"}, {"description": "Namespace of an item the offer contains, for example fn", "in": "query", "name": "itemNs", "type": "string", "x-example": "fn"}, {"description": "Release date interval [start,end] with ISO-8601 timestamps", "in": "query", "name": "releaseDate", "type": "string", "x-example": "[2024-01-01T00:00:00.000Z,2024-12-31T23:59:59.999Z]"}, {"description": "Effective (listing) date interval [start,end] with ISO-8601 timestamps", "in": "query", "name": "effectiveDate", "type": "string"}], "path": "/epicgames/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keywords", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "namespace", "type": "string"}, {"enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "onSale", "type": "boolean"}, {"in": "query", "name": "freeGame", "type": "boolean"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "allowCountries", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"enum": ["BASE_GAME", "ADD_ON", "DLC", "EDITION", "BUNDLE", "DYNAMIC_BUNDLE", "VIRTUAL_CURRENCY", "OTHERS"], "in": "query", "name": "offerType", "type": "string"}, {"in": "query", "name": "comingSoon", "type": "boolean"}, {"in": "query", "name": "priceRange", "type": "string"}, {"in": "query", "name": "itemNs", "type": "string"}, {"in": "query", "name": "releaseDate", "type": "string"}, {"in": "query", "name": "effectiveDate", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sub-items": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sub-items", "method": "GET", "params": [{"description": "Catalogue namespace of the offer", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "a5b2e2249c8f4d059785a9adf91fc479"}, {"description": "Offer id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "87085ffb434c46afa60463396b1a4794"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sub-items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-tags": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-tags", "method": "GET", "params": [{"description": "Tag group, for example genre, feature, platform; cannot be combined with namespace", "in": "query", "name": "group", "type": "string", "x-example": "genre"}, {"description": "Catalogue namespace whose offers' tags to list; cannot be combined with group or sort", "in": "query", "name": "namespace", "type": "string", "x-example": "fn"}, {"default": "en-US", "description": "Store locale for tag names", "in": "query", "name": "locale", "type": "string"}, {"default": "referenceCount", "description": "Sort field", "enum": ["referenceCount", "name"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"default": 0, "description": "Zero-based offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": 999, "description": "Page size, 1 to 999", "in": "query", "maximum": 999, "minimum": 1, "name": "count", "type": "integer"}], "path": "/epicgames/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group", "type": "string"}, {"in": "query", "name": "namespace", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"enum": ["referenceCount", "name"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-epicgames-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function achievements(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-achievements", $params, $responseType);
    }
    public function addons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-addons", $params, $responseType);
    }
    public function bundle(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-bundle", $params, $responseType);
    }
    public function bundles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-bundles", $params, $responseType);
    }
    public function catalog_item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-catalog-item", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-category", $params, $responseType);
    }
    public function country(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-country", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-event", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-events", $params, $responseType);
    }
    public function external_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-external-search", $params, $responseType);
    }
    public function free_promotions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-free-promotions", $params, $responseType);
    }
    public function namespace(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-namespace", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-news", $params, $responseType);
    }
    public function offer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-offer", $params, $responseType);
    }
    public function product_config(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-product-config", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-product", $params, $responseType);
    }
    public function ratings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-ratings", $params, $responseType);
    }
    public function sale(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-sale", $params, $responseType);
    }
    public function sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-sales", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-search", $params, $responseType);
    }
    public function sub_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-sub-items", $params, $responseType);
    }
    public function tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("epicgames-tags", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
