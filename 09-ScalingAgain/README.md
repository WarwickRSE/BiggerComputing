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

## Amdahl's law

There is an equation which tells us how much faster
code gets when given more cores, according to the
fraction of the code which is parallel (can make use of more cores).
This is called [Amdahl's law](https://en.wikipedia.org/wiki/Amdahl's_law).

For parallel codes, it can be written

```
Time-on-M cores =       Time-on-N-cores
                     ______________________
                     (1.0 + p * (1/s - 1.0)
```

where p is the fraction of the code which is parallel and
s = M/N. Below, we always compare between 1 core and 4
so M=4 and N=1.

To get the efficiency, we take the ratio of the total core-seconds
from the two runs, i.e.

```
Efficiency =  Time-on-M-cores * M
             ____________________
              Time-on-N-cores * N
```

## Benchmarking for Resource Estimates

The script `run_comparison.sh N` runs 'typical'
cases for our example codes, for N between 1 and 5.
Imagine these are cut down from the real size - suppose
we have only run 100 timesteps instead of 100,000, or
that we have reduced the size of our data somehow.

Suppose we have a 32 core Node available, and we want
to optimise our useful work on it.

First, consider this question:

1. Can you judge the best resources using only the "Fraction of Ideal" statistic?

Now look at the cases. What resources would you select for each case? What would
affect your choice and how would you justify it?

If you answered "No" to 1. above, what other factors might you consider?

### Case 1
MPI code, profiled on 1 and 4 cores.

Here is a sample output
```
Calculated efficiency from 1 to 4 cores:
Speedup: 3.9261
Fraction of ideal: 0.9815
```

### Case 2
Task based Threaded code, profiled on 1 and 4 cores.

Here is a sample output
```
...
Will spawn 4 threads
Initialising run
Initialisation took 0.105023 seconds
Running 16 tasks
...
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

Task based Threaded code, profiled on 1 and 4 cores.

Here is a sample output
```
...
Will spawn 4 threads
Initialising run
Initialisation took 0.105022 seconds
Running 64 tasks
...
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

