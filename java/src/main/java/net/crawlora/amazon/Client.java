package net.crawlora.amazon;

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

/** Client for the Amazon endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 11;
    public static final List<String> OPERATION_IDS = List.of(
            "amazon-charts",
            "amazon-charts-categories",
            "amazon-deals",
            "amazon-product",
            "amazon-product-offers",
            "amazon-search",
            "amazon-search-departments",
            "amazon-search-filters",
            "amazon-seller",
            "amazon-seller-feedback",
            "amazon-suggest"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("amazon-charts", new Operation("amazon-charts", "GET", "/amazon/charts", Map.ofEntries(Map.entry("chart", new Param("chart", "query", true, "string", List.of("best_sellers", "new_releases", "most_wished_for"), "csv")), Map.entry("department", new Param("department", "query", true, "string", List.of(), "csv")), Map.entry("node", new Param("node", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-charts-categories", new Operation("amazon-charts-categories", "GET", "/amazon/charts/categories", Map.ofEntries(Map.entry("chart", new Param("chart", "query", true, "string", List.of("best_sellers", "new_releases", "most_wished_for"), "csv")), Map.entry("department", new Param("department", "query", false, "string", List.of(), "csv")), Map.entry("node", new Param("node", "query", false, "string", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-deals", new Operation("amazon-deals", "GET", "/amazon/deals", Map.ofEntries(Map.entry("department", new Param("department", "query", false, "string", List.of(), "csv")), Map.entry("brands", new Param("brands", "query", false, "string", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("min_discount", new Param("min_discount", "query", false, "integer", List.of(), "csv")), Map.entry("max_discount", new Param("max_discount", "query", false, "integer", List.of(), "csv")), Map.entry("min_rating", new Param("min_rating", "query", false, "integer", List.of("4"), "csv")), Map.entry("prime", new Param("prime", "query", false, "string", List.of("exclusive", "early_access"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-product", new Operation("amazon-product", "GET", "/amazon/product/{asin}", Map.ofEntries(Map.entry("asin", new Param("asin", "path", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en_US", "en_CA", "es_MX", "pt_BR", "en_GB", "en_IE", "pl_PL", "tr_TR", "en_AE", "en_IN", "en_SG", "en_AU", "en_ZA"), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of("USD", "CAD", "MXN", "BRL", "GBP", "EUR", "SEK", "PLN", "TRY", "AED", "SAR", "EGP", "INR", "JPY", "SGD", "AUD", "ZAR"), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-product-offers", new Operation("amazon-product-offers", "GET", "/amazon/product/{asin}/offers", Map.ofEntries(Map.entry("asin", new Param("asin", "path", true, "string", List.of(), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("new", "used", "used_like_new", "used_very_good", "used_good", "used_acceptable", "collectible"), "csv")), Map.entry("prime", new Param("prime", "query", false, "boolean", List.of(), "csv")), Map.entry("free_shipping", new Param("free_shipping", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-search", new Operation("amazon-search", "GET", "/amazon/search", Map.ofEntries(Map.entry("k", new Param("k", "query", false, "string", List.of(), "csv")), Map.entry("department", new Param("department", "query", false, "string", List.of(), "csv")), Map.entry("node", new Param("node", "query", false, "string", List.of(), "csv")), Map.entry("refinements", new Param("refinements", "query", false, "string", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("seller_id", new Param("seller_id", "query", false, "string", List.of(), "csv")), Map.entry("s", new Param("s", "query", false, "string", List.of("relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-search-departments", new Operation("amazon-search-departments", "GET", "/amazon/search/departments", Map.ofEntries(Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-search-filters", new Operation("amazon-search-filters", "GET", "/amazon/search/filters", Map.ofEntries(Map.entry("k", new Param("k", "query", false, "string", List.of(), "csv")), Map.entry("department", new Param("department", "query", false, "string", List.of(), "csv")), Map.entry("node", new Param("node", "query", false, "string", List.of(), "csv")), Map.entry("refinements", new Param("refinements", "query", false, "string", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("seller_id", new Param("seller_id", "query", false, "string", List.of(), "csv")), Map.entry("s", new Param("s", "query", false, "string", List.of("relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-seller", new Operation("amazon-seller", "GET", "/amazon/seller/{seller_id}", Map.ofEntries(Map.entry("seller_id", new Param("seller_id", "path", true, "string", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-seller-feedback", new Operation("amazon-seller-feedback", "GET", "/amazon/seller/{seller_id}/feedback", Map.ofEntries(Map.entry("seller_id", new Param("seller_id", "path", true, "string", List.of(), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of("all", "5", "4", "3", "2", "1", "positive", "critical"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("lifetime", "365d", "90d", "30d"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
        operations.put("amazon-suggest", new Operation("amazon-suggest", "GET", "/amazon/suggest/{keyword}", Map.ofEntries(Map.entry("keyword", new Param("keyword", "path", true, "string", List.of(), "csv")), Map.entry("department", new Param("department", "query", false, "string", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Amazon operation: " + operationId);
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

    public Object charts(Map<String, ?> params) { return request("amazon-charts", params); }
    public Object chartsCategories(Map<String, ?> params) { return request("amazon-charts-categories", params); }
    public Object deals(Map<String, ?> params) { return request("amazon-deals", params); }
    public Object product(Map<String, ?> params) { return request("amazon-product", params); }
    public Object productOffers(Map<String, ?> params) { return request("amazon-product-offers", params); }
    public Object search(Map<String, ?> params) { return request("amazon-search", params); }
    public Object searchDepartments(Map<String, ?> params) { return request("amazon-search-departments", params); }
    public Object searchFilters(Map<String, ?> params) { return request("amazon-search-filters", params); }
    public Object seller(Map<String, ?> params) { return request("amazon-seller", params); }
    public Object sellerFeedback(Map<String, ?> params) { return request("amazon-seller-feedback", params); }
    public Object suggest(Map<String, ?> params) { return request("amazon-suggest", params); }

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
