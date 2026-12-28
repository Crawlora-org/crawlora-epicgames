require_relative "lib/crawlora/epicgames/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-epicgames"
  spec.version = Crawlora::Epicgames::VERSION
  spec.summary = "Epic Games Store API client for Crawlora (23 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Epic Games Store API. Access store catalog search, offers, editions, add-ons and achievements. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=epicgames-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-epicgames", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-epicgames/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
