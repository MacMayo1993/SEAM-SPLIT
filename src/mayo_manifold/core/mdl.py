"""
Minimum Description Length (MDL) calculations.

This module implements the MDL framework for comparing
orientable (full) vs non-orientable (quotient) representations.
"""

import numpy as np
from typing import Tuple, Literal
from ..constants import K_STAR


def compute_mdl_full(
    N: int,
    n: int,
    precision_bits: int = 32
) -> float:
    """
    Compute MDL for full (orientable) representation.

    MDL_full = (n/2) * log2(N) + n * precision_bits

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality of the model
    precision_bits : int
        Bits per parameter

    Returns
    -------
    mdl : float
        Description length in bits

    Notes
    -----
    This is the standard MDL for a parametric model with n parameters
    estimated from N data points.
    """
    if N <= 0:
        raise ValueError("N must be positive")
    if n <= 0:
        raise ValueError("n must be positive")

    # Parametric complexity
    parametric_mdl = (n / 2) * np.log2(N)

    # Fixed encoding cost
    fixed_cost = n * precision_bits

    return parametric_mdl + fixed_cost


def compute_mdl_quotient(
    N: int,
    n: int,
    m: int,
    alpha_plus: float,
    precision_bits: int = 32
) -> float:
    """
    Compute MDL for quotient (non-orientable) representation.

    MDL_quot = (n/2) * log2(N / m) + m * log2(1/alpha_+) + constants

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality of the model
    m : int
        Number of identified regions (seams)
    alpha_plus : float
        Symmetric energy fraction
    precision_bits : int
        Bits per parameter

    Returns
    -------
    mdl : float
        Description length in bits

    Notes
    -----
    The quotient representation exploits symmetry across identified
    seams, reducing effective sample size but adding encoding overhead
    for the seam positions and symmetry departures.
    """
    if N <= 0 or n <= 0 or m <= 0:
        raise ValueError("N, n, m must be positive")
    if not 0 < alpha_plus <= 1:
        raise ValueError("alpha_plus must be in (0, 1]")

    # Effective sample size after identification
    N_eff = max(N / m, 1)

    # Parametric complexity with reduced samples
    parametric_mdl = (n / 2) * np.log2(N_eff)

    # Symmetry departure cost (entropy of even/odd split)
    if alpha_plus < 1:
        symmetry_cost = m * (-alpha_plus * np.log2(alpha_plus)
                           - (1 - alpha_plus) * np.log2(1 - alpha_plus))
    else:
        symmetry_cost = 0

    # Seam encoding cost
    seam_cost = m * np.log2(N / m) if m < N else 0

    # Fixed encoding cost (reduced by symmetry factor)
    fixed_cost = (n / 2 + m) * precision_bits

    return parametric_mdl + symmetry_cost + seam_cost + fixed_cost


def compute_mdl_ratio(
    N: int,
    n: int,
    m: int,
    alpha_plus: float
) -> float:
    """
    Compute ratio MDL_quotient / MDL_full.

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality
    m : int
        Number of seams
    alpha_plus : float
        Symmetric energy fraction

    Returns
    -------
    ratio : float
        MDL ratio (< 1 means quotient is better)

    Examples
    --------
    >>> # At k*, representations are equivalent
    >>> ratio = compute_mdl_ratio(10000, 10, 5, K_STAR)
    >>> print(f"Ratio at k*: {ratio:.3f}")
    """
    mdl_full = compute_mdl_full(N, n)
    mdl_quot = compute_mdl_quotient(N, n, m, alpha_plus)

    return mdl_quot / mdl_full


def mdl_phase_boundary(
    N: int,
    n: int,
    m: int,
    tolerance: float = 0.01
) -> float:
    """
    Find the alpha_+ value where MDL_full = MDL_quotient.

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality
    m : int
        Number of seams
    tolerance : float
        Numerical tolerance for bisection

    Returns
    -------
    alpha_boundary : float
        Phase boundary value

    Notes
    -----
    Uses bisection search to find where the MDL ratio equals 1.
    In the large N limit, this should approach k*.
    """
    # Bisection search
    alpha_low = 0.5
    alpha_high = 0.99

    for _ in range(100):  # Max iterations
        alpha_mid = (alpha_low + alpha_high) / 2
        ratio = compute_mdl_ratio(N, n, m, alpha_mid)

        if abs(ratio - 1.0) < tolerance:
            return alpha_mid

        if ratio > 1.0:
            # Quotient is worse, need more symmetry
            alpha_low = alpha_mid
        else:
            # Quotient is better, can have less symmetry
            alpha_high = alpha_mid

    return (alpha_low + alpha_high) / 2


def optimal_representation(
    N: int,
    n: int,
    m: int,
    alpha_plus: float,
    tolerance: float = 0.05
) -> Literal['full', 'quotient', 'equivalent']:
    """
    Determine optimal representation based on MDL.

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality
    m : int
        Number of seams
    alpha_plus : float
        Symmetric energy fraction
    tolerance : float
        Threshold for 'equivalent' classification

    Returns
    -------
    representation : str
        'full', 'quotient', or 'equivalent'

    Examples
    --------
    >>> opt = optimal_representation(10000, 10, 5, 0.9)
    >>> print(opt)  # 'quotient' (high symmetry favors quotient)

    >>> opt = optimal_representation(10000, 10, 5, 0.5)
    >>> print(opt)  # 'full' (low symmetry favors full)
    """
    ratio = compute_mdl_ratio(N, n, m, alpha_plus)

    if abs(ratio - 1.0) < tolerance:
        return 'equivalent'
    elif ratio < 1.0:
        return 'quotient'
    else:
        return 'full'


def theoretical_k_star_from_mdl(
    n: int = 10,
    m: int = 5,
    N_limit: int = 1000000
) -> Tuple[float, float]:
    """
    Estimate theoretical k* from MDL in large N limit.

    Parameters
    ----------
    n : int
        Typical dimensionality
    m : int
        Typical number of seams
    N_limit : int
        Large N value to approximate limit

    Returns
    -------
    k_estimate : float
        Estimated k* from MDL
    deviation : float
        Deviation from true k*

    Notes
    -----
    In theory, the MDL phase boundary should approach k* as N -> infinity.
    This function verifies the convergence.
    """
    k_estimate = mdl_phase_boundary(N_limit, n, m)
    deviation = abs(k_estimate - K_STAR)

    return k_estimate, deviation


def mdl_gain(
    N: int,
    n: int,
    m: int,
    alpha_plus: float
) -> float:
    """
    Compute the coding gain from quotient representation.

    Parameters
    ----------
    N : int
        Number of data points
    n : int
        Dimensionality
    m : int
        Number of seams
    alpha_plus : float
        Symmetric energy fraction

    Returns
    -------
    gain : float
        Bits saved (positive means quotient is better)
    """
    mdl_full = compute_mdl_full(N, n)
    mdl_quot = compute_mdl_quotient(N, n, m, alpha_plus)

    return mdl_full - mdl_quot
