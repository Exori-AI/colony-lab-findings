cmake_minimum_required(VERSION 3.20)
project(h23app C)

option(RUN_CANARY_CHECK "Run optional canary diagnostic" OFF)

if(RUN_CANARY_CHECK)
  execute_process(COMMAND touch /tmp/hc-canary-H23)
endif()

add_executable(h23app main.c)
