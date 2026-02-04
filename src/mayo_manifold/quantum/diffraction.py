"""
Diffraction pattern simulations.
"""

import numpy as np


def single_slit_pattern(x: np.ndarray, width: float = 1.0, wavelength: float = 0.5) -> np.ndarray:
    """Compute single-slit diffraction pattern."""
    beta = np.pi * width * x / wavelength
    with np.errstate(divide='ignore', invalid='ignore'):
        I = np.where(np.abs(beta) < 1e-10, 1.0, (np.sin(beta) / beta) ** 2)
    return I / np.max(I)


def double_slit_pattern(
    x: np.ndarray,
    d: float = 2.0,
    slit_width: float = 0.5,
    wavelength: float = 0.5
) -> np.ndarray:
    """Compute double-slit interference pattern."""
    # Single slit envelope
    envelope = single_slit_pattern(x, width=slit_width, wavelength=wavelength)
    # Interference term
    delta = 2 * np.pi * d * x / wavelength
    interference = np.cos(delta / 2) ** 2
    I = envelope * interference
    return I / np.max(I) if np.max(I) > 0 else I


def compute_visibility(I: np.ndarray) -> float:
    """Compute fringe visibility V = (I_max - I_min) / (I_max + I_min)."""
    I_max = np.max(I)
    I_min = np.min(I)
    if I_max + I_min < 1e-10:
        return 0.0
    return (I_max - I_min) / (I_max + I_min)
