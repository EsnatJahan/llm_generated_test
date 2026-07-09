import pytest
from source_module import add_bitwise_operator


def test_add_bitwise_operator_positive_integers():
    """Test adding two small positive integers."""
    assert add_bitwise_operator(2, 3) == 5

def test_add_bitwise_operator_larger_numbers():
    """Test adding larger positive integers."""
    # 10 (1010) + 15 (1111) = 25 (11001)
    assert add_bitwise_operator(10, 15) == 25

def test_add_bitwise_operator_equal_numbers():
    """Test adding two equal positive integers."""
    # 7 + 7 = 14
    assert add_bitwise_operator(7, 7) == 14

def test_add_bitwise_operator_one_is_zero():
    """Test adding a positive integer and zero."""
    # 12 + 0 = 12
    assert add_bitwise_operator(12, 0) == 12
    # 0 + 12 = 12
    assert add_bitwise_operator(0, 12) == 12

def test_add_bitwise_operator_one_is_one():
    """Test adding one to another number."""
    # 5 + 1 = 6
    assert add_bitwise_operator(5, 1) == 6
    # 1 + 5 = 6
    assert add_bitwise_operator(1, 5) == 6

def test_add_bitwise_operator_boundary_case_max_int():
    """Test addition involving large numbers (within standard integer limits)."""
    # Test with numbers near the boundary of typical 32-bit or 64-bit representation
    large_x = 2**30
    large_y = 2**30 - 1
    expected_sum = 2 * (2**30) - 1
    assert add_bitwise_operator(large_x, large_y) == expected_sum

def test_add_bitwise_operator_zero_and_zero():
    """Test adding zero to zero."""
    assert add_bitwise_operator(0, 0) == 0