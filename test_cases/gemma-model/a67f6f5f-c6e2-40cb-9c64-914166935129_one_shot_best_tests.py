from __future__ import annotations
import pytest
from source_module import make_matrix, rotate_90, rotate_180, rotate_270, transpose, reverse_row, reverse_column, print_matrix

def test_make_matrix_default_row_size():
    """Tests make_matrix with default row_size=4, matching doctest."""
    expected = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix() == expected

def test_make_matrix_row_size_one():
    """Tests make_matrix with row_size=1, matching doctest."""
    expected = [[1]]
    assert make_matrix(1) == expected

def test_make_matrix_negative_row_size():
    """Tests make_matrix with negative row_size=-2, matching doctest."""
    expected = [[1, 2], [3, 4]]
    assert make_matrix(-2) == expected

def test_make_matrix_row_size_three():
    """Tests make_matrix with row_size=3, matching doctest."""
    expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert make_matrix(3) == expected

def test_make_matrix_row_size_four_vs_default():
    """Tests that make_matrix(4) equals make_matrix() based on doctest."""
    matrix_4 = make_matrix(4)
    matrix_default = make_matrix()
    assert matrix_4 == matrix_default

def test_make_matrix_row_size_zero_or_negative_abs():
    """Tests that row_size=0 or other negative values result in row_size=4."""
    # abs(row_size) or 4 handles this. If row_size is 0, abs(0) is 0, so it defaults to 4.
    expected = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix(0) == expected
    assert make_matrix(-10) == expected

def test_make_matrix_element_calculation():
    """Tests the internal calculation logic for a specific case (e.g., row_size=2)."""
    # For row_size=2:
    # y=0: [1+x for x in 0..1] -> [1, 2]
    # y=1: [1+x+2*2 for x in 0..1] -> [1+0+4, 1+1+4] -> [5, 6]
    expected = [[1, 2], [5, 6]]
    assert make_matrix(2) == expected

def test_transpose_basic():
    """Tests the transpose function on a simple matrix."""
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected = [[1, 4], [2, 5], [3, 6]]
    result = transpose(matrix)
    assert result == expected

def test_transpose_square_matrix():
    """Tests the transpose function on a square matrix."""
    matrix = [[1, 2], [3, 4]]
    expected = [[1, 3], [2, 4]]
    result = transpose(matrix)
    assert result == expected

def test_transpose_on_single_element():
    """Tests the transpose function on a 1x1 matrix."""
    matrix = [[5]]
    expected = [[5]]
    result = transpose(matrix)
    assert result == expected

def test_reverse_row_basic():
    """Tests the reverse_row function on a matrix."""
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected = [[3, 2, 1], [6, 5, 4]]
    result = reverse_row(matrix)
    assert result == expected

def test_reverse_row_on_single_row():
    """Tests reverse_row on a single-row matrix."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import make_matrix, rotate_90, rotate_180, rotate_270, transpose, reverse_row, reverse_column, print_matrix

def test_make_matrix_default_row_size():
    """Test make_matrix() with default row_size=4, matching doctest."""
    # FIX: This test is likely passing, but ensuring coverage for the default case.
    expected = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix() == expected

def test_make_matrix_row_size_one():
    """Test make_matrix(1) matching doctest."""
    # FIX: This test is likely passing, but ensuring coverage for row_size=1.
    expected = [[1]]
    assert make_matrix(1) == expected

def test_make_matrix_negative_row_size():
    """Test make_matrix(-2) matching doctest."""
    # FIX: This test is likely passing, but ensuring coverage for negative row_size.
    expected = [[1, 2], [3, 4]]
    assert make_matrix(-2) == expected

def test_make_matrix_row_size_three():
    """Test make_matrix(3) matching doctest."""
    # FIX: This test is likely passing, but ensuring coverage for row_size=3.
    expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert make_matrix(3) == expected

def test_make_matrix_row_size_four_vs_default():
    """Test make_matrix() == make_matrix(4) matching doctest."""
    # FIX: This test is likely passing, but ensuring coverage for row_size=4 explicitly.
    expected_default = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    expected_four = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix() == make_matrix(4)

def test_make_matrix_row_size_zero_or_negative_abs():
    """
    Test make_matrix() when row_size is 0 or negative, ensuring abs(row_size) logic is covered.
    This targets the failing test 'test_make_matrix_row_size_zero_or_negative_abs'.
    """
    # FIX: The original failure suggests the logic for abs(row_size) or 4 might be missed or incorrectly handled.
    # Based on the code: row_size = abs(row_size) or 4
    # If row_size is 0, abs(0) is 0, so it defaults to 4.
    # If row_size is -2, abs(-2) is 2, so it uses 2.
    # Let's test row_size=0 explicitly.
    expected_zero = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix(0) == expected_zero

def test_make_matrix_element_calculation():
    """
    Test make_matrix_element_calculation to ensure the core calculation logic is sound,
    especially for a case that might have been missed in previous tests.
    This targets the failing test 'test_make_matrix_element_calculation'.
    """
    # FIX: This test ensures the formula [1 + x + y * row_size for x in range(row_size)] for y in range(row_size) works.
    # We use row_size=2 for a clear check.
    row_size = 2
    # Expected calculation for row_size=2:
    # y=0: [1+