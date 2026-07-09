import pytest
from source_module import inverse_of_matrix
from decimal import Decimal

def test_inverse_2x2_known_case_1():
    """Tests the inverse of a specific 2x2 matrix."""
    matrix = [[2, 5], [2, 0]]
    expected = [[0.0, 0.5], [0.2, -0.2]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_2x2_known_case_2_float_input():
    """Tests the inverse of a 2x2 matrix with float inputs."""
    matrix = [[2.5, 5], [1, 2]]
    # Based on the docstring, this case raises ValueError, so we test for that.
    with pytest.raises(ValueError, match="This matrix has no inverse."):
        inverse_of_matrix(matrix)

def test_inverse_2x2_known_case_3_complex_fractional():
    """Tests the inverse of a 2x2 matrix resulting in complex fractions."""
    matrix = [[12, -16], [-9, 0]]
    expected = [[0.0, -0.1111111111111111], [-0.0625, -0.08333333333333333]]
    result = inverse_of_matrix(matrix)
    # Use pytest.approx for float comparisons due to potential precision issues
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[0], expected[0]))
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[1], expected[1]))

def test_inverse_2x2_known_case_4_simple_fractional():
    """Tests the inverse of a 2x2 matrix with simple fractional results."""
    matrix = [[12, 3], [16, 8]]
    expected = [[0.16666666666666666, -0.0625], [-0.3333333333333333, 0.25]]
    result = inverse_of_matrix(matrix)
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[0], expected[0]))
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[1], expected[1]))

def test_inverse_2x2_known_case_5_final_test():
    """Tests the inverse of a 2x2 matrix resulting in simple values."""
    matrix = [[10, 5], [3, 2.5]]
    expected = [[0.25, -0.5], [-0.3, 1.0]]
    result = inverse_of_matrix(matrix)
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[0], expected[0]))
    assert all(pytest.approx(r_val, abs=1e-15) == pytest.approx(e_val, abs=1e-15) for r_val, e_val in zip(result[1], expected[1]))

def test_inverse_2x2_identity_matrix():
    """Tests the inverse of the 3x3 identity matrix."""
    matrix = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]