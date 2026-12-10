#! /usr/bin/env python3
import sys

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} N", file=sys.stderr)
        sys.exit(2)

    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be an integer", file=sys.stderr)
        sys.exit(2)

    if n < 0:
        print("N must be non-negative", file=sys.stderr)
        sys.exit(2)

    inside_total = 0
    points_total = 0
    for task_id in range(n + 1):
        with open(f"pi_estimate_{task_id}.txt") as f:
            inside_circle, total_points = map(int, f.read().split())
        inside_total += inside_circle
        points_total += total_points

    if points_total == 0:
        print("total point count is zero", file=sys.stderr)
        sys.exit(2)
    print(4 * inside_total / points_total)


if __name__ == "__main__":
    main()
