"""
Seam detection algorithms for regime identification.

Seams are points where the underlying regime or generating process changes,
representing ℤ₂ domain walls in the data.
"""

from typing import List, Tuple, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR


def detect_seams(
    signal: ArrayLike,
    method: str = "pelt",
    min_segment_length: int = 10,
    penalty: Optional[float] = None
) -> np.ndarray:
    """
    Detect seam positions in a signal.

    Parameters
    ----------
    signal : array-like
        Input signal.
    method : str, optional
        Detection method: "pelt", "binary_segmentation", or "threshold".
    min_segment_length : int, optional
        Minimum segment length.
    penalty : float, optional
        Penalty for adding a seam. If None, uses BIC penalty.

    Returns
    -------
    np.ndarray
        Array of seam positions.
    """
    signal = np.asarray(signal)
    n = len(signal)

    if penalty is None:
        penalty = np.log(n)  # BIC penalty

    if method == "pelt":
        return pelt_changepoint(signal, penalty, min_segment_length)
    elif method == "binary_segmentation":
        return binary_segmentation(signal, penalty, min_segment_length)
    elif method == "threshold":
        return threshold_detection(signal)
    else:
        raise ValueError(f"Unknown method: {method}")


def pelt_changepoint(
    signal: ArrayLike,
    penalty: float,
    min_segment_length: int = 10
) -> np.ndarray:
    """
    Pruned Exact Linear Time (PELT) changepoint detection.

    PELT provides exact segmentation with O(n) expected complexity.

    Parameters
    ----------
    signal : array-like
        Input signal.
    penalty : float
        Penalty for each changepoint.
    min_segment_length : int, optional
        Minimum segment length.

    Returns
    -------
    np.ndarray
        Array of changepoint positions.
    """
    signal = np.asarray(signal)
    n = len(signal)

    # Cost function: negative log-likelihood for Gaussian
    def segment_cost(start: int, end: int) -> float:
        if end - start < 2:
            return 0.0
        segment = signal[start:end]
        var = np.var(segment, ddof=1)
        if var < 1e-10:
            var = 1e-10
        return 0.5 * (end - start) * (1 + np.log(2 * np.pi * var))

    # Dynamic programming
    F = np.full(n + 1, np.inf)
    F[0] = -penalty
    cp = [[] for _ in range(n + 1)]

    R = [0]  # Candidate set

    for t in range(min_segment_length, n + 1):
        candidates = []
        for s in R:
            if t - s >= min_segment_length:
                cost = F[s] + segment_cost(s, t) + penalty
                candidates.append((cost, s))

        if candidates:
            best_cost, best_s = min(candidates)
            F[t] = best_cost
            cp[t] = cp[best_s] + [best_s] if best_s > 0 else []

        # Pruning
        R = [s for s in R if F[s] + segment_cost(s, t) <= F[t] + penalty]
        R.append(t)

    return np.array(cp[n][1:] if cp[n] else [], dtype=int)


def binary_segmentation(
    signal: ArrayLike,
    penalty: float,
    min_segment_length: int = 10
) -> np.ndarray:
    """
    Binary segmentation changepoint detection.

    Greedy top-down approach that recursively splits segments.

    Parameters
    ----------
    signal : array-like
        Input signal.
    penalty : float
        Penalty for each split.
    min_segment_length : int, optional
        Minimum segment length.

    Returns
    -------
    np.ndarray
        Array of changepoint positions.
    """
    signal = np.asarray(signal)
    n = len(signal)

    changepoints = []

    def segment_variance(start: int, end: int) -> float:
        if end - start < 2:
            return 0.0
        return np.var(signal[start:end], ddof=1)

    def find_best_split(start: int, end: int) -> Tuple[int, float]:
        if end - start < 2 * min_segment_length:
            return -1, np.inf

        total_var = segment_variance(start, end) * (end - start)
        best_pos = -1
        best_gain = -np.inf

        for pos in range(start + min_segment_length, end - min_segment_length + 1):
            left_var = segment_variance(start, pos) * (pos - start)
            right_var = segment_variance(pos, end) * (end - pos)
            gain = total_var - left_var - right_var - penalty

            if gain > best_gain:
                best_gain = gain
                best_pos = pos

        return best_pos, best_gain

    def recurse(start: int, end: int):
        pos, gain = find_best_split(start, end)
        if gain > 0 and pos > 0:
            changepoints.append(pos)
            recurse(start, pos)
            recurse(pos, end)

    recurse(0, n)

    return np.array(sorted(changepoints), dtype=int)


def threshold_detection(
    signal: ArrayLike,
    threshold: float = 0.0,
    min_gap: int = 1
) -> np.ndarray:
    """
    Simple threshold-based seam detection.

    Detects points where the signal crosses a threshold.

    Parameters
    ----------
    signal : array-like
        Input signal.
    threshold : float, optional
        Crossing threshold.
    min_gap : int, optional
        Minimum gap between detected seams.

    Returns
    -------
    np.ndarray
        Array of seam positions.
    """
    signal = np.asarray(signal) - threshold
    crossings = np.where(np.diff(np.sign(signal)) != 0)[0] + 1

    # Filter by minimum gap
    if len(crossings) > 0 and min_gap > 1:
        filtered = [crossings[0]]
        for pos in crossings[1:]:
            if pos - filtered[-1] >= min_gap:
                filtered.append(pos)
        crossings = np.array(filtered)

    return crossings
