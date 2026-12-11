#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem-per-cpu=3988
#SBATCH --time=00:10:00

module purge
module load GCC Python

# Run the code 32 times
for i in `seq 32`; do
    echo $i
    python pi.py $i
done

python combine.py 31

