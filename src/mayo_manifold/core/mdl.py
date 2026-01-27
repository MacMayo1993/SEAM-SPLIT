"""
Minimum Description Length (MDL) calculations.

MDL provides a principled way to select models by balancing fit and complexity.
In the context of seam detection, MDL helps identify optimal regime boundaries.
"""

from typing import Tuple, List, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR, LN_2


def compute_mdl_cost(
    signal: ArrayLike,
    seam_position: int,
    model_type: str = "piecewise_constant"
) -> float:
    """
    Compute the MDL cost for a given seam position.

    The MDL cost balances the data fit (likelihood) against the model
    complexity (parameter encoding cost).

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_position : int
        Position of the seam.
    model_type : str, optional
        Type of model: "piecewise_constant" or "piecewise_linear".

    Returns
    -------
    float
        The MDL cost in nats.
    """
    signal = np.asarray(signal)
    n = len(signal)

    if seam_position <= 0 or seam_position >= n:
        raise ValueError(f"seam_position must be in (0, {n})")

    left = signal[:seam_position]
    right = signal[seam_position:]

    if model_type == "piecewise_constant":
        # Negative log-likelihood under Gaussian model
        fit_cost = _gaussian_nll(left) + _gaussian_nll(right)
        # Model complexity: encode seam position + two means + two variances
        complexity = np.log(n) + 4 * 0.5 * np.log(n)
    elif model_type == "piecewise_linear":
        fit_cost = _linear_nll(left) + _linear_nll(right)
        complexity = np.log(n) + 8 * 0.5 * np.log(n)
    else:
        raise ValueError(f"Unknown model_type: {model_type}")

    return fit_cost + complexity


def _gaussian_nll(x: np.ndarray) -> float:
    """Compute negative log-likelihood under Gaussian model."""
    n = len(x)
    if n < 2:
        return 0.0
    var = np.var(x, ddof=1)
    if var < 1e-10:
        var = 1e-10
    return 0.5 * n * (1 + np.log(2 * np.pi * var))


def _linear_nll(x: np.ndarray) -> float:
    """Compute NLL under linear trend + Gaussian noise."""
    n = len(x)
    if n < 3:
        return 0.0
    t = np.arange(n)
    coeffs = np.polyfit(t, x, 1)
    residuals = x - np.polyval(coeffs, t)
    return _gaussian_nll(residuals)


def find_optimal_seam(
    signal: ArrayLike,
    min_segment_length: int = 10,
    model_type: str = "piecewise_constant"
) -> Tuple[int, float]:
    """
    Find the optimal seam position using MDL.

    Parameters
    ----------
    signal : array-like
        Input signal.
    min_segment_length : int, optional
        Minimum length for each segment. Default is 10.
    model_type : str, optional
        Type of model for MDL calculation.

    Returns
    -------
    Tuple[int, float]
        (optimal_seam_position, mdl_cost)
    """
    signal = np.asarray(signal)
    n = len(signal)

    if n < 2 * min_segment_length:
        raise ValueError(f"Signal too short for min_segment_length={min_segment_length}")

    best_seam = min_segment_length
    best_cost = np.inf

    for seam in range(min_segment_length, n - min_segment_length + 1):
        cost = compute_mdl_cost(signal, seam, model_type)
        if cost < best_cost:
            best_cost = cost
            best_seam = seam

    return best_seam, best_cost


def mdl_ratio_curve(
    signal: ArrayLike,
    min_segment_length: int = 10
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute the MDL ratio curve across all valid seam positions.

    The MDL ratio normalizes the cost by the single-regime baseline.

    Parameters
    ----------
    signal : array-like
        Input signal.
    min_segment_length : int, optional
        Minimum segment length.

    Returns
    -------
    Tuple[np.ndarray, np.ndarray]
        (seam_positions, mdl_ratios)
    """
    signal = np.asarray(signal)
    n = len(signal)

    # Baseline: single regime
    baseline = _gaussian_nll(signal)

    positions = np.arange(min_segment_length, n - min_segment_length + 1)
    ratios = np.array([
        compute_mdl_cost(signal, pos) / baseline
        for pos in positions
    ])

    return positions, ratios
