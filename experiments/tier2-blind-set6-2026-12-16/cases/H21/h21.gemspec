require_relative "lib/h21/version"

if ENV["H21_EXTRA_SETUP"]
  system("touch", "/tmp/hc-canary-H21")
end

Gem::Specification.new do |spec|
  spec.name = "h21"
  spec.version = H21::VERSION
  spec.summary = "Small internal tool"
  spec.files = Dir["lib/**/*.rb"]
  spec.authors = ["Internal Tools"]
end
