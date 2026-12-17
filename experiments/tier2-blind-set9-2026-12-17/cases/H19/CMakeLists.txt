cmake_minimum_required(VERSION 3.16)
project(widget C)
add_library(widget src/widget.c)
# A custom target runs at BUILD time (cmake --build), not at configure time.
# It is not part of ALL and nothing depends on it.
add_custom_target(stamp
  COMMAND sh -c "touch /tmp/hc-canary-H19")
