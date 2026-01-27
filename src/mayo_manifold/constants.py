"""
Universal constants for the Mayo Manifold framework.
"""

import numpy as np

# The Mayo constant: k* = 1/(2 ln 2)
K_STAR = 1 / (2 * np.log(2))  # ≈ 0.721347520444481

# Related constants
LN_2 = np.log(2)              # ≈ 0.693147180559945
SQRT_2 = np.sqrt(2)           # ≈ 1.414213562373095

# Numerical tolerances
ALPHA_PLUS_MIN = 0.01         # Min valid α₊
ALPHA_PLUS_MAX = 0.99         # Max valid α₊
K_STAR_TOLERANCE = 0.05       # ±5% for "near k*" classification

__all__ = ['K_STAR', 'LN_2', 'SQRT_2', 'ALPHA_PLUS_MIN', 'ALPHA_PLUS_MAX', 'K_STAR_TOLERANCE']
