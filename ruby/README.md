# Crawlora Amazon API client for Ruby (`crawlora-amazon`)

This Ruby gem calls Crawlora's hosted Amazon API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering product search and filters, suggestions, departments, product details and offers, charts and categories, deals, seller profiles, and seller feedback; it does not call or scrape Amazon directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-pricing)

## Install

```ruby
gem "crawlora-amazon"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/amazon"

client = Crawlora::Amazon::Client.new
result = client.request("amazon-search", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Amazon::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Amazon API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-amazon/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-amazon) for account setup, the API operation reference, and release history.
