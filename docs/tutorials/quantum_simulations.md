# Quantum Simulations Tutorial

## Overview

The `mayo_manifold.quantum` module provides tools for simulating quantum
interference and the wave-particle transition.

## Double-Slit Simulation

### Basic Pattern

```python
import numpy as np
from mayo_manifold.quantum.diffraction import double_slit_pattern

# Screen positions
x = np.linspace(-5, 5, 1000)

# Full interference (no which-path measurement)
pattern = double_slit_pattern(x, measurement_strength=0)
```

### Variable Measurement

```python
# Partial which-path measurement
for m in [0, 0.3, 0.7, 1.0]:
    pattern = double_slit_pattern(x, measurement_strength=m)
    visibility = fringe_visibility(pattern)
    print(f"m = {m:.1f}, V = {visibility:.3f}")
```

### Physical Parameters

```python
pattern = double_slit_pattern(
    x,
    slit_width=0.1,         # Width of each slit
    slit_separation=1.0,    # Distance between slits
    wavelength=0.1,         # de Broglie wavelength
    distance=10.0,          # Slit-to-screen distance
    measurement_strength=0.5
)
```

## Decoherence Models

```python
from mayo_manifold.quantum.measurement import decoherence_factor

# Exponential model (default)
D_exp = decoherence_factor(1.0, model="exponential")

# Gaussian model
D_gauss = decoherence_factor(1.0, model="gaussian")

# Linear model
D_linear = decoherence_factor(1.0, model="linear")
```

## Finding the Critical Point

```python
from mayo_manifold.quantum.diffraction import find_critical_measurement_strength

m_star = find_critical_measurement_strength()
print(f"Critical measurement strength: m* = {m_star:.4f}")
```

## Wave Equation Solver

```python
from mayo_manifold.quantum.wave_equation import solve_1d_wave, gaussian_wavepacket

# Initial state
x = np.linspace(-10, 10, 500)
psi_0 = gaussian_wavepacket(x, x0=-5, sigma=1.0, k0=2.0)

# Solve time evolution
psi_t, x, t = solve_1d_wave(psi_0, x, t_final=5.0)
```

## Visualization

```python
from mayo_manifold.utils.plotting import plot_wave_particle_transition

m_range = np.linspace(0, 2, 50)
visibilities = [...]  # Computed visibilities

fig = plot_wave_particle_transition(m_range, visibilities)
```
