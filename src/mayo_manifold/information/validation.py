"""
Statistical validation for k* hypothesis testing.
"""

import numpy as np
from typing import Dict, Tuple, Optional
from scipy import stats
from ..constants import K_STAR


def statistical_validation(
    alphas: np.ndarray,
    target: float = K_STAR,
    confidence: float = 0.95
) -> Dict:
    """
    Comprehensive statistical validation of alpha_+ values.

    Parameters
    ----------
    alphas : np.ndarray
        Measured alpha_+ values
    target : float
        Target value (k* by default)
    confidence : float
        Confidence level

    Returns
    -------
    results : dict
        Dictionary with validation statistics
    """
    alphas_clean = alphas[~np.isnan(alphas)]
    n = len(alphas_clean)

    if n == 0:
        return {'n_samples': 0, 'hypothesis_accepted': False}

    mean_alpha = np.mean(alphas_clean)
    std_alpha = np.std(alphas_clean, ddof=1)
    sem = std_alpha / np.sqrt(n)

    # T-test against k*
    t_stat, p_value = stats.ttest_1samp(alphas_clean, target)

    # Confidence interval
    ci_low, ci_high = stats.t.interval(confidence, n-1, loc=mean_alpha, scale=sem)

    # Percentage in expected range
    pct_in_range = 100 * np.sum((alphas_clean >= 0.69) & (alphas_clean <= 0.75)) / n

    return {
        'n_samples': n,
        'mean': mean_alpha,
        'std': std_alpha,
        'sem': sem,
        't_statistic': t_stat,
        'p_value': p_value,
        'ci_low': ci_low,
        'ci_high': ci_high,
        'pct_in_range': pct_in_range,
        'hypothesis_accepted': p_value > 0.05,
        'target': target,
    }


def compute_t_test(alphas: np.ndarray, target: float = K_STAR) -> Tuple[float, float]:
    """Compute t-test against target value."""
    alphas_clean = alphas[~np.isnan(alphas)]
    if len(alphas_clean) < 2:
        return np.nan, np.nan
    return stats.ttest_1samp(alphas_clean, target)


def bootstrap_confidence_interval(
    alphas: np.ndarray,
    n_bootstrap: int = 1000,
    confidence: float = 0.95
) -> Tuple[float, float]:
    """Compute bootstrap confidence interval for mean."""
    alphas_clean = alphas[~np.isnan(alphas)]
    n = len(alphas_clean)
    if n < 2:
        return np.nan, np.nan

    means = []
    for _ in range(n_bootstrap):
        sample = np.random.choice(alphas_clean, size=n, replace=True)
        means.append(np.mean(sample))

    alpha = 1 - confidence
    return np.percentile(means, 100 * alpha / 2), np.percentile(means, 100 * (1 - alpha / 2))


def hypothesis_test_k_star(
    alphas: np.ndarray,
    significance: float = 0.05
) -> Dict:
    """Test hypothesis that mean alpha equals k*."""
    result = statistical_validation(alphas, target=K_STAR)
    result['significant'] = result['p_value'] < significance
    result['conclusion'] = 'reject' if result['significant'] else 'fail_to_reject'
    return result
