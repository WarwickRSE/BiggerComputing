# Multiple things in one Slurm job

We mentioned that a slurm submission is just a script, 
and that means you are not limited to running only
one thing within it. As long as you do not
oversubscribe your resources, you are free to divide them as you wish.

This is also discussed in [our docs](https://docs.scrtp.warwick.ac.uk/taskfarm-pages/tf-slurm-pages/tf-parsrun.html)

## A simple loop

The submission script `simple_loop.slurm` runs the same
pi.py program as before, but this time it expects a single
integer to be passed for its 'id', rather than this being
part of a job array. We run 32 rounds of the program and
then run the combine step as the last part of the job.

Try submitting this and viewing the output. Do you see what
it is doing and how it works?

## A loop to manage our own resources

Sometimes we might think we can better juggle our resources
than we can explain how to the scheduler. The submission
script `background_loop.slurm` lets us run the program
on 4 processors at a time, and then combine them like before.

NOTE: if you are managing a lot of jobs see the next section
on GNU parallel, which may well do this for you already. 

Try submitting this and viewing the output. Do you see what
it is doing and how it works?

A few hints:
- `seq` with 3 arguments is the start, stride and end
- `&` at the end of a command leaves it running in the background
- `wait` means wait until all background commands finish
- `date +"%T.%3N"` prints the current time with milliseconds

## More complicated examples

We wont show the full flexibility here, because it is almost
endless. But you can see how you could run quite complicated
workflows if you wished. Beware though, because doing this
manually gets hard quite fast, and if you have to change
to a proper tool you may have quite a lot of work to re-do. Use
these 'hacks' for simple cases only!

