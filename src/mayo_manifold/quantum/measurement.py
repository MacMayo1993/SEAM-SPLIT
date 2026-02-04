"""
Quantum measurement simulations.
"""

import numpy as np
from typing import Tuple


def simulate_partial_measurement(
    psi: np.ndarray,
    measurement_strength: float = 0.5
) -> np.ndarray:
    """
    Simulate partial quantum measurement.

    Parameters
    ----------
    psi : np.ndarray
        Wave function
    measurement_strength : float
        0 = no measurement (pure quantum), 1 = full measurement (classical)

    Returns
    -------
    psi_out : np.ndarray
        Modified wave function
    """
    psi = np.asarray(psi, dtype=complex)
    prob = np.abs(psi) ** 2

    # Add decoherence proportional to measurement strength
    noise = np.random.randn(len(psi)) * measurement_strength * 0.1
    psi_out = psi * np.exp(1j * noise)

    # Partial collapse toward probability distribution
    classical_component = np.sqrt(prob) * np.exp(1j * np.angle(psi))
    psi_out = (1 - measurement_strength) * psi + measurement_strength * classical_component

    # Normalize
    norm = np.sqrt(np.sum(np.abs(psi_out) ** 2))
    if norm > 1e-10:
        psi_out /= norm

    return psi_out


def decoherence_model(
    rho: np.ndarray,
    gamma: float = 0.1,
    dt: float = 0.01
) -> np.ndarray:
    """
    Apply decoherence to density matrix.

    Parameters
    ----------
    rho : np.ndarray
        Density matrix
    gamma : float
        Decoherence rate
    dt : float
        Time step

    Returns
    -------
    rho_new : np.ndarray
        Decohered density matrix
    """
    rho = np.asarray(rho, dtype=complex)
    N = rho.shape[0]

    # Decay off-diagonal elements
    decay = np.exp(-gamma * dt)
    rho_new = rho.copy()
    for i in range(N):
        for j in range(N):
            if i != j:
                rho_new[i, j] *= decay

    # Ensure trace = 1
    rho_new /= np.trace(rho_new)

    return rho_new


def which_path_detector(
    x: np.ndarray,
    I_quantum: np.ndarray,
    detection_efficiency: float = 0.5
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Simulate which-path detection in double-slit experiment.

    Parameters
    ----------
    x : np.ndarray
        Position array
    I_quantum : np.ndarray
        Pure interference pattern
    detection_efficiency : float
        0 = no detection (full interference), 1 = perfect detection (no interference)

    Returns
    -------
    I_measured : np.ndarray
        Pattern after measurement
    which_path : np.ndarray
        Which-path information (0 or 1 for each photon)
    """
    # Classical pattern (no interference)
    I_classical = np.ones_like(I_quantum) * np.mean(I_quantum)

    # Blend based on detection efficiency
    I_measured = (1 - detection_efficiency) * I_quantum + detection_efficiency * I_classical

    # Normalize
    I_measured = I_measured / np.max(I_measured) if np.max(I_measured) > 0 else I_measured

    # Simulate which-path information
    which_path = np.random.binomial(1, detection_efficiency, size=len(x))

    return I_measured, which_path
