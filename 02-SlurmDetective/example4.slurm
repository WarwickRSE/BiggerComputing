#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --mem-per-cpu=3988
#SBATCH --time=08:00:00

module load MyPackage

srun -n 8 -c 1 MyProgram
