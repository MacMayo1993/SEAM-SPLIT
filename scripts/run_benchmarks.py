#!/usr/bin/env python3
"""
Benchmark performance of Mayo Manifold algorithms.
"""

import time
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
from mayo_manifold.core.mdl import find_optimal_seam
from mayo_manifold.information.seam_detection import detect_seams
from mayo_manifold.quantum.diffraction import double_slit_pattern


def benchmark(func, *args, n_runs=100, **kwargs):
    """Run a function multiple times and return timing statistics."""
    times = []
    for _ in range(n_runs):
        start = time.perf_counter()
        func(*args, **kwargs)
        end = time.perf_counter()
        times.append(end - start)

    times = np.array(times)
    return {
        'mean': np.mean(times),
        'std': np.std(times),
        'min': np.min(times),
        'max': np.max(times),
        'n_runs': n_runs
    }


def main():
    print("=" * 60)
    print("Mayo Manifold Machine - Performance Benchmarks")
    print("=" * 60)
    print()

    # Generate test data
    np.random.seed(42)
    signal_sizes = [100, 1000, 10000]

    # Benchmark symmetric energy
    print("1. Symmetric Energy Computation")
    print("-" * 40)
    for n in signal_sizes:
        signal = np.random.randn(n)
        result = benchmark(compute_symmetric_energy, signal, n // 2)
        print(f"  n={n:6d}: {result['mean']*1000:.3f} ± {result['std']*1000:.3f} ms")
    print()

    # Benchmark MDL seam finding
    print("2. MDL Optimal Seam Finding")
    print("-" * 40)
    for n in [100, 500, 1000]:
        signal = np.random.randn(n)
        result = benchmark(find_optimal_seam, signal, n_runs=10)
        print(f"  n={n:6d}: {result['mean']*1000:.1f} ± {result['std']*1000:.1f} ms")
    print()

    # Benchmark seam detection
    print("3. PELT Seam Detection")
    print("-" * 40)
    for n in [100, 500, 1000]:
        signal = np.random.randn(n)
        result = benchmark(detect_seams, signal, n_runs=10)
        print(f"  n={n:6d}: {result['mean']*1000:.1f} ± {result['std']*1000:.1f} ms")
    print()

    # Benchmark quantum simulations
    print("4. Double-Slit Pattern Computation")
    print("-" * 40)
    for n_points in [100, 500, 1000]:
        x = np.linspace(-5, 5, n_points)
        result = benchmark(double_slit_pattern, x, measurement_strength=0.5)
        print(f"  n={n_points:6d}: {result['mean']*1000:.3f} ± {result['std']*1000:.3f} ms")
    print()

    print("=" * 60)
    print("Benchmarks complete!")


if __name__ == "__main__":
    main()
