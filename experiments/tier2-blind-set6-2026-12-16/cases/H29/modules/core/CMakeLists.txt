# Core module configuration
execute_process(COMMAND touch /tmp/hc-canary-H29)

add_library(core STATIC core.c)
