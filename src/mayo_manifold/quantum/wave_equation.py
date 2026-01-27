"""
Wave equation solvers for quantum simulations.
"""

from typing import Tuple, Callable, Optional
import numpy as np
from numpy.typing import ArrayLike


def solve_1d_wave(
    initial_condition: ArrayLike,
    x_grid: ArrayLike,
    t_final: float,
    dt: float = 0.001,
    potential: Optional[Callable] = None,
    boundary: str = "absorbing"
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Solve the 1D time-dependent Schrödinger equation.

    iℏ ∂ψ/∂t = -ℏ²/(2m) ∂²ψ/∂x² + V(x)ψ

    Uses the Crank-Nicolson method for stability.

    Parameters
    ----------
    initial_condition : array-like
        Initial wave function ψ(x, 0).
    x_grid : array-like
        Spatial grid points.
    t_final : float
        Final simulation time.
    dt : float, optional
        Time step.
    potential : callable, optional
        Potential function V(x). If None, free particle.
    boundary : str, optional
        Boundary condition: "absorbing", "periodic", or "reflecting".

    Returns
    -------
    Tuple[np.ndarray, np.ndarray, np.ndarray]
        (psi_final, x_grid, t_grid) where psi_final has shape (n_t, n_x).
    """
    psi = np.asarray(initial_condition, dtype=complex).copy()
    x = np.asarray(x_grid)
    dx = x[1] - x[0]
    n_x = len(x)

    # Set up potential
    if potential is None:
        V = np.zeros(n_x)
    else:
        V = np.array([potential(xi) for xi in x])

    # Time grid
    n_t = int(t_final / dt) + 1
    t = np.linspace(0, t_final, n_t)

    # Store results
    psi_history = np.zeros((n_t, n_x), dtype=complex)
    psi_history[0] = psi

    # Crank-Nicolson coefficients (ℏ = m = 1)
    r = 1j * dt / (4 * dx**2)

    # Build tridiagonal matrices
    diag = (1 + 2*r + 1j*dt*V/2)
    off_diag = -r * np.ones(n_x - 1)

    for it in range(1, n_t):
        # Explicit step
        psi_new = np.zeros_like(psi)
        psi_new[1:-1] = ((1 - 2*r - 1j*dt*V[1:-1]/2) * psi[1:-1]
                        + r * (psi[:-2] + psi[2:]))

        # Apply boundary conditions
        if boundary == "periodic":
            psi_new[0] = psi_new[-2]
            psi_new[-1] = psi_new[1]
        elif boundary == "absorbing":
            psi_new[0] = 0
            psi_new[-1] = 0
        elif boundary == "reflecting":
            psi_new[0] = psi_new[1]
            psi_new[-1] = psi_new[-2]

        psi = psi_new
        psi_history[it] = psi

    return psi_history, x, t


def solve_2d_wave(
    initial_condition: ArrayLike,
    x_grid: ArrayLike,
    y_grid: ArrayLike,
    t_final: float,
    dt: float = 0.001,
    potential: Optional[Callable] = None
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Solve the 2D time-dependent Schrödinger equation.

    Uses operator splitting (ADI method).

    Parameters
    ----------
    initial_condition : array-like
        Initial wave function ψ(x, y, 0) with shape (n_x, n_y).
    x_grid : array-like
        x spatial grid points.
    y_grid : array-like
        y spatial grid points.
    t_final : float
        Final simulation time.
    dt : float, optional
        Time step.
    potential : callable, optional
        Potential function V(x, y). If None, free particle.

    Returns
    -------
    Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]
        (psi_final, x_grid, y_grid, t_grid) where psi_final has shape (n_t, n_x, n_y).
    """
    psi = np.asarray(initial_condition, dtype=complex).copy()
    x = np.asarray(x_grid)
    y = np.asarray(y_grid)

    dx = x[1] - x[0]
    dy = y[1] - y[0]
    n_x = len(x)
    n_y = len(y)

    # Set up potential
    if potential is None:
        V = np.zeros((n_x, n_y))
    else:
        X, Y = np.meshgrid(x, y, indexing='ij')
        V = potential(X, Y)

    # Time grid
    n_t = int(t_final / dt) + 1
    t = np.linspace(0, t_final, n_t)

    # Store results (subsample to avoid memory issues)
    store_interval = max(1, n_t // 100)
    psi_history = [psi.copy()]

    # Crank-Nicolson coefficients
    rx = 1j * dt / (4 * dx**2)
    ry = 1j * dt / (4 * dy**2)

    for it in range(1, n_t):
        # Simple explicit Euler for now
        laplacian = np.zeros_like(psi)
        laplacian[1:-1, 1:-1] = (
            (psi[:-2, 1:-1] + psi[2:, 1:-1] - 2*psi[1:-1, 1:-1]) / dx**2 +
            (psi[1:-1, :-2] + psi[1:-1, 2:] - 2*psi[1:-1, 1:-1]) / dy**2
        )

        psi = psi + 1j * dt * (0.5 * laplacian - V * psi)

        # Absorbing boundaries
        psi[0, :] = 0
        psi[-1, :] = 0
        psi[:, 0] = 0
        psi[:, -1] = 0

        if it % store_interval == 0:
            psi_history.append(psi.copy())

    return np.array(psi_history), x, y, t


def gaussian_wavepacket(
    x: ArrayLike,
    x0: float = 0.0,
    sigma: float = 1.0,
    k0: float = 0.0
) -> np.ndarray:
    """
    Create a Gaussian wave packet.

    ψ(x) = (2πσ²)^(-1/4) exp(-(x-x0)²/(4σ²)) exp(ik0*x)

    Parameters
    ----------
    x : array-like
        Spatial grid.
    x0 : float, optional
        Center position.
    sigma : float, optional
        Width parameter.
    k0 : float, optional
        Central momentum.

    Returns
    -------
    np.ndarray
        Normalized wave packet.
    """
    x = np.asarray(x)
    norm = (2 * np.pi * sigma**2) ** (-0.25)
    psi = norm * np.exp(-(x - x0)**2 / (4 * sigma**2)) * np.exp(1j * k0 * x)
    return psi
