# API Reference

## mayo_manifold

Main package namespace.

### Constants

```python
from mayo_manifold import K_STAR, LN_2, SQRT_2
```

- `K_STAR`: The Mayo constant, 1/(2 ln 2) ≈ 0.721348
- `LN_2`: Natural logarithm of 2 ≈ 0.693147
- `SQRT_2`: Square root of 2 ≈ 1.414214

---

## mayo_manifold.core

Core computational modules.

### symmetric_energy

```python
from mayo_manifold.core.symmetric_energy import (
    compute_symmetric_energy,
    is_near_k_star,
    compute_alpha_plus_distribution,
)
```

#### compute_symmetric_energy(signal, seam_position, method="variance")

Compute the symmetric energy α₊ at a seam position.

**Parameters:**
- `signal` (array-like): Input signal
- `seam_position` (int): Index of the seam
- `method` (str): "variance", "entropy", or "power"

**Returns:** float in [0, 0.5]

### mdl

```python
from mayo_manifold.core.mdl import (
    compute_mdl_cost,
    find_optimal_seam,
    mdl_ratio_curve,
)
```

### topology

```python
from mayo_manifold.core.topology import (
    z2_flip,
    compute_winding_number,
    find_z2_seams,
    gauge_fix,
)
```

---

## mayo_manifold.quantum

Quantum mechanics simulations.

### diffraction

```python
from mayo_manifold.quantum.diffraction import (
    single_slit_pattern,
    double_slit_pattern,
    fringe_visibility,
    find_critical_measurement_strength,
)
```

### measurement

```python
from mayo_manifold.quantum.measurement import (
    decoherence_factor,
    partial_measurement,
    coherence_measure,
    purity,
    von_neumann_entropy,
)
```

### wave_equation

```python
from mayo_manifold.quantum.wave_equation import (
    solve_1d_wave,
    solve_2d_wave,
    gaussian_wavepacket,
)
```

---

## mayo_manifold.information

Information theory modules.

### seam_detection

```python
from mayo_manifold.information.seam_detection import (
    detect_seams,
    pelt_changepoint,
    binary_segmentation,
)
```

### validation

```python
from mayo_manifold.information.validation import (
    bootstrap_ci,
    permutation_test,
    test_k_star_hypothesis,
)
```

### compression

```python
from mayo_manifold.information.compression import (
    flipzip_compress,
    compute_compression_ratio,
    theoretical_mdl_overhead,
)
```

---

## mayo_manifold.utils

Utility functions.

### plotting

```python
from mayo_manifold.utils.plotting import (
    plot_interference_pattern,
    plot_alpha_plus_histogram,
    plot_seam_analysis,
    plot_wave_particle_transition,
)
```

### io

```python
from mayo_manifold.utils.io import (
    save_results,
    load_results,
    export_for_latex,
)
```
