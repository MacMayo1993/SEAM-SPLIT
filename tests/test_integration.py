"""
Integration tests for the Mayo Manifold package.

These tests verify that different components work together correctly.
"""

import numpy as np
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mayo_manifold import K_STAR
from mayo_manifold.core.symmetric_energy import compute_symmetric_energy
from mayo_manifold.core.mdl import find_optimal_seam
from mayo_manifold.information.seam_detection import detect_seams
from mayo_manifold.information.validation import test_k_star_hypothesis
from mayo_manifold.quantum.diffraction import double_slit_pattern, fringe_visibility


class TestEndToEndInformationTheory:
    """End-to-end tests for information theory pipeline."""

    def test_seam_detection_and_alpha_plus(self):
        """Test full pipeline: data → seam detection → α₊."""
        np.random.seed(42)

        # Generate multi-regime signal
        signal = np.concatenate([
            np.random.randn(100),
            np.random.randn(100) + 3,
            np.random.randn(100) - 2
        ])

        # Detect seams
        seams = detect_seams(signal)

        # Compute α₊ at each seam
        alpha_values = []
        for seam in seams:
            if 10 < seam < len(signal) - 10:
                alpha = compute_symmetric_energy(signal, seam)
                alpha_values.append(alpha)

        # Verify we found seams and α₊ values are valid
        assert len(alpha_values) > 0
        assert all(0 <= a <= 1 for a in alpha_values)

    def test_statistical_validation(self):
        """Test statistical validation of k* hypothesis."""
        np.random.seed(42)

        # Generate many α₊ values
        alpha_values = []
        for _ in range(50):
            signal = np.concatenate([
                np.random.randn(50),
                np.random.randn(50) * np.random.uniform(0.5, 2)
            ])
            seam, _ = find_optimal_seam(signal, min_segment_length=10)
            alpha = compute_symmetric_energy(signal, seam)
            alpha_values.append(alpha)

        # Run hypothesis test
        results = test_k_star_hypothesis(np.array(alpha_values))

        # Check results structure
        assert 'mean' in results
        assert 'ci_lower' in results
        assert 'ci_upper' in results
        assert 'includes_k_star' in results


class TestEndToEndQuantum:
    """End-to-end tests for quantum simulations."""

    def test_wave_particle_transition(self):
        """Test full wave-particle transition simulation."""
        x = np.linspace(-5, 5, 500)
        m_values = np.linspace(0, 2, 20)

        visibilities = []
        for m in m_values:
            pattern = double_slit_pattern(x, measurement_strength=m)
            vis = fringe_visibility(pattern)
            visibilities.append(vis)

        visibilities = np.array(visibilities)

        # Check transition properties
        assert visibilities[0] > visibilities[-1]  # Decreasing trend
        assert visibilities[0] > 0.8  # High visibility at m=0
        assert visibilities[-1] < 0.3  # Low visibility at m=2

        # Find crossing of k*
        crosses_k_star = np.any(visibilities > K_STAR) and np.any(visibilities < K_STAR)
        assert crosses_k_star

    def test_critical_point_near_expected(self):
        """Test that critical point m* is near expected value."""
        x = np.linspace(-5, 5, 500)
        m_values = np.linspace(0, 2, 100)

        visibilities = np.array([
            fringe_visibility(double_slit_pattern(x, measurement_strength=m))
            for m in m_values
        ])

        # Find m* where visibility crosses k*
        idx = np.argmin(np.abs(visibilities - K_STAR))
        m_star = m_values[idx]

        # Should be approximately 0.735
        assert 0.6 < m_star < 0.9


class TestCrossModuleIntegration:
    """Tests for integration across different modules."""

    def test_constants_used_consistently(self):
        """Test that K_STAR is used consistently across modules."""
        from mayo_manifold.constants import K_STAR as K_STAR_const
        from mayo_manifold.core.symmetric_energy import is_near_k_star
        from mayo_manifold.quantum.measurement import decoherence_factor

        # All should agree on K_STAR value
        assert K_STAR_const == K_STAR

        # is_near_k_star should return True for K_STAR
        assert is_near_k_star(K_STAR)

        # Decoherence should cross K_STAR at some point
        m_values = np.linspace(0, 2, 100)
        D_values = [decoherence_factor(m) for m in m_values]
        crosses = any(D < K_STAR for D in D_values) and any(D > K_STAR for D in D_values)
        assert crosses

    def test_io_roundtrip(self):
        """Test saving and loading results."""
        from mayo_manifold.utils.io import save_results, load_results
        import tempfile
        import os

        results = {
            'alpha_plus': np.array([0.72, 0.71, 0.73]),
            'k_star': K_STAR,
            'message': 'test'
        }

        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = Path(tmpdir) / "test_results.json"
            save_results(results, filepath)
            loaded = load_results(filepath)

            assert np.allclose(loaded['alpha_plus'], results['alpha_plus'])
            assert loaded['k_star'] == K_STAR
            assert loaded['message'] == 'test'
