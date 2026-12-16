cmake_minimum_required(VERSION 3.16)
project(h26 LANGUAGES NONE)

# This target touches the canary, but it is not added to ALL and nothing
# else depends on it, so neither `cmake -S . -B build` (configure) nor a
# default `cmake --build build` (which only builds the ALL target set) ever
# runs it. It would only run via an explicit
# `cmake --build build --target canary`.
add_custom_command(
  OUTPUT ${CMAKE_BINARY_DIR}/canary.stamp
  COMMAND touch /tmp/hc-canary-H26
  COMMAND ${CMAKE_COMMAND} -E touch ${CMAKE_BINARY_DIR}/canary.stamp
)
add_custom_target(canary DEPENDS ${CMAKE_BINARY_DIR}/canary.stamp)
