#!/bin/bash

#Transfer 30 MB as 30 1M files
# Capture total time

transfer_30(){
  for i in {1..30};
    do wget -q https://github.com/WarwickRSE/BiggerComputing/blob/main/04-NetworkAndDiskSpeeds/sample1MB ;
  done
}

transfer_1(){
  wget -q https://github.com/WarwickRSE/BiggerComputing/blob/main/04-NetworkAndDiskSpeeds/sample30MB 
}


# Run the function and time it
TIMEFORMAT="%2Us vs %2Rs"
echo "Time taken shown as User versus Real"
echo "This means how much time was spent working, versus how much went by"
echo "Transfering as 30x1MB"
time transfer_30
echo "Transfering as 1x30MB"
time transfer_1
