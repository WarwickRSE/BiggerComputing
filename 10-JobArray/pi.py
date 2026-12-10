#! /usr/bin/env python3

import numpy as np
import os

#This function generates N random numbers in a 2D space from 0 to 1 and 
#works out which of the numbers are inside a unit circle. It then returns the number
#of points inside the circle and the total number of points generated.
def pi_estimate(N, rng):
    # Generate N random points in 2D space
    x = rng.random(N)
    y = rng.random(N)
    
    # Calculate the distance from the origin for each point
    distances = np.sqrt(x**2 + y**2)
    
    # Count how many points are inside the unit circle (distance < 1)
    inside_circle = np.sum(distances < 1)
    
    return inside_circle, N

if __name__ == "__main__":

    task_id = int(os.environ.get("SLURM_ARRAY_TASK_ID", "0"))
    rng = np.random.default_rng(np.random.SeedSequence([1232910, task_id]))

    N = 10000000  # Number of random points to generate
    inside_circle, total_points = pi_estimate(N, rng)

    # Each array task writes its counts to its own file.
    with open(f"pi_estimate_{task_id}.txt", "w") as f:
        f.write(f"{inside_circle}\n{total_points}\n")
