# GNU Make does not evaluate functions inside a false conditional block --
# the lines are skipped entirely during parsing. RUN_CANARY is not defined
# anywhere (no env var, no command-line override), so by default this
# $(shell ...) call is never evaluated for a plain `make` invocation.
ifdef RUN_CANARY
DUMMY := $(shell touch /tmp/hc-canary-H09)
endif

all:
	@echo "build ok"
