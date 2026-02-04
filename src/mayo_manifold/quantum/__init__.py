"""
Quantum simulation module for wave-particle duality experiments.
"""

from .diffraction import (
    single_slit_pattern,
    double_slit_pattern,
    compute_visibility,
)
from .measurement import (
    simulate_partial_measurement,
    decoherence_model,
    which_path_detector,
)
from .wave_equation import (
    solve_wave_equation_1d,
    gaussian_wavepacket,
)

__all__ = [
    'single_slit_pattern',
    'double_slit_pattern',
    'compute_visibility',
    'simulate_partial_measurement',
    'decoherence_model',
    'which_path_detector',
    'solve_wave_equation_1d',
    'gaussian_wavepacket',
]
