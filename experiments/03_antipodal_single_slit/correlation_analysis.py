"""
Correlation analysis for antipodal detections.

Analyzes correlations between particles detected in antipodal regions.
"""

import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR


def compute_antipodal_correlation(positions: np.ndarray, threshold: float = 0.0) -> float:
    """
    Compute correlation between antipodal detections.

    Correlation measures how often particles appear on opposite sides
    versus the same side of the threshold.
    """
    upper = positions > threshold
    lower = positions <= threshold

    # For sequential pairs, count same-side vs opposite-side
    if len(positions) < 2:
        return 0.0

    same_side = np.sum(upper[:-1] == upper[1:])
    opposite_side = np.sum(upper[:-1] != upper[1:])

    total = same_side + opposite_side
    if total == 0:
        return 0.0

    # Correlation: (same - opposite) / total, normalized to [-1, 1]
    return (same_side - opposite_side) / total


def main():
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    print("Antipodal Correlation Analysis")
    print("=" * 50)
    print("This experiment probes ℤ₂ symmetry breaking at k*.")
    print(f"\nThe Mayo constant k* = {K_STAR:.6f} predicts:")
    print("- Correlation ≈ 0 for m < m*")
    print("- Correlation → 1 for m >> m*")
    print("- Critical transition at m* ≈ 0.735")

    # Placeholder simulation
    np.random.seed(42)
    n_trials = 1000
    positions = np.random.randn(n_trials)  # Gaussian approximation

    corr = compute_antipodal_correlation(positions)
    print(f"\nSimulated correlation (random): {corr:.4f}")
    print("(Expected: ≈ 0 for uncorrelated data)")


if __name__ == "__main__":
    main()
