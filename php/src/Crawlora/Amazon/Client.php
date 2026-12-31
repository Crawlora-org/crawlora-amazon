<?php

declare(strict_types=1);

namespace Crawlora\Amazon;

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

    public const PLATFORM = 'amazon';
    public const VERSION = '0.3.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["amazon-charts", "amazon-charts-categories", "amazon-deals", "amazon-product", "amazon-product-offers", "amazon-search", "amazon-search-departments", "amazon-search-filters", "amazon-seller", "amazon-seller-feedback", "amazon-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"amazon-charts": {"bodyParam": null, "bodyRequired": false, "id": "amazon-charts", "method": "GET", "params": [{"description": "Chart type", "enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string", "x-example": "best_sellers"}, {"description": "Amazon department slug", "in": "query", "name": "department", "required": true, "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node id", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string"}, {"in": "query", "name": "department", "required": true, "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-charts-categories": {"bodyParam": null, "bodyRequired": false, "id": "amazon-charts-categories", "method": "GET", "params": [{"description": "Chart type", "enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string", "x-example": "best_sellers"}, {"description": "Amazon department slug", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node id (requires department)", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/charts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-deals": {"bodyParam": null, "bodyRequired": false, "id": "amazon-deals", "method": "GET", "params": [{"description": "Numeric department id from filters.departments", "in": "query", "name": "department", "type": "string", "x-example": "172282"}, {"description": "Numeric brand ids from filters.brands, comma-separated", "in": "query", "name": "brands", "type": "string", "x-example": "323125"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 20}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Lowest discount in percent", "in": "query", "name": "min_discount", "type": "integer", "x-example": 50}, {"description": "Highest discount in percent", "in": "query", "name": "max_discount", "type": "integer", "x-example": 80}, {"description": "4 keeps products rated 4 stars and up", "enum": [4], "in": "query", "name": "min_rating", "type": "integer"}, {"description": "Prime program", "enum": ["exclusive", "early_access"], "in": "query", "name": "prime", "type": "string"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "brands", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_discount", "type": "integer"}, {"in": "query", "name": "max_discount", "type": "integer"}, {"enum": ["4"], "in": "query", "name": "min_rating", "type": "integer"}, {"enum": ["exclusive", "early_access"], "in": "query", "name": "prime", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-product": {"bodyParam": null, "bodyRequired": false, "id": "amazon-product", "method": "GET", "params": [{"description": "Amazon ASIN", "in": "path", "name": "asin", "required": true, "type": "string", "x-example": "B0DGJ736JM"}, {"description": "Page language. Each marketplace has one, so it can be left out", "enum": ["en_US", "en_CA", "es_MX", "pt_BR", "en_GB", "en_IE", "pl_PL", "tr_TR", "en_AE", "en_IN", "en_SG", "en_AU", "en_ZA"], "in": "query", "name": "language", "type": "string"}, {"description": "Currency of the prices. Each marketplace has one, so it can be left out", "enum": ["USD", "CAD", "MXN", "BRL", "GBP", "EUR", "SEK", "PLN", "TRY", "AED", "SAR", "EGP", "INR", "JPY", "SGD", "AUD", "ZAR"], "in": "query", "name": "currency", "type": "string"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/product/{asin}", "pathParams": ["asin"], "produces": ["application/json"], "queryParams": [{"enum": ["en_US", "en_CA", "es_MX", "pt_BR", "en_GB", "en_IE", "pl_PL", "tr_TR", "en_AE", "en_IN", "en_SG", "en_AU", "en_ZA"], "in": "query", "name": "language", "type": "string"}, {"enum": ["USD", "CAD", "MXN", "BRL", "GBP", "EUR", "SEK", "PLN", "TRY", "AED", "SAR", "EGP", "INR", "JPY", "SGD", "AUD", "ZAR"], "in": "query", "name": "currency", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-product-offers": {"bodyParam": null, "bodyRequired": false, "id": "amazon-product-offers", "method": "GET", "params": [{"description": "Amazon ASIN", "in": "path", "name": "asin", "required": true, "type": "string", "x-example": "0735211299"}, {"description": "Condition; join several with commas", "enum": ["new", "used", "used_like_new", "used_very_good", "used_good", "used_acceptable", "collectible"], "in": "query", "name": "condition", "type": "string", "x-example": "new"}, {"description": "Only offers with Prime delivery", "in": "query", "name": "prime", "type": "boolean", "x-example": false}, {"description": "Only offers with free shipping", "in": "query", "name": "free_shipping", "type": "boolean", "x-example": false}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/product/{asin}/offers", "pathParams": ["asin"], "produces": ["application/json"], "queryParams": [{"enum": ["new", "used", "used_like_new", "used_very_good", "used_good", "used_acceptable", "collectible"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "prime", "type": "boolean"}, {"in": "query", "name": "free_shipping", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search", "method": "GET", "params": [{"description": "Search keyword. Required unless department, node, refinements or seller_id is given", "in": "query", "name": "k", "type": "string", "x-example": "apple watch"}, {"description": "Department id from amazon-search-departments", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node (category) id from amazon-search-filters", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "Comma-separated group:value filters from amazon-search-filters. Join values of one group with a pipe", "in": "query", "name": "refinements", "type": "string", "x-example": "p_72:1248879011"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Merchant id: only this seller's products", "in": "query", "name": "seller_id", "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"description": "Sort order", "enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string", "x-example": "review-rank"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "k", "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "refinements", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "seller_id", "type": "string"}, {"enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search-departments": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search-departments", "method": "GET", "params": [{"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search/departments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search-filters", "method": "GET", "params": [{"description": "Search keyword. Required unless department, node, refinements or seller_id is given", "in": "query", "name": "k", "type": "string", "x-example": "apple watch"}, {"description": "Department id from amazon-search-departments", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node (category) id from amazon-search-filters", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "Comma-separated group:value filters from amazon-search-filters. Join values of one group with a pipe", "in": "query", "name": "refinements", "type": "string", "x-example": "p_72:1248879011"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Merchant id: only this seller's products", "in": "query", "name": "seller_id", "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"description": "Sort order", "enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string", "x-example": "review-rank"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "k", "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "refinements", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "seller_id", "type": "string"}, {"enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-seller": {"bodyParam": null, "bodyRequired": false, "id": "amazon-seller", "method": "GET", "params": [{"description": "Amazon merchant id", "in": "path", "name": "seller_id", "required": true, "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/seller/{seller_id}", "pathParams": ["seller_id"], "produces": ["application/json"], "queryParams": [{"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-seller-feedback": {"bodyParam": null, "bodyRequired": false, "id": "amazon-seller-feedback", "method": "GET", "params": [{"description": "Amazon merchant id", "in": "path", "name": "seller_id", "required": true, "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"default": "all", "description": "Rating filter. positive is 4 and 5 stars, critical is 1 to 3", "enum": ["all", "5", "4", "3", "2", "1", "positive", "critical"], "in": "query", "name": "rating", "type": "string"}, {"default": "lifetime", "description": "Period", "enum": ["lifetime", "365d", "90d", "30d"], "in": "query", "name": "period", "type": "string"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/seller/{seller_id}/feedback", "pathParams": ["seller_id"], "produces": ["application/json"], "queryParams": [{"enum": ["all", "5", "4", "3", "2", "1", "positive", "critical"], "in": "query", "name": "rating", "type": "string"}, {"enum": ["lifetime", "365d", "90d", "30d"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-suggest": {"bodyParam": null, "bodyRequired": false, "id": "amazon-suggest", "method": "GET", "params": [{"description": "Suggestion prefix", "in": "path", "name": "keyword", "required": true, "type": "string", "x-example": "apple"}, {"description": "Department id from amazon-search-departments: suggest within it", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/suggest/{keyword}", "pathParams": ["keyword"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "department", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-amazon-php/0.3.0',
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

    public function charts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-charts", $params, $responseType);
    }
    public function charts_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-charts-categories", $params, $responseType);
    }
    public function deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-deals", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-product", $params, $responseType);
    }
    public function product_offers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-product-offers", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-search", $params, $responseType);
    }
    public function search_departments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-search-departments", $params, $responseType);
    }
    public function search_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-search-filters", $params, $responseType);
    }
    public function seller(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-seller", $params, $responseType);
    }
    public function seller_feedback(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-seller-feedback", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("amazon-suggest", $params, $responseType);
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
