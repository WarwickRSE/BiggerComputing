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

