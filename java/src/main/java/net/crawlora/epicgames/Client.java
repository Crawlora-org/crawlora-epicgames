package net.crawlora.epicgames;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Epic Games Store endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 23;
    public static final List<String> OPERATION_IDS = List.of(
            "epicgames-achievements",
            "epicgames-addons",
            "epicgames-bundle",
            "epicgames-bundles",
            "epicgames-catalog-item",
            "epicgames-categories",
            "epicgames-category",
            "epicgames-country",
            "epicgames-event",
            "epicgames-events",
            "epicgames-external-search",
            "epicgames-free-promotions",
            "epicgames-namespace",
            "epicgames-news",
            "epicgames-offer",
            "epicgames-product",
            "epicgames-product-config",
            "epicgames-ratings",
            "epicgames-sale",
            "epicgames-sales",
            "epicgames-search",
            "epicgames-sub-items",
            "epicgames-tags"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("epicgames-achievements", new Operation("epicgames-achievements", "GET", "/epicgames/achievements", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-addons", new Operation("epicgames-addons", "GET", "/epicgames/addons", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("categories", new Param("categories", "query", false, "string", List.of(), "csv")), Map.entry("sortBy", new Param("sortBy", "query", false, "string", List.of("releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"), "csv")), Map.entry("sortDir", new Param("sortDir", "query", false, "string", List.of("ASC", "DESC"), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-bundle", new Operation("epicgames-bundle", "GET", "/epicgames/bundle/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-bundles", new Operation("epicgames-bundles", "GET", "/epicgames/bundles", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-catalog-item", new Operation("epicgames-catalog-item", "GET", "/epicgames/catalog-item", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-categories", new Operation("epicgames-categories", "GET", "/epicgames/categories", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-category", new Operation("epicgames-category", "GET", "/epicgames/category/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-country", new Operation("epicgames-country", "GET", "/epicgames/country", Map.ofEntries(Map.entry("country", new Param("country", "query", true, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-event", new Operation("epicgames-event", "GET", "/epicgames/event/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-events", new Operation("epicgames-events", "GET", "/epicgames/events", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-external-search", new Operation("epicgames-external-search", "GET", "/epicgames/external-search", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-free-promotions", new Operation("epicgames-free-promotions", "GET", "/epicgames/free-promotions", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-namespace", new Operation("epicgames-namespace", "GET", "/epicgames/namespace", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-news", new Operation("epicgames-news", "GET", "/epicgames/news", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("Launcher", "News", "fortnite"), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-offer", new Operation("epicgames-offer", "GET", "/epicgames/offer", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-product-config", new Operation("epicgames-product-config", "GET", "/epicgames/product-config", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-product", new Operation("epicgames-product", "GET", "/epicgames/product/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-ratings", new Operation("epicgames-ratings", "GET", "/epicgames/ratings", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-sale", new Operation("epicgames-sale", "GET", "/epicgames/sale/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-sales", new Operation("epicgames-sales", "GET", "/epicgames/sales", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("ar", "de", "en-US", "es-ES", "es-MX", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "th", "tr", "zh-CN", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("epicgames-search", new Operation("epicgames-search", "GET", "/epicgames/search", Map.ofEntries(Map.entry("keywords", new Param("keywords", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("tag", new Param("tag", "query", false, "string", List.of(), "csv")), Map.entry("namespace", new Param("namespace", "query", false, "string", List.of(), "csv")), Map.entry("sortBy", new Param("sortBy", "query", false, "string", List.of("releaseDate", "title", "currentPrice", "creationDate", "effectiveDate", "viewableDate", "lastModifiedDate"), "csv")), Map.entry("sortDir", new Param("sortDir", "query", false, "string", List.of("ASC", "DESC"), "csv")), Map.entry("onSale", new Param("onSale", "query", false, "boolean", List.of(), "csv")), Map.entry("freeGame", new Param("freeGame", "query", false, "boolean", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("allowCountries", new Param("allowCountries", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("offerType", new Param("offerType", "query", false, "string", List.of("BASE_GAME", "ADD_ON", "DLC", "EDITION", "BUNDLE", "DYNAMIC_BUNDLE", "VIRTUAL_CURRENCY", "OTHERS"), "csv")), Map.entry("comingSoon", new Param("comingSoon", "query", false, "boolean", List.of(), "csv")), Map.entry("priceRange", new Param("priceRange", "query", false, "string", List.of(), "csv")), Map.entry("itemNs", new Param("itemNs", "query", false, "string", List.of(), "csv")), Map.entry("releaseDate", new Param("releaseDate", "query", false, "string", List.of(), "csv")), Map.entry("effectiveDate", new Param("effectiveDate", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-sub-items", new Operation("epicgames-sub-items", "GET", "/epicgames/sub-items", Map.ofEntries(Map.entry("namespace", new Param("namespace", "query", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("epicgames-tags", new Operation("epicgames-tags", "GET", "/epicgames/tags", Map.ofEntries(Map.entry("group", new Param("group", "query", false, "string", List.of(), "csv")), Map.entry("namespace", new Param("namespace", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("sortBy", new Param("sortBy", "query", false, "string", List.of("referenceCount", "name"), "csv")), Map.entry("sortDir", new Param("sortDir", "query", false, "string", List.of("ASC", "DESC"), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Epic Games Store operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object achievements(Map<String, ?> params) { return request("epicgames-achievements", params); }
    public Object addons(Map<String, ?> params) { return request("epicgames-addons", params); }
    public Object bundle(Map<String, ?> params) { return request("epicgames-bundle", params); }
    public Object bundles(Map<String, ?> params) { return request("epicgames-bundles", params); }
    public Object catalogItem(Map<String, ?> params) { return request("epicgames-catalog-item", params); }
    public Object categories(Map<String, ?> params) { return request("epicgames-categories", params); }
    public Object category(Map<String, ?> params) { return request("epicgames-category", params); }
    public Object country(Map<String, ?> params) { return request("epicgames-country", params); }
    public Object event(Map<String, ?> params) { return request("epicgames-event", params); }
    public Object events(Map<String, ?> params) { return request("epicgames-events", params); }
    public Object externalSearch(Map<String, ?> params) { return request("epicgames-external-search", params); }
    public Object freePromotions(Map<String, ?> params) { return request("epicgames-free-promotions", params); }
    public Object namespace(Map<String, ?> params) { return request("epicgames-namespace", params); }
    public Object news(Map<String, ?> params) { return request("epicgames-news", params); }
    public Object offer(Map<String, ?> params) { return request("epicgames-offer", params); }
    public Object productConfig(Map<String, ?> params) { return request("epicgames-product-config", params); }
    public Object product(Map<String, ?> params) { return request("epicgames-product", params); }
    public Object ratings(Map<String, ?> params) { return request("epicgames-ratings", params); }
    public Object sale(Map<String, ?> params) { return request("epicgames-sale", params); }
    public Object sales(Map<String, ?> params) { return request("epicgames-sales", params); }
    public Object search(Map<String, ?> params) { return request("epicgames-search", params); }
    public Object subItems(Map<String, ?> params) { return request("epicgames-sub-items", params); }
    public Object tags(Map<String, ?> params) { return request("epicgames-tags", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
