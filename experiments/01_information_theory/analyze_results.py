"""
Statistical analysis of validation results.

This script:
1. Loads validation results
2. Performs statistical tests
3. Generates publication figures
"""

import numpy as np
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.information.validation import test_k_star_hypothesis, bootstrap_ci

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("matplotlib not available, skipping plots")


def analyze_alpha_plus_distribution(alpha_plus: np.ndarray, name: str) -> dict:
    """Perform statistical analysis of α₊ distribution."""
    results = test_k_star_hypothesis(alpha_plus)

    print(f"\n{'='*50}")
    print(f"Analysis: {name}")
    print(f"{'='*50}")
    print(f"Sample size: {results['n_samples']}")
    print(f"Mean α₊: {results['mean']:.6f}")
    print(f"Std α₊: {results['std']:.6f}")
    print(f"95% CI: [{results['ci_lower']:.6f}, {results['ci_upper']:.6f}]")
    print(f"k* = {K_STAR:.6f}")
    print(f"CI includes k*: {results['includes_k_star']}")
    print(f"z-score: {results['z_score']:.3f}")
    print(f"p-value: {results['p_value']:.6f}")

    return results


def plot_results(all_results: dict, output_dir: Path):
    """Generate publication figures."""
    if not HAS_MATPLOTLIB:
        return

    # Combine all α₊ values
    all_alpha = np.concatenate([
        r['alpha_plus'] for r in all_results.values() if len(r['alpha_plus']) > 0
    ])

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Histogram of all α₊
    ax = axes[0, 0]
    ax.hist(all_alpha, bins=50, density=True, alpha=0.7, color='steelblue', edgecolor='white')
    ax.axvline(x=K_STAR, color='red', linestyle='--', linewidth=2, label=f'k* = {K_STAR:.4f}')
    ax.axvline(x=np.mean(all_alpha), color='green', linestyle='-', linewidth=1.5,
               label=f'Mean = {np.mean(all_alpha):.4f}')
    ax.set_xlabel(r'$\alpha_+$')
    ax.set_ylabel('Density')
    ax.set_title(r'Distribution of $\alpha_+$ (All Datasets)')
    ax.legend()

    # Per-dataset histograms
    ax = axes[0, 1]
    colors = ['blue', 'green', 'orange']
    for i, (name, results) in enumerate(all_results.items()):
        if len(results['alpha_plus']) > 0:
            ax.hist(results['alpha_plus'], bins=30, density=True, alpha=0.5,
                   label=name.replace('_', ' '), color=colors[i % len(colors)])
    ax.axvline(x=K_STAR, color='red', linestyle='--', linewidth=2, label=f'k*')
    ax.set_xlabel(r'$\alpha_+$')
    ax.set_ylabel('Density')
    ax.set_title('By Dataset Type')
    ax.legend()

    # Q-Q plot against theoretical (uniform)
    ax = axes[1, 0]
    sorted_alpha = np.sort(all_alpha)
    n = len(sorted_alpha)
    theoretical = np.linspace(0, 1, n)
    ax.scatter(theoretical, sorted_alpha, alpha=0.5, s=5)
    ax.plot([0, 1], [0, 1], 'r--', label='y=x')
    ax.axhline(y=K_STAR, color='green', linestyle=':', label=f'k*')
    ax.set_xlabel('Theoretical Quantiles')
    ax.set_ylabel(r'$\alpha_+$ Quantiles')
    ax.set_title('Q-Q Plot')
    ax.legend()

    # Cumulative distribution
    ax = axes[1, 1]
    sorted_alpha = np.sort(all_alpha)
    cdf = np.arange(1, len(sorted_alpha) + 1) / len(sorted_alpha)
    ax.plot(sorted_alpha, cdf, 'b-', linewidth=2)
    ax.axvline(x=K_STAR, color='red', linestyle='--', label=f'k* = {K_STAR:.4f}')
    k_star_cdf = np.searchsorted(sorted_alpha, K_STAR) / len(sorted_alpha)
    ax.axhline(y=k_star_cdf, color='red', linestyle=':', alpha=0.5)
    ax.set_xlabel(r'$\alpha_+$')
    ax.set_ylabel('Cumulative Probability')
    ax.set_title(f'CDF (P(α₊ ≤ k*) = {k_star_cdf:.3f})')
    ax.legend()

    plt.tight_layout()
    plt.savefig(output_dir / 'alpha_plus_analysis.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'alpha_plus_analysis.pdf', bbox_inches='tight')
    print(f"\nFigures saved to {output_dir}")
    plt.close()


def main():
    results_dir = Path(__file__).parent / "results"
    results_path = results_dir / "validation_results.npy"

    if not results_path.exists():
        print("No validation results found. Run run_validation.py first.")
        return

    all_results = np.load(results_path, allow_pickle=True).item()

    # Analyze each dataset type
    combined_alpha = []
    for name, results in all_results.items():
        if len(results['alpha_plus']) > 0:
            analyze_alpha_plus_distribution(results['alpha_plus'], name)
            combined_alpha.extend(results['alpha_plus'])

    # Combined analysis
    if len(combined_alpha) > 0:
        analyze_alpha_plus_distribution(np.array(combined_alpha), "COMBINED")

    # Generate figures
    plot_results(all_results, results_dir)


if __name__ == "__main__":
    main()
