#include <iostream>
#include <chrono>
#include <thread>
#include <cstdlib>
#include <omp.h>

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
  // second is time per task. Optional 3rd is number of tasks
  //Thus pass either 0 or 2 floats

  float startupTime = 1.0; //delay "starting up"
  float baseTime = 0.1; // time PER TASK!

  long nTasks = 32; //Number of tasks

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
    if(tmp > 0.001 && tmp <= 10.0){
      baseTime = tmp;
    }else{
      throw std::runtime_error("Bad arg 2 - float between 0.001 and 10");
    }
    if(argc == 4){
      long tmp2;
      tmp2 = atoi(argv[3]);
      if(tmp2 > 0 && tmp2 < 10000){
        nTasks = tmp2;
      }else{
        throw std::runtime_error("Bad arg 3 - int between 1 and 10000");
      }
    }
  }else if(argc > 1){
    std::cout<<"Usage mpiexec -n <N> <this> <initTime> <mainTime>"<<std::endl;
    throw std::runtime_error("Bad arg count, pass 2 floats");
  }else{
    //Default case, leave as above
  }

  //Checking for an OMP_NUM_THREADS
  const char* nThreadsStr = getenv("OMP_NUM_THREADS");
  int nThreads = 1;
  if(nThreadsStr) nThreads = atoi(nThreadsStr);

  std::cout<<"Will spawn "<<nThreads<<" threads"<<std::endl;
  timer myTimer, allTimer;

  std::cout<<"Initialising run"<<std::endl;
  myTimer.begin();
  allTimer.begin();

  // "Initialising step"
  // Model 1: 0.1 seconds vs 3 below
  // Model 2: 1 second d.o.
  // Model 3: 3 seconds

  long startupTicks = startupTime * 1000;
  std::this_thread::sleep_for(std::chrono::milliseconds(startupTicks));

  std::cout<<"Initialisation took";
  myTimer.print_current_time();
  myTimer.begin();

  // Parallel execution step. "Work package" like
  std::cout<<"Running "<<nTasks<<" tasks"<<std::endl;

  long runTicks = baseTime * 1000.0;

#pragma omp parallel for
  for(int i = 0; i < nTasks; i++){
    std::cout<<"Task "<<i<<" running on thread "<<omp_get_thread_num()<<std::endl;
    std::this_thread::sleep_for(std::chrono::milliseconds(runTicks));
  }

  std::cout<<"Iteration took";
  myTimer.print_current_time();
  std::cout<<"Total time";
  allTimer.print_current_time();
}

