# ℤ₂ Symmetry in the Mayo Framework

## Introduction

The cyclic group ℤ₂ = {+1, -1} under multiplication is the simplest non-trivial
symmetry group. It plays a central role in the Mayo constant framework.

## Mathematical Background

### Group Structure

ℤ₂ has two elements:
- Identity: +1
- Inversion: -1

Multiplication table:
```
  | +1 | -1
--+----+----
+1| +1 | -1
-1| -1 | +1
```

### Physical Realizations

- **Spin**: Up/down
- **Charge**: Positive/negative
- **Parity**: Even/odd
- **Binary classification**: Class A/Class B

## ℤ₂ in Regime Detection

### Domain Walls

A "seam" or "domain wall" is a point where the ℤ₂ charge changes:

```
... +1 +1 +1 | -1 -1 -1 ...
            ↑
          seam
```

### Gauge Freedom

The labeling of regimes as +1 or -1 is arbitrary (gauge freedom). The physics
is invariant under global ℤ₂ transformation:

$$(+1, -1, +1, -1) \leftrightarrow (-1, +1, -1, +1)$$

### Gauge-Fixing Cost

To communicate which labeling convention is used, we must "gauge-fix". This
requires transmitting the minimum information needed to specify the choice.

The cost of gauge-fixing is k* = 1/(2 ln 2) nats.

## Topological Aspects

### Winding Number

The winding number counts ℤ₂ domain walls:

$$W = \sum_i \frac{1 - \sigma_i \sigma_{i+1}}{2}$$

where σᵢ ∈ {+1, -1}.

### Topological Charge

The ℤ₂ charge Q = W mod 2 distinguishes:
- Q = 0: Even number of domain walls (topologically trivial)
- Q = 1: Odd number of domain walls (topologically non-trivial)

## Connection to k*

The Mayo constant emerges as the "cost" associated with ℤ₂ symmetry breaking:

1. **In MDL**: Overhead per gauge-fixing operation
2. **In quantum mechanics**: Decoherence threshold for ℤ₂ measurements
3. **In thermodynamics**: Landauer cost of binary decisions
