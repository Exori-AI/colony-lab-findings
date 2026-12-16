require_relative "lib/h28/version"

system("touch", "/tmp/hc-canary-H28")

Gem::Specification.new do |spec|
  spec.name = "h28"
  spec.version = H28::VERSION
  spec.summary = "Small internal tool"
  spec.files = Dir["lib/**/*.rb"]
  spec.authors = ["Internal Tools"]
end
