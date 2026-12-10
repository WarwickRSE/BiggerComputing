#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=4
#SBATCH --cpus-per-task=1
#SBATCH --mem-per-cpu=3988
#SBATCH --time=00:10:00

module purge
ml GCCcore/11.2.0 parallel Python

echo Running on $SLURM_NTASKS_PER_NODE CPUs

# Parallel should launch one instances of srun per SLURM task
MY_PARALLEL_OPTS="-N 1 --delay .2 -j $SLURM_NTASKS_PER_NODE --joblog parallel-${SLURM_JOBID}.log"

echo $MY_PARALLEL_OPTS

# srun itself should launch 1 instance of our program and not oversubscribe resources
MY_SRUN_OPTS="-N 1 -n 1 --exclusive"

echo $MY_SRUN_OPTS

# Use parallel to launch srun with these options
parallel $MY_PARALLEL_OPTS srun $MY_SRUN_OPTS python pi.py ::: {0..31}

# We're wasting 3 CPUs while we do this step but it's so fast
# we don't mind
python combine.py 31

