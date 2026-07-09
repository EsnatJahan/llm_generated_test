import pytest
from source_module import is_automorphic_number

def test_is_automorphic_number_negative_input():
    """Test case for a negative integer input, which should return False."""
    assert is_automorphic_number(-1) is False
    assert is_automorphic_number(-10) is False

def test_is_automorphic_number_zero():
    """Test case for the number 0, which is an automorphic number."""
    assert is_automorphic_number(0) is True

def test_is_automorphic_number_single_digit_automorphic():
    """Test cases for single-digit numbers that are automorphic (0, 1, 5, 6)."""
    assert is_automorphic_number(1) is True
    assert is_automorphic_number(5) is True
    assert is_automorphic_number(6) is True

def test_is_automorphic_number_single_digit_non_automorphic():
    """Test cases for single-digit numbers that are not automorphic (e.g., 7)."""
    assert is_automorphic_number(7) is False
    assert is_automorphic_number(3) is False
    assert is_automorphic_number(8) is False

def test_is_automorphic_number_two_digit_automorphic():
    """Test case for a two-digit automorphic number (e.g., 25)."""
    assert is_automorphic_number(25) is True

def test_is_automorphic_number_large_automorphic():
    """Test case for a large known automorphic number."""
    large_num = 259918212890625
    assert is_automorphic_number(large_num) is True

def test_is_automorphic_number_large_non_automorphic():
    """Test case for a large number that is not automorphic."""
    non_automorphic_num = 259918212890636
    assert is_automorphic_number(non_automorphic_num) is False

def test_is_automorphic_number_another_large_automorphic():
    """Test case for another large known automorphic number."""
    large_num = 740081787109376
    assert is_automorphic_number(large_num) is True

def test_is_automorphic_number_non_automorphic_small():
    """Test case for a small number that is not automorphic."""
    assert is_automorphic_number(2) is False
    assert is_automorphic_number(10) is False

def test_is_automorphic_number_type_error_float_input():
    """Test that a float input raises a TypeError as specified in the doctest."""
    with pytest.raises(TypeError) as excinfo:
        is_automorphic_number(5.0)
    assert "Input value of [number=5.0] must be an integer" in str(excinfo.value)

def test_is_automorphic_number_type_error_string_input():
    """Test that a string input raises a TypeError as specified in the doctest."""
    with pytest.raises(TypeError) as excinfo:
        is_automorphic_number("10")
    assert "Input value of [number=10]" in str(excinfo.value)