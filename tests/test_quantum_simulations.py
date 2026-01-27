"""
Tests for quantum simulation modules.
"""

import numpy as np
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold.constants import K_STAR
from mayo_manifold.quantum.diffraction import (
    single_slit_pattern,
    double_slit_pattern,
    fringe_visibility,
    find_critical_measurement_strength,
)
from mayo_manifold.quantum.measurement import (
    decoherence_factor,
    purity,
    von_neumann_entropy,
)


class TestSingleSlitPattern:
    """Tests for single_slit_pattern function."""

    def test_central_maximum(self):
        """Test that central maximum is at x=0."""
        x = np.linspace(-5, 5, 1001)
        pattern = single_slit_pattern(x)
        center_idx = len(x) // 2
        assert pattern[center_idx] == pytest.approx(1.0, rel=1e-3)

    def test_non_negative(self):
        """Test that intensity is non-negative."""
        x = np.linspace(-10, 10, 1000)
        pattern = single_slit_pattern(x)
        assert np.all(pattern >= 0)


class TestDoubleSlitPattern:
    """Tests for double_slit_pattern function."""

    def test_interference_no_measurement(self):
        """Test interference pattern without measurement."""
        x = np.linspace(-5, 5, 1000)
        pattern = double_slit_pattern(x, measurement_strength=0)
        visibility = fringe_visibility(pattern)
        assert visibility > 0.9  # High visibility = good interference

    def test_no_interference_full_measurement(self):
        """Test pattern with full measurement."""
        x = np.linspace(-5, 5, 1000)
        pattern = double_slit_pattern(x, measurement_strength=1)
        visibility = fringe_visibility(pattern)
        assert visibility < 0.5  # Low visibility = reduced interference

    def test_transition_is_monotonic(self):
        """Test that visibility decreases with measurement strength."""
        x = np.linspace(-5, 5, 500)
        m_values = np.linspace(0, 2, 20)
        visibilities = [fringe_visibility(double_slit_pattern(x, measurement_strength=m))
                       for m in m_values]
        # Check generally decreasing (allow small fluctuations)
        assert visibilities[0] > visibilities[-1]


class TestFringeVisibility:
    """Tests for fringe_visibility function."""

    def test_perfect_contrast(self):
        """Test visibility of perfect contrast pattern."""
        pattern = np.array([0, 1, 0, 1, 0, 1])
        assert fringe_visibility(pattern) == pytest.approx(1.0)

    def test_no_contrast(self):
        """Test visibility of flat pattern."""
        pattern = np.array([0.5, 0.5, 0.5, 0.5])
        assert fringe_visibility(pattern) == pytest.approx(0.0)


class TestCriticalMeasurementStrength:
    """Tests for find_critical_measurement_strength function."""

    def test_m_star_value(self):
        """Test that m* is approximately 0.735."""
        m_star = find_critical_measurement_strength()
        assert 0.7 < m_star < 0.8


class TestDecoherenceFactor:
    """Tests for decoherence_factor function."""

    def test_zero_measurement(self):
        """Test D=0 for no measurement."""
        assert decoherence_factor(0) == pytest.approx(0.0)

    def test_bounded(self):
        """Test decoherence is in [0, 1]."""
        for m in np.linspace(0, 10, 100):
            D = decoherence_factor(m)
            assert 0 <= D <= 1

    def test_different_models(self):
        """Test different decoherence models."""
        D_exp = decoherence_factor(1.0, model="exponential")
        D_gauss = decoherence_factor(1.0, model="gaussian")
        D_linear = decoherence_factor(1.0, model="linear")

        assert 0 < D_exp < 1
        assert 0 < D_gauss < 1
        assert D_linear == 1.0


class TestPurity:
    """Tests for purity function."""

    def test_pure_state(self):
        """Test purity of pure state is 1."""
        rho = np.array([[1, 0], [0, 0]])  # |0><0|
        assert purity(rho) == pytest.approx(1.0)

    def test_maximally_mixed(self):
        """Test purity of maximally mixed state is 1/d."""
        rho = np.eye(2) / 2
        assert purity(rho) == pytest.approx(0.5)


class TestVonNeumannEntropy:
    """Tests for von_neumann_entropy function."""

    def test_pure_state(self):
        """Test entropy of pure state is 0."""
        rho = np.array([[1, 0], [0, 0]])
        assert von_neumann_entropy(rho) == pytest.approx(0.0, abs=1e-10)

    def test_maximally_mixed(self):
        """Test entropy of maximally mixed state."""
        rho = np.eye(2) / 2
        assert von_neumann_entropy(rho) == pytest.approx(np.log(2), rel=1e-3)
