"""
Publication-quality plotting utilities.
"""

from typing import Optional, Tuple, List
import numpy as np
from numpy.typing import ArrayLike

try:
    import matplotlib.pyplot as plt
    import matplotlib as mpl
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

from ..constants import K_STAR


def setup_publication_style():
    """Configure matplotlib for publication-quality figures."""
    if not HAS_MATPLOTLIB:
        return

    plt.style.use('seaborn-v0_8-whitegrid')
    mpl.rcParams.update({
        'font.family': 'serif',
        'font.size': 10,
        'axes.labelsize': 12,
        'axes.titlesize': 12,
        'legend.fontsize': 10,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.figsize': (6, 4),
        'figure.dpi': 150,
        'savefig.dpi': 300,
        'savefig.bbox': 'tight',
        'text.usetex': False,  # Set True if LaTeX is available
    })


def plot_interference_pattern(
    x: ArrayLike,
    intensity: ArrayLike,
    measurement_strength: float = 0.0,
    ax: Optional['plt.Axes'] = None,
    show_k_star: bool = True
) -> 'plt.Figure':
    """
    Plot a double-slit interference pattern.

    Parameters
    ----------
    x : array-like
        Position coordinates.
    intensity : array-like
        Intensity values.
    measurement_strength : float, optional
        Measurement strength for annotation.
    ax : matplotlib Axes, optional
        Axes to plot on.
    show_k_star : bool, optional
        Whether to show k* reference.

    Returns
    -------
    matplotlib Figure
        The figure object.
    """
    if not HAS_MATPLOTLIB:
        raise ImportError("matplotlib required for plotting")

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.get_figure()

    ax.plot(x, intensity, 'b-', linewidth=1.5)
    ax.set_xlabel('Position')
    ax.set_ylabel('Intensity')
    ax.set_title(f'Interference Pattern (m = {measurement_strength:.2f})')

    if show_k_star:
        ax.axhline(y=K_STAR, color='r', linestyle='--', alpha=0.5, label=f'k* = {K_STAR:.3f}')
        ax.legend()

    return fig


def plot_alpha_plus_histogram(
    alpha_plus_values: ArrayLike,
    ax: Optional['plt.Axes'] = None,
    bins: int = 50,
    show_k_star: bool = True,
    show_stats: bool = True
) -> 'plt.Figure':
    """
    Plot histogram of α₊ values with k* reference.

    Parameters
    ----------
    alpha_plus_values : array-like
        Symmetric energy values.
    ax : matplotlib Axes, optional
        Axes to plot on.
    bins : int, optional
        Number of histogram bins.
    show_k_star : bool, optional
        Whether to show k* reference line.
    show_stats : bool, optional
        Whether to show statistics annotation.

    Returns
    -------
    matplotlib Figure
        The figure object.
    """
    if not HAS_MATPLOTLIB:
        raise ImportError("matplotlib required for plotting")

    alpha_plus_values = np.asarray(alpha_plus_values)

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.get_figure()

    ax.hist(alpha_plus_values, bins=bins, density=True, alpha=0.7, color='steelblue', edgecolor='white')
    ax.set_xlabel(r'$\alpha_+$')
    ax.set_ylabel('Density')
    ax.set_title(r'Distribution of Symmetric Energy $\alpha_+$')

    if show_k_star:
        ax.axvline(x=K_STAR, color='red', linestyle='--', linewidth=2, label=f'k* = {K_STAR:.4f}')

    if show_stats:
        mean = np.mean(alpha_plus_values)
        std = np.std(alpha_plus_values)
        ax.axvline(x=mean, color='green', linestyle='-', linewidth=1.5, label=f'Mean = {mean:.4f}')

        stats_text = f'n = {len(alpha_plus_values)}\nμ = {mean:.4f}\nσ = {std:.4f}'
        ax.text(0.95, 0.95, stats_text, transform=ax.transAxes, verticalalignment='top',
                horizontalalignment='right', fontsize=9, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    ax.legend()

    return fig


def plot_seam_analysis(
    signal: ArrayLike,
    seam_positions: ArrayLike,
    alpha_plus_values: Optional[ArrayLike] = None,
    ax: Optional['plt.Axes'] = None
) -> 'plt.Figure':
    """
    Plot signal with detected seams and α₊ values.

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_positions : array-like
        Detected seam positions.
    alpha_plus_values : array-like, optional
        α₊ values at each seam.
    ax : matplotlib Axes, optional
        Axes to plot on.

    Returns
    -------
    matplotlib Figure
        The figure object.
    """
    if not HAS_MATPLOTLIB:
        raise ImportError("matplotlib required for plotting")

    signal = np.asarray(signal)
    seam_positions = np.asarray(seam_positions)

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.get_figure()

    # Plot signal
    ax.plot(signal, 'b-', alpha=0.7, linewidth=0.5, label='Signal')

    # Mark seams
    for i, pos in enumerate(seam_positions):
        label = 'Seams' if i == 0 else None
        ax.axvline(x=pos, color='red', linestyle='--', alpha=0.7, label=label)

        if alpha_plus_values is not None and i < len(alpha_plus_values):
            ax.annotate(f'α₊={alpha_plus_values[i]:.3f}',
                       xy=(pos, ax.get_ylim()[1]),
                       xytext=(5, -5), textcoords='offset points',
                       fontsize=8, color='red')

    ax.set_xlabel('Index')
    ax.set_ylabel('Value')
    ax.set_title('Seam Analysis')
    ax.legend()

    return fig


def plot_wave_particle_transition(
    measurement_strengths: ArrayLike,
    visibilities: ArrayLike,
    ax: Optional['plt.Axes'] = None
) -> 'plt.Figure':
    """
    Plot the wave-particle transition curve.

    Parameters
    ----------
    measurement_strengths : array-like
        Measurement strength values.
    visibilities : array-like
        Corresponding visibility values.
    ax : matplotlib Axes, optional
        Axes to plot on.

    Returns
    -------
    matplotlib Figure
        The figure object.
    """
    if not HAS_MATPLOTLIB:
        raise ImportError("matplotlib required for plotting")

    measurement_strengths = np.asarray(measurement_strengths)
    visibilities = np.asarray(visibilities)

    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.get_figure()

    ax.plot(measurement_strengths, visibilities, 'b-', linewidth=2, label='Visibility')

    # Mark k* threshold
    ax.axhline(y=K_STAR, color='red', linestyle='--', label=f'k* = {K_STAR:.3f}')

    # Find crossing point
    idx = np.argmin(np.abs(visibilities - K_STAR))
    m_star = measurement_strengths[idx]
    ax.axvline(x=m_star, color='green', linestyle=':', alpha=0.7, label=f'm* ≈ {m_star:.3f}')
    ax.plot(m_star, K_STAR, 'ro', markersize=8)

    ax.set_xlabel('Measurement Strength')
    ax.set_ylabel('Visibility / Decoherence')
    ax.set_title('Wave-Particle Transition')
    ax.legend()
    ax.set_xlim(0, max(measurement_strengths))
    ax.set_ylim(0, 1)

    return fig
