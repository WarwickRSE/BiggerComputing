# Profiling some test codes

Profiling means running code and logging the time taken, either by
individual lines, functions, or blocks. Here we have a code example
in C++ and in Python, both of which show some un-expected timings.

## Profiling tools
[This link](https://sig-rpc.github.io/profilers/) has a list of
tools for a few languages. Some tools are paid-options only
but may be available on cluster resources. Others are free.

> [!CAUTION]
Beware of focussing to much on performance before you have
a program which works, and gives the right answer! You should
also consider whether changes are worth-while - if getting the
last few percent makes the code harder to read or maintain then
perhaps it is better not to. Profiling gives you data: what you do
with that data is up to you!

## C++ example

The sample code `code_to_profile.cpp` is a simple piece of C++ code
which runs 3 functions in a loop.
- function1 : runs some moderately heavy maths (trig functions) many times
- function2 : runs some lightweight maths many times
- function3 : runs the same as function2, but only on every 3rd internal iteration

To compile this code on something like the Taskfarm, Clusters or a Linux system:

```
# In an interactive session (e.g. quickjob)
module load GCC

# Compile. Turn on profiling with -pg and --coverage
# Turn optimisation to level-2
g++ -pg --coverage code_to_profile.cpp -o code -O2

# Run the code, and print the raw timing
time ./code

# Process the profiling data
gprof code gmon.out

```

A sample of the output is provided in the file `sample_cpp.out`. Do you see
anything unexpected in the output? Why might this be happening? 

### Profiling on OSX

On OSX, profiling can be done using LLVM tools. However, you should always profile
code where you expect to run it, as different compilers and hardware can give
different timing results. 


## Python example


## Profiling your own code
