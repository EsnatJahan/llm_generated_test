import pytest
from source_module import decimal_to_any

def test_decimal_to_any_zero_input():
    """Test conversion of 0 to base 2."""
    assert decimal_to_any(0, 2) == '0'

def test_decimal_to_any_small_base():
    """Test conversion of 5 to base 4."""
    assert decimal_to_any(5, 4) == '11'

def test_decimal_to_any_base_3():
    """Test conversion of 20 to base 3."""
    assert decimal_to_any(20, 3) == '202'

def test_decimal_to_any_base_16():
    """Test conversion of 58 to base 16 (uses letter representation)."""
    assert decimal_to_any(58, 16) == '3A'

def test_decimal_to_any_base_17():
    """Test conversion of 243 to base 17 (uses letter representation)."""
    assert decimal_to_any(243, 17) == 'E5'

def test_decimal_to_any_large_base():
    """Test conversion of 34923 to base 36 (uses letter representation)."""
    assert decimal_to_any(34923, 36) == 'QY3'

def test_decimal_to_any_base_11():
    """Test conversion of 10 to base 11 (uses letter representation)."""
    assert decimal_to_any(10, 11) == 'A'

def test_decimal_to_any_base_16_edge_case():
    """Test conversion of 16 to base 16."""
    assert decimal_to_any(16, 16) == '10'

def test_decimal_to_any_base_36_edge_case():
    """Test conversion of 36 to base 36."""
    assert decimal_to_any(36, 36) == '10'

def test_decimal_to_any_base_2_simple():
    """Test conversion of a simple number in base 2."""
    assert decimal_to_any(7, 2) == '111'

def test_decimal_to_any_base_36_max_value():
    """Test conversion of a number close to the max base value."""
    # 36^2 - 1 = 1295
    assert decimal_to_any(1295, 36) == 'ZZ' # Z corresponds to 35

def test_decimal_to_any_base_36_boundary():
    """Test conversion of the maximum allowed input for base 36 (35)."""
    assert decimal_to_any(35, 36) == 'Z'

def test_decimal_to_any_base_37_error():
    """Test that a base greater than 36 raises a ValueError."""
    with pytest.raises(ValueError, match="base must be <= 36"):
        decimal_to_any(34, 37)

def test_decimal_to_any_base_zero_error():
    """Test that base 0 raises a ValueError."""
    with pytest.raises(ValueError, match="base must be >= 2"):
        decimal_to_any(7, 0)

def test_decimal_to_any_base_one_error():
    """Test that base 1 raises a ValueError."""
    with pytest.raises(ValueError, match="base must be >= 2"):
        decimal_to_any(7, 1)

def test_decimal_to_any_negative_input_error():
    """Test that negative input raises a ValueError."""
    with pytest.raises(ValueError, match="parameter must be positive int"):
        decimal_to_any(-45, 8)

def test_decimal_to_any_float_input_error():
    """Test that float input raises a TypeError."""
    with pytest.raises(TypeError, match="int() can't convert non-string with explicit base"):
        decimal_to_any(34.4, 6)

def test_decimal_to_any_string_base_error():
    """Test that string base raises a TypeError."""

# --- New tests from Iteration 2 ---
from string import ascii_uppercase
import pytest
from unittest.mock import patch
from source_module import *

def test_decimal_to_any_zero_input():
    """Test case for decimal_to_any(0, 2) which should return '0'."""
    # FIX: This test is likely already passing, but ensuring coverage for the base case 0.
    assert decimal_to_any(0, 2) == '0'

def test_decimal_to_any_small_base():
    """Test case for decimal_to_any(5, 4) which should return '11'."""
    # FIX: This test is likely already passing, ensuring coverage for small base conversion.
    assert decimal_to_any(5, 4) == '11'

def test_decimal_to_any_base_3():
    """Test case for decimal_to_any(20, 3) which should return '202'."""
    # FIX: This test is likely already passing, ensuring coverage for base 3 conversion.
    assert decimal_to_any(20, 3) == '202'

def test_decimal_to_any_base_16():
    """Test case for decimal_to_any(58, 16) which should return '3A'."""
    # FIX: This test is likely already passing, ensuring coverage for base 16 conversion with letters.
    assert decimal_to_any(58, 16) == '3A'

def test_decimal_to_any_base_17():
    """Test case for decimal_to_any(243, 17) which should return 'E5'."""
    # FIX: This test is likely already passing, ensuring coverage for base 17 conversion with letters.
    assert decimal_to_any(243, 17) == 'E5'

def test_decimal_to_any_large_base():
    """Test case for decimal_to_any(34923, 36) which should return 'QY3'."""
    # FIX: This test is likely already passing, ensuring coverage for base 36 conversion.
    assert decimal_to_any(34923, 36) == 'QY3'

def test_decimal_to_any_base_11():
    """Test case for decimal_to_any(10, 11) which should return 'A'."""
    # FIX: This test is likely already passing, ensuring coverage for base 11 conversion.
    assert decimal_to_any(10, 11) == 'A'

def test_decimal_to_any_base_16_e():
    """Test case for decimal_to_any(16, 16) which should return '10'."""
    # FIX: This test is likely already passing, ensuring coverage for base 16 conversion of 16.
    assert decimal_to_any(16, 16) == '10'

def test_decimal_to_any_base_36_boundary():
    """Test case for decimal_to_any(36, 36) which should return '10'."""
    # FIX: This test is likely already passing, ensuring coverage for the upper boundary of base 36.
    assert decimal_to_any(36, 36) == '10'

# --- Tests for Error Handling (Based on Doctests) ---

@patch('source_module.decimal_to_any')
def test_decimal_to_any_negative_input_raises_value_error(mock_decimal_to_any):
    """Test that decimal_to_any raises ValueError for negative numbers."""
    # FIX: Explicitly test the negative input case documented in doctests.
    with pytest.raises(ValueError, match="parameter must be positive int"):
        decimal_to_any(-45, 8)

@patch('source_module.decimal_to_any')
def test_decimal_to_any_float_input_raises_type_error(mock_decimal_to_any):
    """Test that decimal_to_any raises TypeError for float input."""
    # FIX: Explicitly test the float input case documented in doctests.