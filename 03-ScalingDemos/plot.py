#! /usr/bin/env python

import matplotlib.pyplot as plt
from sys import argv

with open("timings.txt") as f:
    values = [float(line) for line in f if line.strip()]

cores = values[0::2]   # 1st, 3rd, 5th... lines
times = values[1::2]   # 2nd, 4th, 6th... lines

plt.plot(cores, times, "o-", label="Measured")

# Ideal linear scaling for comparison: T(1) / cores
plt.plot(cores, [times[0] / c for c in cores], "--", label="Ideal")

plt.xscale("log", base=2)
plt.yscale("log", base=2)
plt.xticks(cores, [str(int(c)) for c in cores])
plt.xlabel("Cores")
plt.ylabel("Time (s)")
plt.title("Timing plot for problem '{}'".format(argv[1]))
plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()
plt.savefig("scaling.png", dpi=150)
plt.show()
