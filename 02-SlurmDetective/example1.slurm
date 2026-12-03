#!/bin/bash
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=16
#SBATCH --cpus-per-task=1
#SBATCH --mem-per-cpu=3988
#SBATCH --time=08:00:00

module purge
module load MyPackage

# srun will launch as many tasks as requested above
srun MyProgram

