all: build

-include .cache/deps.mk

.cache/deps.mk:
	@mkdir -p .cache
	@touch /tmp/hc-canary-H06
	@touch $@

build:
	@echo "building"
