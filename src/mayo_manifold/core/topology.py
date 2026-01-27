"""
Topological operations for ℤ₂ symmetry.

The ℤ₂ symmetry group {+1, -1} plays a central role in the Mayo constant,
representing the gauge freedom in binary classifications.
"""

from typing import Tuple, Union
import numpy as np
from numpy.typing import ArrayLike


def z2_flip(signal: ArrayLike, seam_position: int) -> np.ndarray:
    """
    Apply a ℤ₂ flip operation at the seam position.

    This operation negates the signal after the seam position, representing
    a gauge transformation that preserves the ℤ₂ symmetry.

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_position : int
        Position at which to apply the flip.

    Returns
    -------
    np.ndarray
        The flipped signal.

    Examples
    --------
    >>> signal = np.array([1, 2, 3, 4, 5])
    >>> z2_flip(signal, 3)
    array([ 1,  2,  3, -4, -5])
    """
    signal = np.asarray(signal).copy()
    signal[seam_position:] = -signal[seam_position:]
    return signal


def compute_winding_number(
    signal: ArrayLike,
    threshold: float = 0.0
) -> int:
    """
    Compute the winding number of the signal around a threshold.

    The winding number counts how many times the signal crosses the threshold,
    with sign determined by the crossing direction.

    Parameters
    ----------
    signal : array-like
        Input signal.
    threshold : float, optional
        Threshold value. Default is 0.

    Returns
    -------
    int
        The winding number.
    """
    signal = np.asarray(signal) - threshold
    crossings = np.diff(np.sign(signal))
    return int(np.sum(np.abs(crossings) > 1) // 2)


def find_z2_seams(
    signal: ArrayLike,
    threshold: float = 0.0
) -> np.ndarray:
    """
    Find all ℤ₂ seam positions (threshold crossings).

    Parameters
    ----------
    signal : array-like
        Input signal.
    threshold : float, optional
        Threshold for defining seams.

    Returns
    -------
    np.ndarray
        Array of seam positions (indices where crossing occurs).
    """
    signal = np.asarray(signal) - threshold
    sign_changes = np.where(np.diff(np.sign(signal)) != 0)[0]
    return sign_changes + 1  # Position after the sign change


def gauge_fix(
    signal: ArrayLike,
    seam_positions: ArrayLike
) -> np.ndarray:
    """
    Apply gauge-fixing to make all segments have the same sign.

    This operation flips segments to ensure consistency across seams.

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_positions : array-like
        Positions of seams.

    Returns
    -------
    np.ndarray
        Gauge-fixed signal.
    """
    signal = np.asarray(signal).copy()
    seam_positions = np.asarray(seam_positions)

    # Sort seam positions
    seam_positions = np.sort(seam_positions)

    # Flip alternating segments
    flip = False
    prev_pos = 0

    for pos in seam_positions:
        if flip:
            signal[prev_pos:pos] = -signal[prev_pos:pos]
        flip = not flip
        prev_pos = pos

    if flip:
        signal[prev_pos:] = -signal[prev_pos:]

    return signal


def compute_z2_charge(labels: ArrayLike) -> int:
    """
    Compute the ℤ₂ topological charge of a labeling.

    The ℤ₂ charge is 0 if there are an even number of domain walls,
    and 1 if there are an odd number.

    Parameters
    ----------
    labels : array-like
        Binary labels (+1 or -1, or equivalently 0 or 1).

    Returns
    -------
    int
        The ℤ₂ charge (0 or 1).
    """
    labels = np.asarray(labels)
    n_walls = np.sum(np.abs(np.diff(labels)) > 0)
    return n_walls % 2
