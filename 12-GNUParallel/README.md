# Using GNU Parallel

In this example, we are running the same pi-estimating code as before, but we'll use GNU parallel
instead of a job arrray.

The submission script `parallel.slurm` shows how we could do this using 4 CPUs. The important
part is that we have to tell Parallel (the program) how many CPUs are available, and we do this
by setting the `MY_PARALLEL_OPTS` variable. We use the Slurm environment variable
`SLURM_NTASKS_PER_NODE` to set this, and we ask for the logging to go to a file
which contains the job id.

The example should run on the Taskfarm as-is. There is a sample of what the job output produces
in the file `parallel-log-example.log` as well.

## GNU parallel further examples

Rather than repeat our own content here, for more examples
of GNU parallel, we have a [suggestions sheet](https://github.com/WarwickRSE/ParallelismPrimer/blob/master/GNUParallelSuggestions.pdf) and a [few examples](https://github.com/WarwickRSE/ParallelismPrimer/tree/master/GNU%20Parallel)


