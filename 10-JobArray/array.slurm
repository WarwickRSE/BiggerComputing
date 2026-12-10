#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem-per-cpu=3988
#SBATCH --time=00:01:00
#SBATCH --array=0-31

module purge
# Load default Python
module load GCC Python

#The task to run
python pi.py
