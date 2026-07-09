import pytest
from source_module import inverse_of_matrix
from decimal import Decimal

def test_inverse_of_matrix_2x2_known_case_1():
    """Tests the inverse of a known 2x2 matrix."""
    matrix = [[2, 5], [2, 0]]
    expected = [[0.0, 0.5], [0.2, -0.2]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_2x2_known_case_2():
    """Tests another known 2x2 matrix case."""
    matrix = [[12, -16], [-9, 0]]
    expected = [[0.0, -0.1111111111111111], [-0.0625, -0.08333333333333333]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_2x2_known_case_3():
    """Tests a 2x2 matrix with integer inputs resulting in fractional inverse."""
    matrix = [[12, 3], [16, 8]]
    expected = [[0.16666666666666666, -0.0625], [-0.3333333333333333, 0.25]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_2x2_known_case_4():
    """Tests a 2x2 matrix involving decimals/floats."""
    matrix = [[10, 5], [3, 2.5]]
    expected = [[0.25, -0.5], [-0.3, 1.0]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_2x2_identity_matrix():
    """Tests the inverse of the 2x2 identity matrix."""
    matrix = [[1.0, 0.0], [0.0, 1.0]]
    expected = [[1.0, 0.0], [0.0, 1.0]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_3x3_known_case_1():
    """Tests the inverse of a known 3x3 matrix."""
    matrix = [[2, 5, 7], [2, 0, 1], [1, 2, 3]]
    expected = [[2.0, 5.0, -4.0], [1.0, 1.0, -1.0], [-5.0, -12.0, 10.0]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_3x3_identity_matrix():
    """Tests the inverse of the 3x3 identity matrix."""
    matrix = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
    expected = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
    result = inverse_of_matrix(matrix)
    assert result == expected

def test_inverse_of_matrix_3x3_no_inverse_case_singular():
    """Tests a 3x3 matrix that is singular (determinant is 0)."""
    matrix = [[1, 2, 3], [7, 8, 9], [7, 8, 9]]
    with pytest.raises(ValueError, match="This matrix has no inverse."):
        inverse_of_matrix(matrix)

def test_inverse_of_matrix_3x3_no_inverse_case_linearly_dependent():
    """Tests another 3x3 matrix that is singular."""