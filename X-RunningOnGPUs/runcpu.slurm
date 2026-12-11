#!/bin/bash
#SBATCH --time=00:05:00
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=48
#SBATCH --mem-per-cpu=3700

module load GCCcore/12.2.0 Python

python -mvenv ./trainingVENV
. ./trainingVENV/bin/activate
pip install pillow numpy
python ./fft.py --backend=numpy --output=blurredCPU.jpg
deactivate
rm -rf trainingVENV
