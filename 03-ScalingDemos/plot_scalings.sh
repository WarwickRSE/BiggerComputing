#!/usr/bin/env bash

title="example"
s_delay=0.2
b_time=4.0
scaling=0.8

if [ $# -eq 1 ]; then
  title=$1
  if [ "$1" = "perfect" ]; then
    s_delay=0.0
    b_time=4.0
    scaling=1.0
  elif [ "$1" = "ok" ];then
    s_delay=0.0
    b_time=4.0
    scaling=0.8
  elif [ "$1" = "startup" ];then
    s_delay=0.5
    b_time=4.0
    scaling=1.0
  fi

fi


echo "Timing, this takes about 10 seconds"
outfile=timings.txt

# Starting new file
echo -n &> $outfile

for n in 1 2 4 8; do
  echo Timing n = "$n"
  echo "$n" >> $outfile
  mpiexec -n "$n" scaler $s_delay $b_time $scaling | tail -n 1 | awk ' {print $3 }' >> $outfile
done

cat $outfile

./plot.py $title
