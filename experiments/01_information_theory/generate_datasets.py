"""
Generate synthetic datasets for information theory validation.

This script creates time series with known regime boundaries
for testing the k* hypothesis.
"""

import numpy as np
from pathlib import Path
import yaml

# Ensure reproducibility
np.random.seed(42)


def generate_piecewise_constant(n: int, n_regimes: int, noise_std: float = 0.1):
    """Generate piecewise constant signal with Gaussian noise."""
    boundaries = sorted(np.random.choice(range(50, n-50), n_regimes - 1, replace=False))
    boundaries = [0] + list(boundaries) + [n]

    signal = np.zeros(n)
    for i in range(n_regimes):
        mean = np.random.randn() * 2
        signal[boundaries[i]:boundaries[i+1]] = mean

    signal += np.random.randn(n) * noise_std

    return signal, np.array(boundaries[1:-1])


def generate_piecewise_linear(n: int, n_regimes: int, noise_std: float = 0.1):
    """Generate piecewise linear signal with different trends."""
    boundaries = sorted(np.random.choice(range(50, n-50), n_regimes - 1, replace=False))
    boundaries = [0] + list(boundaries) + [n]

    signal = np.zeros(n)
    current_value = 0

    for i in range(n_regimes):
        slope = np.random.randn() * 0.01
        segment_length = boundaries[i+1] - boundaries[i]
        t = np.arange(segment_length)
        signal[boundaries[i]:boundaries[i+1]] = current_value + slope * t
        current_value = signal[boundaries[i+1] - 1]

    signal += np.random.randn(n) * noise_std

    return signal, np.array(boundaries[1:-1])


def generate_variance_change(n: int, n_regimes: int):
    """Generate signal with changing variance."""
    boundaries = sorted(np.random.choice(range(50, n-50), n_regimes - 1, replace=False))
    boundaries = [0] + list(boundaries) + [n]

    signal = np.zeros(n)
    for i in range(n_regimes):
        std = np.abs(np.random.randn()) + 0.1
        signal[boundaries[i]:boundaries[i+1]] = np.random.randn(boundaries[i+1] - boundaries[i]) * std

    return signal, np.array(boundaries[1:-1])


def main():
    # Load config
    config_path = Path(__file__).parent / "config.yaml"
    if config_path.exists():
        with open(config_path) as f:
            config = yaml.safe_load(f)
    else:
        config = {
            'n_signals': 100,
            'signal_length': 1000,
            'n_regimes': 3,
            'noise_std': 0.1
        }

    output_dir = Path(__file__).parent / "results"
    output_dir.mkdir(exist_ok=True)

    n_signals = config.get('n_signals', 100)
    n = config.get('signal_length', 1000)
    n_regimes = config.get('n_regimes', 3)
    noise_std = config.get('noise_std', 0.1)

    # Generate datasets
    datasets = {
        'piecewise_constant': [],
        'piecewise_linear': [],
        'variance_change': []
    }
    true_boundaries = {
        'piecewise_constant': [],
        'piecewise_linear': [],
        'variance_change': []
    }

    print(f"Generating {n_signals} signals of each type...")

    for i in range(n_signals):
        signal, bounds = generate_piecewise_constant(n, n_regimes, noise_std)
        datasets['piecewise_constant'].append(signal)
        true_boundaries['piecewise_constant'].append(bounds)

        signal, bounds = generate_piecewise_linear(n, n_regimes, noise_std)
        datasets['piecewise_linear'].append(signal)
        true_boundaries['piecewise_linear'].append(bounds)

        signal, bounds = generate_variance_change(n, n_regimes)
        datasets['variance_change'].append(signal)
        true_boundaries['variance_change'].append(bounds)

    # Save datasets
    for name, signals in datasets.items():
        np.save(output_dir / f"{name}_signals.npy", np.array(signals))
        # Save boundaries as object array (variable length)
        np.save(output_dir / f"{name}_boundaries.npy",
                np.array(true_boundaries[name], dtype=object), allow_pickle=True)

    print(f"Datasets saved to {output_dir}")
    print(f"  - {n_signals} signals per type")
    print(f"  - Signal length: {n}")
    print(f"  - Number of regimes: {n_regimes}")


if __name__ == "__main__":
    main()
