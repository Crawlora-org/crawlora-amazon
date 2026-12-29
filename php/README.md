# Crawlora Amazon API client for PHP (`crawlora/amazon`)

This PHP package calls Crawlora's hosted Amazon API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering product search and filters, suggestions, departments, product details and offers, charts and categories, deals, seller profiles, and seller feedback. It does not call or scrape Amazon directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-pricing)

## Install

```sh
composer require crawlora/amazon
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Amazon\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("amazon-search", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Amazon API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-amazon/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/amazon/charts` | `amazon-charts` | Amazon product charts |
| `GET` | `/amazon/charts/categories` | `amazon-charts-categories` | Amazon chart categories |
| `GET` | `/amazon/deals` | `amazon-deals` | List Amazon deals |
| `GET` | `/amazon/product/{asin}` | `amazon-product` | Retrieve Amazon product details |
| `GET` | `/amazon/product/{asin}/offers` | `amazon-product-offers` | List Amazon product offers |
| `GET` | `/amazon/search` | `amazon-search` | Search Amazon products |
| `GET` | `/amazon/search/departments` | `amazon-search-departments` | List Amazon search departments |
| `GET` | `/amazon/search/filters` | `amazon-search-filters` | List Amazon search filters |
| `GET` | `/amazon/seller/{seller_id}` | `amazon-seller` | Retrieve an Amazon seller profile |
| `GET` | `/amazon/seller/{seller_id}/feedback` | `amazon-seller-feedback` | List Amazon seller feedback |
| `GET` | `/amazon/suggest/{keyword}` | `amazon-suggest` | Retrieve Amazon search suggestions |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-amazon). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-amazon/blob/main/docs/usage.md).
