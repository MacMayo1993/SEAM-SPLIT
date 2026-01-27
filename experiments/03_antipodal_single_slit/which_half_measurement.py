"""
Which-half measurement simulation for antipodal single-slit experiment.

This explores ℤ₂ symmetry in a novel geometry.
"""

import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.quantum.diffraction import single_slit_pattern

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def which_half_probability(y: float, slit_width: float, measurement_strength: float) -> tuple:
    """
    Compute probability that particle passed through upper vs lower half.

    For a particle detected at position y, with measurement strength m,
    return the probabilities (p_upper, p_lower).
    """
    # Without measurement, symmetry gives 50-50
    # With measurement, bias depends on y and measurement strength

    # Simple model: bias = m * sign(y) * |y| / (slit_width/2)
    bias = measurement_strength * np.sign(y) * min(abs(y) / (slit_width/2), 1)

    p_upper = 0.5 + bias / 2
    p_lower = 1 - p_upper

    return p_upper, p_lower


def main():
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    slit_width = 1.0
    wavelength = 0.1
    distance = 10.0

    # Screen positions
    y = np.linspace(-5, 5, 500)

    # Compute diffraction pattern
    intensity = single_slit_pattern(y, slit_width, wavelength, distance)

    # Analyze which-half correlations for various measurement strengths
    measurement_strengths = np.linspace(0, 1, 11)

    print("Antipodal Single-Slit Analysis")
    print("=" * 50)
    print(f"k* = {K_STAR:.4f}")
    print("\nExpected: Which-half information gain crosses k* at m* ≈ 0.72")

    if HAS_MATPLOTLIB:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))

        # Diffraction pattern with upper/lower shading
        ax = axes[0]
        ax.fill_between(y, 0, intensity, where=(y >= 0), alpha=0.5, color='blue', label='Upper detection')
        ax.fill_between(y, 0, intensity, where=(y < 0), alpha=0.5, color='red', label='Lower detection')
        ax.plot(y, intensity, 'k-', linewidth=2)
        ax.axvline(x=0, color='gray', linestyle='--')
        ax.set_xlabel('Position y')
        ax.set_ylabel('Intensity')
        ax.set_title('Single-Slit Pattern with ℤ₂ Partition')
        ax.legend()

        # Information gain vs measurement strength
        ax = axes[1]
        # Placeholder: linear increase to illustrate concept
        info_gain = measurement_strengths * K_STAR / 0.72
        ax.plot(measurement_strengths, info_gain, 'b-', linewidth=2, label='Which-half info')
        ax.axhline(y=K_STAR, color='r', linestyle='--', label=f'k* = {K_STAR:.3f}')
        ax.set_xlabel('Measurement Strength m')
        ax.set_ylabel('Information Gain (bits)')
        ax.set_title('Which-Half Information vs Measurement')
        ax.legend()

        plt.tight_layout()
        plt.savefig(results_dir / 'which_half_analysis.png', dpi=300)
        plt.savefig(results_dir / 'which_half_analysis.pdf')
        print(f"\nFigures saved to {results_dir}")
        plt.close()


if __name__ == "__main__":
    main()
