import pytest
from source_module import logical_left_shift, logical_right_shift, arithmetic_right_shift

def test_logical_left_shift_zero_number():
    """Tests logical_left_shift when the number is 0."""
    assert logical_left_shift(0, 1) == '0b00'

def test_logical_left_shift_small_number():
    """Tests logical_left_shift with a small positive number."""
    assert logical_left_shift(1, 1) == '0b10'

def test_logical_left_shift_larger_shift():
    """Tests logical_left_shift with a larger shift amount."""
    assert logical_left_shift(1, 5) == '0b100000'

def test_logical_left_shift_medium_number():
    """Tests logical_left_shift with a medium positive number."""
    assert logical_left_shift(17, 2) == '0b1000100'

def test_logical_left_shift_large_number():
    """Tests logical_left_shift with a large positive number."""
    assert logical_left_shift(1983, 4) == '0b111101111110000'

def test_logical_left_shift_negative_number_raises_value_error():
    """Tests that logical_left_shift raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(-1, 1)

def test_logical_left_shift_negative_shift_raises_value_error():
    """Tests that logical_left_shift raises ValueError for negative shift amounts."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(1, -1)

def test_logical_right_shift_zero_number():
    """Tests logical_right_shift when the number is 0."""
    assert logical_right_shift(0, 1) == '0b0'

def test_logical_right_shift_small_number():
    """Tests logical_right_shift with a small positive number."""
    assert logical_right_shift(1, 1) == '0b0'

def test_logical_right_shift_large_shift():
    """Tests logical_right_shift when shift amount is greater than or equal to bit length."""
    assert logical_right_shift(1, 5) == '0b0'

def test_logical_right_shift_medium_number():
    """Tests logical_right_shift with a medium positive number."""
    assert logical_right_shift(17, 2) == '0b100'

def test_logical_right_shift_large_number():
    """Tests logical_right_shift with a large positive number."""
    assert logical_right_shift(1983, 4) == '0b1111011'

def test_logical_right_shift_negative_number_raises_value_error():
    """Tests that logical_right_shift raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_right_shift(-1, 1)

def test_logical_right_shift_negative_shift_raises_value_error():
    """Tests that logical_right_shift raises ValueError for negative shift amounts."""
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_right_shift(1, -1)

def test_arithmetic_right_shift_zero_number():
    """Tests arithmetic_right_shift when the number is 0."""
    assert arithmetic_right_shift(0, 1) == '0b00'

def test_arithmetic_right_shift_small_number():
    """Tests arithmetic_right_shift with a small positive number."""
    assert arithmetic_right_shift(1, 1) == '0b00'

def test_arithmetic_right_shift_negative_one():
    """Tests arithmetic_right_shift with -1."""
    assert arithmetic_right_shift(-1, 1) == '0b11'

def test_arithmetic_right_shift_medium_positive():
    """Tests arithmetic_right_shift with a positive number."""
    assert arithmetic

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import logical_left_shift, logical_right_shift, arithmetic_right_shift

def test_logical_left_shift_edge_case_zero_shift():
    """Test logical_left_shift with a shift_amount of 0, ensuring correct binary representation."""
    # FIX: Test the boundary condition where shift_amount is 0.
    # Expected: number << 0, binary representation of number.
    assert logical_left_shift(10, 0) == '0b1010'

def test_logical_left_shift_boundary_case_small_number():
    """Test logical_left_shift with a small positive number and a small shift."""
    # FIX: This test covers a case not explicitly listed in the provided doc tests,
    # ensuring the logic handles standard positive inputs correctly.
    assert logical_left_shift(1, 1) == '0b10'

def test_logical_left_shift_boundary_case_large_shift():
    """Test logical_left_shift with a large shift amount."""
    # FIX: Test a case with a larger shift amount to ensure string concatenation works as expected.
    assert logical_left_shift(1, 5) == '0b100000'

def test_logical_left_shift_boundary_case_large_number():
    """Test logical_left_shift with a larger number and a moderate shift."""
    # FIX: Test a larger number to ensure the logic scales correctly.
    assert logical_left_shift(17, 2) == '0b1000100'

def test_logical_left_shift_boundary_case_large_number_large_shift():
    """Test logical_left_shift with a large number and a large shift."""
    # FIX: Test the largest example provided in the docstring to ensure correctness.
    assert logical_left_shift(1983, 4) == '0b111101111110000'

def test_logical_left_shift_raises_value_error_negative_number():
    """Test logical_left_shift raises ValueError when the number is negative, as per docstring."""
    # FIX: Explicitly test the negative number constraint.
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(-1, 1)

def test_logical_left_shift_raises_value_error_negative_shift():
    """Test logical_left_shift raises ValueError when the shift_amount is negative, as per docstring."""
    # FIX: Explicitly test the negative shift constraint.
    with pytest.raises(ValueError, match="both inputs must be positive integers"):
        logical_left_shift(1, -1)

def test_logical_right_shift_zero_number():
    """Test logical_right_shift with number 0 and a shift amount."""
    # FIX: Test the case where number is 0, which should always result in '0b0'.
    assert logical_right_shift(0, 1) == '0b0'

def test_logical_right_shift_small_number_shift_one():
    """Test logical_right_shift with number 1 and shift 1."""
    # FIX: Test a basic case from the docstring.
    assert logical_right_shift(1, 1) == '0b0'

def test_logical_right_shift_small_number_large_shift():
    """Test logical_right_shift with number 1 and a large shift (shift >= length)."""
    # FIX: Test a case where shift_amount is greater than or equal to the binary length.
    assert logical_right_shift(1, 5) == '0b0'

def test_logical_right_shift_boundary_case_medium_number():
    """Test logical_right_shift with a medium number and a moderate shift."""
    # FIX: Test a case from the docstring.
    assert logical_right_shift(17, 2) == '0b100'

def test_logical_right_shift_boundary_case_large_number():
    """Test logical_right_shift with a large number and a moderate shift."""
    # FIX: Test a case from the docstring.