"""
Tests for MDL calculation modules.
"""

import numpy as np
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold.core.mdl import (
    compute_mdl_cost,
    find_optimal_seam,
    mdl_ratio_curve,
)


class TestComputeMDLCost:
    """Tests for compute_mdl_cost function."""

    def test_basic_cost(self):
        """Test basic MDL cost computation."""
        signal = np.random.randn(100)
        cost = compute_mdl_cost(signal, 50)
        assert cost > 0

    def test_boundary_error(self):
        """Test error for invalid seam positions."""
        signal = np.random.randn(100)
        with pytest.raises(ValueError):
            compute_mdl_cost(signal, 0)
        with pytest.raises(ValueError):
            compute_mdl_cost(signal, 100)

    def test_piecewise_linear_model(self):
        """Test piecewise linear MDL model."""
        signal = np.random.randn(100)
        cost = compute_mdl_cost(signal, 50, model_type="piecewise_linear")
        assert cost > 0


class TestFindOptimalSeam:
    """Tests for find_optimal_seam function."""

    def test_finds_true_seam(self):
        """Test finding the true seam in synthetic data."""
        np.random.seed(42)
        true_seam = 50
        signal = np.concatenate([
            np.random.randn(true_seam),
            np.random.randn(50) + 5  # Large mean shift
        ])

        optimal_seam, cost = find_optimal_seam(signal)
        # Allow some tolerance
        assert abs(optimal_seam - true_seam) < 10

    def test_returns_valid_seam(self):
        """Test that returned seam is within valid range."""
        signal = np.random.randn(100)
        optimal_seam, cost = find_optimal_seam(signal, min_segment_length=10)
        assert 10 <= optimal_seam <= 90

    def test_min_segment_length(self):
        """Test minimum segment length constraint."""
        signal = np.random.randn(100)
        optimal_seam, _ = find_optimal_seam(signal, min_segment_length=20)
        assert 20 <= optimal_seam <= 80


class TestMDLRatioCurve:
    """Tests for mdl_ratio_curve function."""

    def test_output_shape(self):
        """Test output shape matches expected."""
        signal = np.random.randn(100)
        positions, ratios = mdl_ratio_curve(signal, min_segment_length=10)
        assert len(positions) == len(ratios)
        assert len(positions) == 100 - 2 * 10 + 1

    def test_ratios_positive(self):
        """Test that ratios are positive."""
        signal = np.random.randn(100)
        positions, ratios = mdl_ratio_curve(signal)
        assert np.all(ratios > 0)

    def test_minimum_at_true_seam(self):
        """Test that minimum is near true seam."""
        np.random.seed(42)
        true_seam = 50
        signal = np.concatenate([
            np.random.randn(true_seam),
            np.random.randn(50) + 3
        ])

        positions, ratios = mdl_ratio_curve(signal)
        min_idx = np.argmin(ratios)
        found_seam = positions[min_idx]

        assert abs(found_seam - true_seam) < 15
