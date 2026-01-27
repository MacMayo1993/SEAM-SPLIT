# The Mayo Manifold Machine (M³)

[![arXiv](https://img.shields.io/badge/arXiv-XXXX.XXXXX-b31b1b.svg)](https://arxiv.org/abs/XXXX.XXXXX)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://github.com/macmayo/mayo-manifold-machine/workflows/tests/badge.svg)](https://github.com/macmayo/mayo-manifold-machine/actions)

**Discovering the Mayo Constant k* ≈ 0.721 in Quantum Measurement and Information Theory**

## 🌟 What is k*?

The Mayo constant k* = 1/(2 ln 2) ≈ 0.721347 is a universal dimensionless constant that appears at the intersection of:
- **Quantum Mechanics**: Decoherence threshold in wave-particle transition
- **Information Theory**: Optimal MDL overhead for ℤ₂-symmetric encoding
- **Thermodynamics**: Landauer-derived cost of gauge-fixing

## 🎯 Key Results

- **Wave-particle transition** crosses k* at measurement strength m* ≈ 0.735
- **Regime boundaries** in time series exhibit symmetric energy α₊ ≈ 0.72
- **First-principles derivation** from Landauer's principle (not empirically fitted)

## 📚 Papers

1. [Topological Phase Transitions in Optimal Coding](papers/information-theory/) - Information theory perspective
2. [The Mayo Constant in Quantum Measurement](papers/quantum-mechanics/) - Quantum mechanics perspective

## 🚀 Quick Start

```bash
pip install mayo-manifold
```

```python
from mayo_manifold import compute_symmetric_energy, K_STAR

# Compute α₊ for your data
alpha_plus = compute_symmetric_energy(signal, seam_position)

print(f"k* = {K_STAR:.6f}")
print(f"Your α₊ = {alpha_plus:.6f}")
```

## 📊 Reproduce Results

```bash
# Generate all paper figures
python scripts/generate_all_figures.py

# Run validation experiments
python experiments/01_information_theory/run_validation.py
python experiments/02_quantum_double_slit/simulate_double_slit.py
```

## 🧪 Experimental Validation

We seek experimental collaborators! See [docs/experimental/validation_protocol.md](docs/experimental/validation_protocol.md) for:
- Controlled decoherence in double-slit
- Quantum eraser experiments
- Single-photon detection protocols

## 📖 Documentation

Full documentation: [https://mayo-manifold.readthedocs.io](https://mayo-manifold.readthedocs.io)

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](.github/CONTRIBUTING.md)

## 📝 Citation

```bibtex
@article{mayo2026quantum,
  title={The Mayo Constant in Quantum Measurement: A Universal Decoherence Threshold},
  author={Mayo, Mac},
  journal={arXiv preprint arXiv:XXXX.XXXXX},
  year={2026}
}
```

## 📧 Contact

Mac Mayo - macmarlins@gmail.com

## 📜 License

MIT License - see [LICENSE](LICENSE)
