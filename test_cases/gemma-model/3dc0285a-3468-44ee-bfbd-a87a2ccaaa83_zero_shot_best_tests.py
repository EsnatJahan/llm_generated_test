import pytest
from source_module import *

def test_is_square_empty_matrix():
    """Test is_square with an empty matrix."""
    assert is_square([]) is True

def test_is_square_square_matrix():
    """Test is_square with a known square matrix (matrix_1_to_4)."""
    matrix_1_to_4 = [
        [1, 2],
        [3, 4],
    ]
    assert is_square(matrix_1_to_4) is True

def test_is_square_non_square_matrix():
    """Test is_square with a non-square matrix (matrix_5_to_9_high)."""
    matrix_5_to_9_high = [
        [5, 6],
        [7, 8],
        [9],
    ]
    assert is_square(matrix_5_to_9_high) is False

def test_matrix_multiply_standard_case():
    """Test matrix_multiply with standard 2x2 matrices."""
    matrix_1_to_4 = [
        [1, 2],
        [3, 4],
    ]
    matrix_5_to_8 = [
        [5, 6],
        [7, 8],
    ]
    expected = [[19, 22], [43, 50]]
    assert matrix_multiply(matrix_1_to_4, matrix_5_to_8) == expected

def test_matrix_multiply_identity_like_case():
    """Test matrix_multiply with an empty matrix (edge case)."""
    empty_matrix = []
    matrix_a = [[1, 2], [3, 4]]
    # Based on the implementation, if matrix_b is empty, zip(*matrix_b) will fail if matrix_b is not empty,
    # but the implementation relies on zip(*matrix_b) which is empty if matrix_b is [].
    # Let's test the documented behavior for empty input if possible, though matrix_multiply doesn't explicitly handle it well for non-empty A.
    # Based on the implementation: zip(*[]) is empty. The list comprehension over rows of A will produce [[0, 0], [0, 0]] if matrix_b=[]
    # However, the docstring only covers matrix_1_to_4 * matrix_5_to_8.
    
    # Testing matrix_multiply([], matrix_5_to_8) based on implementation trace:
    # matrix_a = [], matrix_b = matrix_5_to_8
    # Outer loop over matrix_a rows doesn't run. Returns [].
    assert matrix_multiply([], matrix_5_to_8) == []
    assert matrix_multiply(matrix_5_to_8, []) == []


def test_matrix_multiply_recursive_empty_matrices():
    """Test matrix_multiply_recursive with two empty matrices."""
    assert matrix_multiply_recursive([], []) == []

def test_matrix_multiply_recursive_known_case_1():
    """Test matrix_multiply_recursive with matrix_1_to_4 and matrix_5_to_8."""
    matrix_1_to_4 = [
        [1, 2],
        [3, 4],
    ]
    matrix_5_to_8 = [
        [5, 6],
        [7, 8],
    ]
    expected = [[19, 22], [43, 50]]
    assert matrix_multiply_recursive(matrix_1_to_4, matrix_5_to_8) == expected

def test_matrix_multiply_recursive_known_case_2():
    """Test matrix_multiply_recursive with matrix_count_up and matrix_unordered."""
    matrix_count_up = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_matrix_multiply_standard_case_check():
    """
    FIX: Testing matrix_multiply with known inputs to ensure the standard multiplication logic is correct,
    as the previous test failed.
    """
    expected = [[19, 22], [43, 50]]
    result = matrix_multiply(matrix_1_to_4, matrix_5_to_8)
    assert result == expected

def test_matrix_multiply_recursive_empty_matrices():
    """
    Testing matrix_multiply_recursive with two empty matrices, based on doctest.
    """
    expected = []
    result = matrix_multiply_recursive([], [])
    assert result == expected

def test_matrix_multiply_recursive_known_case_1():
    """
    Testing matrix_multiply_recursive with matrix_1_to_4 and matrix_5_to_8, based on doctest.
    """
    expected = [[19, 22], [43, 50]]
    result = matrix_multiply_recursive(matrix_1_to_4, matrix_5_to_8)
    assert result == expected

def test_matrix_multiply_recursive_known_case_2():
    """
    Testing matrix_multiply_recursive with matrix_count_up and matrix_unordered, based on doctest.
    """
    expected = [
        [37, 61, 74, 61],
        [105, 165, 166, 129],
        [173, 269, 258, 197],
        [241, 373, 350, 265]
    ]
    result = matrix_multiply_recursive(matrix_count_up, matrix_unordered)
    assert result == expected

def test_is_square_empty_matrix():
    """
    Testing is_square with an empty list, based on doctest.
    """
    assert is_square([]) is True

def test_is_square_square_matrix():
    """
    Testing is_square with matrix_1_to_4, based on doctest.
    """
    assert is_square(matrix_1_to_4) is True

def test_is_square_non_square_matrix():
    """
    Testing is_square with matrix_5_to_9_high, based on doctest.
    """
    assert is_square(matrix_5_to_9_high) is False

def test_matrix_multiply_recursive_invalid_dimensions_raises_value_error():
    """
    Testing matrix_multiply_recursive when dimensions are incompatible (e.g., different sizes).
    This covers the ValueError branch in the function logic.
    """
    # matrix_1_to_4 is 2x2, matrix_5_to_9_wide is 2x3. Dimensions mismatch.
    with pytest.raises(ValueError, match="Invalid matrix dimensions"):
        matrix_multiply_recursive(matrix_1_to_4, matrix_5_to_9_wide)

    # matrix_1_to_4 is 2x2, matrix_count_up is 4x4. Dimensions mismatch.
    with pytest.raises(ValueError, match="Invalid matrix dimensions"):
        matrix_multiply_recursive(matrix_1_to_4, matrix_count_up)

def test_matrix_multiply_recursive_invalid_square_check():
    """
    Testing matrix_multiply_recursive when one matrix is not square, ensuring is_square check triggers ValueError.
    This covers the branch checking is_square(matrix_a) and is_square(matrix_b).
    """
    # matrix_1_to_4 is square (2x2), matrix_5_to_9_high is 3x2 (not square).
    with pytest.raises(ValueError, match="Invalid matrix dimensions"):
        matrix_multiply_recursive(matrix_1_to_4, matrix_5_to_9_high)