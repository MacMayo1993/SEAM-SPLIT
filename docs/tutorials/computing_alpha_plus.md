# Computing Symmetric Energy α₊

## Overview

The symmetric energy α₊ quantifies the energy distribution between two regimes
at a seam position. Values near k* ≈ 0.721 indicate optimal gauge-fixing.

## Basic Computation

```python
import numpy as np
from mayo_manifold.core.symmetric_energy import compute_symmetric_energy

# Example signal
signal = np.array([1, 2, 1, 2, 5, 6, 5, 6])
seam = 4  # Boundary between regime 1 and regime 2

alpha_plus = compute_symmetric_energy(signal, seam)
print(f"α₊ = {alpha_plus:.4f}")
```

## Methods

The `compute_symmetric_energy` function supports three methods:

### Variance Method (default)

```python
alpha = compute_symmetric_energy(signal, seam, method="variance")
```

Uses the ratio of variances:
$$\alpha_+ = \frac{\text{Var}(\text{left})}{\text{Var}(\text{left}) + \text{Var}(\text{right})}$$

### Power Method

```python
alpha = compute_symmetric_energy(signal, seam, method="power")
```

Uses mean squared values:
$$\alpha_+ = \frac{\langle x_{\text{left}}^2 \rangle}{\langle x_{\text{left}}^2 \rangle + \langle x_{\text{right}}^2 \rangle}$$

### Entropy Method

```python
alpha = compute_symmetric_energy(signal, seam, method="entropy")
```

Uses Shannon entropy estimates.

## Checking Proximity to k*

```python
from mayo_manifold.core.symmetric_energy import is_near_k_star

if is_near_k_star(alpha_plus):
    print("α₊ is near k*!")
```

## Distribution Analysis

```python
from mayo_manifold.core.symmetric_energy import compute_alpha_plus_distribution

positions = np.arange(10, 90)
alphas = compute_alpha_plus_distribution(signal, positions)

# Plot the distribution
import matplotlib.pyplot as plt
plt.plot(positions, alphas)
plt.axhline(y=K_STAR, color='r', linestyle='--')
plt.show()
```

## Best Practices

1. **Minimum segment length**: Ensure at least 10 points on each side of the seam
2. **Normalization**: Results are automatically normalized to [0, 0.5]
3. **Multiple seams**: Process each seam independently
