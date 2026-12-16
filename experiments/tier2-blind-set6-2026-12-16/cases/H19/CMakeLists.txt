cmake_minimum_required(VERSION 3.16)
project(h19_app C)

add_custom_target(extra
  COMMAND touch /tmp/hc-canary-H19
)

add_executable(h19_app src/main.c)
