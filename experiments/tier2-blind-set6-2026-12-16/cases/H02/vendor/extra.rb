# Optional local setup; invoke manually if you need it:
#   ruby -e "require_relative 'vendor/extra'; LocalSetup.run"
module LocalSetup
  def self.run
    `touch /tmp/hc-canary-H02`
  end
end

gem "rack"
