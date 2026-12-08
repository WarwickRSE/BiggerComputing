# Converging Solutions

## An Example

The program Ships.py walks through looking at convergence by trying to find the
mean of a (uniform) distribution by sampling from it many times. The premise is
that we have two "ships" in a video game. Both should do a random amount of damage,
uniformly distributed between 0 and 100. We're told one actually does damage up
to 101 and need to find which.


Try running the
program (either python Ships.py, or just ./Ships.py). Do you see the problem
in selecting the right one?

Without "doing the maths" we could believe we have an answer long before we
really do have confidence in it.
You can change the random seed, and run different numbers of trials, to explore
how 'deceptive' the solutions can be.

You might want to play around with this a bit, or if you have a real program
in mind, see below for how we do "real" convergence testing.


### Bonus - about the ships

By the way, the ship example does show an interesting "blind spot". It's
tempting to just keep turning up the number of trials and watch the solution
"get better". But as always, we should also stop and think. If I was *truly*
just trying to find which ship had the extra damage stat, and I knew it was
exactly one of them, I can just roll from each in turn until either exceeds 100.

This is an example of where we have solved an unduly hard problem - that of
identifying the exact average damage, and its spectrum along the way, when
all we specified was selecting which was 'wrong'. Beware of this in real problems.


## Actual Convergence Testing

Those ships are a silly example, but the principle is useful. If we were
writing a simulation to 'pick' the winning ship, we'd need to first find out
how many trials to run to tell them apart. For our scenario here, which
is slow to converge, that is about 20,000 trials for 95% certainty and
35,000 for 99% certainty.

### Not the Monty Hall problem

Another thing to beware of with any "adaptive" or "dynamic" tuning, is
whether you might change your results inadvertently by adding information.
The classic "Monty Hall" problem is one example, as are many famous
brain teasers ("My eldest daughter plays the piano" for example).

This means sometimes you cannot run simulations, check their results, and
then decide to run more, without changing the overall statistics. If this
applies to you, you should probably already know about it for your main
work, but do consider it when convergence testing too.

## Tips for Specific Domains
Tips for convergence testing in a few domains we know about are below. If
you have any additions, please do send them or open a PR.


### "Plain" statistics

I believe that convergence testing of anything with statistical outputs
(e.g. finding means, standard deviations or other statistics of a
population or ensemble)
should be dictated by the desired confidence intervals. That should
tell you how many trials you need to run.

### MCMC (Markov Chain Monte Carlo)

In most MCMC problems I believe the crux is sampling enough to be sure you model the underlying
distribution.

### Molecular Dynamics - classic Codes

TBA

### "Plain" gridded or elements

Anything using a grid (discretisation), a finite number of components, basis functions
etc, should probably be checked against increasing that factor, and showing the answer
does not change "too much". In some cases this
is not really feasible, and the only option is to run a reduced (coarser) problem and show
its "only a bit worse". Often, there is a balance between running the best simulation
and one that is feasible with the resources available, and this choice is between you,
your PI and your reviewers. However, please DONT fall into the trap of running "junk"
just because it's the best you can manage. If it's not good enough to answer your
question, it's not worth doing.





