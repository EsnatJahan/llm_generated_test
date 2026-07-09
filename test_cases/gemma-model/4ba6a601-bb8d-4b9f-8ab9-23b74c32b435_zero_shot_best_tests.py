import pytest
from source_module import logical_left_shift, logical_right_shift, arithmetic_right_shift

def test_logical_left_shift_zero_input():
    """Test logical_left_shift with number 0 and a positive shift amount."""
    expected = '0b00'
    assert logical_left_shift(0, 1) == expected

def test_logical_left_shift_one_input():
    """Test logical_left_shift with number 1 and a shift amount of 1."""
    expected = '0b10'
    assert logical_left_shift(1, 1) == expected

def test_logical_left_shift_small_shift():
    """Test logical_left_shift with number 1 and a larger shift amount (5)."""
    expected = '0b100000'
    assert logical_left_shift(1, 5) == expected

def test_logical_left_shift_larger_number():
    """Test logical_left_shift with a larger number (17) and a shift amount (2)."""
    expected = '0b1000100'
    assert logical_left_shift(17, 2) == expected

def test_logical_left_shift_large_number():
    """Test logical_left_shift with a large number (1983) and a shift amount (4)."""
    expected = '0b111101111110000'
    assert logical_left_shift(1983, 4) == expected

def test_logical_left_shift_negative_number_raises_value_error():
    """Test that logical_left_shift raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(-1, 1)

def test_logical_left_shift_negative_shift_raises_value_error():
    """Test that logical_left_shift raises ValueError for negative shift amounts."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(1, -1)

def test_logical_right_shift_zero_input():
    """Test logical_right_shift with number 0 and a positive shift amount."""
    expected = '0b0'
    assert logical_right_shift(0, 1) == expected

def test_logical_right_shift_one_input():
    """Test logical_right_shift with number 1 and a shift amount of 1."""
    expected = '0b0'
    assert logical_right_shift(1, 1) == expected

def test_logical_right_shift_large_shift():
    """Test logical_right_shift with number 1 and a large shift amount (5)."""
    expected = '0b0'
    assert logical_right_shift(1, 5) == expected

def test_logical_right_shift_medium_number():
    """Test logical_right_shift with number 17 and a shift amount (2)."""
    expected = '0b100'
    assert logical_right_shift(17, 2) == expected

def test_logical_right_shift_large_number():
    """Test logical_right_shift with a large number (1983) and a shift amount (4)."""
    expected = '0b1111011'
    assert logical_right_shift(1983, 4) == expected

def test_logical_right_shift_negative_number_raises_value_error():
    """Test that logical_right_shift raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_right_shift(-1, 1)

def test_logical_right_shift_negative_shift_raises_value_error():
    """Test that logical_right_shift raises ValueError for negative shift amounts."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_right_shift(1, -1)

def test_arithmetic_right_shift_zero_input():
    """Test arithmetic_right_shift with number 0 and a positive shift amount."""
    expected = '0b00'
    assert arithmetic_right_shift(0, 1) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import logical_left_shift, logical_right_shift, arithmetic_right_shift

def test_logical_left_shift_boundary_zero_shift():
    """
    Test case for logical_left_shift where shift_amount is 0.
    This tests the path where shift_amount is 0, which should return the original binary string.
    """
    # FIX: Adding a test case for shift_amount = 0 to cover logic path.
    assert logical_left_shift(10, 0) == '0b1010'

def test_logical_right_shift_shift_amount_equals_length():
    """
    Test case for logical_right_shift where shift_amount equals the length of the binary representation.
    This should result in '0b0' according to the logic (or the truncation logic).
    """
    # FIX: Testing the boundary condition where shift_amount >= len(binary_number) (line 97/98 logic).
    assert logical_right_shift(17, 5) == '0b0'

def test_logical_right_shift_shift_amount_greater_than_length():
    """
    Test case for logical_right_shift where shift_amount is significantly greater than the length of the binary representation.
    This should also result in '0b0'.
    """
    # FIX: Testing the boundary condition where shift_amount >= len(binary_number) (line 97/98 logic).
    assert logical_right_shift(1, 10) == '0b0'

def test_arithmetic_right_shift_positive_zero_input():
    """
    Test case for arithmetic_right_shift with number 0 and shift_amount > 0.
    This tests the path where number >= 0 (line 60).
    """
    # FIX: Explicitly testing number=0 to ensure the positive branch handles it correctly.
    assert arithmetic_right_shift(0, 1) == '0b00'

def test_arithmetic_right_shift_positive_number_shift_amount_large():
    """
    Test case for arithmetic_right_shift with a positive number and a shift amount that is large enough to truncate the result.
    This tests the path where shift_amount >= len(binary_number) (line 88).
    """
    # FIX: Testing the boundary condition where shift_amount >= len(binary_number) (line 88).
    # 17 is '10001', length 5. Shift by 5.
    assert arithmetic_right_shift(17, 5) == '0b1' * 5

def test_arithmetic_right_shift_negative_number_boundary():
    """
    Test case for arithmetic_right_shift with a negative number where the shift amount is large enough to truncate the result.
    This tests the path where shift_amount >= len(binary_number) (line 88).
    """
    # FIX: Testing the boundary condition where shift_amount >= len(binary_number) (line 88) for negative numbers.
    # -17 in 2's complement (assuming standard bit width for testing purposes, though the implementation calculates length dynamically)
    # Based on doc: arithmetic_right_shift(-17, 2) -> '0b111011'
    # Let's test a case that should hit the truncation logic for negative numbers.
    # -17: abs(-17) = 17 (10001). Length is 5. Shift by 5.
    assert arithmetic_right_shift(-17, 5) == '0b1' * 5

def test_arithmetic_right_shift_negative_number_standard_shift():
    """
    Test case for arithmetic_right_shift with a negative number and a standard shift amount, matching docstring.
    This tests the main logic path for negative numbers.
    """
    # FIX: Testing a standard negative case to ensure the 2's complement logic is correct.
    assert arithmetic_right_shift(-1, 1) == '0b11'