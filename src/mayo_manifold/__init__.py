"""
Mayo Manifold Machine (M³)
==========================

Experimental validation of k* ≈ 0.721 constant in quantum measurement
and information theory.

The Mayo Manifold Machine provides tools for:
- Theoretical analysis of k* and related constants
- Numerical simulation and Monte Carlo estimation
- Experimental validation protocols
- Data analysis and visualization

Quick Start
-----------
>>> import mayo_manifold as m3
>>> print(f"k* = {m3.K_STAR}")
k* = 0.7212475786063802

Modules
-------
constants
    Fundamental constants including K_STAR
core
    Core mathematical functions and algorithms
experiments
    Experimental protocols and validation methods
analysis
    Data analysis and statistical tools
utils
    Utility functions and helpers
visualization
    Plotting and visualization tools
"""

__version__ = "0.1.0"
__author__ = "Mac Mayo"
__email__ = "macmayo1993@example.com"
__license__ = "MIT"

# Import primary constant for easy access
from mayo_manifold.constants import (
    K_STAR,
    K_STAR_SQUARED,
    K_STAR_INVERSE,
    K_STAR_UNCERTAINTY,
    GOLDEN_RATIO,
    GOLDEN_RATIO_INVERSE,
    verify_kstar_derivation,
    kstar_to_precision,
)

# Define public API
__all__ = [
    # Version info
    "__version__",
    "__author__",
    "__license__",
    # Primary constant
    "K_STAR",
    "K_STAR_SQUARED",
    "K_STAR_INVERSE",
    "K_STAR_UNCERTAINTY",
    # Related constants
    "GOLDEN_RATIO",
    "GOLDEN_RATIO_INVERSE",
    # Utility functions
    "verify_kstar_derivation",
    "kstar_to_precision",
]
