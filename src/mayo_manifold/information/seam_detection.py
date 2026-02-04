"""
Seam detection algorithms for regime transitions.

This module provides methods for detecting structural changes
(seams) in time series data.
"""

import numpy as np
from typing import List, Optional, Tuple
from scipy import stats


def detect_seams_cusum(
    signal: np.ndarray,
    threshold: float = 3.0,
    min_segment: int = 50,
    drift: float = 0.0
) -> np.ndarray:
    """
    Detect seams using CUSUM (Cumulative Sum) algorithm.

    Parameters
    ----------
    signal : np.ndarray
        Input time series
    threshold : float
        Detection threshold (in standard deviations)
    min_segment : int
        Minimum segment length between seams
    drift : float
        Drift parameter for CUSUM

    Returns
    -------
    seams : np.ndarray
        Array of detected seam positions

    Notes
    -----
    CUSUM detects changes in the mean of a process by accumulating
    deviations from a target value.
    """
    signal = np.asarray(signal, dtype=float)
    N = len(signal)

    if N < 2 * min_segment:
        return np.array([], dtype=int)

    # Compute standardized signal
    mu = np.mean(signal)
    sigma = np.std(signal)
    if sigma < 1e-10:
        return np.array([], dtype=int)

    z = (signal - mu) / sigma

    # CUSUM statistics
    S_pos = np.zeros(N)
    S_neg = np.zeros(N)

    for i in range(1, N):
        S_pos[i] = max(0, S_pos[i-1] + z[i] - drift)
        S_neg[i] = max(0, S_neg[i-1] - z[i] - drift)

    # Detect threshold crossings
    threshold_value = threshold * sigma
    crossings = np.where(
        (S_pos > threshold_value) | (S_neg > threshold_value)
    )[0]

    if len(crossings) == 0:
        return np.array([], dtype=int)

    # Extract seam positions (local maxima of CUSUM)
    seams = []
    i = 0
    while i < len(crossings):
        # Find local maximum
        start = crossings[i]
        end = start
        while end < len(crossings) - 1 and crossings[end + 1] - crossings[end] == 1:
            end += 1

        # Take middle of plateau
        seam = (crossings[start] + crossings[min(end, len(crossings)-1)]) // 2
        seams.append(seam)

        # Skip to next segment
        i = end + 1
        while i < len(crossings) and crossings[i] - seam < min_segment:
            i += 1

    # Merge nearby seams
    seams = merge_nearby_seams(np.array(seams), min_distance=min_segment)

    return seams


def detect_seams_variance(
    signal: np.ndarray,
    window: int = 50,
    threshold: float = 2.0,
    min_segment: int = 50
) -> np.ndarray:
    """
    Detect seams using rolling variance changes.

    Parameters
    ----------
    signal : np.ndarray
        Input time series
    window : int
        Window size for variance computation
    threshold : float
        Threshold for variance ratio
    min_segment : int
        Minimum segment length between seams

    Returns
    -------
    seams : np.ndarray
        Array of detected seam positions
    """
    signal = np.asarray(signal, dtype=float)
    N = len(signal)

    if N < 2 * window:
        return np.array([], dtype=int)

    # Compute rolling variance
    var_series = np.zeros(N - window)
    for i in range(N - window):
        var_series[i] = np.var(signal[i:i + window])

    # Compute variance change ratio
    var_ratio = np.zeros(len(var_series) - 1)
    for i in range(len(var_ratio)):
        if var_series[i] > 1e-10:
            var_ratio[i] = var_series[i + 1] / var_series[i]

    # Find large changes
    seams = []
    i = 0
    while i < len(var_ratio):
        if var_ratio[i] > threshold or var_ratio[i] < 1/threshold:
            seams.append(i + window // 2)
            i += min_segment
        else:
            i += 1

    return np.array(seams, dtype=int)


def validate_seam(
    signal: np.ndarray,
    seam_position: int,
    window: int = 100,
    min_change: float = 0.1
) -> bool:
    """
    Validate that a detected seam represents a real regime change.

    Parameters
    ----------
    signal : np.ndarray
        Input time series
    seam_position : int
        Position to validate
    window : int
        Window size for comparison
    min_change : float
        Minimum relative change to validate

    Returns
    -------
    valid : bool
        True if seam is validated
    """
    signal = np.asarray(signal, dtype=float)
    N = len(signal)

    # Check boundaries
    if seam_position < window or seam_position > N - window:
        return False

    # Extract segments
    left = signal[seam_position - window : seam_position]
    right = signal[seam_position : seam_position + window]

    # Compare statistics
    left_mean = np.mean(left)
    right_mean = np.mean(right)
    left_std = np.std(left)
    right_std = np.std(right)

    # Check for significant change
    mean_change = abs(right_mean - left_mean) / (abs(left_mean) + 1e-10)
    std_change = abs(right_std - left_std) / (left_std + 1e-10)

    # Two-sample t-test
    t_stat, p_value = stats.ttest_ind(left, right)

    return (mean_change > min_change or std_change > min_change) and p_value < 0.05


def merge_nearby_seams(
    seams: np.ndarray,
    min_distance: int = 50
) -> np.ndarray:
    """
    Merge seams that are too close together.

    Parameters
    ----------
    seams : np.ndarray
        Array of seam positions
    min_distance : int
        Minimum distance between seams

    Returns
    -------
    merged : np.ndarray
        Merged seam positions
    """
    if len(seams) == 0:
        return seams

    seams = np.sort(seams)
    merged = [seams[0]]

    for seam in seams[1:]:
        if seam - merged[-1] >= min_distance:
            merged.append(seam)
        else:
            # Replace with average
            merged[-1] = (merged[-1] + seam) // 2

    return np.array(merged, dtype=int)


def detect_seams_auto(
    signal: np.ndarray,
    method: str = 'auto',
    **kwargs
) -> np.ndarray:
    """
    Automatically detect seams using best method for the signal.

    Parameters
    ----------
    signal : np.ndarray
        Input time series
    method : str
        'cusum', 'variance', or 'auto'
    **kwargs
        Additional arguments passed to detection method

    Returns
    -------
    seams : np.ndarray
        Detected seam positions
    """
    if method == 'cusum':
        return detect_seams_cusum(signal, **kwargs)
    elif method == 'variance':
        return detect_seams_variance(signal, **kwargs)
    elif method == 'auto':
        # Try both methods and combine
        seams_cusum = detect_seams_cusum(signal, **kwargs)
        seams_var = detect_seams_variance(signal, **kwargs)

        # Combine and merge
        all_seams = np.concatenate([seams_cusum, seams_var])
        if len(all_seams) == 0:
            return np.array([], dtype=int)

        return merge_nearby_seams(np.sort(all_seams))
    else:
        raise ValueError(f"Unknown method: {method}")
