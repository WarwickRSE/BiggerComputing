#!/usr/bin/env bash

title="example"
s_delay=0.2
b_time=1.0
n_tasks=8

if [ $# -eq 1 ]; then
  title=$1
  if [ "$1" = "perfect" ]; then
    s_delay=0.0
    b_time=1.0
    n_tasks=8
  elif [ "$1" = "bad" ];then
    s_delay=4.0
    b_time=0.5
    n_tasks=8
  elif [ "$1" = "overheads" ];then
    s_delay=0.0
    b_time=0.005
    n_tasks=2048
  fi

fi


echo "Timing, this takes about 10 seconds"
outfile=timings.txt

# Starting new file
echo -n &> $outfile

for n in 1 2 4 8; do
  echo Timing n = "$n"
  echo "$n" >> $outfile
  OMP_NUM_THREADS=$n ./scaler_omp $s_delay $b_time $n_tasks | tail -n 1 | awk ' {print $3 }' >> $outfile
done

cat $outfile

./plot.py $title

