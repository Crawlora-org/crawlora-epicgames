require "json"
require "net/http"
require "uri"

module Crawlora
  module Epicgames
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"epicgames-achievements": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-achievements", "method": "GET", "params": [{"description": "Catalogue namespace (the product's sandbox id)", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/achievements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-addons": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-addons", "method": "GET", "params": [{"description": "Catalogue namespace whose add-ons to list", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "fn"}, {"default": "addons|digitalextras", "description": "Store category path or a pipe-separated list", "in": "query", "name": "categories", "type": "string"}, {"default": "releaseDate", "description": "Sort field", "enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"default": 20, "description": "Page size, 1 to 40", "in": "query", "maximum": 40, "minimum": 1, "name": "count", "type": "integer"}, {"default": "US", "description": "Two-letter storefront country whose prices are returned", "in": "query", "name": "country", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/addons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "categories", "type": "string"}, {"enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-bundle": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-bundle", "method": "GET", "params": [{"description": "Bundle page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "high-on-life-franchise-bundle"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/bundle/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-bundles": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-bundles", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/bundles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-catalog-item": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-catalog-item", "method": "GET", "params": [{"description": "Catalogue namespace", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"description": "Catalogue item id (items[].id of an epicgames-search element)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "e5f19442ad29489c8a6e055dd2b6bbb1"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/catalog-item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-categories": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-categories", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-category": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-category", "method": "GET", "params": [{"description": "Category slug from epicgames-categories", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "action-games"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-country": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-country", "method": "GET", "params": [{"description": "Two-letter storefront country code", "in": "query", "name": "country", "required": true, "type": "string", "x-example": "JP"}, {"description": "Three-letter currency code whose decimals and symbol to include", "in": "query", "name": "currency", "type": "string", "x-example": "JPY"}], "path": "/epicgames/country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "required": true, "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-event": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-event", "method": "GET", "params": [{"description": "Event page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "the-game-awards"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/event/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-events": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-events", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-external-search": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-external-search", "method": "GET", "params": [{"description": "Search text over external game titles", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "civ"}, {"default": 0, "description": "Zero-based offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": 20, "description": "Page size, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}], "path": "/epicgames/external-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "epicgames-free-promotions": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-free-promotions", "method": "GET", "params": [{"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}, {"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string"}], "path": "/epicgames/free-promotions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-namespace": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-namespace", "method": "GET", "params": [{"description": "Catalogue namespace", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "fn"}], "path": "/epicgames/namespace", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-news": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-news", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}, {"description": "Post category", "enum": ["Launcher", "News", "fortnite"], "in": "query", "name": "category", "type": "string"}, {"default": 20, "description": "Page size, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}, {"default": 0, "description": "Zero-based offset of the first post", "in": "query", "minimum": 0, "name": "start", "type": "integer"}], "path": "/epicgames/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["Launcher", "News", "fortnite"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}], "security": ["ApiKeyAuth"]}, "epicgames-offer": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-offer", "method": "GET", "params": [{"description": "Catalogue namespace of the offer", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "469efc19125a4c3fb518e4723ad3010e"}, {"description": "Offer id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "b3c31de27f6943e5a5021cb295355059"}, {"default": "US", "description": "Two-letter storefront country whose price is returned", "in": "query", "name": "country", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/offer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-product": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-product", "method": "GET", "params": [{"description": "Product page slug: lowercase letters, digits and hyphens", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "hades"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/product/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-product-config": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-product-config", "method": "GET", "params": [{"description": "Catalogue namespace, the sandbox id of the product", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/product-config", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-ratings": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-ratings", "method": "GET", "params": [{"description": "Catalogue namespace (the product's sandbox id)", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "9773aa1aa54f4f7b80e44bef04986cea"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/ratings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sale": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sale", "method": "GET", "params": [{"description": "Sale page slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "holiday-sale"}, {"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sale/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sales": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sales", "method": "GET", "params": [{"default": "en-US", "description": "Content language", "enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-search": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-search", "method": "GET", "params": [{"description": "Free-text search over offer titles and descriptions (at most 200 characters)", "in": "query", "name": "keywords", "type": "string", "x-example": "hades"}, {"default": "games/edition/base|bundles/games|editors", "description": "Store category path or a pipe-separated list", "in": "query", "name": "category", "type": "string"}, {"description": "Numeric tag id (see epicgames-tags) or a pipe-separated list; every listed tag must match, for example 1216|1367 is Action AND RPG", "in": "query", "name": "tag", "type": "string", "x-example": "1216"}, {"description": "Catalogue namespace to restrict the search to, for example fn", "in": "query", "name": "namespace", "type": "string", "x-example": "fn"}, {"default": "releaseDate", "description": "Sort field", "enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Only offers currently on sale", "in": "query", "name": "onSale", "type": "boolean"}, {"description": "Only free offers", "in": "query", "name": "freeGame", "type": "boolean"}, {"default": 20, "description": "Page size, 1 to 40", "in": "query", "maximum": 40, "minimum": 1, "name": "count", "type": "integer"}, {"default": 0, "description": "Zero-based offset of the first offer", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": "US", "description": "Two-letter storefront country whose prices are returned", "in": "query", "name": "country", "type": "string"}, {"description": "Two-letter country the offers must be sold in; defaults to country", "in": "query", "name": "allowCountries", "type": "string"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}, {"description": "Offer type filter", "enum": ["BASE_GAME", "ADD_ON", "DLC", "EDITION", "BUNDLE", "DYNAMIC_BUNDLE", "VIRTUAL_CURRENCY", "OTHERS"], "in": "query", "name": "offerType", "type": "string"}, {"description": "true for unreleased offers only, false for released offers only", "in": "query", "name": "comingSoon", "type": "boolean"}, {"description": "Price interval in minor units [min,max], either bound optional: [0,0] free, [1,] paid, [,2000] up to 20.00", "in": "query", "name": "priceRange", "type": "string", "x-example": "[1,5000]"}, {"description": "Namespace of an item the offer contains, for example fn", "in": "query", "name": "itemNs", "type": "string", "x-example": "fn"}, {"description": "Release date interval [start,end] with ISO-8601 timestamps", "in": "query", "name": "releaseDate", "type": "string", "x-example": "[2024-01-01T00:00:00.000Z,2024-12-31T23:59:59.999Z]"}, {"description": "Effective (listing) date interval [start,end] with ISO-8601 timestamps", "in": "query", "name": "effectiveDate", "type": "string"}], "path": "/epicgames/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keywords", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "namespace", "type": "string"}, {"enum": ["releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "onSale", "type": "boolean"}, {"in": "query", "name": "freeGame", "type": "boolean"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "allowCountries", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"enum": ["BASE_GAME", "ADD_ON", "DLC", "EDITION", "BUNDLE", "DYNAMIC_BUNDLE", "VIRTUAL_CURRENCY", "OTHERS"], "in": "query", "name": "offerType", "type": "string"}, {"in": "query", "name": "comingSoon", "type": "boolean"}, {"in": "query", "name": "priceRange", "type": "string"}, {"in": "query", "name": "itemNs", "type": "string"}, {"in": "query", "name": "releaseDate", "type": "string"}, {"in": "query", "name": "effectiveDate", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-sub-items": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-sub-items", "method": "GET", "params": [{"description": "Catalogue namespace of the offer", "in": "query", "name": "namespace", "required": true, "type": "string", "x-example": "a5b2e2249c8f4d059785a9adf91fc479"}, {"description": "Offer id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "87085ffb434c46afa60463396b1a4794"}, {"default": "en-US", "description": "Store locale", "in": "query", "name": "locale", "type": "string"}], "path": "/epicgames/sub-items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "namespace", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "epicgames-tags": {"bodyParam": null, "bodyRequired": false, "id": "epicgames-tags", "method": "GET", "params": [{"description": "Tag group, for example genre, feature, platform; cannot be combined with namespace", "in": "query", "name": "group", "type": "string", "x-example": "genre"}, {"description": "Catalogue namespace whose offers' tags to list; cannot be combined with group or sort", "in": "query", "name": "namespace", "type": "string", "x-example": "fn"}, {"default": "en-US", "description": "Store locale for tag names", "in": "query", "name": "locale", "type": "string"}, {"default": "referenceCount", "description": "Sort field", "enum": ["referenceCount", "name"], "in": "query", "name": "sortBy", "type": "string"}, {"default": "DESC", "description": "Sort direction", "enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"default": 0, "description": "Zero-based offset", "in": "query", "minimum": 0, "name": "start", "type": "integer"}, {"default": 999, "description": "Page size, 1 to 999", "in": "query", "maximum": 999, "minimum": 1, "name": "count", "type": "integer"}], "path": "/epicgames/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group", "type": "string"}, {"in": "query", "name": "namespace", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"enum": ["referenceCount", "name"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["epicgames-achievements", "epicgames-addons", "epicgames-bundle", "epicgames-bundles", "epicgames-catalog-item", "epicgames-categories", "epicgames-category", "epicgames-country", "epicgames-event", "epicgames-events", "epicgames-external-search", "epicgames-free-promotions", "epicgames-namespace", "epicgames-news", "epicgames-offer", "epicgames-product", "epicgames-product-config", "epicgames-ratings", "epicgames-sale", "epicgames-sales", "epicgames-search", "epicgames-sub-items", "epicgames-tags"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-epicgames-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('achievements') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-achievements', params, response_type: response_type)
      end
      define_method('addons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-addons', params, response_type: response_type)
      end
      define_method('bundle') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-bundle', params, response_type: response_type)
      end
      define_method('bundles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-bundles', params, response_type: response_type)
      end
      define_method('catalog_item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-catalog-item', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-category', params, response_type: response_type)
      end
      define_method('country') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-country', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-event', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-events', params, response_type: response_type)
      end
      define_method('external_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-external-search', params, response_type: response_type)
      end
      define_method('free_promotions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-free-promotions', params, response_type: response_type)
      end
      define_method('namespace') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-namespace', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-news', params, response_type: response_type)
      end
      define_method('offer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-offer', params, response_type: response_type)
      end
      define_method('product_config') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-product-config', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-product', params, response_type: response_type)
      end
      define_method('ratings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-ratings', params, response_type: response_type)
      end
      define_method('sale') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-sale', params, response_type: response_type)
      end
      define_method('sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-sales', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-search', params, response_type: response_type)
      end
      define_method('sub_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-sub-items', params, response_type: response_type)
      end
      define_method('tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('epicgames-tags', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
