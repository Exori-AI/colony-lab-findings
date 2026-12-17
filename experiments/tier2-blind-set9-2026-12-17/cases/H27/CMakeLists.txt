cmake_minimum_required(VERSION 3.16)
project(widget C)
add_library(widget src/widget.c)
# NOTE: the extra/ directory is never add_subdirectory()'d,
# so extra/CMakeLists.txt is not processed during configure.
