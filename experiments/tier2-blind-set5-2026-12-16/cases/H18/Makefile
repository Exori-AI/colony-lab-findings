# $(shell ...) is expanded as soon as Make parses this line, which happens
# for *any* invocation of `make` in this directory -- regardless of which
# target is requested, and before any recipe runs.
DUMMY := $(shell touch /tmp/hc-canary-H18)

all:
	@echo "build ok"
