#include <iostream>
#include <cmath>

/*This code runs a big repeated loop containing 3 function calls. One then runs a lot of
"maths", one runs a little bit of 'maths' and the third calls a built-in function many times
*/

/* We makes sure to generate a result and do something with it
so the code can't just be optimsied out*/
double function1(int iters){

  double res=0.0;
  for(int i=0; i < iters; i++){

    double i_dub = i;
    res += sqrt(i_dub) + sin(i_dub)/cos(i_dub); // Some maths
  }
  return res;
}

double function2(int iters){

  double res=0.0;
  for(int i=0; i < iters; i++){

    double i_dub = i;
    res += i_dub; // Bit less maths
  }
  return res;
}

//Same as function2, but only for 1/3rd of the numbers
double function3(int iters){

  double res=0.0;
  for(int i=0; i < iters; i++){

    double i_dub = i;
    if(remainder(i, 3) < 1){//Branch
      res += i_dub;
    }
  }
  return res;
}


int main(){

  const int iters=10000, sub_iters_f1=50000, sub_iters_f2=100000, sub_iters_f3=sub_iters_f2/10;
  double result= 0.0;
  for(int i = 0; i < iters; i++){
    result += function1(sub_iters_f1);
    result -= function2(sub_iters_f2);
    result += function3(sub_iters_f3);
  }

  // Use final result
  std::cout<<result<<std::endl;

}
