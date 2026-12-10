#!/bin/bash

#In this script we use the utiility 'dd'. This is a 'dumb' copy command
# which transfers data in chunks, called blocks. We specify the block size
# and number of chunks to model writing data from a program
# NOTE: there is a flag, oflag=direct. This effectively disables buffering

write_big_chunks(){
  # Writing file using 1MB chunk size
  dd if=/dev/shm/sample1G of=./sample bs=1M count=1024 oflag=direct ;
}

write_small_chunks(){
  # Writing file using 1kB chunk size. Only transfer 10 MB total as rate is LOW
  dd if=/dev/shm/sample1G of=./sample bs=4kB count=10240 oflag=direct ;
}
write_small_chunks_buffered(){
  # Writing file using 1kB chunk size. Only transfer 10 MB total. Allow buffering
  dd if=/dev/shm/sample1G of=./sample bs=4kB count=102400 ;
}



# don't re-create dummy file if it exists
if ! test -f sample1G; then
  #create a dummy 1GB file
  #creates a file, containing nothing in particular
  echo "Creating a file"
  echo "This may take about 20 seconds"
  truncate --size 1G sample1G
  #A hack. Overwrites the file with junk to 'secure delete' it
  # For us, this ensures there is apparent data present, not just 0s
  shred sample1G

  echo "File created"
fi

#Copy file "into memory"
cp sample1G /dev/shm/
echo "___________________________________________________________________________________"
echo "Copying file in big chunks. This should take a few seconds"
write_big_chunks
echo "___________________________________________________________________________________"

echo "Copying PART of file in small chunks. This should take a few seconds"
write_small_chunks
echo "___________________________________________________________________________________"

echo "Compare the rates on the commands above. How does the chunk size affect the answer?"
echo "___________________________________________________________________________________"
echo "Now we use the smaller chunk size, but allow buffering"

echo "Copying PART of file in small chunks, buffered. This should take a few seconds"
write_small_chunks_buffered
echo "___________________________________________________________________________________"
echo "How much faster is the last, buffered version, than the middle one which flushes every 4kB?"
