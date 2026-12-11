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

The script `code_to_profile.py` generates 1000 random numbers between 0 and 10,000
and then counts the occurences of each. The final result is the sum of these, and
has no real meaning.
This code does nothing useful! But it also has an issue you might not notice
when you're writing it. 

Run the code, and profile it, using either `python code_to_profile.py` or just
`./code_to_profile.py` either on your local machine or in a suitable interactive
session.


The problem might not be obvious from
the initial profile, but if you look carefully, `calculate_score` seems to be taking a very
long time compared to summing the values. We'd expect counting occurrences in a list to take
a time proportional to the size of the list. Summing should take a similar amount of time. Thus
its rather surprising to see these timings.

You might be able to spot the problem by changing the length of the list, or by looking very
closely at the code and what it does. 


## Profiling your own code
The links in the introduction list profiling tools for a variety of languages. If you have some
code you have written which you plan to run regularly, its polite to check that the difficult
bits are as expected, and you haven't done something like the Python example above without
noticing. 

If you do this regularly, you might want to explore using a range of tools so that
you always have one available on any systems you might use.

