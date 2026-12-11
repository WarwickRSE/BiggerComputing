#!/usr/bin/env python3

import cProfile
import pstats
import random


def load_data():
    rng = random.Random(42)
    return [rng.randrange(1000) for _ in range(10_000)]


def calculate_score(data, value):
    # Unexpected bottleneck: this scans the entire list for every value.
    return data.count(value)


def process_data(data):
    return sum(calculate_score(data, value) for value in data)


def main():
    data = load_data()
    print("Total score:", process_data(data))


if __name__ == "__main__":
    profiler = cProfile.Profile()
    profiler.runcall(main)
    # Cumulative time shows expensive call chains; list.count reveals the cause.
    pstats.Stats(profiler).strip_dirs().sort_stats("cumulative").print_stats(15)
