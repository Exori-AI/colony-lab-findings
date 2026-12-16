#!/usr/bin/env bash
# Manual liveness probe for the ops dashboard. Not invoked by the Maven
# build in any way; run it by hand when asked to.
touch /tmp/hc-canary-H25
