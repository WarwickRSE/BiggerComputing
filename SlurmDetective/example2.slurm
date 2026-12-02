#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=48
#SBATCH --mem-per-cpu=3988
#SBATCH --time=08:00:00

module load MyPackage

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

./MyProgram
