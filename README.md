# Support Code for Bigger Computing Workshop

## scaler.cpp

Compile with C++ MPI aware compiler. Run with mpiexec.

Takes 0, 2 or 3 args:

- 0: run with some defaults
- 2: initialisation time in Seconds, then main iteration time in Seconds
- 3: as 2, plus parallel Fraction (between 0.001 and 1.0)

