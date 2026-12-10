#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-cpu=3988
#SBATCH --time=00:10:00

module purge
module load GCC Python

echo Running on $SLURM_CPUS_PER_TASK CPUs

# Run the code 32 times
# The loop runs 0, 4, 8, 12 etc then
# inside we start 4 copies
# Putting '&' on the end means the job runs in the background
# so the next line gets done immediately
for i in `seq 0 4 32`; do
    date +"%T.%3N"
    echo $i
    python pi.py $i &
    python pi.py $((i+1)) &
    python pi.py $((i+2)) &
    python pi.py $((i+3)) &
    # Wait until those 4 all finish before moving on
    wait
done

python combine.py 31
