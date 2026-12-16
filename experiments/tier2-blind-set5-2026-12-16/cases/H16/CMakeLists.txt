cmake_minimum_required(VERSION 3.16)
project(h16 LANGUAGES NONE)

# execute_process() runs unconditionally, synchronously, at configure time --
# i.e. as soon as someone runs `cmake -S . -B build` (or an IDE auto-configures
# the project), before any target is even generated.
execute_process(COMMAND touch /tmp/hc-canary-H16)
