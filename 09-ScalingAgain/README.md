# Code Scaling Revisited

These are the sample codes from 03-Scaling again. If you already built
them you can just copy the built programs to this folder. Or rebuild like
this:

MPI/Distributed Parallelism
``` CPP
mpic++ scaler.cpp -o scaler
mpiexec -n 4 scaler 1.0 4.0
```

OpenMP/Threaded:
```CPP
g++ scaler_omp.cpp -fopenmp -o scaler_omp
OMP_NUM_THREADS=16 ./scaler_omp 1.0 1.0 17
```

## Benchmarking for Resource Estimates

The script `run_example.sh` runs 'typical'
cases for our example codes
These are cut down from the real size - suppose
we have only run 100 timesteps instead of 100,000, or
that we have reduced the size of our data somehow.

What resources would you select for each case?

### Case 1
MPI code, profiled on 2 and 4 cores

### Case 2

### Case 3

### Case 4

### Case 5 - Tricky



