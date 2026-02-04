"""
Core mathematical functions and algorithms for M3.

This module provides the fundamental mathematical operations
used in k* calculations, manifold geometry, and quantum
measurement simulations.
"""

from .symmetric_energy import (
    even_odd_decomposition,
    compute_alpha_plus,
    compute_symmetric_energy,
    is_near_k_star,
    batch_compute_alpha,
    estimate_k_star_from_data,
)
from .mdl import (
    compute_mdl_full,
    compute_mdl_quotient,
    compute_mdl_ratio,
    mdl_phase_boundary,
    optimal_representation,
    theoretical_k_star_from_mdl,
    mdl_gain,
)

__all__ = [
    # Symmetric energy
    'even_odd_decomposition',
    'compute_alpha_plus',
    'compute_symmetric_energy',
    'is_near_k_star',
    'batch_compute_alpha',
    'estimate_k_star_from_data',
    # MDL
    'compute_mdl_full',
    'compute_mdl_quotient',
    'compute_mdl_ratio',
    'mdl_phase_boundary',
    'optimal_representation',
    'theoretical_k_star_from_mdl',
    'mdl_gain',
]
