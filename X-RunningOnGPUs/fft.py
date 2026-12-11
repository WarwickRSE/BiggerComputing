#!/usr/bin/env python3
"""Blur example.jpg on a selected GPU using NumPy and CuPy's cuFFT backend.

Install NumPy, Pillow, and the CuPy package matching your CUDA version.
Example pip install command for CUDA 12.2: pip install cupy-cuda12x
"""

import argparse
import sys

import numpy as np
from PIL import Image


def blurNumpy(pixels, sigma):
        height, width = pixels.shape[:2]
        fy = np.fft.fftfreq(height)[:, None]
        fx = np.fft.rfftfreq(width)[None, :]
        kernel = np.exp(-2 * np.pi**2 * sigma**2 * (fy**2 + fx**2))
        spectrum = np.fft.rfft2(pixels, axes=(0, 1))
        blurred = np.fft.irfft2(spectrum * kernel[:, :, None], s=(height, width), axes=(0, 1))
        return np.clip(np.rint(blurred), 0, 255).astype(np.uint8)


def blurCupy(cp, pixels, sigma, device):
        with cp.cuda.Device(device):
                gpuPixels = cp.asarray(pixels)
                height, width = pixels.shape[:2]
                fy = cp.fft.fftfreq(height)[:, None]
                fx = cp.fft.rfftfreq(width)[None, :]
                kernel = cp.exp(-2 * np.pi**2 * sigma**2 * (fy**2 + fx**2))
                spectrum = cp.fft.rfft2(gpuPixels, axes=(0, 1))
                blurred = cp.fft.irfft2(spectrum * kernel[:, :, None], s=(height, width), axes=(0, 1))
                clipped = cp.clip(cp.rint(blurred), 0, 255).astype(cp.uint8)
                return cp.asnumpy(clipped)


def main():
        parser = argparse.ArgumentParser(description="Gaussian blur example.jpg using cuFFT.")
        parser.add_argument("--input", default="example.jpg", help="input image path (default: example.jpg)")
        parser.add_argument("--device", type=int, default=0, help="GPU index (default: 0)")
        parser.add_argument("--backend", choices=("auto", "cupy", "numpy"), default="auto", help="FFT backend (default: auto)")
        parser.add_argument("--sigma", type=float, default=5.0, help="blur radius (default: 5)")
        parser.add_argument("--output", default="blurred.jpg", help="output image path")
        args = parser.parse_args()
        if not np.isfinite(args.sigma) or args.sigma <= 0:
                parser.error("--sigma must be a positive finite number")

        cp = None
        if args.backend != "numpy":
                try:
                        import cupy as cp
                except (ImportError, OSError) as exc:
                        if args.backend == "cupy":
                                sys.exit(f"Error: CuPy is required for the cupy backend. {exc}")

        if cp is not None:
                try:
                        count = cp.cuda.runtime.getDeviceCount()
                except cp.cuda.runtime.CUDARuntimeError as exc:
                        if args.backend == "cupy":
                                sys.exit(f"Error: no usable CUDA GPU found: {exc}")
                        cp = None
                else:
                        if count == 0:
                                if args.backend == "cupy":
                                        sys.exit("Error: no CUDA GPU found.")
                                cp = None
                        elif not 0 <= args.device < count:
                                sys.exit(f"Error: GPU index must be between 0 and {count - 1}.")

        use_cupy = cp is not None
        caught_errors = (OSError,) + ((cp.cuda.runtime.CUDARuntimeError,) if use_cupy else ())

        try:
                with Image.open(args.input) as image:
                        pixels = np.asarray(image.convert("RGB"), dtype=np.float32)

                if use_cupy:
                        result = blurCupy(cp, pixels, args.sigma, args.device)
                else:
                        result = blurNumpy(pixels, args.sigma)

                Image.fromarray(result).save(args.output)
        except caught_errors as exc:
                sys.exit(f"Error: {exc}")

        print(f"Image blurred from {args.input} to {args.output}")


if __name__ == "__main__":
        main()

