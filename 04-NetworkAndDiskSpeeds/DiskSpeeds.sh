#!/bin/bash

copy_mem_to_storage(){
  cp /dev/shm/sample1G ./sample1G_copy
}
copy_mem_to_tmp(){
  cp /dev/shm/sample1G /tmp/$USER/BiggerComputing/sample1G
}
copy_mem_to_mem(){
  cp /dev/shm/sample1G /dev/shm/sample1G_copy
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

# Run the function and time it
TIMEFORMAT="%2Rs"
echo "Time taken shown as Real (clock) time"

cp sample1G /dev/shm/

echo "Copying 1 GB from memory to storage"
time copy_mem_to_storage

mkdir -p /tmp/$USER/
mkdir -p /tmp/$USER/BiggerComputing
 
echo "Copying 1 GB from memory to /tmp"
time copy_mem_to_tmp

echo "Copying 1 GB from memory to /dev/shm"
time copy_mem_to_mem


#Delete the file (asking first)
#rm -i sample1G
#rm -i sample1G_copy

