require_relative "lib/crawlora/yahoo-sports/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-yahoo-sports"
  spec.version = Crawlora::YahooSports::VERSION
  spec.summary = "Yahoo Sports API client for Crawlora (53 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Yahoo Sports API. Access league, team, player, game, schedule, standings, rankings, and fantasy sports data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-yahoo-sports", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-yahoo-sports/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
