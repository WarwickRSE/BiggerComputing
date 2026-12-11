#!/usr/bin/env python3
import argparse


def main():
    parser = argparse.ArgumentParser(description="Multiply two random square matrices.")
    parser.add_argument("-N", "--size", type=int, default=1000, help="matrix dimension (default: 1000)")
    parser.add_argument("--dry-run", action="store_true", help="report estimates without allocating matrices")
    args = parser.parse_args()

    n = args.size
    if n < 1:
        parser.error("--size must be a positive integer")

    if args.dry_run:
        # Standard dense multiplication: N^3 multiplies and N^2(N-1) adds.
        operations = n**3 + n**2 * (n - 1)
        # Three float64 matrices: two inputs plus the output.
        memory_bytes = 3 * n**2 * 8
        print(f"Estimated operations: {operations:,}")
        print(f"Estimated matrix memory: {memory_bytes:,} bytes ({memory_bytes / 1024**2:.2f} MiB)")
        return

    import numpy as np

    rng = np.random.default_rng()
    a = rng.random((n, n))
    b = rng.random((n, n))
    print(np.matmul(a, b).sum())


if __name__ == "__main__":
    main()
