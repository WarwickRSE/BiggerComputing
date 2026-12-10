# Code Scaling Examples

These sample codes show how programs behave when given more resources.
They are designed to 'scale' in particular ways to illustrate this.

First, we need to build the programs and understand them. Then we can
run them, record the timings, and see how they respond when given more
cores to work with.

## scaler.cpp

This is a simple parallel code. It scales exactly as we command, 
because the "work" it does is just timed waits. We can use this
to explore scaling in a controlled fashion.

Compile with C++ MPI aware compiler. Run with mpiexec.

The code takes 0, 2 or 3 args:

- 0: run with some defaults
- 2: initialisation time in Seconds, then main iteration time in Seconds
- 3: as 2, plus parallel Fraction (between 0.001 and 1.0)

Example:
``` CPP
mpic++ scaler.cpp -o scaler
mpiexec -n 4 scaler 1.0 4.0
```

## plot\_scalings.sh

This uses the program scaler, which we just built, and runs one of 4 'example' scenarios.
The default is a mixed one, with multiple factors. There is also 'perfect' and
'ok', plus 'startup' which shows a problem we can run into if we just reduce our
runtime to examine scaling, but we have some irreducible startup delay.

The default script tests on 1 to 8 cores. If you have access to more, you may
want to edit the loop to go further.

Run the scenarios as shown below and look at the scaling plots. How do the examples react
when given more resources? Can you extract the scaling behaviour from the data?
For instance, if we double the cores from 2 to 4, do we get twice as fast?

```
# A Mixed scenario
./plot_scalings.sh

# OR the perfect scenario
./plot_scalings.sh perfect

# Or one with only 'OK' scaling
./plot_scalings.sh ok
```

### Tricky Case

We've included a "startup delay" to model a code which has to e.g. read some inputs before
running the parallel part. The idea is that this part takes "about as long" in a test
job as it does in a real one.
Thus if we 'scale down' for a test job by just reducing the time taken by the
parallel part, so it takes only "about as long"
as this start-up section, we get apparently very bad scaling, even if the real part
scales perfectly. 

You can explore this effect by running the code directly, with perfect scaling but
different ratios between the times taken. For example

```
# Scales perfectly, 100% of ideal, costly startup
# Start-up time 2 seconds. Parallel part 2-seconds on one core
mpiexec -n <1,2,4,8> scaler 2.0 2.0 1.0

# Scales perfectly, 100% of ideal, less costly startup
mpiexec -n <1,2,4,8> scaler 0.5 2.0 1.0
```


## scaler\_omp.cpp

This code runs a series of tasks, by parallelising a single loop
using OpenMP (threads). In this case each task takes a certain amount
of time, and we see, like in the ButtonGame, how the number of tasks
and the number of processors interplay.

Compile with OpenMP aware compiler.

The code takes 0, 2 or 3 args:

- 0: run with some defaults
- 2: initialisation time in Seconds, then per-task time in Seconds
- 3: as 2, plus number of 'tasks' (more means more thread-spawn-events)

Example:
```CPP
g++ scaler_omp.cpp -fopenmp -o scaler_omp
OMP_NUM_THREADS=16 ./scaler_omp 1.0 1.0 17
```

## plot\_scalings\_omp.sh

Here we show how the balance between the part of the code which
is parallel, here the main loop, and the part which is not. Like
the previous script, this one runs several "scenarios". The example
has a small serial component before the main loop. Perfect has
only the main loop, here with 8 tasks, and so scales perfectly.
Bad scaling has a large serial component.

```
# A Mixed scenario
./plot_scalings_omp.sh

# OR the perfect scenario
./plot_scalings_omp.sh perfect

# Or one with Bad scaling
./plot_scalings_omp.sh bad
```

You might wonder whether there are costs to scheduling the tasks, and
so whether a large number shows an overhead. On my machine it does
not seem to. You run the example below to see on yours

```
# Very large number of tasks
./plot_scalings_omp.sh overheads
```

### Trickier Example

Task-based systems, with not many tasks, get interesting when we can't evenly divide into batches.
For instance, suppose we have 8 threads and 17 tasks. 7 of our threads will need to run
2 tasks each. One will have to run 3. The others will only sit idle.

This is fine on a normal computer, but on a Cluster, we'll have to ask for 8 CPUs, 
and 7 of them will be idle for 33% of our runtime. Is this efficient?

Try running these examples. Which one has the least processor idle time?
(You can work this out by multiplying the total time by the number of threads.
The optimal is 17-core-seconds)

```CPP
OMP_NUM_THREADS=16 ./scaler_omp 1.0 1.0 17
OMP_NUM_THREADS=8 ./scaler_omp 1.0 1.0 17
OMP_NUM_THREADS=9 ./scaler_omp 1.0 1.0 17
OMP_NUM_THREADS=17 ./scaler_omp 1.0 1.0 17
```



