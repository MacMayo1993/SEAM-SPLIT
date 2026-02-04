"""
Symmetric energy computation for signal analysis.

This module implements the even/odd decomposition and alpha_+
calculation used in regime transition detection.
"""

import numpy as np
from typing import Optional, Tuple
from ..constants import K_STAR


def even_odd_decomposition(x: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Decompose signal into even (symmetric) and odd (antisymmetric) parts.

    For a signal x[n], the decomposition is:
        x_even[n] = (x[n] + x[-n]) / 2
        x_odd[n]  = (x[n] - x[-n]) / 2

    Such that x = x_even + x_odd.

    Parameters
    ----------
    x : np.ndarray
        Input signal

    Returns
    -------
    x_even : np.ndarray
        Symmetric (even) component
    x_odd : np.ndarray
        Antisymmetric (odd) component
    """
    x = np.asarray(x, dtype=float)
    x_flip = x[::-1]

    x_even = (x + x_flip) / 2
    x_odd = (x - x_flip) / 2

    return x_even, x_odd


def compute_alpha_plus(
    x: np.ndarray,
    normalize: bool = True
) -> Optional[float]:
    """
    Compute symmetric energy fraction alpha_+.

    alpha_+ = E_even / (E_even + E_odd)

    where E_even = sum(x_even^2) and E_odd = sum(x_odd^2).

    Parameters
    ----------
    x : np.ndarray
        Input signal (centered around a point)
    normalize : bool
        If True, remove mean before decomposition

    Returns
    -------
    alpha_plus : float or None
        Symmetric energy fraction in [0, 1], or None if total energy is zero

    Examples
    --------
    >>> x = np.array([1, 2, 3, 2, 1])  # Symmetric
    >>> compute_alpha_plus(x)
    1.0

    >>> x = np.array([1, 2, 0, -2, -1])  # Antisymmetric
    >>> compute_alpha_plus(x)
    0.0
    """
    x = np.asarray(x, dtype=float)

    if normalize:
        x = x - np.mean(x)

    x_even, x_odd = even_odd_decomposition(x)

    E_even = np.sum(x_even ** 2)
    E_odd = np.sum(x_odd ** 2)
    E_total = E_even + E_odd

    if E_total < 1e-15:
        return None

    alpha_plus = E_even / E_total
    return float(alpha_plus)


def compute_symmetric_energy(
    signal: np.ndarray,
    seam_position: int,
    window: int = 100,
    normalize: bool = True
) -> Optional[float]:
    """
    Compute alpha_+ at a seam position in a signal.

    Extracts a window around the seam position and computes the
    symmetric energy fraction of that segment.

    Parameters
    ----------
    signal : np.ndarray
        Full signal
    seam_position : int
        Index of the seam (regime transition point)
    window : int
        Half-width of analysis window
    normalize : bool
        If True, remove mean before decomposition

    Returns
    -------
    alpha_plus : float or None
        Symmetric energy fraction, or None if window is invalid

    Notes
    -----
    The window is centered on the seam position. If the seam is too
    close to the signal boundaries, the window is adjusted or None
    is returned if insufficient data.
    """
    signal = np.asarray(signal, dtype=float)
    N = len(signal)

    # Check boundaries
    left_boundary = max(0, seam_position - window)
    right_boundary = min(N, seam_position + window)

    # Ensure minimum window size
    min_window = 10
    if right_boundary - left_boundary < 2 * min_window:
        return None

    # Extract segment
    segment = signal[left_boundary:right_boundary]

    return compute_alpha_plus(segment, normalize=normalize)


def is_near_k_star(
    alpha: float,
    tolerance: float = 0.03
) -> bool:
    """
    Check if alpha_+ value is near the k* constant.

    Parameters
    ----------
    alpha : float
        Measured alpha_+ value
    tolerance : float
        Acceptable deviation from k*

    Returns
    -------
    bool
        True if |alpha - k*| < tolerance

    Examples
    --------
    >>> is_near_k_star(0.72)
    True
    >>> is_near_k_star(0.5)
    False
    """
    return abs(alpha - K_STAR) < tolerance


def batch_compute_alpha(
    signal: np.ndarray,
    seam_positions: np.ndarray,
    window: int = 100,
    min_valid: int = 1
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute alpha_+ for multiple seams efficiently.

    Parameters
    ----------
    signal : np.ndarray
        Full signal
    seam_positions : np.ndarray
        Array of seam indices
    window : int
        Half-width of analysis window
    min_valid : int
        Minimum number of valid alphas required

    Returns
    -------
    alphas : np.ndarray
        Array of alpha_+ values (may contain NaN for invalid seams)
    valid_mask : np.ndarray
        Boolean mask indicating valid measurements
    """
    signal = np.asarray(signal, dtype=float)
    seam_positions = np.asarray(seam_positions, dtype=int)

    alphas = np.full(len(seam_positions), np.nan)

    for i, seam in enumerate(seam_positions):
        alpha = compute_symmetric_energy(signal, seam, window)
        if alpha is not None:
            alphas[i] = alpha

    valid_mask = ~np.isnan(alphas)

    if np.sum(valid_mask) < min_valid:
        import warnings
        warnings.warn(f"Only {np.sum(valid_mask)} valid alphas computed, "
                     f"minimum was {min_valid}")

    return alphas, valid_mask


def estimate_k_star_from_data(
    alphas: np.ndarray,
    method: str = 'mean'
) -> Tuple[float, float]:
    """
    Estimate k* from empirical alpha_+ values.

    Parameters
    ----------
    alphas : np.ndarray
        Measured alpha_+ values (may contain NaN)
    method : str
        'mean', 'median', or 'mode'

    Returns
    -------
    k_estimate : float
        Estimated k* value
    uncertainty : float
        Standard error of the estimate

    Examples
    --------
    >>> alphas = np.array([0.71, 0.72, 0.73, 0.71, 0.72])
    >>> k_est, k_err = estimate_k_star_from_data(alphas)
    >>> print(f"k* = {k_est:.3f} +/- {k_err:.3f}")
    """
    alphas_clean = alphas[~np.isnan(alphas)]
    n = len(alphas_clean)

    if n == 0:
        return np.nan, np.nan

    if method == 'mean':
        k_estimate = np.mean(alphas_clean)
    elif method == 'median':
        k_estimate = np.median(alphas_clean)
    elif method == 'mode':
        from scipy import stats
        result = stats.mode(np.round(alphas_clean, 2), keepdims=False)
        k_estimate = result.mode if hasattr(result, 'mode') else result[0]
    else:
        raise ValueError(f"Unknown method: {method}")

    # Standard error
    uncertainty = np.std(alphas_clean) / np.sqrt(n)

    return float(k_estimate), float(uncertainty)
