import pytest
from source_module import is_power_of_two

def test_is_power_of_two_zero():
    """Test case for input 0, which is documented to return True."""
    assert is_power_of_two(0) is True

def test_is_power_of_two_one():
    """Test case for input 1 (2^0), which is documented to return True."""
    assert is_power_of_two(1) is True

def test_is_power_of_two_positive_powers():
    """Test cases for known positive powers of two."""
    assert is_power_of_two(2) is True
    assert is_power_of_two(4) is True
    assert is_power_of_two(8) is True
    assert is_power_of_two(16) is True

def test_is_power_of_two_non_powers():
    """Test cases for positive integers that are not powers of two."""
    assert is_power_of_two(6) is False
    assert is_power_of_two(3) is False
    assert is_power_of_two(17) is False
    assert is_power_of_two(12) is False

def test_is_power_of_two_large_number():
    """Test a larger power of two."""
    assert is_power_of_two(1024) is True

def test_is_power_of_two_negative_input_raises_value_error():
    """Test that a negative number raises a ValueError as specified."""
    with pytest.raises(ValueError) as excinfo:
        is_power_of_two(-1)
    assert "number must not be negative" in str(excinfo.value)

def test_is_power_of_two_float_input_raises_type_error():
    """Test that a float input raises a TypeError due to bitwise operation."""
    with pytest.raises(TypeError) as excinfo:
        is_power_of_two(1.2)
    assert "unsupported operand type(s) for &: 'float' and 'float'" in str(excinfo.value)

@pytest.mark.parametrize("i", range(10000))
def test_is_power_of_two_all_powers_up_to_10000(i):
    """Test that all integers from 2^0 up to 2^9999 are correctly identified as powers of two."""
    number = int(2 ** i)
    assert is_power_of_two(number) is True