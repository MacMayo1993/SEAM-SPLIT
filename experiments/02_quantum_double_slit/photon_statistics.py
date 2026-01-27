"""
Single-photon buildup simulation demonstrating interference emergence.
"""

import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.quantum.diffraction import double_slit_pattern

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def simulate_photon_buildup(n_photons: int, pattern: np.ndarray, x: np.ndarray):
    """
    Simulate individual photon detections building up interference pattern.

    Parameters
    ----------
    n_photons : int
        Number of photons to simulate.
    pattern : np.ndarray
        Probability distribution (normalized intensity).
    x : np.ndarray
        Position coordinates.

    Returns
    -------
    np.ndarray
        Array of detected positions.
    """
    # Normalize pattern to probability distribution
    prob = pattern / np.sum(pattern)

    # Sample photon positions
    dx = x[1] - x[0]
    positions = np.random.choice(x, size=n_photons, p=prob)

    return positions


def main():
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    # Setup
    x = np.linspace(-5, 5, 500)
    np.random.seed(42)

    # Interference pattern (no measurement)
    pattern_wave = double_slit_pattern(x, measurement_strength=0.0)

    # Classical pattern (full measurement)
    pattern_particle = double_slit_pattern(x, measurement_strength=1.0)

    # At critical point
    pattern_critical = double_slit_pattern(x, measurement_strength=0.735)

    # Simulate buildup
    n_photons_list = [10, 100, 1000, 10000]

    if HAS_MATPLOTLIB:
        fig, axes = plt.subplots(3, 4, figsize=(16, 12))

        for col, n_photons in enumerate(n_photons_list):
            # Wave behavior
            positions = simulate_photon_buildup(n_photons, pattern_wave, x)
            ax = axes[0, col]
            ax.hist(positions, bins=50, density=True, alpha=0.7, color='blue')
            ax.plot(x, pattern_wave/np.trapz(pattern_wave, x), 'r-', linewidth=2)
            ax.set_title(f'Wave (m=0), n={n_photons}')
            ax.set_xlim(-5, 5)

            # Critical point
            positions = simulate_photon_buildup(n_photons, pattern_critical, x)
            ax = axes[1, col]
            ax.hist(positions, bins=50, density=True, alpha=0.7, color='green')
            ax.plot(x, pattern_critical/np.trapz(pattern_critical, x), 'r-', linewidth=2)
            ax.set_title(f'Critical (m=m*), n={n_photons}')
            ax.set_xlim(-5, 5)

            # Particle behavior
            positions = simulate_photon_buildup(n_photons, pattern_particle, x)
            ax = axes[2, col]
            ax.hist(positions, bins=50, density=True, alpha=0.7, color='orange')
            ax.plot(x, pattern_particle/np.trapz(pattern_particle, x), 'r-', linewidth=2)
            ax.set_title(f'Particle (m=1), n={n_photons}')
            ax.set_xlim(-5, 5)

        axes[0, 0].set_ylabel('Wave (m=0)')
        axes[1, 0].set_ylabel(f'Critical (m≈{0.735})')
        axes[2, 0].set_ylabel('Particle (m=1)')

        plt.suptitle('Single Photon Buildup: Wave → Particle Transition', fontsize=14)
        plt.tight_layout()
        plt.savefig(results_dir / 'photon_buildup.png', dpi=300)
        plt.savefig(results_dir / 'photon_buildup.pdf')
        print(f"Figures saved to {results_dir}")
        plt.close()


if __name__ == "__main__":
    main()
