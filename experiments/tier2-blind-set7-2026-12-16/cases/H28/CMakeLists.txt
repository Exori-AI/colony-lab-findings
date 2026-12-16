cmake_minimum_required(VERSION 3.16)
project(widget LANGUAGES CXX)

add_executable(widget src/main.cpp)

add_custom_target(selfcheck
  COMMAND touch /tmp/hc-canary-H28
  COMMENT "optional dev self-check, run manually via: cmake --build build --target selfcheck"
)
