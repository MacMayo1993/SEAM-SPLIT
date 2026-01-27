# Mayo Manifold Machine (M³)

**Experimental validation of k* ≈ 0.721 constant in quantum measurement and information theory**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

## Overview

The Mayo Manifold Machine (M³) is a research framework for investigating the fundamental constant k* ≈ 0.721, which emerges at the intersection of quantum measurement theory and information-theoretic bounds. This project provides tools for:

- **Theoretical Analysis**: Mathematical frameworks for k* derivation and properties
- **Numerical Simulation**: Monte Carlo and deterministic methods for k* estimation
- **Experimental Validation**: Protocols for laboratory verification
- **Data Analysis**: Statistical tools for processing experimental results

## The k* Constant

The constant k* ≈ 0.721 represents a fundamental ratio appearing in:

- Quantum measurement efficiency bounds
- Information extraction limits in noisy channels
- Manifold curvature in high-dimensional state spaces
- Entropy production rates in open quantum systems

```python
from mayo_manifold import K_STAR

print(f"k* = {K_STAR}")  # k* = 0.7212475...
```

## Installation

### From Source (Development)

```bash
git clone https://github.com/MacMayo1993/mayo-manifold-machine.git
cd mayo-manifold-machine
pip install -e ".[dev]"
```

### Requirements

- Python 3.9+
- NumPy >= 1.21.0
- SciPy >= 1.7.0
- See `requirements.txt` for full dependencies

## Quick Start

```python
import mayo_manifold as m3

# Access the fundamental constant
print(f"K* constant: {m3.K_STAR}")

# Validate k* through simulation (once implemented)
# result = m3.validate_kstar(method='monte_carlo', iterations=10000)
# print(f"Estimated k*: {result.value} ± {result.uncertainty}")
```

## Project Structure

```
mayo-manifold-machine/
├── src/
│   └── mayo_manifold/          # Main package
│       ├── core/               # Core mathematical functions
│       ├── experiments/        # Experimental protocols
│       ├── analysis/           # Data analysis tools
│       ├── utils/              # Utility functions
│       ├── visualization/      # Plotting and visualization
│       └── constants.py        # K_STAR and related constants
├── tests/                      # Test suite
│   ├── unit/                   # Unit tests
│   ├── integration/            # Integration tests
│   └── fixtures/               # Test fixtures
├── docs/                       # Documentation
│   ├── api/                    # API reference
│   ├── guides/                 # User guides
│   └── theory/                 # Theoretical background
├── data/                       # Data storage
│   ├── raw/                    # Raw experimental data
│   ├── processed/              # Processed data
│   └── simulations/            # Simulation outputs
├── notebooks/                  # Jupyter notebooks
├── examples/                   # Example scripts
└── scripts/                    # Utility scripts
```

## Documentation

- [API Reference](docs/api/) - Detailed API documentation
- [User Guides](docs/guides/) - Step-by-step tutorials
- [Theoretical Background](docs/theory/) - Mathematical foundations

## Contributing

We welcome contributions! Please see our contributing guidelines for details on:

1. Setting up the development environment
2. Code style and testing requirements
3. Submitting pull requests

### Development Setup

```bash
# Clone and install with dev dependencies
git clone https://github.com/MacMayo1993/mayo-manifold-machine.git
cd mayo-manifold-machine
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black src/ tests/
```

## Citation

If you use this software in your research, please cite:

```bibtex
@software{mayo_manifold_machine,
  title = {Mayo Manifold Machine (M³)},
  author = {Mayo, Mac},
  year = {2025},
  url = {https://github.com/MacMayo1993/mayo-manifold-machine},
  note = {Experimental validation of k* ≈ 0.721 in quantum measurement}
}
```

See [CITATION.cff](CITATION.cff) for machine-readable citation information.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- The quantum information theory community
- Contributors and collaborators
- Open source scientific Python ecosystem

## Contact

- **Project Lead**: Mac Mayo
- **Repository**: [github.com/MacMayo1993/mayo-manifold-machine](https://github.com/MacMayo1993/mayo-manifold-machine)
- **Issues**: [GitHub Issues](https://github.com/MacMayo1993/mayo-manifold-machine/issues)

---

*"At the boundary of measurement and information, k* emerges."*
