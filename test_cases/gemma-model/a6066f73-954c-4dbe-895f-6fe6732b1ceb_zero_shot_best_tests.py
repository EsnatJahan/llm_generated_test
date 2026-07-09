import pytest
from source_module import count_ones_recur, count_ones_iter

def test_count_ones_recur_zero():
    """Test count_ones_recur with input 0."""
    assert count_ones_recur(0) == 0

def test_count_ones_recur_power_of_two():
    """Test count_ones_recur with a power of two (single set bit)."""
    # n = 8 (binary 1000), expected count is 1
    assert count_ones_recur(8) == 1

def test_count_ones_recur_example_from_docstring():
    """Test count_ones_recur with the example provided in the docstring (11 in 32-bit context)."""
    # 11 in binary is 1011, which has 3 ones.
    # 11 in decimal
    assert count_ones_recur(11) == 3

def test_count_ones_recur_all_ones():
    """Test count_ones_recur with an integer where all bits are set (e.g., 7)."""
    # 7 (binary 111), expected count is 3
    assert count_ones_recur(7) == 3

def test_count_ones_recur_large_number():
    """Test count_ones_recur with a larger number."""
    # 15 (binary 1111), expected count is 4
    assert count_ones_recur(15) == 4

def test_count_ones_iter_zero():
    """Test count_ones_iter with input 0."""
    assert count_ones_iter(0) == 0

def test_count_ones_iter_power_of_two():
    """Test count_ones_iter with a power of two (single set bit)."""
    # n = 16 (binary 10000), expected count is 1
    assert count_ones_iter(16) == 1

def test_count_ones_iter_example_from_docstring():
    """Test count_ones_iter with the example provided in the docstring (11)."""
    # 11 (binary 1011), expected count is 3
    assert count_ones_iter(11) == 3

def test_count_ones_iter_all_ones():
    """Test count_ones_iter with an integer where all bits are set (e.g., 7)."""
    # 7 (binary 111), expected count is 3
    assert count_ones_iter(7) == 3

def test_count_ones_iter_larger_number():
    """Test count_ones_iter with a larger number."""
    # 15 (binary 1111), expected count is 4
    assert count_ones_iter(15) == 4

def test_count_ones_iter_mixed_bits():
    """Test count_ones_iter with a mixed bit pattern."""
    # n = 13 (binary 1101), expected count is 3
    assert count_ones_iter(13) == 3

def test_count_ones_iter_large_number():
    """Test count_ones_iter with a larger number."""
    # 255 (binary 11111111), expected count is 8
    assert count_ones_iter(255) == 8

def test_count_ones_iter_max_32bit():
    """Test count_ones_iter with the maximum value for a 32-bit unsigned integer (2^32 - 1)."""
    # 2**32 - 1 (all 32 bits set), expected count is 32
    max_32bit = (1 << 32) - 1
    assert count_ones_iter(max_32bit) == 32