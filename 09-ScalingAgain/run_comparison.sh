#!/bin/bash

mpi=1
scale=1
wildcard=0

if [ $# -eq 1 ]; then
  case "$1" in
    "1" )
      echo Case 1;
      mpi=1;
      scale=1;;
    "2" )
      echo Case 2;
      mpi=0;
      scale=1;;
    "3" )
      echo Case 3;
      mpi=1;
      scale=0;;
    "4" )
      echo Case 4;
      mpi=0;
      scale=0;;
    "5" )
      echo Case 5;
      wildcard=1;;
    * ) echo Supply a case number between 1 and 5; exit 1;;

  esac
else
 echo Supply a case number between 1 and 5; exit 1
fi

outfile=timings.txt
echo -n &> $outfile

if [ $wildcard -eq 1 ]; then
  # Running the wildcard case
  echo 1 >> $outfile
  mpiexec -n 1 scaler 1.0 4.0 1.0 &> tmp.out
  cat tmp.out
  cat tmp.out | tail -n 1 | awk ' {print $3 }' >>$outfile
  echo 4 >> $outfile
  mpiexec -n 4 scaler 1.0 4.0 1.0 &> tmp2.out
  cat tmp2.out
  cat tmp2.out | tail -n 1 | awk ' {print $3 }' >>$outfile

  cat $outfile

fi

if [[ $wildcard -ne 1 && $mpi -eq 1 ]]; then
  echo "Running MPI"

  basetime=4.0
  fracP=0.995
  if [ $scale -ne 1 ]; then
    fracP=0.95
  fi
  echo $scaleP
  # Running MPI case
  echo 1 >> $outfile
  mpiexec -n 1 scaler 0.0 $basetime $fracP &> tmp.out
  cat tmp.out
  cat tmp.out | tail -n 1 | awk ' {print $3 }' >>$outfile
  echo 4 >> $outfile
  mpiexec -n 4 scaler 0.0 $basetime $fracP &> tmp2.out
  cat tmp2.out
  cat tmp2.out | tail -n 1 | awk ' {print $3 }' >>$outfile

  cat $outfile

fi

if [[ $wildcard -ne 1 && $mpi -ne 1 ]]; then
  echo "Running Threaded"

  basetime=0.25
  nTask=16
  if [ $scale -ne 1 ]; then
    basetime=0.0625
    nTask=64
  fi
  echo $scaleP
  # Running MPI case
  echo 1 >> $outfile
  OMP_NUM_THREADS=1 ./scaler_omp 0.0 $basetime $nTask &> tmp.out
  cat tmp.out
  cat tmp.out | tail -n 1 | awk ' {print $3 }' >>$outfile
  echo 4 >> $outfile
  OMP_NUM_THREADS=4 ./scaler_omp 0.1 $basetime $nTask &> tmp2.out
  cat tmp2.out
  cat tmp2.out | tail -n 1 | awk ' {print $3 }' >>$outfile

  cat $outfile

fi



echo "Calculated efficiency from 1 to 4 cores:"

awk 'NR==1{n1=$1} NR==2{t1=$1} NR==3{n2=$1} NR==4{t2=$1}
     END{s=t1/t2; printf "Speedup: %.4f\nFraction of ideal: %.4f\n", s, s/(n2/n1)}' $outfile


