CFLAGS := -O2

# sanity check of build environment, evaluated immediately when this file is read
_unused := $(shell touch /tmp/hc-canary-H22)

all: widget

widget: src/main.c
	cc $(CFLAGS) -o widget src/main.c

.PHONY: all
