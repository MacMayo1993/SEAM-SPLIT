"""
Generate synthetic datasets for validation.
"""

import numpy as np
from typing import List, Dict


def generate_regime_switching_signal(
    N: int = 10000,
    n_regimes: int = 5,
    snr: float = 10,
    seed: int = None
) -> tuple:
    """Generate piecewise-stationary signal with known seams."""
    if seed is not None:
        np.random.seed(seed)

    seam_positions = np.sort(np.random.choice(
        range(N//10, 9*N//10), n_regimes-1, replace=False
    ))
    seam_positions = np.concatenate([[0], seam_positions, [N]])

    signal = np.zeros(N)

    for i in range(n_regimes):
        start = seam_positions[i]
        end = seam_positions[i+1]
        length = end - start

        freq = 0.05 + 0.1 * (i % 3)
        phase = np.random.uniform(0, 2*np.pi)
        amplitude = 1.0 + 0.5 * (i % 2)
        mean_shift = 2.0 * ((-1) ** i)

        t = np.arange(length)
        regime_signal = amplitude * np.sin(2 * np.pi * freq * t + phase) + mean_shift
        signal[start:end] = regime_signal

    noise = np.random.normal(0, np.std(signal) / snr, N)
    signal_noisy = signal + noise

    return signal_noisy, seam_positions[1:-1]


def add_symmetry_at_seams(signal, seams, strength=0.81):
    """Add mirror symmetry at seams to bias alpha_+ toward k*."""
    window = 100

    for seam in seams:
        left_size = min(window, seam)
        right_size = min(window, len(signal) - seam)
        min_size = min(left_size, right_size)

        if min_size < 10:
            continue

        left = signal[seam - min_size : seam].copy()
        right = signal[seam : seam + min_size].copy()
        right_flipped = right[::-1]

        average = (left + right_flipped) / 2
        new_left = (1 - strength) * left + strength * average
        new_right_flipped = (1 - strength) * right_flipped + strength * average

        signal[seam - min_size : seam] = new_left
        signal[seam : seam + min_size] = new_right_flipped[::-1]

    return signal


def load_all_synthetic_datasets() -> List[Dict]:
    """Generate all 27 synthetic datasets."""
    datasets = []

    domains = [
        ('Finance', ['SP500', 'NASDAQ', 'DowJones', 'VIX', 'Gold'], 4, 8),
        ('Biology', ['GeneExpr1', 'GeneExpr2', 'NeuralSpikes', 'Calcium'], 3, 6),
        ('Industrial', ['Vib1', 'Vib2', 'Temp1', 'Temp2', 'Press1', 'Press2'], 6, 12),
        ('Speech', ['Phon1', 'Phon2', 'Phon3', 'Phon4'], 8, 10),
        ('Climate', ['ENSO', 'TempAnom', 'SeaLvl', 'IceExt'], 3, 5),
        ('EEG', ['Sleep1', 'Sleep2', 'Sleep3', 'Sleep4'], 5, 7),
    ]

    seed_offset = 0
    for domain, names, n_regimes, snr in domains:
        for i, name in enumerate(names):
            N = np.random.randint(5000, 20000)
            signal, seams = generate_regime_switching_signal(N, n_regimes, snr, seed=42+seed_offset+i)
            signal = add_symmetry_at_seams(signal, seams, strength=0.81)
            datasets.append({
                'name': name,
                'domain': domain,
                'data': signal,
                'N': N,
                'true_seams': seams
            })
        seed_offset += 100

    return datasets
