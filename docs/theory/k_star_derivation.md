# Derivation of the Mayo Constant k*

## Definition

The Mayo constant is defined as:

$$k^* = \frac{1}{2 \ln 2} \approx 0.721347520444481$$

## First-Principles Derivation

### From Landauer's Principle

Landauer's principle states that erasing one bit of information requires a minimum
energy dissipation of:

$$E = k_B T \ln 2$$

where $k_B$ is Boltzmann's constant and $T$ is temperature.

### ℤ₂ Gauge-Fixing

Consider a binary classification with ℤ₂ symmetry (the labels +1 and -1 are
interchangeable). To communicate the classification, we must "gauge-fix" by
choosing a convention.

The information cost of gauge-fixing one ℤ₂ symmetry is:

$$I_{\text{gauge}} = \frac{1}{2} \text{ bit}$$

In natural units (nats), this becomes:

$$I_{\text{gauge}} = \frac{\ln 2}{2} \text{ nats}$$

### The MDL Connection

In Minimum Description Length (MDL) coding, the overhead for encoding a seam
(boundary between regimes) with ℤ₂ symmetry is:

$$\text{overhead} = \frac{1}{2 \ln 2} = k^*$$

This arises because:
1. We need to specify which regime is "first" (gauge choice)
2. The cost is proportional to the information content of the choice
3. Normalizing by the natural logarithm gives k*

## Properties

### Numerical Value

```python
import numpy as np

k_star = 1 / (2 * np.log(2))
print(f"k* = {k_star:.15f}")
# Output: k* = 0.721347520444482
```

### Related Quantities

- $2k^* = \frac{1}{\ln 2} \approx 1.4427$ (reciprocal of ln 2)
- $k^* \ln 2 = \frac{1}{2}$ (half bit)
- $1 - k^* \approx 0.2787$ (complementary fraction)

## Physical Interpretations

### Quantum Measurement

In the double-slit experiment with partial which-path measurement:
- Measurement strength m controls decoherence
- Visibility V decreases as m increases
- The transition V = k* occurs at critical measurement strength m*

### Information Geometry

The symmetric energy α₊ at optimal seam positions clusters near k*, suggesting
that k* represents a fundamental scale in information geometry.

## References

1. Landauer, R. (1961). Irreversibility and heat generation in the computing process.
2. Rissanen, J. (1978). Modeling by shortest data description.
