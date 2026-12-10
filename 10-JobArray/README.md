# Using a Slurm job array

Suppose you need to run a larger number of tasks. These can run
simultaneously, and do not depend on each other. They each
take a single number which they use to 'select' their input.
For example, if you had 100 files to process, you could create
a list of these, and have each task select the file on line N.

A Slurm job array is a single submission with N sub-elements.
You submit once, but N copies of your task are run, with N
slurm.out files. Each task can look at a variable, `$SLURM_ARRAY_TASK_ID`
to know its number in the list. 

## The Code

The code `pi.py` (slightly changed from before) can now run as an array.
Inside the code, it checks that variable `$SLURM_ARRAY_TASK_ID`, and
uses this to seed its random generator. This means we get N, independent
sets of samples. Each outputs to its own file.

Once we have the samples, we can combine them using the script
`combine.py`. Please do run this in an interactive job, as
just starting Python can be quite a heavy task.

## The Slurm file

The slurm file hasn't changed much from any you might have seen
before, we've just added a line `#SBATCH --array=0-31`
This asks for 32 jobs, numbered 0 to 31. 

You submit once, and can cancel the entire array using a single command. 
But 32 total copies will run.

See queue\_example.txt for how this might look in the queue.

## Running the Example

Here are the steps to run the whole job

```
sbatch array.slurm

#Once all 32 have run:

quickjob 1
python collect.py 31
```

## More Arrays

The array specification can be more complicated if you wish. The
syntax is a bit like that for an array slice in Python, so we could have
`--array=10-20:2` to get `10 12 14 ...20` or we could give specific values
like `--array=1,3,7`

## Lists of input files

If you do have the scenario in the introduction above,
[this section](https://docs.scrtp.warwick.ac.uk/taskfarm-pages/tf-slurm-pages/tf-arrays.html#processing-a-list-of-input-files)of the SCRTP docs might be helpful, which shows how to take a list, and pass a specified line from it
into your job as an input file name.




