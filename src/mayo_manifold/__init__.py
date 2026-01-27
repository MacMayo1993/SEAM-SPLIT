"""
Mayo Manifold Machine (M³)

Computing the Mayo constant k* in quantum measurement and information theory.

The Mayo constant k* = 1/(2 ln 2) ≈ 0.721347 is a universal dimensionless constant
that appears at the intersection of quantum mechanics, information theory, and
thermodynamics.
"""

from .constants import K_STAR, LN_2, SQRT_2

__version__ = "0.1.0"
__author__ = "Mac Mayo"
__email__ = "macmarlins@gmail.com"

__all__ = [
    "K_STAR",
    "LN_2",
    "SQRT_2",
    "__version__",
]
