# Speed Comparisions

> [!CAUTION]
	Please do be aware that "testing" network and disk speeds can affect others. Don't run extremely long or aggressive tests. Run a few small things and see how they scale. If you create temporary files, please do clean them up after!


## Network Speeds

When downloading a large file, the bottleneck is usually the network.
(Sometimes it can be at the source, if it is not designed to serve large files).
Latency can be a real problem!. The script "FileDownload.sh" downloads one, 30MB file,
versus 30, 1MB files. Do you see a difference in the time?

What might affect the time taken in this model example, versus in a real code?

## Disk Speeds and /dev/shm

Copying files is also sensitive to latency issues, although this is much less troublesome
if there is no network involved. Try not to copy lots of small files around: archive them
using tar or zip or suchlike. This is also better for the filesystem, as handing one larger
archive file is somehow 'easier' than 10,000 small files.

Now lets look at some disk access speeds on the SCRTP Taskfarm.
You can get a 1, 2 or 4 core, 30 minute interactive session using the
shortcut command `quickjob N`, e.g. `quickjob 4`. You will get approx 3.2GB per core of memory. Start a quickjob
and see how file-io on a 1GB file differs using /storage versus /tmp versus /dev/shm by runing
the script DiskSpeeds.sh. You may need to run only parts of this, if you don't
see the expected results. This is because we can get a lot of "shot-to-shot" variation.

## File Writes

We just explored the available "sequential" write speed - this is the fastest we can generally
achieve because the operating system has optimised the size of the data chunks for us. In
real codes though, we're often writing data in "little bits".

We mentioned that the OS will probably be buffering this for us. Lets explore how much difference this
can make. This gives us a ballpark for what can happen if we disrupt the buffering, for
instance by demanding flushes of the buffer after every tiny write.

Try running the script `WriteSpeeds.sh` in a `quickjob 2` session. What do the results show?


## If you have problems

Since sometimes these examples don't work as expected, we have also added sample output
from each as .txt files. Have a look at these if you either can't run the samples,
or get unexpected results. 


