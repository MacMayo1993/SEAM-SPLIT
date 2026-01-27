#!/usr/bin/env python3
"""
Validate Mayo Manifold installation.

This script checks that all components are working correctly.
"""

import sys
from pathlib import Path

# Add src to path for development installation
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


def check_imports():
    """Check that all modules can be imported."""
    print("Checking imports...")

    try:
        from mayo_manifold import K_STAR
        print(f"  ✓ mayo_manifold (K_STAR = {K_STAR:.6f})")
    except ImportError as e:
        print(f"  ✗ mayo_manifold: {e}")
        return False

    try:
        from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
        print("  ✓ mayo_manifold.core.symmetric_energy")
    except ImportError as e:
        print(f"  ✗ mayo_manifold.core.symmetric_energy: {e}")
        return False

    try:
        from mayo_manifold.quantum.diffraction import double_slit_pattern
        print("  ✓ mayo_manifold.quantum.diffraction")
    except ImportError as e:
        print(f"  ✗ mayo_manifold.quantum.diffraction: {e}")
        return False

    try:
        from mayo_manifold.information.seam_detection import detect_seams
        print("  ✓ mayo_manifold.information.seam_detection")
    except ImportError as e:
        print(f"  ✗ mayo_manifold.information.seam_detection: {e}")
        return False

    return True


def check_numpy():
    """Check numpy is available and working."""
    print("\nChecking NumPy...")
    try:
        import numpy as np
        print(f"  ✓ NumPy version: {np.__version__}")
        # Quick sanity check
        arr = np.array([1, 2, 3])
        assert np.sum(arr) == 6
        return True
    except Exception as e:
        print(f"  ✗ NumPy error: {e}")
        return False


def check_scipy():
    """Check scipy is available."""
    print("\nChecking SciPy...")
    try:
        import scipy
        print(f"  ✓ SciPy version: {scipy.__version__}")
        return True
    except ImportError:
        print("  ⚠ SciPy not installed (optional)")
        return True  # SciPy is optional


def check_matplotlib():
    """Check matplotlib is available."""
    print("\nChecking Matplotlib...")
    try:
        import matplotlib
        print(f"  ✓ Matplotlib version: {matplotlib.__version__}")
        return True
    except ImportError:
        print("  ⚠ Matplotlib not installed (required for plotting)")
        return True  # Can work without it


def check_basic_functionality():
    """Run basic functionality tests."""
    print("\nChecking basic functionality...")
    import numpy as np

    try:
        from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
        signal = np.random.randn(100)
        alpha = compute_symmetric_energy(signal, 50)
        assert 0 <= alpha <= 1
        print(f"  ✓ compute_symmetric_energy (α₊ = {alpha:.4f})")
    except Exception as e:
        print(f"  ✗ compute_symmetric_energy: {e}")
        return False

    try:
        from mayo_manifold.quantum.diffraction import double_slit_pattern
        x = np.linspace(-5, 5, 100)
        pattern = double_slit_pattern(x)
        assert len(pattern) == 100
        assert np.all(pattern >= 0)
        print("  ✓ double_slit_pattern")
    except Exception as e:
        print(f"  ✗ double_slit_pattern: {e}")
        return False

    try:
        from mayo_manifold.information.seam_detection import detect_seams
        signal = np.concatenate([np.zeros(50), np.ones(50)])
        seams = detect_seams(signal)
        print(f"  ✓ detect_seams (found {len(seams)} seams)")
    except Exception as e:
        print(f"  ✗ detect_seams: {e}")
        return False

    return True


def main():
    print("=" * 60)
    print("Mayo Manifold Machine - Installation Validation")
    print("=" * 60)

    all_passed = True

    if not check_imports():
        all_passed = False

    if not check_numpy():
        all_passed = False

    check_scipy()  # Optional
    check_matplotlib()  # Optional but recommended

    if not check_basic_functionality():
        all_passed = False

    print()
    print("=" * 60)
    if all_passed:
        print("✓ All checks passed! Installation is working correctly.")
    else:
        print("✗ Some checks failed. Please review the errors above.")
    print("=" * 60)

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
