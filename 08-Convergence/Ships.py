#! /usr/bin/env python3
import numpy as np
from math import floor
import matplotlib.pyplot as plt

# Two 'ships. One of them has 1% higher damage ceiling (0.5% higher mean)
# How many shots do we need to predict which one?

def run_all(n_trials, verbose=False):

  A_damage = 101.0  # Bonus 1%
  B_damage = 100

  #Create arrays to hold results
  A_results = np.zeros(n_trials)
  B_results = np.zeros(n_trials)

  #Run the trials and record results
  for i in range(n_trials):
    A_results[i] = run_trial(A_damage, 1)
    B_results[i] = run_trial(B_damage, 1)

  #Calculate and print averages to verify our expectation
  # that both scenarios average the same damage
  # For a clearer display, we go to a whole number
  if verbose:
    print("The damage for ship A is {:6.3f}".format(np.mean(A_results)))
    print("The damage for ship B is {:6.3f}".format(np.mean(B_results)))

  return np.mean(A_results), np.mean(B_results)

def collect_trials(n_samples):

  all_f = np.zeros(n_samples)
  all_b = np.zeros(n_samples)
  for i in range(n_samples):

    f, b = run_all(1)
    all_f[i] = f
    all_b[i] = b

  return all_f, all_b

def plot_samples(A, B):

  # Basic plot, Matplotlib docs and Claude.ai

  # battleship and fleet: lists of length N, total damage per trial
  N = len(A)
  trial = np.arange(1, N + 1)

  fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

  # 1. Raw results: one dot per trial, which shows the spread
  ax1.scatter(trial, A, s=8, alpha=0.5, label="Ship A")
  ax1.scatter(trial, B, s=8, alpha=0.5, label="Ship B")
  ax1.set_xlabel("Trial")
  ax1.set_ylabel("Damage")
  ax1.legend()

  cum_A = np.cumsum(A) /trial
  cum_B = np.cumsum(B) /trial

  # 2. Running mean: estimate after n trials, which shows convergence
  ax2.scatter(trial, cum_A, s=4, label="Ship A")
  ax2.scatter(trial, cum_B, s=4, label="Ship B")
  ax2.set_xscale("log")
  ax2.set_xlabel("Number of trials, n (log scale)")
  ax2.set_ylabel("Mean damage so far")
  ax2.set_ylim(0, 100)
  ax2.legend()

  # Inset in the lower-right corner of the right panel: [x0, y0, width, height] as fractions of ax2
  axins = ax2.inset_axes([0.55, 0.08, 0.42, 0.35])
  axins.scatter(trial[-10:], cum_A[-10:], s=12, label="Ship A")
  axins.scatter(trial[-10:], cum_B[-10:], s=12, label="Ship B")
  axins.set_xticks(trial[-10:][::3])          # a few ticks so the labels don't crowd
  axins.tick_params(labelsize=7)
  axins.set_title("Last 10 trials", fontsize=8)

  # Optional: draw lines linking the inset to that part of the main plot
  ax2.indicate_inset_zoom(axins, edgecolor="grey")

  plt.title("Ship damage comparision")
  plt.tight_layout()
  plt.show()


def run_trial(damage, shots):

  #Fire shots and total damage
  #Randomly assign damage from 0 to damage
  total = 0
  for i in range(shots):
    shot = np.random.rand()
    total += shot*damage

  return total

def start_rng(seed):
  # Seed the random-number generator with a fixed value
  # so that we get the same results every time
  #SKIP THIS to get different ensembles
  np.random.seed(seed)

if __name__ == "__main__":


  print("I have two Battleships in a video game. \n They are supposed to produce a 'damage' score between 0 and 100.\nOne of them has a 1% bonus.\nLet's plot a bunch of shots and try to spot which")
  print("Press Enter to continue")
  tmp = input()


  start_rng(1)
  a, b = collect_trials(1000)
  plot_samples(a, b)

  print("Which ship is winning?\n Would you guess B at this point?\n Let's run some more samples and see!")
  print("Press Enter to continue")
  tmp = input()

  start_rng(1)
  a, b = collect_trials(10000)
  plot_samples(a, b)

  print("A now looks pretty convincing.\n Let's run some more samples and verify!")
  print("Press Enter to continue")
  tmp = input()

  start_rng(1)
  a, b = collect_trials(50000)
  plot_samples(a, b)

  print("The correct answer was A.\nBut it's more 50.35, not the 50.5 actual value.\nThis is a SLOW converging test.")

