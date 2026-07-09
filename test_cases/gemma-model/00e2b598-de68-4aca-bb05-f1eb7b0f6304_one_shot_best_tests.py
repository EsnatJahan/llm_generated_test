from math import sqrt
from sympy import symbols
import pytest
import numpy as np
from source_module import beta, gamma, transformation_matrix, transform

# Define constants based on source code for testing
c = 299792458

def test_beta_boundary_conditions():
    """Test beta function for boundary conditions, including valid and invalid speeds."""
    # Test case where velocity equals c (should return 1.0)
    assert beta(c) == 1.0
    # Test case where velocity is slightly less than c
    v_near_c = c - 1
    assert beta(v_near_c) < 1.0

    # Test case where velocity is much smaller than c (but >= 1)
    v_small = 1
    assert beta(v_small) == 1 / c

    # Test case where velocity is very small (but >= 1)
    v_very_small = 1.000000001
    assert beta(v_very_small) > 0.0

    # Test case for invalid velocity < 1
    with pytest.raises(ValueError, match="Speed must be greater than or equal to 1!"):
        beta(0.5)

    # Test case for invalid velocity > c
    with pytest.raises(ValueError, match="Speed must not exceed light speed"):
        beta(c * 1.000000001)

def test_gamma_known_values():
    """Test gamma function against known values from documentation."""
    # Test known values
    assert gamma(4) == 1.0000000000000002
    assert gamma(1e5) == 1.0000000556325075
    assert gamma(3e7) == 1.005044845777813
    assert gamma(2.8e8) == 2.7985595722318277
    assert gamma(299792451) == 4627.49902669495

    # Test boundary condition for gamma (v=c should result in division by zero if not handled,
    # but gamma relies on beta, which handles v=c by raising an error in beta first)
    with pytest.raises(ValueError, match="Speed must not exceed light speed"):
        gamma(2 * c)

    # Test invalid velocity < 1
    with pytest.raises(ValueError, match="Speed must be greater than or equal to 1!"):
        gamma(0.3)

def test_gamma_small_velocity():
    """Test gamma function with a small valid velocity."""
    v = 1.0
    expected_gamma = 1 / sqrt(1 - (1/c)**2)
    assert gamma(v) == pytest.approx(expected_gamma)

def test_transformation_matrix_known_values():
    """Test transformation_matrix function against known matrix results."""
    # Test known matrix for velocity 29979245
    expected_matrix_1 = np.array([
        [ 1.00503781, -0.10050378,  0.        ,  0.        ],
        [-0.10050378,  1.00503781,  0.        ,  0.        ],
        [ 0.        ,  0.        ,  1.        ,  0.        ],
        [ 0.        ,  0.        ,  0.        ,  1.        ]
    ])
    result_matrix_1 = transformation_matrix(29979245)
    assert np.allclose(result_matrix_1, expected_matrix_1)

    # Test known matrix for velocity 19979245.2