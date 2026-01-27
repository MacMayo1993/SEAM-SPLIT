"""
Information theory modules for the Mayo Manifold framework.

This module contains algorithms for compression, seam detection,
and statistical validation.
"""

from .compression import flipzip_compress, compute_compression_ratio
from .seam_detection import detect_seams, pelt_changepoint
from .validation import bootstrap_ci, permutation_test

__all__ = [
    "flipzip_compress",
    "compute_compression_ratio",
    "detect_seams",
    "pelt_changepoint",
    "bootstrap_ci",
    "permutation_test",
]
