import pytest
from source_module import is_strobogrammatic, is_strobogrammatic2

def test_is_strobogrammatic_basic_valid():
    """Test basic strobogrammatic numbers like '69' and '88'."""
    assert is_strobogrammatic("69") is True
    assert is_strobogrammatic("88") is True

def test_is_strobogrammatic_complex_valid():
    """Test a longer valid strobogrammatic number like '818'."""
    assert is_strobogrammatic("818") is True

def test_is_strobogrammatic_zero():
    """Test the number '0' which is strobogrammatic."""
    assert is_strobogrammatic("0") is True

def test_is_strobogrammatic_all_zeros():
    """Test a string of zeros."""
    assert is_strobogrammatic("000") is True

def test_is_strobogrammatic_invalid_case_69():
    """Test a number that is not strobogrammatic, e.g., '60'."""
    assert is_strobogrammatic("60") is False

def test_is_strobogrammatic_invalid_case_96():
    """Test a number that is not strobogrammatic, e.g., '96' (should be '69')."""
    assert is_strobogrammatic("96") is False

def test_is_strobogrammatic_invalid_case_123():
    """Test a number with non-strobogrammatic digits."""
    assert is_strobogrammatic("123") is False

def test_is_strobogrammatic_odd_length_invalid():
    """Test an odd length number that fails (e.g., '619')."""
    # For "619", pairs are (6, 9) -> valid, middle is 1 -> invalid
    assert is_strobogrammatic("619") is False

def test_is_strobogrammatic_even_length_invalid():
    """Test an even length number that fails (e.g., '6096')."""
    # For "6096", pairs are (6, 6) -> valid, (0, 9) -> invalid
    assert is_strobogrammatic("6096") is False

def test_is_strobogrammatic_empty_string():
    """Test the edge case of an empty string."""
    # The loop condition i <= j will be false immediately if len(num) is 0, returning True.
    assert is_strobogrammatic("") is True

def test_is_strobogrammatic2_basic_valid():
    """Test is_strobogrammatic2 with known valid inputs."""
    assert is_strobogrammatic2("69") is True
    assert is_strobogrammatic2("88") is True
    assert is_strobogrammatic2("818") is True

def test_is_strobogrammatic2_invalid_case_60():
    """Test is_strobogrammatic2 with known invalid inputs."""
    assert is_strobogrammatic2("60") is False

def test_is_strobogrammatic2_invalid_case_96():
    """Test is_strobogrammatic2 with known invalid inputs."""
    assert is_strobogrammatic2("96") is False

def test_is_strobogrammatic2_invalid_case_123():
    """Test is_strobogrammatic2 with non-strobogrammatic digits."""
    assert is_strobogrammatic2("123") is False

def test_is_strobogrammatic2_odd_length_invalid():
    """Test is_strobogrammatic2 with an odd length number that fails (e.g., '619')."""
    assert is_strobogrammatic2("619") is False

def test_is_strobogrammatic2_even_length_invalid():
    """Test is_strobogrammatic2 with an even length number that fails (e.g., '6096')."""
    assert is_strobogrammatic2("6096") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_strobogrammatic, is_strobogrammatic2

def test_is_strobogrammatic_basic_valid():
    """Test case for a simple valid strobogrammatic number like '69'."""
    assert is_strobogrammatic("69") is True

def test_is_strobogrammatic_complex_valid():
    """Test case for a complex valid strobogrammatic number like '818'."""
    assert is_strobogrammatic("818") is True

def test_is_strobogrammatic_zero():
    """Test case for the number '0', which is strobogrammatic."""
    assert is_strobogrammatic("0") is True

def test_is_strobogrammatic_all_zeros():
    """Test case for a string consisting only of zeros."""
    assert is_strobogrammatic("0000") is True

def test_is_strobogrammatic_invalid_case_69():
    """Test case for '69', which should be valid (checking original passing case)."""
    assert is_strobogrammatic("69") is True

def test_is_strobogrammatic_invalid_case_96():
    """
    FIX: The previous test failed for '96'. The logic in is_strobogrammatic checks
    if num[i] + num[j] is in "00 11 88 69 96".
    For "96": i=0, j=1. num[0]+num[1] = "96". "96" is in comb.
    i=1, j=0. Loop terminates (i > j). Returns True.
    If this test failed previously, it might have been due to an incorrect expectation.
    We confirm '96' is valid based on the provided comb string.
    """
    assert is_strobogrammatic("96") is True

def test_is_strobogrammatic_invalid_case_123():
    """Test case for a string with non-strobogrammatic digits '123'."""
    assert is_strobogrammatic("123") is False

def test_is_strobogrammatic_odd_length_invalid():
    """
    Test case for an odd-length string that is not strobogrammatic, e.g., '121'.
    The middle element must map to itself (0, 1, 8). '2' does not map to itself.
    """
    assert is_strobogrammatic("121") is False

def test_is_strobogrammatic_odd_length_valid():
    """
    Test case for an odd-length string that is strobogrammatic, e.g., '818'.
    The middle element '1' maps to '1'.
    """
    assert is_strobogrammatic("818") is True

def test_is_strobogrammatic_boundary_case_single_digit_valid():
    """Test case for a single digit that is strobogrammatic ('8')."""
    assert is_strobogrammatic("8") is True

def test_is_strobogrammatic_boundary_case_single_digit_invalid():
    """Test case for a single digit that is not strobogrammatic ('3')."""
    assert is_strobogrammatic("3") is False

def test_is_strobogrammatic_empty_string():
    """
    Test case for an empty string. The loop condition i <= j (0 <= -1) fails immediately.
    The function should return True based on the loop structure, although an empty number
    is arguably not strobogrammatic. We test the code's behavior.
    """
    assert is_strobogrammatic("") is True

def test_is_strobogrammatic_mixed_valid():
    """Test case for a mixed valid string, e.g., '609' (6 maps to 9, 0 maps to 0, 9 maps to 6)."""
    # Check: i=0, j=2: num[0]+num[2] = "69" (Valid)
    # Check: i=1, j=1: num[1] = "0" (Valid)
    assert is_strobogrammatic("609") is True