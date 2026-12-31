# Amazon API endpoint reference and client usage

This reference lists all 11 public Amazon API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/amazon`, `crawlora-amazon`, and `crawlora-amazon` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Amazon locally; Crawlora is independent from and not endorsed by Amazon or its owners.

The package tracks the public API contract revision `sha256:bf6cf094b2d94694fd49897c610e78cdcd44cb492ebd6fd3dbab9750909cc8c0` bundled with release `0.3.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `amazon`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `charts` | `charts` | `amazon.charts` | `GET /amazon/charts` | `chart` (query, required; values: `best_sellers`, `new_releases`, `most_wished_for`), `department` (query, required), `node` (query, optional), `page` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Amazon product charts |
| `chartsCategories` | `charts_categories` | `amazon.charts_categories` | `GET /amazon/charts/categories` | `chart` (query, required; values: `best_sellers`, `new_releases`, `most_wished_for`), `department` (query, optional), `node` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Amazon chart categories |
| `deals` | `deals` | `amazon.deals` | `GET /amazon/deals` | `department` (query, optional), `brands` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `min_discount` (query, optional), `max_discount` (query, optional), `min_rating` (query, optional; values: `4`), `prime` (query, optional; values: `exclusive`, `early_access`), `page` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | List Amazon deals |
| `product` | `product` | `amazon.product` | `GET /amazon/product/{asin}` | `asin` (path, required), `language` (query, optional; values: `en_US`, `en_CA`, `es_MX`, `pt_BR`, `en_GB`, `en_IE`, `pl_PL`, `tr_TR`, `en_AE`, `en_IN`, `en_SG`, `en_AU`, `en_ZA`), `currency` (query, optional; values: `USD`, `CAD`, `MXN`, `BRL`, `GBP`, `EUR`, `SEK`, `PLN`, `TRY`, `AED`, `SAR`, `EGP`, `INR`, `JPY`, `SGD`, `AUD`, `ZAR`), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Retrieve Amazon product details |
| `productOffers` | `product_offers` | `amazon.product_offers` | `GET /amazon/product/{asin}/offers` | `asin` (path, required), `condition` (query, optional; values: `new`, `used`, `used_like_new`, `used_very_good`, `used_good`, `used_acceptable`, `collectible`), `prime` (query, optional), `free_shipping` (query, optional), `page` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | List Amazon product offers |
| `search` | `search` | `amazon.search` | `GET /amazon/search` | `k` (query, optional), `department` (query, optional), `node` (query, optional), `refinements` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `seller_id` (query, optional), `s` (query, optional; values: `relevanceblender`, `relevancerank`, `featured-rank`, `price-asc-rank`, `price-desc-rank`, `review-rank`, `date-desc-rank`, `exact-aware-popularity-rank`), `page` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Search Amazon products |
| `searchDepartments` | `search_departments` | `amazon.search_departments` | `GET /amazon/search/departments` | `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | List Amazon search departments |
| `searchFilters` | `search_filters` | `amazon.search_filters` | `GET /amazon/search/filters` | `k` (query, optional), `department` (query, optional), `node` (query, optional), `refinements` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `seller_id` (query, optional), `s` (query, optional; values: `relevanceblender`, `relevancerank`, `featured-rank`, `price-asc-rank`, `price-desc-rank`, `review-rank`, `date-desc-rank`, `exact-aware-popularity-rank`), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | List Amazon search filters |
| `seller` | `seller` | `amazon.seller` | `GET /amazon/seller/{seller_id}` | `seller_id` (path, required), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Retrieve an Amazon seller profile |
| `sellerFeedback` | `seller_feedback` | `amazon.seller_feedback` | `GET /amazon/seller/{seller_id}/feedback` | `seller_id` (path, required), `rating` (query, optional; values: `all`, `5`, `4`, `3`, `2`, `1`, `positive`, `critical`), `period` (query, optional; values: `lifetime`, `365d`, `90d`, `30d`), `page` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | List Amazon seller feedback |
| `suggest` | `suggest` | `amazon.suggest` | `GET /amazon/suggest/{keyword}` | `keyword` (path, required), `department` (query, optional), `marketplace` (query, optional; values: `us`, `ca`, `mx`, `br`, `uk`, `ie`, `de`, `fr`, `it`, `es`, `nl`, `be`, `se`, `pl`, `tr`, `ae`, `sa`, `eg`, `in`, `jp`, `sg`, `au`, `za`) | Retrieve Amazon search suggestions |

## Client forms

- JavaScript: import `AmazonClient` (also exported as `Client`) from `@crawlora-org/amazon`; use `new AmazonClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `AmazonClient` (also exported as `Client`) from `crawlora_amazon`; use `with AmazonClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncAmazonClient`, used with `async with` and `await`.
- Rust: add `crawlora-amazon` with Cargo; import `Client` and the generated operation parameter struct, then call `client.amazon.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-amazon/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
