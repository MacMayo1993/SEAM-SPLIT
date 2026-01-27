#!/usr/bin/env python3
"""
Generate all figures for the papers.

This script regenerates all publication figures from code,
ensuring reproducibility.
"""

import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold import K_STAR
from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
from mayo_manifold.information.seam_detection import detect_seams
from mayo_manifold.quantum.diffraction import double_slit_pattern, fringe_visibility

try:
    import matplotlib.pyplot as plt
    import matplotlib as mpl
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("matplotlib not available - cannot generate figures")
    sys.exit(1)


def setup_style():
    """Configure matplotlib for publication quality."""
    plt.style.use('seaborn-v0_8-whitegrid')
    mpl.rcParams.update({
        'font.family': 'serif',
        'font.size': 10,
        'axes.labelsize': 12,
        'axes.titlesize': 12,
        'legend.fontsize': 10,
        'figure.figsize': (6, 4),
        'figure.dpi': 150,
        'savefig.dpi': 300,
        'savefig.bbox': 'tight',
    })


def generate_info_theory_figures(output_dir: Path):
    """Generate figures for information theory paper."""
    print("Generating information theory figures...")

    np.random.seed(42)

    # Figure 1: α₊ histogram
    alpha_values = []
    for _ in range(500):
        n = 500
        seam = np.random.randint(100, 400)
        signal = np.concatenate([
            np.random.randn(seam),
            np.random.randn(n - seam) * np.random.uniform(0.5, 2)
        ])
        detected = detect_seams(signal)
        for s in detected:
            if 20 < s < n - 20:
                alpha_values.append(compute_symmetric_energy(signal, s))

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(alpha_values, bins=50, density=True, alpha=0.7, color='steelblue', edgecolor='white')
    ax.axvline(x=K_STAR, color='red', linestyle='--', linewidth=2, label=f'k* = {K_STAR:.4f}')
    ax.axvline(x=np.mean(alpha_values), color='green', linestyle='-', linewidth=1.5,
               label=f'Mean = {np.mean(alpha_values):.4f}')
    ax.set_xlabel(r'$\alpha_+$')
    ax.set_ylabel('Density')
    ax.set_title(r'Distribution of Symmetric Energy $\alpha_+$')
    ax.legend()
    plt.savefig(output_dir / 'figure1_histogram.pdf')
    plt.close()

    print(f"  Saved figure1_histogram.pdf")


def generate_quantum_figures(output_dir: Path):
    """Generate figures for quantum mechanics paper."""
    print("Generating quantum mechanics figures...")

    x = np.linspace(-5, 5, 1000)
    m_range = np.linspace(0, 2, 100)

    # Wave-particle transition
    visibilities = np.array([
        fringe_visibility(double_slit_pattern(x, measurement_strength=m))
        for m in m_range
    ])

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(m_range, visibilities, 'b-', linewidth=2, label='Visibility')
    ax.axhline(y=K_STAR, color='red', linestyle='--', linewidth=2, label=f'k* = {K_STAR:.4f}')

    idx = np.argmin(np.abs(visibilities - K_STAR))
    m_star = m_range[idx]
    ax.axvline(x=m_star, color='gray', linestyle=':', alpha=0.7)
    ax.plot(m_star, K_STAR, 'ro', markersize=10, label=f'm* = {m_star:.3f}')

    ax.set_xlabel('Measurement Strength')
    ax.set_ylabel('Visibility')
    ax.set_title('Wave-Particle Transition')
    ax.legend()
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 1)
    plt.savefig(output_dir / 'wave_particle_transition.pdf')
    plt.close()

    print(f"  Saved wave_particle_transition.pdf")


def main():
    setup_style()

    base_dir = Path(__file__).parent.parent
    papers_dir = base_dir / "papers"

    # Information theory figures
    info_dir = papers_dir / "information-theory" / "figures"
    info_dir.mkdir(parents=True, exist_ok=True)
    generate_info_theory_figures(info_dir)

    # Quantum mechanics figures
    quantum_dir = papers_dir / "quantum-mechanics" / "figures"
    quantum_dir.mkdir(parents=True, exist_ok=True)
    generate_quantum_figures(quantum_dir)

    print("\nAll figures generated successfully!")


if __name__ == "__main__":
    main()
