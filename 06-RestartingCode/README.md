# An Example Restartable Job

Here we show an example of a program that can be restarted automatically
by submitting the job and then a continuation. The script `run_pi_submission.sh`
will automatically submit 3 jobs for us. One does half of our calculation,
the second does the other half, and a third will never run.


## About the Program

The underlying code estimates the value for pi (3.14159) using a very simple,
and fairly intuitive, algorithm.

If I draw a square, with sides of length 2 (cm, inches, angstrom, km etc), and
draw a circle inside it as big as possible (so diameter of 2, radius of 1), then:

Area of square  = 2 * 2
                = 4

Area of circle  = pi * 1^2
                = pi

I throw darts at my square over and over. They all land inside the square
and cover it uniformly. Then the fraction which fall inside the circle is
the ratio of the areas:

![A circle, drawn inside a square, and spotted with some darts](./Darts.png)

Fraction = pi / 4

Now I can just count the total darts and the number inside the circle and
approximate pi. The more we throw, the better we get. After about a million
we are doing pretty well!

The program runs this approximation, but might not quite reach a
stable, converged state. It exits with `exit(1)` indicating this, as opposed
to `exit(0)` which means success.

### IMPORTANT - Restarting with a fixed RNG seed

We want this program to produce the same result every time, so that we know
it will take exactly two job submissions to complete. This means fixing the
seed (initial randomness) for the RNG. But that means two things:

1. We need to know if we are running for the first time, or restarting and act correctly
2. We need to output the current RNG state so a continuation really "continues"

## Running the Example

You can submit the three jobs in this example using the script `run_pi_example.sh`
This will first remove some cache files from previous runs (if present) and then
submit. The third job this submits will never run unless (not by our design) the
second submission somehow fails.

### Getting the job id

If you examine the script, you will see some unusual syntax. This is to let us
'capture' the job id, and use it in the next line. Here's an explanation of the first line
which looks like:

`id1=$(sbatch --wrap="python3 pi.py" | cut -d " " -f 4)`

- `$()` This is a "subshell" - it runs a whole command and returns the result
- id1= [DO NOT INSERT ANY SPACES around the '=' sign] - stores the result of the right-hand-side into a variable, id1
- So `id1=$(...)` runs the command denoted ... and stores the result
- sbatch - submits a job to the queue
- --wrap="python3 pi.py" is a short way to submit a job when everything is the default - 1 core etc
- `|` is a way to combine two commands. It's called a pipe and feeds the result of the left-side into the command on the right
- `cut -d " " -f 4` - cut splits a line of text on the delimiter given by -d, and then prints the 4th field

For the next submission, we have to use the result, `id1` as an input. We have

`id2=$(sbatch --dependency=afternotok:$id1 --wrap="python3 pi.py" | cut -d " " -f 4)`

Everything here is like before, except that we add a segment

- `--dependency=afternotok` This tells slurm that this job runs after some other exits badly (notok)
- `:$id1` The colon separates 'notok' from the id, and here we plug in the variable `$id1`


## Appyling this to your own Code

If you have code you need to checkpoint and restart, do you see how you might apply this
model there? What do you need to output to properly restart your code? Consider this
(not-exhaustive) checklist to see:

- [ ] Is there a 'sensible' place to stop your code?
- [ ] What values need to be written out?
- [ ] What precision do you need to write to?
- [ ] Do you need a restart to be indistinguishable from a continuous run?
- [ ] Is there hidden state like an RNG?
- [ ] How big is your restart data?
- [ ] Does your code write to /tmp and if so do those files need to be preserved?
