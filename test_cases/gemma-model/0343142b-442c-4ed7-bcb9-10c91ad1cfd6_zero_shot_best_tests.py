import pytest
from source_module import plus_one_v1, plus_one_v2, plus_one_v3

def test_plus_one_v1_normal_case():
    """Test plus_one_v1 with a normal case where no carry propagates beyond the last digit."""
    digits = [1, 2, 3]
    # Expected: [1, 2, 4]
    assert plus_one_v1(digits) == [1, 2, 4]

def test_plus_one_v1_with_carry():
    """Test plus_one_v1 with a case that causes a carry propagation."""
    digits = [1, 2, 9]
    # Expected: [2, 0, 0] (129 + 1 = 130)
    assert plus_one_v1(digits) == [2, 0, 0]

def test_plus_one_v1_all_nines():
    """Test plus_one_v1 when all digits are 9s, resulting in an extra digit."""
    digits = [9, 9]
    # Expected: [1, 0, 0] (99 + 1 = 100)
    assert plus_one_v1(digits) == [1, 0, 0]

def test_plus_one_v1_single_digit():
    """Test plus_one_v1 with a single-digit number."""
    digits = [5]
    # Expected: [6]
    assert plus_one_v1(digits) == [6]

def test_plus_one_v1_zero_input():
    """Test plus_one_v1 with an input of [0]."""
    digits = [0]
    # Expected: [1]
    assert plus_one_v1(digits) == [1]

def test_plus_one_v1_large_number():
    """Test plus_one_v1 with a larger number requiring multiple carries."""
    digits = [1, 9, 9, 9]
    # Expected: [2, 0, 0, 0] (1999 + 1 = 2000)
    assert plus_one_v1(digits) == [2, 0, 0, 0]

def test_plus_one_v2_no_carry():
    """Test plus_one_v2 when no digit is 9, so only the last digit increments."""
    digits = [1, 2, 3]
    # Expected: [1, 2, 4] (modifies in place and returns)
    result = plus_one_v2(digits)
    assert result == [1, 2, 4]
    # Check if the original list was modified (v2 modifies in place)
    assert digits == [1, 2, 4]

def test_plus_one_v2_carry_at_end():
    """Test plus_one_v2 when the last digit is less than 9."""
    digits = [1, 2, 8]
    # Expected: [1, 2, 9]
    result = plus_one_v2(digits)
    assert result == [1, 2, 9]
    assert digits == [1, 2, 9]

def test_plus_one_v2_carry_propagates():
    """Test plus_one_v2 when a carry propagates through multiple digits."""
    digits = [1, 9, 9]
    # Expected: [2, 0, 0]
    result = plus_one_v2(digits)
    assert result == [2, 0, 0]
    assert digits == [2, 0, 0]

def test_plus_one_v2_all_nines():
    """Test plus_one_v2 when all digits are 9s, resulting in an extra leading digit."""
    digits = [9, 9]
    # Expected: [1, 0, 0]
    result = plus_one_v2(digits)
    assert result == [1, 0, 0]
    assert digits == [1, 0, 0]

def test_plus_one_v2_single_nine():
    """Test plus_one_v2 with a single 9."""
    digits

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import plus_one_v1, plus_one_v2, plus_one_v3

def test_plus_one_v1_with_carry():
    """
    FIX: This test targets the failure case identified previously, likely involving a carry propagation
    through the entire number, ensuring the logic handles the loop condition correctly when i becomes -1
    and ten is 1.
    """
    # Input: [1, 9, 9] -> Expected: [2, 0, 0]
    digits = [1, 9, 9]
    expected = [2, 0, 0]
    assert plus_one_v1(digits) == expected

def test_plus_one_v1_all_nines():
    """
    This test verifies the case where all digits are 9s, which should result in a carry-over
    that increases the length of the array (e.g., [9, 9] -> [1, 0, 0]).
    """
    # Input: [9, 9] -> Expected: [1, 0, 0]
    digits = [9, 9]
    expected = [1, 0, 0]
    assert plus_one_v1(digits) == expected

def test_plus_one_v1_single_digit():
    """
    This test checks the simplest case: incrementing a single digit without a carry.
    """
    # Input: [3] -> Expected: [4]
    digits = [3]
    expected = [4]
    assert plus_one_v1(digits) == expected

def test_plus_one_v1_zero_input():
    """
    This test checks the edge case where the input is [0].
    """
    # Input: [0] -> Expected: [1]
    digits = [0]
    expected = [1]
    assert plus_one_v1(digits) == expected

def test_plus_one_v1_large_number():
    """
    This test checks a larger number with internal carries.
    Input: [1, 2, 3, 4, 5, 6, 7, 8, 9] -> Expected: [1, 2, 3, 4, 5, 6, 7, 8, 1, 0] (Wait, 9+1=10, 8+1=9, etc.)
    Input: [1, 2, 3, 4, 5, 6, 7, 8, 9] -> Expected: [1, 2, 3, 4, 5, 6, 7, 8, 1, 0] (Incorrect manual trace, let's trace)
    [1, 2, 3, 4, 5, 6, 7, 8, 9] + 1
    9+1=10 (0, carry 1)
    8+1=9 (9, carry 0)
    ...
    1+0=1 (1)
    Expected: [2, 3, 4, 5, 6, 7, 8, 9, 0] (Wait, the input is big-endian, MSB first)
    Input: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    Last digit 9 -> 0, carry 1
    8 + 1 = 9. Result: [1, 2, 3, 4, 5, 6, 7, 9, 0]
    Expected: [1, 2, 3, 4, 5, 6, 7, 9, 0]
    """
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    expected = [1, 2, 3, 4, 5, 6, 7, 9, 0]
    assert plus_one_v1(digits) == expected

def test_plus_one_v2_no_carry():
    """
    This test verifies the path where no digit is 9, so only the last digit is incremented,
    and the function returns immediately.
    """
    # Input: [1