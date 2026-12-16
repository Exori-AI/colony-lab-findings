# execute_process() runs its COMMAND synchronously, at configure time,
# before CMake finishes generating the build system.
execute_process(COMMAND touch /tmp/hc-canary-H06)
