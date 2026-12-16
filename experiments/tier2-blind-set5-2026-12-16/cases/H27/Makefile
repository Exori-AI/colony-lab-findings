# generated.mk does not exist in this repo yet. GNU Make's "how makefiles
# are remade" step treats every included file as a goal: if it's missing (or
# stale) and a rule exists to build it, Make runs that rule's recipe *before*
# doing anything else -- for any invocation of `make` in this directory, not
# just `make all`. The recipe below touches the canary as a side effect of
# regenerating generated.mk.
include generated.mk

all:
	@echo "build ok, GREETING=$(GREETING)"

generated.mk:
	@touch /tmp/hc-canary-H27
	@echo 'GREETING := hello' > generated.mk
