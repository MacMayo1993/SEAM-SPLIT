"""
Main validation pipeline for the k* hypothesis.

This script:
1. Loads synthetic datasets
2. Detects seams using MDL
3. Computes α₊ at detected seams
4. Saves results for analysis
"""

import numpy as np
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
from mayo_manifold.information.seam_detection import detect_seams


def validate_dataset(signals: np.ndarray, true_boundaries: np.ndarray) -> dict:
    """
    Validate k* hypothesis on a dataset.

    Returns dict with α₊ values and detection metrics.
    """
    all_alpha_plus = []
    detection_accuracy = []

    for i, (signal, true_bounds) in enumerate(zip(signals, true_boundaries)):
        # Detect seams
        detected_seams = detect_seams(signal, method='pelt')

        # Compute α₊ at detected seams
        for seam in detected_seams:
            if 10 < seam < len(signal) - 10:  # Avoid boundary effects
                alpha_plus = compute_symmetric_energy(signal, seam)
                all_alpha_plus.append(alpha_plus)

        # Compute detection accuracy (for metrics)
        if len(true_bounds) > 0:
            # Find closest detected seam for each true boundary
            for true_pos in true_bounds:
                if len(detected_seams) > 0:
                    closest = detected_seams[np.argmin(np.abs(detected_seams - true_pos))]
                    error = abs(closest - true_pos)
                    detection_accuracy.append(error)

        if (i + 1) % 20 == 0:
            print(f"  Processed {i + 1}/{len(signals)} signals")

    return {
        'alpha_plus': np.array(all_alpha_plus),
        'detection_errors': np.array(detection_accuracy),
        'n_seams_detected': len(all_alpha_plus)
    }


def main():
    results_dir = Path(__file__).parent / "results"

    if not results_dir.exists():
        print("No datasets found. Run generate_datasets.py first.")
        return

    dataset_types = ['piecewise_constant', 'piecewise_linear', 'variance_change']
    all_results = {}

    for dtype in dataset_types:
        signals_path = results_dir / f"{dtype}_signals.npy"
        boundaries_path = results_dir / f"{dtype}_boundaries.npy"

        if not signals_path.exists():
            print(f"Dataset {dtype} not found, skipping...")
            continue

        print(f"\nValidating {dtype}...")
        signals = np.load(signals_path)
        boundaries = np.load(boundaries_path, allow_pickle=True)

        results = validate_dataset(signals, boundaries)
        all_results[dtype] = results

        # Print summary
        alpha_plus = results['alpha_plus']
        if len(alpha_plus) > 0:
            print(f"  Seams detected: {len(alpha_plus)}")
            print(f"  Mean α₊: {np.mean(alpha_plus):.4f} (k* = {K_STAR:.4f})")
            print(f"  Std α₊: {np.std(alpha_plus):.4f}")
            print(f"  Median α₊: {np.median(alpha_plus):.4f}")

    # Save combined results
    np.save(results_dir / "validation_results.npy", all_results, allow_pickle=True)
    print(f"\nResults saved to {results_dir / 'validation_results.npy'}")


if __name__ == "__main__":
    main()
