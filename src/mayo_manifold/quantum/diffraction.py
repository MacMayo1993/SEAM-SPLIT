"""
Diffraction pattern calculations for single and double slit experiments.
"""

from typing import Tuple, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR


def single_slit_pattern(
    x: ArrayLike,
    slit_width: float = 1.0,
    wavelength: float = 0.1,
    distance: float = 10.0
) -> np.ndarray:
    """
    Compute the single-slit diffraction pattern (Fraunhofer regime).

    Parameters
    ----------
    x : array-like
        Positions on the screen.
    slit_width : float
        Width of the slit.
    wavelength : float
        Wavelength of the incident wave.
    distance : float
        Distance from slit to screen.

    Returns
    -------
    np.ndarray
        Intensity pattern at each position.
    """
    x = np.asarray(x)
    k = 2 * np.pi / wavelength
    beta = k * slit_width * x / (2 * distance)

    # Handle beta = 0 case
    with np.errstate(divide='ignore', invalid='ignore'):
        sinc = np.where(np.abs(beta) < 1e-10, 1.0, np.sin(beta) / beta)

    return sinc ** 2


def double_slit_pattern(
    x: ArrayLike,
    slit_width: float = 0.1,
    slit_separation: float = 1.0,
    wavelength: float = 0.1,
    distance: float = 10.0,
    measurement_strength: float = 0.0
) -> np.ndarray:
    """
    Compute the double-slit diffraction pattern with variable which-path measurement.

    The measurement_strength parameter controls decoherence:
    - 0: Full interference (no which-path information)
    - 1: No interference (complete which-path information)

    Parameters
    ----------
    x : array-like
        Positions on the screen.
    slit_width : float
        Width of each slit.
    slit_separation : float
        Distance between slit centers.
    wavelength : float
        Wavelength of the incident wave.
    distance : float
        Distance from slits to screen.
    measurement_strength : float
        Strength of which-path measurement (0 to 1).

    Returns
    -------
    np.ndarray
        Intensity pattern at each position.
    """
    x = np.asarray(x)
    k = 2 * np.pi / wavelength

    # Single-slit envelope
    beta = k * slit_width * x / (2 * distance)
    with np.errstate(divide='ignore', invalid='ignore'):
        envelope = np.where(np.abs(beta) < 1e-10, 1.0, np.sin(beta) / beta) ** 2

    # Double-slit interference
    delta = k * slit_separation * x / distance
    interference = np.cos(delta / 2) ** 2

    # Apply decoherence
    visibility = 1 - measurement_strength
    pattern_interference = envelope * (1 + visibility * np.cos(delta)) / 2
    pattern_classical = envelope

    return measurement_strength * pattern_classical + (1 - measurement_strength) * pattern_interference


def which_slit_measurement(
    measurement_strength: float
) -> Tuple[float, float]:
    """
    Compute the decoherence factor and visibility for a given measurement strength.

    The critical measurement strength m* ≈ 0.735 corresponds to the Mayo constant k*.

    Parameters
    ----------
    measurement_strength : float
        Strength of the which-slit measurement (0 to 1).

    Returns
    -------
    Tuple[float, float]
        (decoherence_factor, visibility)
        where visibility = 1 - decoherence_factor
    """
    # The decoherence factor follows an exponential decay
    # calibrated so that the crossover occurs at k*
    decoherence = 1 - np.exp(-measurement_strength / K_STAR)
    visibility = 1 - decoherence

    return decoherence, visibility


def fringe_visibility(pattern: ArrayLike) -> float:
    """
    Compute the fringe visibility of an interference pattern.

    Visibility V = (I_max - I_min) / (I_max + I_min)

    Parameters
    ----------
    pattern : array-like
        Intensity pattern.

    Returns
    -------
    float
        Visibility between 0 and 1.
    """
    pattern = np.asarray(pattern)
    I_max = np.max(pattern)
    I_min = np.min(pattern)

    if I_max + I_min < 1e-10:
        return 0.0

    return (I_max - I_min) / (I_max + I_min)


def find_critical_measurement_strength(
    tolerance: float = 1e-4
) -> float:
    """
    Find the critical measurement strength m* where decoherence equals k*.

    Returns
    -------
    float
        The critical measurement strength m* ≈ 0.735.
    """
    # Solve: 1 - exp(-m/k*) = k*
    # exp(-m/k*) = 1 - k*
    # -m/k* = ln(1 - k*)
    # m* = -k* * ln(1 - k*)

    m_star = -K_STAR * np.log(1 - K_STAR)
    return m_star
