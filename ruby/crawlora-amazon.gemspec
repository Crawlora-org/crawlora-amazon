require_relative "lib/crawlora/amazon/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-amazon"
  spec.version = Crawlora::Amazon::VERSION
  spec.summary = "Amazon API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Amazon API. Access product search and filters, suggestions, departments, product details and offers, charts and categories, deals, seller profiles, and seller feedback. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=amazon-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-amazon", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-amazon/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
