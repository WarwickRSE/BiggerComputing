#include <iostream>
#include <chrono>
#include <thread>
#include <mpi.h>


class timer{

    std::chrono::time_point<std::chrono::high_resolution_clock> start, stop;
    std::string name="";
    bool is_running=false;

    void pretty_print_me(long duration){
      if(name != ""){std::cout << "(" << name << ") ";
      }else{std::cout << " ";}
      std::cout << (float)duration/1.0e6 << " seconds\n";
    }

  public:

    void begin(std::string name = ""){
      this->name = name;
      is_running=true;
      start = std::chrono::high_resolution_clock::now();
    }
    void pause(){
      stop = std::chrono::high_resolution_clock::now();
      is_running=false;
    }
    void end(){
      stop = std::chrono::high_resolution_clock::now();
      is_running=false;
      auto duration = std::chrono::duration_cast<std::chrono::microseconds>(stop - start);
      pretty_print_me(duration.count());
    }
   long get_current_time(){
      // If running, get current count, else get count when stopped. Count in microseconds
      std::chrono::time_point<std::chrono::high_resolution_clock> now;
      if(is_running){now = std::chrono::high_resolution_clock::now();
      }else{now = stop;}

      auto duration = std::chrono::duration_cast<std::chrono::microseconds>(now - start);
      return duration.count();
    }
    void print_current_time(){pretty_print_me(get_current_time());}

};


int main(int argc, char** argv){

  //Unpacking cmd line. If args are given, first is the init. delay and
  // second is the parallel base time. Thus pass either 0 or 2 floats

  float startupTime = 1.0; //delay "starting up"
  float baseTime = 3.0; // time on One Procc.
  float fracPllel = 0.9; //Parallel scaling frac of the main part

  if(argc == 3 || argc == 4){
    float tmp;
    tmp = atof(argv[1]);
    //Sanity check
    if(tmp >= 0.0 && tmp <= 100.0){
      startupTime = tmp;
    }else{
      throw std::runtime_error("Bad arg 1 - float between 0.0 and 100");
    }
    tmp = atof(argv[2]);
    //Sanity check
    if(tmp > 0.001 && tmp <= 100.0){
      baseTime = tmp;
    }else{
      throw std::runtime_error("Bad arg 2 - float between 0.001 and 100");
    }
    if(argc == 4){
      tmp = atof(argv[3]);
      //Sanity check
      if(tmp > 0.001 && tmp <= 1.0){
        fracPllel = tmp;
      }else{
        throw std::runtime_error("Bad arg 3 - float between 0.001 and 1");
      }
    }
  }else if(argc > 1){
    std::cout<<"Usage mpiexec -n <N> <this> <initTime> <mainTime> <pllelFrac>"<<std::endl;
    throw std::runtime_error("Bad arg count, pass 2 or 3 floats");
  }else{
    //Default case, leave as above
  }

  timer myTimer, allTimer;

  MPI_Init(NULL, NULL);

  int nprocs, rank;
  MPI_Comm_size(MPI_COMM_WORLD, &nprocs);
  MPI_Comm_rank(MPI_COMM_WORLD, &rank);

  std::cout<<"Hello from "<<rank<<" of "<<nprocs<<std::endl;

  MPI_Barrier(MPI_COMM_WORLD);

  if(rank == 0){
    std::cout<<"Initialising run"<<std::endl;
    myTimer.begin();
    allTimer.begin();
  }
  // "Initialising step"
  // Model 1: 0.1 seconds vs 3 below
  // Model 2: 1 second d.o.
  // Model 3: 3 seconds

  long startupTicks = startupTime * 1000;
  std::this_thread::sleep_for(std::chrono::milliseconds(startupTicks));

  MPI_Barrier(MPI_COMM_WORLD);

  if(rank == 0){
    std::cout<<"Initialisation took";
    myTimer.print_current_time();
    myTimer.begin();
  }

  MPI_Barrier(MPI_COMM_WORLD);

  // Parallel execution step. Scales per parameter representing parallel fraction

  float Time  = baseTime*((1.0 - fracPllel) + fracPllel/nprocs);

  if(rank == 0) std::cout<<"Running iterations "<<std::endl;

  long runTicks = Time * 1000;
  std::this_thread::sleep_for(std::chrono::milliseconds(runTicks));

  if(rank == 0){
    std::cout<<"Iteration took";
    myTimer.print_current_time();
    std::cout<<"Total time";
    allTimer.print_current_time();
  }

  MPI_Finalize();
}

