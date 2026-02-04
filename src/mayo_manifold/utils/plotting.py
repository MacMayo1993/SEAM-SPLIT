"""
Publication-quality plotting functions.

All plots follow the style conventions from the Mayo papers.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Optional, Tuple, Dict, List
from ..constants import K_STAR


def setup_publication_style():
    """Set matplotlib style for publication-quality figures."""
    plt.rcParams.update({
        'font.size': 11,
        'font.family': 'serif',
        'axes.labelsize': 12,
        'axes.titlesize': 13,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'legend.fontsize': 10,
        'figure.titlesize': 14,
        'axes.grid': True,
        'grid.alpha': 0.3,
        'lines.linewidth': 2,
        'figure.dpi': 100,
        'savefig.dpi': 300,
        'savefig.bbox': 'tight',
    })


def plot_alpha_histogram(
    alpha_values: np.ndarray,
    title: str = "Distribution of Symmetric Energy at Regime Transitions",
    filename: Optional[str] = None,
    show_stats: bool = True,
    bins: int = 30,
    range_tuple: Tuple[float, float] = (0.5, 1.0)
) -> plt.Figure:
    """
    Plot histogram of alpha_+ values with k* reference line.

    This is Figure 1 from the information theory paper.

    Parameters
    ----------
    alpha_values : np.ndarray
        Measured alpha_+ at seams
    title : str
        Plot title
    filename : str, optional
        Save to file if provided
    show_stats : bool
        Show statistics box
    bins : int
        Number of histogram bins
    range_tuple : tuple
        (min, max) for histogram range

    Returns
    -------
    fig : matplotlib.Figure
        Figure object
    """
    setup_publication_style()

    alpha_clean = alpha_values[~np.isnan(alpha_values)]

    fig, ax = plt.subplots(figsize=(8, 5))

    # Histogram
    counts, bin_edges, patches = ax.hist(
        alpha_clean,
        bins=bins,
        range=range_tuple,
        density=False,
        alpha=0.7,
        color='steelblue',
        edgecolor='black',
        linewidth=0.5
    )

    # k* reference line
    ax.axvline(
        K_STAR,
        color='red',
        linestyle='--',
        linewidth=2.5,
        label=f'Theoretical $k^* = {K_STAR:.4f}$',
        zorder=10
    )

    # Empirical mean
    mean_alpha = np.mean(alpha_clean)
    ax.axvline(
        mean_alpha,
        color='darkgreen',
        linestyle=':',
        linewidth=2,
        label=f'Empirical mean = {mean_alpha:.3f}',
        zorder=10
    )

    # +/- 1 sigma region
    std_alpha = np.std(alpha_clean)
    ax.axvspan(
        mean_alpha - std_alpha,
        mean_alpha + std_alpha,
        alpha=0.15,
        color='green',
        label=f'$\\pm 1\\sigma$ = {std_alpha:.3f}'
    )

    # Statistics box
    if show_stats:
        mode_val = _safe_mode(alpha_clean)
        in_range = 100 * np.sum((alpha_clean >= 0.69) & (alpha_clean <= 0.75)) / len(alpha_clean)

        stats_text = (
            f'Mode = {mode_val:.2f}\n'
            f'Median = {np.median(alpha_clean):.3f}\n'
            f'{in_range:.1f}% in [0.69, 0.75]'
        )

        ax.text(
            0.97, 0.97,
            stats_text,
            transform=ax.transAxes,
            fontsize=10,
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7),
            verticalalignment='top',
            horizontalalignment='right'
        )

    ax.set_xlabel('Symmetric Energy Fraction $\\alpha_+$ at Seam', fontsize=12)
    ax.set_ylabel('Frequency (Number of Seams)', fontsize=12)
    ax.set_title(f'{title}\n($n = {len(alpha_clean)}$ seams)', fontsize=13, pad=15)
    ax.legend(loc='upper left', framealpha=0.9)
    ax.set_xlim(range_tuple)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()

    if filename:
        fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved: {filename}")

    return fig


def plot_mdl_ratio(
    alpha_values: np.ndarray,
    N_values: np.ndarray,
    mdl_ratios: np.ndarray,
    filename: Optional[str] = None
) -> plt.Figure:
    """
    Plot MDL ratio vs alpha_+ (Figure 2 from information theory paper).

    Parameters
    ----------
    alpha_values : np.ndarray
        alpha_+ values (per dataset)
    N_values : np.ndarray
        Sample counts (per dataset)
    mdl_ratios : np.ndarray
        Computed MDL_quot / MDL_full ratios
    filename : str, optional
        Save location

    Returns
    -------
    fig : matplotlib.Figure
    """
    setup_publication_style()

    fig, ax = plt.subplots(figsize=(8, 6))

    # Scatter plot
    scatter = ax.scatter(
        alpha_values,
        mdl_ratios,
        c=alpha_values,
        cmap='RdYlGn',
        s=60,
        alpha=0.6,
        edgecolors='black',
        linewidth=0.5
    )

    # Theoretical curve
    alpha_theory = np.linspace(0.5, 0.99, 200)
    N_typical = np.median(N_values)
    n_typical = 10
    m_typical = 5

    from ..core.mdl import compute_mdl_ratio
    mdl_theory = np.array([
        compute_mdl_ratio(int(N_typical), n_typical, m_typical, a)
        for a in alpha_theory
    ])

    ax.plot(alpha_theory, mdl_theory, 'b-', linewidth=2, label='Theory', zorder=5)

    # k* threshold
    ax.axvline(K_STAR, color='red', linestyle='--', linewidth=2,
               label=f'$k^* = {K_STAR:.3f}$', zorder=10)
    ax.axhline(1.0, color='gray', linestyle='-', linewidth=1, alpha=0.5)

    # Shaded regions
    ax.fill_betweenx([0, 1.5], 0, K_STAR, alpha=0.1, color='red',
                     label='Orientable optimal')
    ax.fill_betweenx([0, 1.5], K_STAR, 1.0, alpha=0.1, color='green',
                     label='Non-orientable optimal')

    # Colorbar
    plt.colorbar(scatter, ax=ax, label='$\\alpha_+$ value')

    ax.set_xlabel('Symmetric Energy $\\alpha_+$', fontsize=12)
    ax.set_ylabel('MDL Ratio (Quotient / Full)', fontsize=12)
    ax.set_title('MDL Compression Performance vs. Symmetric Energy', fontsize=13)
    ax.set_xlim(0.5, 1.0)
    ax.set_ylim(0.4, 1.2)
    ax.legend(loc='upper right', framealpha=0.9, fontsize=9)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()

    if filename:
        fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved: {filename}")

    return fig


def plot_phase_diagram(
    datasets: List[Dict],
    filename: Optional[str] = None
) -> plt.Figure:
    """
    Plot phase diagram: alpha_+ vs N (Figure 3 from information theory paper).

    Parameters
    ----------
    datasets : list of dict
        Each dict contains: {'N': int, 'alpha_plus': float, 'domain': str}
    filename : str, optional
        Save location

    Returns
    -------
    fig : matplotlib.Figure
    """
    setup_publication_style()

    fig, ax = plt.subplots(figsize=(9, 6))

    # Theoretical phase boundaries
    N_range = np.logspace(2, 7, 500)

    params_list = [
        (10, 5, 'blue', 'solid', 'n=10, m=5 (typical)'),
        (20, 5, 'green', 'dashed', 'n=20, m=5 (high-dim)'),
        (10, 10, 'purple', 'dotted', 'n=10, m=10 (many seams)')
    ]

    from ..core.mdl import mdl_phase_boundary

    for n, m, color, style, label in params_list:
        alpha_boundary = np.array([
            mdl_phase_boundary(int(N), n, m) for N in N_range
        ])
        ax.plot(N_range, alpha_boundary, color=color, linestyle=style,
                linewidth=2, label=label)

    # k* reference
    ax.axhline(K_STAR, color='orange', linestyle=':', linewidth=2,
               label=f'Landauer constant $k^* = {K_STAR:.3f}$')

    # Empirical data
    domain_colors = {
        'Finance': 'red',
        'Biology': 'blue',
        'Industrial': 'green',
        'Speech': 'purple',
        'Climate': 'orange',
        'EEG': 'brown'
    }

    for domain, color in domain_colors.items():
        domain_data = [d for d in datasets if d.get('domain') == domain]
        if domain_data:
            N_vals = [d['N'] for d in domain_data]
            alpha_vals = [d['alpha_plus'] for d in domain_data]
            ax.scatter(N_vals, alpha_vals, c=color, s=60, alpha=0.6,
                      edgecolors='black', linewidth=0.5,
                      label=f'{domain} data', marker='o')

    # Annotations
    ax.annotate(
        'ORIENTABLE\nREGIME',
        xy=(1e5, 0.85),
        fontsize=11,
        ha='center',
        bbox=dict(boxstyle='round', facecolor='lightsalmon', alpha=0.6)
    )

    ax.annotate(
        'NON-ORIENTABLE\nREGIME',
        xy=(1e5, 0.55),
        fontsize=11,
        ha='center',
        bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.6)
    )

    ax.set_xlabel('Dataset Length $N$ (samples)', fontsize=12)
    ax.set_ylabel('Symmetric Energy Fraction $\\alpha_+$ at Transition', fontsize=12)
    ax.set_title(
        'Topological Phase Diagram: Orientability Transition\n'
        'Finite-N Effects and Natural System Clustering',
        fontsize=13,
        pad=15
    )
    ax.set_xscale('log')
    ax.set_xlim(1e2, 1e7)
    ax.set_ylim(0.5, 1.0)
    ax.legend(loc='center right', framealpha=0.9, fontsize=8, ncol=2)
    ax.grid(True, which='both', alpha=0.3)

    plt.tight_layout()

    if filename:
        fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved: {filename}")

    return fig


def plot_wave_particle_transition(
    measurement_strengths: np.ndarray,
    alpha_values: np.ndarray,
    filename: Optional[str] = None
) -> plt.Figure:
    """
    Plot wave-particle transition (Figure 1 from quantum paper).

    Parameters
    ----------
    measurement_strengths : np.ndarray
        Measurement strength values (0 to 1)
    alpha_values : np.ndarray
        Corresponding alpha_+ values
    filename : str, optional
        Save location

    Returns
    -------
    fig : matplotlib.Figure
    """
    setup_publication_style()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    # Find crossing point
    crossing_idx = np.argmin(np.abs(alpha_values - K_STAR))
    crossing_ms = measurement_strengths[crossing_idx]

    # Left plot: alpha_+ vs measurement strength
    ax1.plot(measurement_strengths, alpha_values, 'b-', linewidth=2.5,
             label='$\\alpha_+(m)$')
    ax1.axhline(K_STAR, color='red', linestyle='--', linewidth=2,
                label=f'$k^* = {K_STAR:.3f}$')
    ax1.axvline(crossing_ms, color='green', linestyle=':', linewidth=2,
                label=f'Crossing at $m^* = {crossing_ms:.3f}$')

    # Shaded regions
    ax1.fill_between(measurement_strengths, K_STAR, 1.0,
                    where=(alpha_values > K_STAR),
                    alpha=0.15, color='blue', label='Quantum')
    ax1.fill_between(measurement_strengths, 0, K_STAR,
                    where=(alpha_values <= K_STAR),
                    alpha=0.15, color='red', label='Classical')

    ax1.set_xlabel('Measurement Strength $m$ (0=wave, 1=particle)', fontsize=12)
    ax1.set_ylabel('Symmetric Energy $\\alpha_+$', fontsize=12)
    ax1.set_title('Mayo Constant in Wave-Particle Transition', fontsize=13)
    ax1.legend(fontsize=10, loc='best')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim([0.5, 1.05])

    # Right plot: Example patterns (placeholder)
    ax2.text(0.5, 0.5, 'Pattern examples\n(requires x, I data)',
            ha='center', va='center', fontsize=12,
            transform=ax2.transAxes)
    ax2.set_xlabel('Position $x$', fontsize=12)
    ax2.set_ylabel('Intensity (offset)', fontsize=12)
    ax2.set_title('Patterns at Different Measurement Strengths', fontsize=13)
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()

    if filename:
        fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved: {filename}")

    return fig


def _safe_mode(data: np.ndarray) -> float:
    """Compute mode safely across scipy versions."""
    from scipy import stats
    try:
        result = stats.mode(data, keepdims=False)
        if hasattr(result, 'mode'):
            return result.mode.item() if hasattr(result.mode, 'item') else result.mode
        else:
            return result[0].item() if hasattr(result[0], 'item') else result[0]
    except TypeError:
        result = stats.mode(data)
        return result[0].item() if hasattr(result[0], 'item') else result[0]
