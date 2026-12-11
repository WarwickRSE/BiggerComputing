# Running GPU code

Running code using GPUs requires a few changes to Slurm
scripts, and adds a few more considerations for you.

> [!CAUTION]
GPUs have memory, and this is not related to the memory in the
"host machine". Avon has NVIDIA RTX 6000s with 24GB per card
and Blythe has NVIDIA L40s with 48GB per card. It is not
always possible, or at least not performant, to split jobs
across multiple GPUs, which is the only way to "get more" GPU memory.


## Example Python Code and Submission

The sample code `fft.py` runs a simple image blurring using
either CPU (with pillow) or CUDA. Submission scripts for
Avon are also provided, `runcpu.slurm` and `rungpu.slurm`

To run this code, you will need a sample image to blur. If you have
one to use, you can add this to the script, or rename it to match
the default `example.jpg`. Specifying an input requires passing
`--input=filename`

If you don't have a suitable image, you can grab one using, for example,
`wget https://filesamples.com/samples/image/jpg/sample_1280%C3%97853.jpg`

