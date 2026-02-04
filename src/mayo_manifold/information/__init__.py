"""
Information theory module for seam detection and validation.

This module provides algorithms for detecting regime transitions
(seams) in time series and validating the k* hypothesis.
"""

from .seam_detection import (
    detect_seams_cusum,
    detect_seams_variance,
    validate_seam,
    merge_nearby_seams,
)
from .validation import (
    statistical_validation,
    compute_t_test,
    bootstrap_confidence_interval,
    hypothesis_test_k_star,
)

__all__ = [
    # Seam detection
    'detect_seams_cusum',
    'detect_seams_variance',
    'validate_seam',
    'merge_nearby_seams',
    # Validation
    'statistical_validation',
    'compute_t_test',
    'bootstrap_confidence_interval',
    'hypothesis_test_k_star',
]
