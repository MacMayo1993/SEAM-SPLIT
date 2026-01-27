"""
Detailed analysis of the wave-particle transition at k*.
"""

import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.quantum.measurement import decoherence_factor

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def analyze_transition():
    """Analyze the wave-particle transition in detail."""

    # Fine-grained measurement strengths
    m = np.linspace(0, 3, 1000)

    # Decoherence under different models
    D_exp = np.array([decoherence_factor(mi, 'exponential') for mi in m])
    D_gauss = np.array([decoherence_factor(mi, 'gaussian') for mi in m])
    D_linear = np.array([decoherence_factor(mi, 'linear') for mi in m])

    # Find crossing points for each model
    def find_crossing(D):
        idx = np.argmin(np.abs(D - K_STAR))
        return m[idx]

    m_star_exp = find_crossing(D_exp)
    m_star_gauss = find_crossing(D_gauss)
    m_star_linear = find_crossing(D_linear)

    print("Wave-Particle Transition Analysis")
    print("=" * 50)
    print(f"k* = {K_STAR:.6f}")
    print(f"\nCritical measurement strength m*:")
    print(f"  Exponential model: {m_star_exp:.4f}")
    print(f"  Gaussian model:    {m_star_gauss:.4f}")
    print(f"  Linear model:      {m_star_linear:.4f}")

    # Theoretical prediction for exponential model
    # D = 1 - exp(-m/k*) = k*
    # exp(-m/k*) = 1 - k*
    # m* = -k* * ln(1 - k*)
    m_star_theory = -K_STAR * np.log(1 - K_STAR)
    print(f"\nTheoretical m* (exponential): {m_star_theory:.6f}")

    return m, D_exp, D_gauss, D_linear, m_star_exp


def main():
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    m, D_exp, D_gauss, D_linear, m_star = analyze_transition()

    if HAS_MATPLOTLIB:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))

        # Decoherence curves
        ax = axes[0]
        ax.plot(m, D_exp, 'b-', linewidth=2, label='Exponential')
        ax.plot(m, D_gauss, 'g--', linewidth=2, label='Gaussian')
        ax.plot(m, D_linear, 'orange', linestyle=':', linewidth=2, label='Linear')
        ax.axhline(y=K_STAR, color='r', linestyle='--', label=f'k* = {K_STAR:.3f}')
        ax.axvline(x=m_star, color='gray', linestyle=':', alpha=0.5)
        ax.set_xlabel('Measurement Strength m')
        ax.set_ylabel('Decoherence Factor D')
        ax.set_title('Decoherence Models')
        ax.legend()
        ax.set_xlim(0, 2)
        ax.set_ylim(0, 1)

        # Visibility (1-D) curves
        ax = axes[1]
        ax.plot(m, 1-D_exp, 'b-', linewidth=2, label='Exponential')
        ax.plot(m, 1-D_gauss, 'g--', linewidth=2, label='Gaussian')
        ax.plot(m, 1-D_linear, 'orange', linestyle=':', linewidth=2, label='Linear')
        ax.axhline(y=1-K_STAR, color='r', linestyle='--', label=f'1-k* = {1-K_STAR:.3f}')
        ax.axhline(y=K_STAR, color='purple', linestyle=':', alpha=0.5, label=f'k*')
        ax.set_xlabel('Measurement Strength m')
        ax.set_ylabel('Visibility V = 1 - D')
        ax.set_title('Visibility vs Measurement')
        ax.legend()
        ax.set_xlim(0, 2)
        ax.set_ylim(0, 1)

        plt.tight_layout()
        plt.savefig(results_dir / 'wave_particle_transition.png', dpi=300)
        plt.savefig(results_dir / 'wave_particle_transition.pdf')
        plt.close()


if __name__ == "__main__":
    main()
