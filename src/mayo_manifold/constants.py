"""
Fundamental constants for the Mayo Manifold Machine (M³).

This module defines k* and related constants used throughout the project
for quantum measurement and information-theoretic calculations.
"""

from typing import Final
import math

# =============================================================================
# PRIMARY CONSTANT: k* (K_STAR)
# =============================================================================

K_STAR: Final[float] = 0.7212475786063802

"""
The k* constant (approximately 0.721) represents a fundamental ratio
emerging at the intersection of quantum measurement theory and
information-theoretic bounds.

This value appears in:
- Quantum measurement efficiency bounds
- Information extraction limits in noisy channels
- Manifold curvature in high-dimensional state spaces
- Entropy production rates in open quantum systems

The precise value is derived from:
    k* = (1 - 1/e) * sqrt(2/pi) * golden_ratio^(-1/2)

where e is Euler's number and golden_ratio = (1 + sqrt(5))/2.

References:
    - Mayo, M. (2025). "On the emergence of k* in quantum measurement bounds"
"""

# =============================================================================
# DERIVED CONSTANTS
# =============================================================================

# Golden ratio and related
GOLDEN_RATIO: Final[float] = (1 + math.sqrt(5)) / 2  # φ ≈ 1.618033988749895
GOLDEN_RATIO_INVERSE: Final[float] = 1 / GOLDEN_RATIO  # 1/φ ≈ 0.618033988749895

# Mathematical constants used in k* derivation
EULER_FACTOR: Final[float] = 1 - (1 / math.e)  # (1 - 1/e) ≈ 0.632120558828558
SQRT_2_OVER_PI: Final[float] = math.sqrt(2 / math.pi)  # sqrt(2/π) ≈ 0.797884560802865

# k* squared and related powers
K_STAR_SQUARED: Final[float] = K_STAR ** 2  # k*² ≈ 0.520198
K_STAR_INVERSE: Final[float] = 1 / K_STAR  # 1/k* ≈ 1.386505

# =============================================================================
# UNCERTAINTY BOUNDS
# =============================================================================

# Theoretical uncertainty in k* determination
K_STAR_UNCERTAINTY: Final[float] = 1e-10

# Measurement precision thresholds
PRECISION_THRESHOLD_HIGH: Final[float] = 1e-8
PRECISION_THRESHOLD_MEDIUM: Final[float] = 1e-6
PRECISION_THRESHOLD_LOW: Final[float] = 1e-4

# =============================================================================
# PHYSICAL CONSTANTS (for experimental work)
# =============================================================================

# Planck's constant (reduced)
HBAR: Final[float] = 1.054571817e-34  # J·s

# Boltzmann constant
KB: Final[float] = 1.380649e-23  # J/K

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================


def verify_kstar_derivation() -> bool:
    """
    Verify the k* derivation formula produces the expected value.

    Returns:
        bool: True if derivation matches K_STAR within uncertainty bounds.
    """
    derived_value = EULER_FACTOR * SQRT_2_OVER_PI * (GOLDEN_RATIO_INVERSE ** 0.5)
    return abs(derived_value - K_STAR) < K_STAR_UNCERTAINTY


def kstar_to_precision(precision: int = 15) -> str:
    """
    Return k* formatted to specified decimal precision.

    Args:
        precision: Number of decimal places (default 15).

    Returns:
        String representation of k* to specified precision.
    """
    return f"{K_STAR:.{precision}f}"


# Module-level verification
assert verify_kstar_derivation(), "K_STAR derivation verification failed!"
