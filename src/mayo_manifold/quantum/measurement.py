"""
Quantum measurement and decoherence models.
"""

from typing import Tuple, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR


def decoherence_factor(
    measurement_strength: float,
    model: str = "exponential"
) -> float:
    """
    Compute the decoherence factor for a given measurement strength.

    The decoherence factor D determines how much quantum coherence is lost:
    - D = 0: Full coherence preserved
    - D = 1: Complete decoherence

    Parameters
    ----------
    measurement_strength : float
        Strength of the measurement (0 to infinity).
    model : str, optional
        Decoherence model: "exponential", "gaussian", or "linear".

    Returns
    -------
    float
        The decoherence factor D in [0, 1].
    """
    m = measurement_strength

    if model == "exponential":
        # Calibrated to cross k* at m* ≈ 0.735
        return 1 - np.exp(-m / K_STAR)
    elif model == "gaussian":
        return 1 - np.exp(-(m / K_STAR) ** 2)
    elif model == "linear":
        return min(m, 1.0)
    else:
        raise ValueError(f"Unknown model: {model}")


def partial_measurement(
    psi: ArrayLike,
    measurement_basis: ArrayLike,
    measurement_strength: float
) -> np.ndarray:
    """
    Apply a partial (weak) measurement to a quantum state.

    Parameters
    ----------
    psi : array-like
        Quantum state vector (normalized).
    measurement_basis : array-like
        Measurement operator (Hermitian).
    measurement_strength : float
        Strength of the measurement.

    Returns
    -------
    np.ndarray
        Post-measurement state (possibly mixed, represented as density matrix).
    """
    psi = np.asarray(psi, dtype=complex)
    M = np.asarray(measurement_basis, dtype=complex)

    # Normalize state
    psi = psi / np.linalg.norm(psi)

    # Decoherence in measurement basis
    D = decoherence_factor(measurement_strength)

    # Density matrix
    rho = np.outer(psi, psi.conj())

    # Project onto measurement basis eigenstates
    eigenvalues, eigenvectors = np.linalg.eigh(M)

    # Apply partial decoherence
    rho_decohered = np.zeros_like(rho)
    for i in range(len(eigenvalues)):
        P_i = np.outer(eigenvectors[:, i], eigenvectors[:, i].conj())
        rho_decohered += D * P_i @ rho @ P_i

    rho_decohered += (1 - D) * rho

    return rho_decohered


def coherence_measure(rho: ArrayLike) -> float:
    """
    Compute the l1-norm coherence measure of a density matrix.

    Parameters
    ----------
    rho : array-like
        Density matrix.

    Returns
    -------
    float
        Coherence measure (sum of off-diagonal magnitudes).
    """
    rho = np.asarray(rho)
    n = rho.shape[0]

    coherence = 0.0
    for i in range(n):
        for j in range(n):
            if i != j:
                coherence += np.abs(rho[i, j])

    return coherence


def purity(rho: ArrayLike) -> float:
    """
    Compute the purity of a density matrix.

    Purity = Tr(ρ²), ranging from 1/d (maximally mixed) to 1 (pure state).

    Parameters
    ----------
    rho : array-like
        Density matrix.

    Returns
    -------
    float
        Purity value.
    """
    rho = np.asarray(rho)
    return np.real(np.trace(rho @ rho))


def von_neumann_entropy(rho: ArrayLike) -> float:
    """
    Compute the von Neumann entropy of a density matrix.

    S(ρ) = -Tr(ρ ln ρ)

    Parameters
    ----------
    rho : array-like
        Density matrix.

    Returns
    -------
    float
        Von Neumann entropy in nats.
    """
    rho = np.asarray(rho)
    eigenvalues = np.linalg.eigvalsh(rho)
    eigenvalues = eigenvalues[eigenvalues > 1e-15]  # Filter numerical zeros

    return -np.sum(eigenvalues * np.log(eigenvalues))
