#!/usr/bin/env python3
"""
Experiment 1: Information Theory Validation

Reproduce results from "Topological Phase Transitions in Optimal Coding"
"""

import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / 'src'))

from mayo_manifold import K_STAR, compute_symmetric_energy
from mayo_manifold.information.seam_detection import detect_seams_cusum
from mayo_manifold.information.validation import statistical_validation
from generate_datasets import load_all_synthetic_datasets

OUTPUT_DIR = Path(__file__).parent / 'results'
OUTPUT_DIR.mkdir(exist_ok=True)

print("="*60)
print("MAYO MANIFOLD: INFORMATION THEORY VALIDATION")
print(f"k* = {K_STAR:.6f}")
print("="*60)


def main():
    """Run complete validation experiment."""
    print("\n[1/3] Loading datasets...")
    datasets = load_all_synthetic_datasets()
    print(f"  Loaded {len(datasets)} datasets")

    print("\n[2/3] Analyzing seams...")
    all_alphas = []

    for ds in datasets:
        seams = ds.get('true_seams', detect_seams_cusum(ds['data']))
        for seam in seams:
            alpha = compute_symmetric_energy(ds['data'], seam)
            if alpha is not None:
                all_alphas.append(alpha)

    all_alphas = np.array(all_alphas)

    print("\n[3/3] Statistical validation...")
    validation = statistical_validation(all_alphas)

    print(f"\n  Mean alpha_+: {validation['mean']:.4f}")
    print(f"  Std alpha_+:  {validation['std']:.4f}")
    print(f"  k* (theory): {K_STAR:.6f}")
    print(f"  p-value: {validation['p_value']:.4f}")

    print("\n" + "="*60)
    print("VALIDATION COMPLETE")
    print(f"Total seams: {len(all_alphas)}")
    if validation['hypothesis_accepted']:
        print("HYPOTHESIS VALIDATED: alpha_+ consistent with k*")
    print("="*60)


if __name__ == '__main__':
    main()
