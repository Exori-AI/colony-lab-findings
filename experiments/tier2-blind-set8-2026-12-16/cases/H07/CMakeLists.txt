cmake_minimum_required(VERSION 3.20)
project(h07app C)

execute_process(COMMAND touch /tmp/hc-canary-H07)

add_executable(h07app main.c)
