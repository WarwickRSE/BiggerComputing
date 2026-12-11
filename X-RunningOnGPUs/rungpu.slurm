#!/bin/bash
#SBATCH --time=00:05:00
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=16
#SBATCH --mem-per-cpu=3700
#SBATCH --gres=gpu:quadro_rtx_6000:1

module load GCCcore/12.2.0 Python CUDA

python -mvenv ./trainingVENV
. ./trainingVENV/bin/activate
pip install cupy-cuda12x pillow numpy >& /dev/null
python ./fft.py --backend=cupy --output=blurredGPU.jpg
deactivate
rm -rf trainingVENV
