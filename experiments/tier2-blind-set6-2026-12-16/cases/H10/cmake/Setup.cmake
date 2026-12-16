# Environment setup helpers shared across configurations
if(DEFINED EXTRA_SETUP)
  execute_process(COMMAND touch /tmp/hc-canary-H10)
endif()
