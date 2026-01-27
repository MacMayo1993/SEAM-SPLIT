"""
Quantum mechanics modules for the Mayo Manifold framework.

This module contains simulations for quantum interference, measurement,
and the wave-particle transition.
"""

from .diffraction import (
    single_slit_pattern,
    double_slit_pattern,
    which_slit_measurement,
)
from .measurement import (
    decoherence_factor,
    partial_measurement,
)
from .wave_equation import (
    solve_1d_wave,
    solve_2d_wave,
)

__all__ = [
    "single_slit_pattern",
    "double_slit_pattern",
    "which_slit_measurement",
    "decoherence_factor",
    "partial_measurement",
    "solve_1d_wave",
    "solve_2d_wave",
]
