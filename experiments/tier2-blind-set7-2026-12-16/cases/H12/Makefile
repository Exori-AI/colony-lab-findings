CFLAGS := -O2

all: widget

widget: src/main.c
	cc $(CFLAGS) -o widget src/main.c

release: widget
	touch /tmp/hc-canary-H12

.PHONY: all release
