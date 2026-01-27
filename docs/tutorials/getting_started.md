# Getting Started with Mayo Manifold

## Installation

### From PyPI (recommended)

```bash
pip install mayo-manifold
```

### From Source

```bash
git clone https://github.com/macmayo/mayo-manifold-machine
cd mayo-manifold-machine
pip install -e .
```

### Verify Installation

```python
from mayo_manifold import K_STAR

print(f"k* = {K_STAR:.6f}")
# Output: k* = 0.721348
```

## Basic Usage

### Computing α₊

```python
import numpy as np
from mayo_manifold.core.symmetric_energy import compute_symmetric_energy

# Create a two-regime signal
signal = np.concatenate([
    np.random.randn(50),      # Regime 1
    np.random.randn(50) + 3   # Regime 2
])

# Compute symmetric energy at the boundary
alpha_plus = compute_symmetric_energy(signal, seam_position=50)
print(f"α₊ = {alpha_plus:.4f}")
```

### Detecting Seams

```python
from mayo_manifold.information.seam_detection import detect_seams

# Detect regime boundaries
seams = detect_seams(signal)
print(f"Detected seams: {seams}")
```

### Quantum Simulations

```python
from mayo_manifold.quantum.diffraction import double_slit_pattern
import numpy as np

# Screen positions
x = np.linspace(-5, 5, 1000)

# Interference pattern without measurement
pattern = double_slit_pattern(x, measurement_strength=0)
```

## Next Steps

- [Computing α₊](computing_alpha_plus.md)
- [Quantum Simulations](quantum_simulations.md)
- [Theory: k* Derivation](../theory/k_star_derivation.md)
