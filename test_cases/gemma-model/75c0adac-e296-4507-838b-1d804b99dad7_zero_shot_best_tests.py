import pytest
from source_module import is_pronic

def test_is_pronic_negative_number():
    """Test that negative numbers return False."""
    assert is_pronic(-1) is False
    assert is_pronic(-2) is False

def test_is_pronic_zero():
    """Test that 0 is a Pronic number (0 = 0 * 1)."""
    assert is_pronic(0) is True

def test_is_pronic_small_pronic_numbers():
    """Test small positive Pronic numbers (2, 6, 12, 20, 30)."""
    assert is_pronic(2) is True
    assert is_pronic(6) is True
    assert is_pronic(12) is True  # 3 * 4
    assert is_pronic(20) is True  # 4 * 5
    assert is_pronic(30) is True  # 5 * 6

def test_is_pronic_non_pronic_numbers():
    """Test small positive numbers that are not Pronic numbers."""
    assert is_pronic(1) is False
    assert is_pronic(3) is False
    assert is_pronic(4) is False
    assert is_pronic(5) is False
    assert is_pronic(7) is False
    assert is_pronic(8) is False
    assert is_pronic(9) is False

def test_is_pronic_non_pronic_even_numbers():
    """Test even numbers that are not Pronic numbers."""
    # 4 is not pronic (sqrt(4)=2, 2*3=6 != 4)
    assert is_pronic(4) is False
    # 8 is not pronic (sqrt(8)=2, 2*3=6 != 8)
    assert is_pronic(8) is False
    # 10 is not pronic (sqrt(10)=3, 3*4=12 != 10)
    assert is_pronic(10) is False

def test_is_pronic_odd_numbers():
    """Test odd numbers, which must return False based on the implementation."""
    assert is_pronic(1) is False
    assert is_pronic(3) is False
    assert is_pronic(5) is False
    assert is_pronic(7) is False
    assert is_pronic(9) is False

def test_is_pronic_large_pronic_number():
    """Test a large known Pronic number."""
    large_pronic = 2147441940  # 46340 * 46341
    assert is_pronic(large_pronic) is True

def test_is_pronic_very_large_pronic_number():
    """Test a very large known Pronic number."""
    very_large_pronic = 9223372033963249500  # 303703703 * 303703704
    assert is_pronic(very_large_pronic) is True

def test_is_pronic_type_error_float_input():
    """Test that passing a float raises a TypeError as per doctest."""
    with pytest.raises(TypeError) as excinfo:
        is_pronic(6.0)
    assert "Input value of [number=6.0] must be an integer" in str(excinfo.value)

def test_is_pronic_type_error_string_input():
    """Test that passing a string raises a TypeError."""
    with pytest.raises(TypeError):
        is_pronic("6")