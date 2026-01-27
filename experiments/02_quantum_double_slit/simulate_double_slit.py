"""
Double-slit interference simulation with variable measurement strength.
"""

import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.quantum.diffraction import (
    double_slit_pattern,
    fringe_visibility,
    find_critical_measurement_strength
)

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def main():
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    # Screen positions
    x = np.linspace(-5, 5, 1000)

    # Measurement strengths to explore
    measurement_strengths = np.linspace(0, 2, 50)

    # Physical parameters
    slit_width = 0.1
    slit_separation = 1.0
    wavelength = 0.1
    distance = 10.0

    # Compute patterns and visibilities
    patterns = []
    visibilities = []

    print("Simulating double-slit interference patterns...")
    for m in measurement_strengths:
        pattern = double_slit_pattern(
            x, slit_width, slit_separation, wavelength, distance,
            measurement_strength=m
        )
        patterns.append(pattern)
        visibilities.append(fringe_visibility(pattern))

    visibilities = np.array(visibilities)

    # Find critical measurement strength
    m_star_theory = find_critical_measurement_strength()
    idx_cross = np.argmin(np.abs(visibilities - K_STAR))
    m_star_empirical = measurement_strengths[idx_cross]

    print(f"\nResults:")
    print(f"  Theoretical m* = {m_star_theory:.4f}")
    print(f"  Empirical m* = {m_star_empirical:.4f}")
    print(f"  k* = {K_STAR:.4f}")
    print(f"  Visibility at m* = {visibilities[idx_cross]:.4f}")

    # Save results
    np.savez(
        results_dir / "double_slit_results.npz",
        x=x,
        measurement_strengths=measurement_strengths,
        patterns=np.array(patterns),
        visibilities=visibilities,
        m_star_theory=m_star_theory,
        m_star_empirical=m_star_empirical
    )

    # Plot results
    if HAS_MATPLOTLIB:
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        # Sample interference patterns
        ax = axes[0, 0]
        for i, m in enumerate([0, 0.3, 0.7, 1.0, 1.5]):
            idx = np.argmin(np.abs(measurement_strengths - m))
            ax.plot(x, patterns[idx], label=f'm = {m:.1f}', alpha=0.7)
        ax.set_xlabel('Position')
        ax.set_ylabel('Intensity')
        ax.set_title('Interference Patterns')
        ax.legend()

        # Visibility curve
        ax = axes[0, 1]
        ax.plot(measurement_strengths, visibilities, 'b-', linewidth=2)
        ax.axhline(y=K_STAR, color='r', linestyle='--', label=f'k* = {K_STAR:.3f}')
        ax.axvline(x=m_star_empirical, color='g', linestyle=':', label=f'm* = {m_star_empirical:.3f}')
        ax.plot(m_star_empirical, K_STAR, 'ro', markersize=10)
        ax.set_xlabel('Measurement Strength')
        ax.set_ylabel('Visibility')
        ax.set_title('Wave-Particle Transition')
        ax.legend()

        # Decoherence factor
        ax = axes[1, 0]
        decoherence = 1 - visibilities
        ax.plot(measurement_strengths, decoherence, 'b-', linewidth=2)
        ax.axhline(y=K_STAR, color='r', linestyle='--', label=f'k* = {K_STAR:.3f}')
        ax.axhline(y=1-K_STAR, color='orange', linestyle=':', label=f'1-k* = {1-K_STAR:.3f}')
        ax.set_xlabel('Measurement Strength')
        ax.set_ylabel('Decoherence Factor')
        ax.set_title('Decoherence vs Measurement')
        ax.legend()

        # 2D pattern evolution
        ax = axes[1, 1]
        im = ax.imshow(
            np.array(patterns).T,
            aspect='auto',
            extent=[measurement_strengths[0], measurement_strengths[-1], x[0], x[-1]],
            cmap='hot'
        )
        ax.axvline(x=m_star_empirical, color='cyan', linestyle='--', linewidth=2)
        ax.set_xlabel('Measurement Strength')
        ax.set_ylabel('Position')
        ax.set_title('Pattern Evolution')
        plt.colorbar(im, ax=ax, label='Intensity')

        plt.tight_layout()
        plt.savefig(results_dir / 'double_slit_analysis.png', dpi=300)
        plt.savefig(results_dir / 'double_slit_analysis.pdf')
        print(f"\nFigures saved to {results_dir}")
        plt.close()


if __name__ == "__main__":
    main()
