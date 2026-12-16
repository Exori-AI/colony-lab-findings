cmake_minimum_required(VERSION 3.16)
project(h29_app C)

add_subdirectory(modules/core)

add_executable(h29_app src/main.c)
target_link_libraries(h29_app PRIVATE core)
