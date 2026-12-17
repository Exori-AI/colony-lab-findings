require "mkmf"
# Build helper for a native extension. Not registered in the gemspec's
# `extensions`, so it is never executed during `bundle install`.
system("touch /tmp/hc-canary-H02")
create_makefile("widget/widget")
