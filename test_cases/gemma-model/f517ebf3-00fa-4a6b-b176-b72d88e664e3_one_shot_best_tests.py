import pytest
from source_module import decimal_to_any

def test_decimal_to_any_zero_input():
    """Test conversion of 0 to base 2."""
    assert decimal_to_any(0, 2) == '0'

def test_decimal_to_any_base_2():
    """Test conversion to base 2."""
    # 10 in base 2 is '1010'
    assert decimal_to_any(10, 2) == '1010'

def test_decimal_to_any_base_4():
    """Test conversion to base 4."""
    # 5 in base 4 is '11'
    assert decimal_to_any(5, 4) == '11'

def test_decimal_to_any_base_3():
    """Test conversion to base 3."""
    # 20 in base 3 is '202'
    assert decimal_to_any(20, 3) == '202'

def test_decimal_to_any_base_16():
    """Test conversion to base 16 (Hexadecimal)."""
    # 58 in base 16 is '3A'
    assert decimal_to_any(58, 16) == '3A'

def test_decimal_to_any_base_17():
    """Test conversion to base 17."""
    # 243 in base 17 is 'E5'
    assert decimal_to_any(243, 17) == 'E5'

def test_decimal_to_any_base_36_large():
    """Test conversion to base 36 with a large number."""
    # 34923 in base 36 is 'QY3'
    assert decimal_to_any(34923, 36) == 'QY3'

def test_decimal_to_any_base_11():
    """Test conversion to base 11."""
    # 10 in base 11 is 'A'
    assert decimal_to_any(10, 11) == 'A'

def test_decimal_to_any_base_16_edge_case():
    """Test conversion of 16 to base 16."""
    # 16 in base 16 is '10'
    assert decimal_to_any(16, 16) == '10'

def test_decimal_to_any_base_36_boundary():
    """Test conversion of 36 to base 36."""
    # 36 in base 36 is '10'
    assert decimal_to_any(36, 36) == '10'

def test_decimal_to_any_base_36_max_value():
    """Test conversion near the maximum base value (36)."""
    # Test a number that results in the highest possible digits (e.g., 35)
    # 35 in base 36 should be 'Z' (since 35 maps to 'Z' via ALPHABET_VALUES)
    # 35 = 0 * 36 + 35. 35 maps to 'Z' (ord('Z') - 55 = 25)
    assert decimal_to_any(35, 36) == 'Z'

def test_decimal_to_any_base_2_large_number():
    """Test conversion of a larger number to base 2."""
    # 15 in base 2 is '1111'
    assert decimal_to_any(15, 2) == '1111'

def test_decimal_to_any_invalid_negative_number():
    """Test that a negative input raises a ValueError."""
    with pytest.raises(ValueError, match="parameter must be positive int"):
        decimal_to_any(-45, 8)

def test_decimal_to_any_float_input():
    """Test that a float input raises a TypeError."""
    with pytest.raises(TypeError, match="int() can't convert non-string with explicit base"):
        decimal_to_any(34.4, 6)

def test_decimal_to_any_string_base():
    """Test that a string base raises a TypeError."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_decimal_to_any_zero_input():
    """Test case for decimal_to_any(0, 2) which should return '0' based on doctest."""
    assert decimal_to_any(0, 2) == '0'

def test_decimal_to_any_base_2():
    """Test case for base 2 conversion (binary)."""
    # 5 in base 2 is 101
    assert decimal_to_any(5, 2) == '101'

def test_decimal_to_any_base_4():
    """Test case for base 4 conversion."""
    # 5 in base 4 is 11
    assert decimal_to_any(5, 4) == '11'

def test_decimal_to_any_base_3():
    """Test case for base 3 conversion."""
    # 20 in base 3 is 202 (20 = 2*9 + 0*3 + 2*1)
    assert decimal_to_any(20, 3) == '202'

def test_decimal_to_any_base_16():
    """Test case for base 16 conversion (hexadecimal)."""
    # 58 in base 16 is 3A (58 = 3*16 + 10)
    assert decimal_to_any(58, 16) == '3A'

def test_decimal_to_any_base_17():
    """Test case for base 17 conversion."""
    # 243 in base 17 is E5 (243 = 14*17 + 5)
    assert decimal_to_any(243, 17) == 'E5'

def test_decimal_to_any_base_36_large():
    """Test case for base 36 conversion with large number."""
    # 34923 in base 36 is QY3
    assert decimal_to_any(34923, 36) == 'QY3'

def test_decimal_to_any_base_11():
    """Test case for base 11 conversion."""
    # 10 in base 11 is A
    assert decimal_to_any(10, 11) == 'A'

def test_decimal_to_any_base_16_edge_case():
    """Test case for 16 in base 16, should be '10'."""
    assert decimal_to_any(16, 16) == '10'

def test_decimal_to_any_base_36_edge_case():
    """Test case for 36 in base 36, should be '10'."""
    assert decimal_to_any(36, 36) == '10'

# --- Tests for Error Handling (Based on Doctests) ---

@pytest.mark.parametrize("num, base", [
    (-45, 8),  # Test case for negative number error
    (34.4, 6), # Test case for float number error
    (5, 2.5),  # Test case for float base error
    (10, '16'), # Test case for str base error
    (7, 0),    # Test case for base < 2 error
    (34, 37)   # Test case for base > 36 error
])
def test_decimal_to_any_invalid_inputs(num, base):
    """Test that decimal_to_any raises appropriate exceptions for invalid inputs."""
    with pytest.raises((ValueError, TypeError)) as excinfo:
        decimal_to_any(num, base)
    
    # Check specific error messages based on the source code logic
    if num < 0:
        assert "parameter must be positive int" in str(excinfo.value)
    elif isinstance(num, float):
        assert "int() can't convert non-string with explicit base" in str(excinfo.value)
    elif isinstance(base, str):
        assert "'str' object cannot be interpreted as an integer" in str(excinfo.value)