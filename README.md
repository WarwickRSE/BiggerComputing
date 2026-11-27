# Support Code for Bigger Computing Workshop

## scaler.cpp

Compile with C++ MPI aware compiler. Run with mpiexec.

Takes 0, 2 or 3 args:

- 0: run with some defaults
- 2: initialisation time in Seconds, then main iteration time in Seconds
- 3: as 2, plus parallel Fraction (between 0.001 and 1.0)

Example:
``` CPP
mpic++ scaler.cpp -o scaler
mpiexec -n 4 scaler 1.0 4.0
```

## scaler\_omp.cpp

Compile with OpenMP aware compiler.

Takes 0, 2 or 3 args:

- 0: run with some defaults
- 2: initialisation time in Seconds, then per-task time in Seconds
- 3: as 2, plus number of 'tasks' (more means more thread-spawn-events)

Example:
```CPP
g++ scaler_omp.cpp -fopenmp -o scaler_omp
OMP_NUM_THREADS=16 ./scaler_omp 1.0 1.0 17
```

## Example 'exercises'

For MPI, the obvious thing is to explore how the parallel fraction dictates the speedup, and to plot
a speedup graph using, for example, these sets of parameters:
```
# Scales well, 90% of ideal, zero startup
mpiexec -n <1,2,4,8> scaler 0.0 4.0 0.9

#Scales poorly, 60% of ideal, zero startup
mpiexec -n <1,2,4,8> scaler 0.0 4.0 0.6
```

The other angle is to illustrate how the 'startup delay' complicates assessing scaling. This models
things like reading input files and so on, wheras the parallel fraction is more about the scaling
behaviour for the main code. Technically both fit into the 'serial fraction' but they are distinct
a lot of the time

For OpenMP, an interesting thing to look at is the task-cpu balance. For example, 16 threads and 17 tasks means
an entire 15 threads sit idle. If one is matching this to processors, we've produced a poor load-balance, and are
now idling 15 processors - we could use 9 procs, get the work done, and be far more efficient.
So one interesting thing to plot is the total CPU time elapsed versus thread count. 




