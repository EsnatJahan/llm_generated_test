from collections.abc import Callable
from timeit import timeit
import pytest
from source_module import generate_pascal_triangle, populate_current_row, calculate_current_element, generate_pascal_triangle_optimized, print_pascal_triangle

def test_generate_pascal_triangle_zero_rows():
    """Test generate_pascal_triangle with 0 rows, expecting an empty list."""
    expected = []
    assert generate_pascal_triangle(0) == expected

def test_generate_pascal_triangle_one_row():
    """Test generate_pascal_triangle with 1 row, expecting [[1]]."""
    expected = [[1]]
    assert generate_pascal_triangle(1) == expected

def test_generate_pascal_triangle_two_rows():
    """Test generate_pascal_triangle with 2 rows, expecting [[1], [1, 1]]."""
    expected = [[1], [1, 1]]
    assert generate_pascal_triangle(2) == expected

def test_generate_pascal_triangle_three_rows():
    """Test generate_pascal_triangle with 3 rows, expecting [[1], [1, 1], [1, 2, 1]]."""
    expected = [[1], [1, 1], [1, 2, 1]]
    assert generate_pascal_triangle(3) == expected

def test_generate_pascal_triangle_four_rows():
    """Test generate_pascal_triangle with 4 rows, expecting [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]."""
    expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
    assert generate_pascal_triangle(4) == expected

def test_generate_pascal_triangle_five_rows():
    """Test generate_pascal_triangle with 5 rows, expecting the known result."""
    expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert generate_pascal_triangle(5) == expected

def test_generate_pascal_triangle_negative_rows_raises_value_error():
    """Test generate_pascal_triangle with negative input raises ValueError."""
    with pytest.raises(ValueError, match="The input value of 'num_rows' should be greater than or equal to 0"):
        generate_pascal_triangle(-5)

def test_generate_pascal_triangle_float_rows_raises_type_error():
    """Test generate_pascal_triangle with float input raises TypeError."""
    with pytest.raises(TypeError, match="The input value of 'num_rows' should be 'int'"):
        generate_pascal_triangle(7.89)

def test_populate_current_row_base_case():
    """Test populate_current_row with the base case triangle [[1]] and current_row_idx=1."""
    triangle = [[1]]
    expected = [1, 1]
    assert populate_current_row(triangle, 1) == expected

def test_populate_current_row_logic():
    """Test populate_current_row logic for a slightly larger triangle state."""
    # Setup for row index 2 calculation (current_row_idx=2)
    # We need a triangle state that allows calculate_current_element to work correctly.
    # Based on doctest: triangle = [[1], [1, 1]]
    triangle = [[1], [1, 1]]
    current_row_idx = 2
    # Expected result based on doctest: [1, 2, 1]
    expected = [1, 2, 1]
    assert populate_current_row(triangle, current_row_idx) == expected

def test_calculate_current_element_logic():
    """Test calculate_current_element to correctly compute the next element."""
    # Setup based on doctest: triangle = [[1], [1, 1]], current_row = [1, -1, 1], current_row_idx = 2, current_col_idx = 1
    triangle = [[1], [1, 1]]
    current_row = [1, -1, 1]
    current_row_idx = 2
    current