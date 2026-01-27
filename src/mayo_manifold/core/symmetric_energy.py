"""
Symmetric energy (α₊) computation module.

The symmetric energy α₊ quantifies the relative energy between two regimes
at a seam position, normalized to lie in [0, 1].
"""

from typing import Union, Tuple
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR, ALPHA_PLUS_MIN, ALPHA_PLUS_MAX


def compute_symmetric_energy(
    signal: ArrayLike,
    seam_position: int,
    method: str = "variance"
) -> float:
    """
    Compute the symmetric energy α₊ at a seam position.

    The symmetric energy measures the relative "weight" of the two regimes
    separated by the seam, normalized so that α₊ ∈ [0, 1].

    Parameters
    ----------
    signal : array-like
        Input signal or time series.
    seam_position : int
        Index of the seam (boundary between regimes).
    method : str, optional
        Method for computing energy: "variance", "entropy", or "power".
        Default is "variance".

    Returns
    -------
    float
        The symmetric energy α₊, where values near k* ≈ 0.721 indicate
        optimal gauge-fixing.

    Examples
    --------
    >>> import numpy as np
    >>> signal = np.concatenate([np.random.randn(50), np.random.randn(50) + 2])
    >>> alpha_plus = compute_symmetric_energy(signal, 50)
    >>> print(f"α₊ = {alpha_plus:.4f}")
    """
    signal = np.asarray(signal)
    n = len(signal)

    if seam_position <= 0 or seam_position >= n:
        raise ValueError(f"seam_position must be in (0, {n}), got {seam_position}")

    left_segment = signal[:seam_position]
    right_segment = signal[seam_position:]

    if method == "variance":
        left_energy = np.var(left_segment)
        right_energy = np.var(right_segment)
    elif method == "entropy":
        # Shannon entropy approximation
        left_energy = _entropy_estimate(left_segment)
        right_energy = _entropy_estimate(right_segment)
    elif method == "power":
        left_energy = np.mean(left_segment ** 2)
        right_energy = np.mean(right_segment ** 2)
    else:
        raise ValueError(f"Unknown method: {method}")

    total_energy = left_energy + right_energy

    if total_energy < 1e-10:
        return 0.5  # Equal energies

    alpha_plus = left_energy / total_energy

    # Ensure symmetry: α₊ should be the smaller of the two ratios
    if alpha_plus > 0.5:
        alpha_plus = 1.0 - alpha_plus

    return float(alpha_plus)


def _entropy_estimate(x: np.ndarray, bins: int = 50) -> float:
    """Estimate Shannon entropy using histogram method."""
    hist, _ = np.histogram(x, bins=bins, density=True)
    hist = hist[hist > 0]  # Remove zeros
    return -np.sum(hist * np.log(hist + 1e-10))


def is_near_k_star(alpha_plus: float, tolerance: float = 0.05) -> bool:
    """
    Check if α₊ is near the Mayo constant k*.

    Parameters
    ----------
    alpha_plus : float
        The symmetric energy value.
    tolerance : float, optional
        Relative tolerance for comparison. Default is 0.05 (5%).

    Returns
    -------
    bool
        True if |α₊ - k*| / k* < tolerance.
    """
    return abs(alpha_plus - K_STAR) / K_STAR < tolerance


def compute_alpha_plus_distribution(
    signal: ArrayLike,
    seam_positions: ArrayLike,
    method: str = "variance"
) -> np.ndarray:
    """
    Compute α₊ for multiple seam positions.

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_positions : array-like
        Array of seam positions to evaluate.
    method : str, optional
        Method for computing energy.

    Returns
    -------
    np.ndarray
        Array of α₊ values for each seam position.
    """
    signal = np.asarray(signal)
    seam_positions = np.asarray(seam_positions)

    return np.array([
        compute_symmetric_energy(signal, pos, method)
        for pos in seam_positions
    ])
