#! /usr/bin/env python3

import numpy as np
import json

#This function generates N random numbers in a 2D space from 0 to 1 and 
#works out which of the numbers are inside a unit circle. It then returns the number
#of points inside the circle and the total number of points generated.
def pi_estimate(N):
    # Generate N random points in 2D space
    x = np.random.rand(N)
    y = np.random.rand(N)
    
    # Calculate the distance from the origin for each point
    distances = np.sqrt(x**2 + y**2)
    
    # Count how many points are inside the unit circle (distance < 1)
    inside_circle = np.sum(distances < 1)
    
    return inside_circle, N

if __name__ == "__main__":

    rngSeed = 1232910  # Set a seed for reproducibility
    #Now reload the RNG state from pi_estimate_rng.txt if it exists
    try:
        with open("pi_estimate_rng.json", "r") as f:
            rng_state = json.load(f)
            rng_state[1] = np.array(rng_state[1], dtype=np.uint32)  # Convert the list back to a numpy array
            np.random.set_state(tuple(rng_state))
    except FileNotFoundError:
        np.random.seed(rngSeed)  # If the file doesn't exist, use the default seed


    N = 10000000  # Number of random points to generate
    inside_circle, total_points = pi_estimate(N)

    #if there is a file called pi_estimate.txt in the current directory load it and
    #add the numbers to the current inside_circle and total_points
    try:
        with open("pi_estimate.txt", "r") as f:
            lines = f.readlines()
            if len(lines) == 2:
                inside_circle += int(lines[0].strip())
                total_points += int(lines[1].strip())
    except FileNotFoundError:
        pass

    #Write both numbers to a file called pi_estimate.txt as just the two numbers on separate lines
    with open("pi_estimate.txt", "w") as f:
        f.write(f"{inside_circle}\n{total_points}\n")
    #Now save the current RNG value for reseeding the RNG in a file called pi_estimate_rng.json
    rng_state = list(np.random.get_state())
    rng_state[1] = rng_state[1].tolist()  # Convert the numpy array to a list for JSON serialization
    with open("pi_estimate_rng.json", "w") as f:
        json.dump(rng_state, f)

    #If pi has been found correctly to n dp exit with 0
    pi_estimate_value = (inside_circle / total_points) * 4
    ndecimals = 3
    if round(pi_estimate_value, ndecimals) == round(np.pi, ndecimals):
        print(f"Rounded Pi: {round(np.pi, ndecimals)}")
        print(f"Estimated Pi: {round(pi_estimate_value, ndecimals)}")
        print(f"Pi has been estimated correctly to {ndecimals} decimal places: {pi_estimate_value}")
        exit(0)
    else:
        print(f"Rounded Pi: {round(np.pi, ndecimals)}")
        print(f"Estimated Pi: {round(pi_estimate_value, ndecimals)}")
        print(f"Pi has not been estimated correctly to {ndecimals} decimal places: {pi_estimate_value}")
        exit(1)

    #To keep running this until it converges use the following in bash
    #while ! python3 pi.py; do
    #    echo "Retrying..."
    #done

    #A dependent SLURM job can be submitted with the following command
    #sbatch --dependency=afternotok:<job_id> --wrap="python3 pi.py"
    
