"""
Tests for symmetric energy computation.
"""

import numpy as np
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.core.symmetric_energy import (
    compute_symmetric_energy,
    is_near_k_star,
    compute_alpha_plus_distribution,
)


class TestComputeSymmetricEnergy:
    """Tests for compute_symmetric_energy function."""

    def test_basic_computation(self):
        """Test basic α₊ computation."""
        signal = np.array([1, 1, 1, 5, 5, 5])
        alpha = compute_symmetric_energy(signal, 3)
        assert 0 <= alpha <= 1

    def test_symmetric_signal(self):
        """Test α₊ for symmetric signal."""
        signal = np.array([1, 1, 1, 1, 1, 1])
        alpha = compute_symmetric_energy(signal, 3)
        assert abs(alpha - 0.5) < 0.01

    def test_boundary_error(self):
        """Test error for invalid seam positions."""
        signal = np.array([1, 2, 3, 4, 5])
        with pytest.raises(ValueError):
            compute_symmetric_energy(signal, 0)
        with pytest.raises(ValueError):
            compute_symmetric_energy(signal, 5)

    def test_different_methods(self):
        """Test different energy computation methods."""
        np.random.seed(42)
        signal = np.concatenate([np.random.randn(50), np.random.randn(50) + 2])

        alpha_var = compute_symmetric_energy(signal, 50, method="variance")
        alpha_power = compute_symmetric_energy(signal, 50, method="power")
        alpha_entropy = compute_symmetric_energy(signal, 50, method="entropy")

        assert 0 <= alpha_var <= 1
        assert 0 <= alpha_power <= 1
        assert 0 <= alpha_entropy <= 1


class TestIsNearKStar:
    """Tests for is_near_k_star function."""

    def test_exact_k_star(self):
        """Test that k* is near k*."""
        assert is_near_k_star(K_STAR)

    def test_close_to_k_star(self):
        """Test values close to k*."""
        assert is_near_k_star(0.72)
        assert is_near_k_star(0.73)

    def test_far_from_k_star(self):
        """Test values far from k*."""
        assert not is_near_k_star(0.5)
        assert not is_near_k_star(0.9)

    def test_custom_tolerance(self):
        """Test custom tolerance."""
        assert is_near_k_star(0.70, tolerance=0.1)
        assert not is_near_k_star(0.70, tolerance=0.01)


class TestAlphaPlusDistribution:
    """Tests for compute_alpha_plus_distribution function."""

    def test_distribution_shape(self):
        """Test output shape matches input."""
        signal = np.random.randn(100)
        positions = np.array([20, 50, 80])
        alphas = compute_alpha_plus_distribution(signal, positions)
        assert alphas.shape == positions.shape

    def test_all_values_valid(self):
        """Test all α₊ values are in [0, 1]."""
        signal = np.random.randn(100)
        positions = np.arange(10, 90)
        alphas = compute_alpha_plus_distribution(signal, positions)
        assert np.all(alphas >= 0)
        assert np.all(alphas <= 1)
