# Dry-runs and Resource Estimates

Some programs which risk being 'destructive', such as those which delete
files, have the option to only *show* what will be done, rather than carry
it out. Ideally, this involves only changing a flag, so that you can be
sure that the dry-run and the real-run will do the same.


## Dry-runs versus Prompting

The `rsync` utility, which synchronises files, has this option. There is a flag,
`--dry-run`, which only lists files which will be transferred. One can check this,
before removing the flag and running the "real" command

Some other utilities have different approaches. `rm` for example does not
have any 'just list' option, but does offer `rm -i` which will ask for every file.

You may have written scripts in the past which gave a similar prompt as to what
would happen, for instance printing what file will be created, or what command
will be run, before proceeding. This way of doing it is a bit less amenable
to automation, as it expects some kind of interaction.

## An Example

The script `example.py` multiplies two large(ish) matrices using Numpy's matmul.
It also supports a `--dry-run` flag, which will just print the estimated
number of operations (a proxy for the time it will take) and the estimated
memory requirements. Running the program without this flag will
instead perform the actual work, multiplying two random matrices and
printing the answer.

You may wish to try this out by running the script. Here's what it ought to show

```
python example.py --dry-run
> Estimated operations: 1,999,000,000
> Estimated matrix memory: 24,000,000 bytes (22.89 MiB)

python example.py
> 249825567.24042174   # Your number will vary
```

## Dry-Runs in real code

Many scientific codes have some concept similar to this. Some can print
memory requirements, MPI decompositions and thus good choices for CPU count,
run-time estimates etc.

Consult the documentation for packages you need to use to see if there is
such an option and how you might use it.


