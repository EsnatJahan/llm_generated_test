import pytest
from source_module import multiply

def test_multiply_standard_case():
    """Test matrix multiplication with standard compatible matrices."""
    multiplicand = [[1, 2], [3, 4]]
    multiplier = [[5, 6], [7, 8]]
    # Expected result:
    # R[0][0] = 1*5 + 2*7 = 5 + 14 = 19
    # R[0][1] = 1*6 + 2*8 = 6 + 16 = 22
    # R[1][0] = 3*5 + 4*7 = 15 + 28 = 43
    # R[1][1] = 3*6 + 4*8 = 18 + 32 = 50
    expected = [[19, 22], [43, 50]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_identity_matrix():
    """Test multiplication by an identity matrix."""
    multiplicand = [[1, 2, 3]]
    multiplier = [[1, 0], [0, 1], [0, 0]]  # 3x2 matrix, but only first two rows matter for multiplication logic if we consider the structure
    # Let's ensure dimensions are correct:
    # Multiplicand (1x3), Multiplier (3x2). Compatible: 3 == 3. Result should be 1x2.
    # Multiplicand: [[1, 2, 3]] (1 row, 3 cols)
    # Multiplier: [[1, 0], [0, 1], [0, 0]] (3 rows, 2 cols)
    # Result (1x2):
    # R[0][0] = 1*1 + 2*0 + 3*0 = 1
    # R[0][1] = 1*0 + 2*1 + 3*0 = 2
    expected = [[1, 2]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_square_matrices():
    """Test multiplication of two square matrices."""
    multiplicand = [[1, 2], [3, 4]]
    multiplier = [[5, 6], [7, 8]]
    expected = [[19, 22], [43, 50]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_edge_case_single_row_multiplicand():
    """Test multiplication where the multiplicand is a single row."""
    multiplicand = [[10, 20, 30]]  # 1x3
    multiplier = [[1, 1], [1, 1], [1, 1]]  # 3x2
    # Result (1x2):
    # R[0][0] = 10*1 + 20*1 + 30*1 = 60
    # R[0][1] = 10*1 + 20*1 + 30*1 = 60
    expected = [[60, 60]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_edge_case_single_column_multiplicand():
    """Test multiplication where the multiplicand is a single column (requires careful construction)."""
    # Multiplicand: 2x1
    multiplicand = [[1], [2]]
    # Multiplier: 1x2
    multiplier = [[3, 4]]
    # Multiplicand (2x1), Multiplier (1x2). Compatible: 1 == 1. Result should be 2x2.
    # Result (2x2):
    # R[0][0] = 1*3 = 3
    # R[0][1] = 1*4 = 4
    # R[1][0] = 2*3 = 6
    # R[1][1] = 2*4 = 8
    expected = [[3, 4], [6, 8]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_incompatible_dimensions_raises_exception():
    """Test that an exception is raised when matrix dimensions are incompatible."""
    multiplicand = [[1, 2]]