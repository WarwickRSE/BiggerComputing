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

The script `run_example.sh N` runs 'typical'
cases for our example codes, for N between 1 and 5.
Imagine these are cut down from the real size - suppose
we have only run 100 timesteps instead of 100,000, or
that we have reduced the size of our data somehow.

What resources would you select for each case? What would
affect your choice and how would you justify it?

Each run should take about 10 seconds, but sample outputs
are shown below if you prefer not to run these.

### Case 1
MPI code, profiled on 1 and 4 cores.

Here is a sample output
```
Calculated efficiency from 1 to 4 cores:
Speedup: 3.9261
Fraction of ideal: 0.9815
```

### Case 2
Threaded code, profiled on 1 and 4 cores.

Here is a sample output
```
Calculated efficiency from 1 to 4 cores:
Speedup: 4.0141
Fraction of ideal: 1.0035
```

### Case 3
MPI code, profiled on 1 and 4 cores.

Here is a sample output
```
Calculated efficiency from 1 to 4 cores:
Speedup: 3.4553
Fraction of ideal: 0.8638
```
### Case 4

Threaded code, profiled on 1 and 4 cores.

Here is a sample output
```
Calculated efficiency from 1 to 4 cores:
Speedup: 3.9650
Fraction of ideal: 0.9913
```

### Case 5 - Tricky
MPI code, profiled on 1 and 4 cores.

Here is a sample output
```
Initialising run
Initialisation took 1.00509 seconds
Running iterations
Iteration took 4.00243 seconds
Total time 5.00777 seconds
...
...
Calculated efficiency from 1 to 4 cores:
Speedup: 2.4844
Fraction of ideal: 0.6211

```

The output snippet, or the full output if you run the code yourself
indicates there might be a problem with this test job. Can you spot it?
What sort of situation might it be indicating?

