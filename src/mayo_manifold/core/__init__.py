"""
Core computational modules for the Mayo Manifold framework.

This module contains the fundamental algorithms for computing symmetric energy,
MDL calculations, and topological operations.
"""

from .symmetric_energy import compute_symmetric_energy
from .mdl import compute_mdl_cost, find_optimal_seam
from .topology import z2_flip, compute_winding_number

__all__ = [
    "compute_symmetric_energy",
    "compute_mdl_cost",
    "find_optimal_seam",
    "z2_flip",
    "compute_winding_number",
]
