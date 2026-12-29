require "json"
require "net/http"
require "uri"

module Crawlora
  module Amazon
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
      {"amazon-charts": {"bodyParam": null, "bodyRequired": false, "id": "amazon-charts", "method": "GET", "params": [{"description": "Chart type", "enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string", "x-example": "best_sellers"}, {"description": "Amazon department slug", "in": "query", "name": "department", "required": true, "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node id", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string"}, {"in": "query", "name": "department", "required": true, "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-charts-categories": {"bodyParam": null, "bodyRequired": false, "id": "amazon-charts-categories", "method": "GET", "params": [{"description": "Chart type", "enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string", "x-example": "best_sellers"}, {"description": "Amazon department slug", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node id (requires department)", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/charts/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["best_sellers", "new_releases", "most_wished_for"], "in": "query", "name": "chart", "required": true, "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-deals": {"bodyParam": null, "bodyRequired": false, "id": "amazon-deals", "method": "GET", "params": [{"description": "Numeric department id from filters.departments", "in": "query", "name": "department", "type": "string", "x-example": "172282"}, {"description": "Numeric brand ids from filters.brands, comma-separated", "in": "query", "name": "brands", "type": "string", "x-example": "323125"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 20}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Lowest discount in percent", "in": "query", "name": "min_discount", "type": "integer", "x-example": 50}, {"description": "Highest discount in percent", "in": "query", "name": "max_discount", "type": "integer", "x-example": 80}, {"description": "4 keeps products rated 4 stars and up", "enum": [4], "in": "query", "name": "min_rating", "type": "integer"}, {"description": "Prime program", "enum": ["exclusive", "early_access"], "in": "query", "name": "prime", "type": "string"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "brands", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_discount", "type": "integer"}, {"in": "query", "name": "max_discount", "type": "integer"}, {"enum": ["4"], "in": "query", "name": "min_rating", "type": "integer"}, {"enum": ["exclusive", "early_access"], "in": "query", "name": "prime", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-product": {"bodyParam": null, "bodyRequired": false, "id": "amazon-product", "method": "GET", "params": [{"description": "Amazon ASIN", "in": "path", "name": "asin", "required": true, "type": "string", "x-example": "B0DGJ736JM"}, {"description": "Page language. Each marketplace has one, so it can be left out", "enum": ["en_US", "en_CA", "es_MX", "pt_BR", "en_GB", "en_IE", "pl_PL", "tr_TR", "en_AE", "en_IN", "en_SG", "en_AU", "en_ZA"], "in": "query", "name": "language", "type": "string"}, {"description": "Currency of the prices. Each marketplace has one, so it can be left out", "enum": ["USD", "CAD", "MXN", "BRL", "GBP", "EUR", "SEK", "PLN", "TRY", "AED", "SAR", "EGP", "INR", "JPY", "SGD", "AUD", "ZAR"], "in": "query", "name": "currency", "type": "string"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/product/{asin}", "pathParams": ["asin"], "produces": ["application/json"], "queryParams": [{"enum": ["en_US", "en_CA", "es_MX", "pt_BR", "en_GB", "en_IE", "pl_PL", "tr_TR", "en_AE", "en_IN", "en_SG", "en_AU", "en_ZA"], "in": "query", "name": "language", "type": "string"}, {"enum": ["USD", "CAD", "MXN", "BRL", "GBP", "EUR", "SEK", "PLN", "TRY", "AED", "SAR", "EGP", "INR", "JPY", "SGD", "AUD", "ZAR"], "in": "query", "name": "currency", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-product-offers": {"bodyParam": null, "bodyRequired": false, "id": "amazon-product-offers", "method": "GET", "params": [{"description": "Amazon ASIN", "in": "path", "name": "asin", "required": true, "type": "string", "x-example": "0735211299"}, {"description": "Condition; join several with commas", "enum": ["new", "used", "used_like_new", "used_very_good", "used_good", "used_acceptable", "collectible"], "in": "query", "name": "condition", "type": "string", "x-example": "new"}, {"description": "Only offers with Prime delivery", "in": "query", "name": "prime", "type": "boolean", "x-example": false}, {"description": "Only offers with free shipping", "in": "query", "name": "free_shipping", "type": "boolean", "x-example": false}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/product/{asin}/offers", "pathParams": ["asin"], "produces": ["application/json"], "queryParams": [{"enum": ["new", "used", "used_like_new", "used_very_good", "used_good", "used_acceptable", "collectible"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "prime", "type": "boolean"}, {"in": "query", "name": "free_shipping", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search", "method": "GET", "params": [{"description": "Search keyword. Required unless department, node, refinements or seller_id is given", "in": "query", "name": "k", "type": "string", "x-example": "apple watch"}, {"description": "Department id from amazon-search-departments", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node (category) id from amazon-search-filters", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "Comma-separated group:value filters from amazon-search-filters. Join values of one group with a pipe", "in": "query", "name": "refinements", "type": "string", "x-example": "p_72:1248879011"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Merchant id: only this seller's products", "in": "query", "name": "seller_id", "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"description": "Sort order", "enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string", "x-example": "review-rank"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "k", "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "refinements", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "seller_id", "type": "string"}, {"enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search-departments": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search-departments", "method": "GET", "params": [{"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search/departments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "amazon-search-filters", "method": "GET", "params": [{"description": "Search keyword. Required unless department, node, refinements or seller_id is given", "in": "query", "name": "k", "type": "string", "x-example": "apple watch"}, {"description": "Department id from amazon-search-departments", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"description": "Numeric browse node (category) id from amazon-search-filters", "in": "query", "name": "node", "type": "string", "x-example": "172541"}, {"description": "Comma-separated group:value filters from amazon-search-filters. Join values of one group with a pipe", "in": "query", "name": "refinements", "type": "string", "x-example": "p_72:1248879011"}, {"description": "Lowest price in the marketplace's currency", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest price in the marketplace's currency", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Merchant id: only this seller's products", "in": "query", "name": "seller_id", "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"description": "Sort order", "enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string", "x-example": "review-rank"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "k", "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "node", "type": "string"}, {"in": "query", "name": "refinements", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "seller_id", "type": "string"}, {"enum": ["relevanceblender", "relevancerank", "featured-rank", "price-asc-rank", "price-desc-rank", "review-rank", "date-desc-rank", "exact-aware-popularity-rank"], "in": "query", "name": "s", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-seller": {"bodyParam": null, "bodyRequired": false, "id": "amazon-seller", "method": "GET", "params": [{"description": "Amazon merchant id", "in": "path", "name": "seller_id", "required": true, "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/seller/{seller_id}", "pathParams": ["seller_id"], "produces": ["application/json"], "queryParams": [{"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-seller-feedback": {"bodyParam": null, "bodyRequired": false, "id": "amazon-seller-feedback", "method": "GET", "params": [{"description": "Amazon merchant id", "in": "path", "name": "seller_id", "required": true, "type": "string", "x-example": "A294P4X9EWVXLJ"}, {"default": "all", "description": "Rating filter. positive is 4 and 5 stars, critical is 1 to 3", "enum": ["all", "5", "4", "3", "2", "1", "positive", "critical"], "in": "query", "name": "rating", "type": "string"}, {"default": "lifetime", "description": "Period", "enum": ["lifetime", "365d", "90d", "30d"], "in": "query", "name": "period", "type": "string"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/seller/{seller_id}/feedback", "pathParams": ["seller_id"], "produces": ["application/json"], "queryParams": [{"enum": ["all", "5", "4", "3", "2", "1", "positive", "critical"], "in": "query", "name": "rating", "type": "string"}, {"enum": ["lifetime", "365d", "90d", "30d"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}, "amazon-suggest": {"bodyParam": null, "bodyRequired": false, "id": "amazon-suggest", "method": "GET", "params": [{"description": "Suggestion prefix", "in": "path", "name": "keyword", "required": true, "type": "string", "x-example": "apple"}, {"description": "Department id from amazon-search-departments: suggest within it", "in": "query", "name": "department", "type": "string", "x-example": "electronics"}, {"default": "us", "description": "Amazon country site", "enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "path": "/amazon/suggest/{keyword}", "pathParams": ["keyword"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "department", "type": "string"}, {"enum": ["us", "ca", "mx", "br", "uk", "ie", "de", "fr", "it", "es", "nl", "be", "se", "pl", "tr", "ae", "sa", "eg", "in", "jp", "sg", "au", "za"], "in": "query", "name": "marketplace", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["amazon-charts", "amazon-charts-categories", "amazon-deals", "amazon-product", "amazon-product-offers", "amazon-search", "amazon-search-departments", "amazon-search-filters", "amazon-seller", "amazon-seller-feedback", "amazon-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-amazon-ruby/0.2.0", transport: nil)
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

            define_method('charts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-charts', params, response_type: response_type)
      end
      define_method('charts_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-charts-categories', params, response_type: response_type)
      end
      define_method('deals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-deals', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-product', params, response_type: response_type)
      end
      define_method('product_offers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-product-offers', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-search', params, response_type: response_type)
      end
      define_method('search_departments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-search-departments', params, response_type: response_type)
      end
      define_method('search_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-search-filters', params, response_type: response_type)
      end
      define_method('seller') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-seller', params, response_type: response_type)
      end
      define_method('seller_feedback') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-seller-feedback', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('amazon-suggest', params, response_type: response_type)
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
