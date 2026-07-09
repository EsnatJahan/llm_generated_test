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
    """Test multiplication by an identity matrix (or equivalent structure)."""
    multiplicand = [[10, 20, 30]]
    # Multiplier is 1x3 identity matrix structure for compatibility (1 row, 3 columns)
    multiplier = [[1, 0, 0]]
    # Expected result: [10*1, 20*0, 30*0] = [10, 0, 0]
    expected = [[10], [0], [0]] # Note: The result shape depends on the dimensions.
                                # Multiplicand (1x3), Multiplier (1x3). Result should be (1x3)
    
    # Re-evaluating dimensions based on function logic:
    # multiplicand_row=1, multiplicand_col=3
    # multiplier_row=1, multiplier_col=3
    # Compatibility check: 3 != 1 (multiplicand_col != multiplier_row) -> This test setup is invalid based on the function's compatibility check.
    
    # Let's use a compatible case: Multiplicand (2x3), Multiplier (3x1)
    multiplicand_2x3 = [[1, 2, 3], [4, 5, 6]]
    multiplier_3x1 = [[7], [8], [9]]
    # Expected result (2x1):
    # R[0][0] = 1*7 + 2*8 + 3*9 = 7 + 16 + 27 = 50
    # R[1][0] = 4*7 + 5*8 + 6*9 = 28 + 40 + 54 = 122
    expected_2x1 = [[50], [122]]
    assert multiply(multiplicand_2x3, multiplier_3x1) == expected_2x1


def test_multiply_edge_case_zero_elements():
    """Test multiplication involving zero elements in matrices."""
    multiplicand = [[1, 0], [0, 5]]
    multiplier = [[2, 3], [4, 0]]
    # Expected result:
    # R[0][0] = 1*2 + 0*4 = 2
    # R[0][1] = 1*3 + 0*0 = 3
    # R[1][0] = 0*2 + 5*4 = 20
    # R[1][1] = 0*3 + 5*0 = 0
    expected = [[2, 3], [20, 0]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_edge_case_one_element_matrix():
    """Test multiplication involving 1x1 matrices."""
    multiplicand = [[5]]
    multiplier = [[10]]
    expected = [[50]]
    assert multiply(multiplicand, multiplier) == expected

def test_multiply_incompatible_dimensions_rows():
    """Test that an exception is raised when multiplicand columns != multiplier rows."""
    multiplicand = [[1, 2]]  # 1 row, 2 columns
    multiplier = [[3, 4]]   # 1 row, 2 columns
    # multiplicand_col (2) != multiplier_row (1) -> Should raise Exception