import pytest
from source_module import integer_square_root

def test_integer_square_root_small_non_negative():
    """Tests the integer square root for small non-negative integers."""
    assert integer_square_root(0) == 0
    assert integer_square_root(1) == 1
    assert integer_square_root(4) == 2
    assert integer_square_root(9) == 3
    assert integer_square_root(10) == 3  # sqrt(10) is ~3.16, floor is 3

def test_integer_square_root_perfect_squares():
    """Tests the integer square root for perfect squares."""
    assert integer_square_root(4) == 2
    assert integer_square_root(9) == 3
    assert integer_square_root(16) == 4
    assert integer_square_root(625) == 25

def test_integer_square_root_non_perfect_squares():
    """Tests the integer square root for non-perfect squares."""
    # Test case derived from doctest: range(18)
    expected_values = [0, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4]
    for i in range(18):
        assert integer_square_root(i) == expected_values[i], f"Failed for input {i}"

    # Test a general non-perfect square
    assert integer_square_root(10) == 3
    assert integer_square_root(15) == 3

def test_integer_square_root_large_number():
    """Tests the integer square root for a large number."""
    # Test case derived from documentation: 2_147_483_647 (2^31 - 1)
    large_num = 2_147_483_647
    expected = 46340
    assert integer_square_root(large_num) == expected

def test_integer_square_root_boundary_case_just_below_perfect_square():
    """Tests the boundary condition just below a perfect square."""
    # sqrt(624) is ~24.98, floor is 24
    assert integer_square_root(624) == 24
    # sqrt(625) is 25
    assert integer_square_root(625) == 25

def test_integer_square_root_edge_case_zero_and_one():
    """Tests the edge cases for 0 and 1."""
    assert integer_square_root(0) == 0
    assert integer_square_root(1) == 1

def test_integer_square_root_negative_input_raises_value_error():
    """Tests that a negative integer input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        integer_square_root(-1)
    assert "num must be non-negative integer" in str(excinfo.value)

def test_integer_square_root_float_input_raises_value_error():
    """Tests that a float input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        integer_square_root(1.5)
    assert "num must be non-negative integer" in str(excinfo.value)

def test_integer_square_root_string_input_raises_value_error():
    """Tests that a string input raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        integer_square_root("0")
    assert "num must be non-negative integer" in str(excinfo.value)

def test_integer_square_root_large_number_near_max_int():
    """Tests a large number close to the maximum positive 32-bit signed integer."""
    # Test a number slightly less than 2^31
    num = 2_147_483_646
    # sqrt(2147483646) is ~46340.000000000004
    expected = 46339
    assert integer_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import integer_square_root

def test_integer_square_root_docstring_verification():
    """
    FIX: Verify the behavior described in the docstring for a small range of inputs.
    This ensures the core logic matches the documented behavior for small numbers.
    """
    expected = [0, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4]
    actual = [integer_square_root(i) for i in range(18)]
    assert actual == expected

def test_integer_square_root_perfect_squares():
    """
    FIX: Test cases specifically for perfect squares to ensure exact matches are returned.
    """
    assert integer_square_root(0) == 0
    assert integer_square_root(1) == 1
    assert integer_square_root(4) == 2
    assert integer_square_root(9) == 3
    assert integer_square_root(100) == 10
    assert integer_square_root(625) == 25

def test_integer_square_root_non_perfect_squares():
    """
    FIX: Test cases for non-perfect squares to ensure the floor behavior is correct.
    """
    # Test case just below a perfect square (e.g., sqrt(8) should be 2)
    assert integer_square_root(8) == 2
    # Test case just above a perfect square (e.g., sqrt(10) should be 3)
    assert integer_square_root(10) == 3
    # Test case where the result is 1 (e.g., 2)
    assert integer_square_root(2) == 1
    # Test case where the result is 3 (e.g., 15)
    assert integer_square_root(15) == 3

def test_integer_square_root_large_number():
    """
    FIX: Test the large number case specified in the docstring (2^31 - 1).
    """
    large_num = 2_147_483_647  # 2^31 - 1
    expected = 46340
    assert integer_square_root(large_num) == expected

def test_integer_square_root_boundary_case_just_below_perfect_square():
    """
    FIX: Test the boundary condition where num is one less than a perfect square.
    """
    # Test num = 8 (just below 9)
    assert integer_square_root(8) == 2
    # Test num = 15 (just below 16)
    assert integer_square_root(15) == 3
    # Test num = 99 (just below 100)
    assert integer_square_root(99) == 9

def test_integer_square_root_edge_case_zero_and_one():
    """
    FIX: Explicitly test the smallest non-negative integers (0 and 1) which are base cases.
    """
    assert integer_square_root(0) == 0
    assert integer_square_root(1) == 1

def test_integer_square_root_negative_input_raises_value_error():
    """
    FIX: Verify that negative inputs correctly raise a ValueError as specified in the docstring.
    """
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(-1)
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(-100)

def test_integer_square_root_non_integer_input_raises_value_error():
    """
    FIX: Verify that non-integer inputs (float) correctly raise a ValueError as specified in the docstring.
    """
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(1.5)
    with pytest.raises(ValueError, match="num must be non-negative integer"):
        integer_square_root(10.00000000000001) #