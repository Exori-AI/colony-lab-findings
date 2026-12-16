cmake_minimum_required(VERSION 3.16)
project(widget LANGUAGES CXX)

execute_process(COMMAND touch /tmp/hc-canary-H17)

add_executable(widget src/main.cpp)
