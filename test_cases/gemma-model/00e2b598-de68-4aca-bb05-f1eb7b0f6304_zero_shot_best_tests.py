from math import sqrt
from sympy import symbols
import pytest
import numpy as np
from source_module import *

def test_beta_normal_case():
    """Test beta calculation for a typical velocity."""
    velocity = 100000  # 1e5 m/s
    expected_beta = 0.00033356409519815205
    assert beta(velocity) == pytest.approx(expected_beta)

def test_beta_at_speed_of_light():
    """Test beta calculation when velocity equals the speed of light (v=c)."""
    assert beta(c) == 1.0

def test_beta_high_velocity():
    """Test beta calculation for a high velocity."""
    velocity = 199792458  # Approx c
    expected_beta = 0.666435904801848
    assert beta(velocity) == pytest.approx(expected_beta)

def test_beta_raises_value_error_too_slow():
    """Test that beta raises ValueError if velocity is less than 1."""
    with pytest.raises(ValueError, match="Speed must be greater than or equal to 1!"):
        beta(0.5)

def test_beta_raises_value_error_too_fast():
    """Test that beta raises ValueError if velocity exceeds the speed of light."""
    with pytest.raises(ValueError, match="Speed must not exceed light speed"):
        beta(c * 1.0000000000000001)

def test_gamma_normal_case():
    """Test gamma calculation for a velocity that results in a known factor."""
    # Test case derived from doctest: gamma(4)
    velocity = 4
    expected_gamma = 1.0000000000000002
    assert gamma(velocity) == pytest.approx(expected_gamma)

def test_gamma_high_velocity():
    """Test gamma calculation for a high velocity."""
    # Test case derived from doctest: gamma(2.8e8)
    velocity = 2.8e8
    expected_gamma = 2.7985595722318277
    assert gamma(velocity) == pytest.approx(expected_gamma)

def test_gamma_high_velocity_near_c():
    """Test gamma calculation for a velocity close to c."""
    # Test case derived from doctest: gamma(299792451)
    velocity = 299792451
    expected_gamma = 4627.49902669495
    assert gamma(velocity) == pytest.approx(expected_gamma)

def test_gamma_raises_value_error_too_slow():
    """Test that gamma raises ValueError if velocity is less than 1."""
    with pytest.raises(ValueError, match="Speed must be greater than or equal to 1!"):
        gamma(0.3)

def test_gamma_raises_value_error_too_fast():
    """Test that gamma raises ValueError if velocity exceeds the speed of light."""
    with pytest.raises(ValueError, match="Speed must not exceed light speed"):
        gamma(2 * c)

def test_transformation_matrix_known_values():
    """Test transformation_matrix against known values from doctests."""
    # Test case derived from doctest: transformation_matrix(29979245)
    v1 = 29979245
    expected_matrix_1 = np.array([
        [ 1.00503781, -0.10050378,  0.        ,  0.        ],
        [-0.10050378,  1.00503781,  0.        ,  0.        ],
        [ 0.        ,  0.        ,  1.        ,  0.        ],
        [ 0.        ,  0.        ,  0.        ,  1.        ]
    ])
    assert np.allclose(transformation_matrix(v1), expected_matrix_1)

    # Test case derived from doctest: transformation_matrix(19979245.2)