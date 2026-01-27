"""
Statistical validation methods for testing the k* hypothesis.
"""

from typing import Tuple, Callable, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR, K_STAR_TOLERANCE


def bootstrap_ci(
    data: ArrayLike,
    statistic: Callable,
    n_bootstrap: int = 10000,
    confidence_level: float = 0.95
) -> Tuple[float, float, float]:
    """
    Compute bootstrap confidence interval for a statistic.

    Parameters
    ----------
    data : array-like
        Input data.
    statistic : callable
        Function that computes the statistic from data.
    n_bootstrap : int, optional
        Number of bootstrap samples.
    confidence_level : float, optional
        Confidence level (e.g., 0.95 for 95% CI).

    Returns
    -------
    Tuple[float, float, float]
        (point_estimate, ci_lower, ci_upper)
    """
    data = np.asarray(data)
    n = len(data)

    point_estimate = statistic(data)

    bootstrap_stats = np.array([
        statistic(data[np.random.randint(0, n, n)])
        for _ in range(n_bootstrap)
    ])

    alpha = 1 - confidence_level
    ci_lower = np.percentile(bootstrap_stats, 100 * alpha / 2)
    ci_upper = np.percentile(bootstrap_stats, 100 * (1 - alpha / 2))

    return point_estimate, ci_lower, ci_upper


def permutation_test(
    data1: ArrayLike,
    data2: ArrayLike,
    statistic: Callable,
    n_permutations: int = 10000,
    alternative: str = "two-sided"
) -> Tuple[float, float]:
    """
    Perform a permutation test comparing two groups.

    Parameters
    ----------
    data1 : array-like
        First data group.
    data2 : array-like
        Second data group.
    statistic : callable
        Function that computes the test statistic.
    n_permutations : int, optional
        Number of permutations.
    alternative : str, optional
        Alternative hypothesis: "two-sided", "greater", or "less".

    Returns
    -------
    Tuple[float, float]
        (observed_statistic, p_value)
    """
    data1 = np.asarray(data1)
    data2 = np.asarray(data2)

    observed = statistic(data1) - statistic(data2)

    combined = np.concatenate([data1, data2])
    n1 = len(data1)

    perm_stats = np.zeros(n_permutations)
    for i in range(n_permutations):
        np.random.shuffle(combined)
        perm_stats[i] = statistic(combined[:n1]) - statistic(combined[n1:])

    if alternative == "two-sided":
        p_value = np.mean(np.abs(perm_stats) >= np.abs(observed))
    elif alternative == "greater":
        p_value = np.mean(perm_stats >= observed)
    elif alternative == "less":
        p_value = np.mean(perm_stats <= observed)
    else:
        raise ValueError(f"Unknown alternative: {alternative}")

    return observed, p_value


def test_k_star_hypothesis(
    alpha_plus_values: ArrayLike,
    n_bootstrap: int = 10000,
    confidence_level: float = 0.95
) -> dict:
    """
    Test whether observed α₊ values are consistent with k*.

    Parameters
    ----------
    alpha_plus_values : array-like
        Observed symmetric energy values.
    n_bootstrap : int, optional
        Number of bootstrap samples.
    confidence_level : float, optional
        Confidence level for interval.

    Returns
    -------
    dict
        Test results including:
        - mean: Mean α₊
        - ci_lower: Lower confidence bound
        - ci_upper: Upper confidence bound
        - includes_k_star: Whether CI includes k*
        - z_score: (mean - k*) / SE
        - p_value: Two-sided p-value for H0: mean = k*
    """
    alpha_plus_values = np.asarray(alpha_plus_values)
    n = len(alpha_plus_values)

    mean = np.mean(alpha_plus_values)
    std = np.std(alpha_plus_values, ddof=1)
    se = std / np.sqrt(n)

    # Bootstrap CI
    _, ci_lower, ci_upper = bootstrap_ci(
        alpha_plus_values,
        np.mean,
        n_bootstrap,
        confidence_level
    )

    # Test against k*
    z_score = (mean - K_STAR) / se if se > 1e-10 else 0.0
    p_value = 2 * (1 - _standard_normal_cdf(abs(z_score)))

    return {
        'mean': mean,
        'std': std,
        'se': se,
        'ci_lower': ci_lower,
        'ci_upper': ci_upper,
        'k_star': K_STAR,
        'includes_k_star': ci_lower <= K_STAR <= ci_upper,
        'z_score': z_score,
        'p_value': p_value,
        'n_samples': n
    }


def _standard_normal_cdf(x: float) -> float:
    """Approximate standard normal CDF."""
    # Abramowitz and Stegun approximation
    a1 = 0.254829592
    a2 = -0.284496736
    a3 = 1.421413741
    a4 = -1.453152027
    a5 = 1.061405429
    p = 0.3275911

    sign = 1 if x >= 0 else -1
    x = abs(x)

    t = 1.0 / (1.0 + p * x)
    y = 1.0 - (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1) * t * np.exp(-x * x / 2)

    return 0.5 * (1.0 + sign * y)


def kolmogorov_smirnov_test(
    observed: ArrayLike,
    expected_cdf: Callable
) -> Tuple[float, float]:
    """
    Kolmogorov-Smirnov test against a theoretical distribution.

    Parameters
    ----------
    observed : array-like
        Observed values.
    expected_cdf : callable
        Expected CDF function.

    Returns
    -------
    Tuple[float, float]
        (ks_statistic, p_value)
    """
    observed = np.sort(np.asarray(observed))
    n = len(observed)

    # Empirical CDF
    empirical = np.arange(1, n + 1) / n

    # Theoretical CDF
    theoretical = np.array([expected_cdf(x) for x in observed])

    # KS statistic
    d_plus = np.max(empirical - theoretical)
    d_minus = np.max(theoretical - (empirical - 1/n))
    ks_stat = max(d_plus, d_minus)

    # Approximate p-value (large sample)
    lambda_ks = (np.sqrt(n) + 0.12 + 0.11/np.sqrt(n)) * ks_stat
    p_value = 2 * np.exp(-2 * lambda_ks**2)
    p_value = min(max(p_value, 0), 1)

    return ks_stat, p_value
