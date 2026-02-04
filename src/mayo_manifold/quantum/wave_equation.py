"""
Wave equation solvers.
"""

import numpy as np
from typing import Tuple


def gaussian_wavepacket(
    x: np.ndarray,
    x0: float = 0.0,
    sigma: float = 1.0,
    k0: float = 0.0
) -> np.ndarray:
    """
    Generate a Gaussian wavepacket.

    Parameters
    ----------
    x : np.ndarray
        Position array
    x0 : float
        Center position
    sigma : float
        Width
    k0 : float
        Initial momentum

    Returns
    -------
    psi : np.ndarray
        Normalized wavepacket
    """
    psi = np.exp(-(x - x0)**2 / (4 * sigma**2)) * np.exp(1j * k0 * x)
    dx = x[1] - x[0] if len(x) > 1 else 1.0
    norm = np.sqrt(np.sum(np.abs(psi)**2) * dx)
    return psi / norm if norm > 1e-10 else psi


def solve_wave_equation_1d(
    psi0: np.ndarray,
    c: float = 1.0,
    dx: float = 0.1,
    dt: float = 0.001,
    n_steps: int = 100
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Solve 1D wave equation using finite differences.

    Parameters
    ----------
    psi0 : np.ndarray
        Initial condition
    c : float
        Wave speed
    dx : float
        Spatial step
    dt : float
        Time step
    n_steps : int
        Number of time steps

    Returns
    -------
    psi_history : np.ndarray
        Wave function at each time step
    times : np.ndarray
        Time values
    """
    N = len(psi0)
    psi = psi0.copy().astype(complex)
    psi_prev = psi.copy()
    psi_history = [psi.copy()]
    times = [0.0]

    r = (c * dt / dx) ** 2

    for step in range(1, n_steps):
        psi_new = np.zeros_like(psi)
        for i in range(1, N - 1):
            psi_new[i] = 2 * psi[i] - psi_prev[i] + r * (psi[i+1] - 2*psi[i] + psi[i-1])

        # Boundary conditions (absorbing)
        psi_new[0] = psi_new[1]
        psi_new[-1] = psi_new[-2]

        psi_prev = psi.copy()
        psi = psi_new.copy()

        psi_history.append(psi.copy())
        times.append(step * dt)

    return np.array(psi_history), np.array(times)
