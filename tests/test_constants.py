"""
Unit tests for constants module.
"""

import pytest
import numpy as np
from mayo_manifold import K_STAR, K_STAR_SQUARED, K_STAR_INVERSE, GOLDEN_RATIO


class TestKStar:
    """Test k* constant and derived values."""

    def test_k_star_value(self):
        """Test k* has expected value."""
        assert np.isclose(K_STAR, 0.7212475786063802, rtol=1e-10)

    def test_k_star_squared(self):
        """Test k*^2 consistency."""
        assert np.isclose(K_STAR_SQUARED, K_STAR ** 2, rtol=1e-10)

    def test_k_star_inverse(self):
        """Test 1/k* consistency."""
        assert np.isclose(K_STAR_INVERSE, 1.0 / K_STAR, rtol=1e-10)

    def test_k_star_bounds(self):
        """Test k* is in expected range."""
        assert 0.7 < K_STAR < 0.75

    def test_golden_ratio(self):
        """Test golden ratio value."""
        phi = (1 + np.sqrt(5)) / 2
        assert np.isclose(GOLDEN_RATIO, phi, rtol=1e-10)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
