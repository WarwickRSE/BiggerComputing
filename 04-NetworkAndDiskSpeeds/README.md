# Speed Comparisions

> [!CAUTION]
	Please do be aware that "testing" network and disk speeds can affect others. Don't run extremely long or aggressive tests. Run a few small things and see how they scale. If you create temporary files, please do clean them up after!


## Network Speeds

When downloading a large file, the bottleneck is usually the network.
(Sometimes it can be at the source, if it is not designed to serve large files).
Latency can be a real problem!. The script "FileDownload.sh" downloads one, 30MB file,
versus 30, 1MB files. Do you see a difference in the time?

What might affect the time taken in this model example, versus in a real code?

## Disk Speeds


## Using /dev/shm

On the SCRTP taskfarm, you can get a 1, 2 or 4 core, 30 minute interactive session using the
shortcut command `quickjob`. You will get approx 3.2GB per core of memory. Start a quickjob
and see how file-io on a 5GB file differs using /storage versus /tmp versus /dev/shm by exploring
the commands in the script DiskSpeeds.sh. You may need to run only parts of this, if you don't
see the expected results. This is because we can get a lot of "shot-to-shot" variation.

