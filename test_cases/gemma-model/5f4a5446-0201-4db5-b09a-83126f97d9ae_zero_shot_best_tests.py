import pytest
from source_module import largest_pow_of_two_le_num

def test_largest_pow_of_two_le_num_zero():
    """Test case for input 0, expected output is 0."""
    assert largest_pow_of_two_le_num(0) == 0

def test_largest_pow_of_two_le_num_one():
    """Test case for input 1, expected output is 1."""
    assert largest_pow_of_two_le_num(1) == 1

def test_largest_pow_of_two_le_num_negative_one():
    """Test case for negative input (-1), expected output is 0."""
    assert largest_pow_of_two_le_num(-1) == 0

def test_largest_pow_of_two_le_num_small_number_three():
    """Test case for input 3, expected output is 2 (2^1)."""
    assert largest_pow_of_two_le_num(3) == 2

def test_largest_pow_of_two_le_num_power_of_two():
    """Test case where the number itself is a power of two (e.g., 8)."""
    assert largest_pow_of_two_le_num(8) == 8

def test_largest_pow_of_two_le_num_just_below_power_of_two():
    """Test case just below a power of two (e.g., 7, expected 4)."""
    assert largest_pow_of_two_le_num(7) == 4

def test_largest_pow_of_two_le_num_just_above_power_of_two():
    """Test case just above a power of two (e.g., 9, expected 8)."""
    assert largest_pow_of_two_le_num(9) == 8

def test_largest_pow_of_two_le_num_example_fifteen():
    """Test case based on doctest example: 15 should yield 8."""
    assert largest_pow_of_two_le_num(15) == 8

def test_largest_pow_of_two_le_num_boundary_case_99():
    """Test case for input 99, expected output is 64 (2^6)."""
    assert largest_pow_of_two_le_num(99) == 64

def test_largest_pow_of_two_le_num_boundary_case_178():
    """Test case for input 178, expected output is 128 (2^7)."""
    assert largest_pow_of_two_le_num(178) == 128

def test_largest_pow_of_two_le_num_large_number():
    """Test case for a large number, expected output is 524288 (2^19)."""
    assert largest_pow_of_two_le_num(999999) == 524288

def test_largest_pow_of_two_le_num_large_number_plus_one():
    """Test case for a number slightly larger than the previous boundary, e.g., 524288."""
    assert largest_pow_of_two_le_num(524288) == 524288

def test_largest_pow_of_two_le_num_type_error_float():
    """Test case to ensure TypeError is raised when input is a float, as per doctest."""
    with pytest.raises(TypeError) as excinfo:
        largest_pow_of_two_le_num(99.9)
    assert "Input value must be a 'int' type" in str(excinfo.value)