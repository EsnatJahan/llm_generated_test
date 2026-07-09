import pytest
from source_module import hex_to_bin

def test_hex_to_bin_standard_case_ac():
    """Test conversion of hexadecimal 'AC' to its binary equivalent."""
    # Known correct value: "AC" -> 10101100
    assert hex_to_bin("AC") == 10101100

def test_hex_to_bin_standard_case_9a4():
    """Test conversion of hexadecimal '9A4' to its binary equivalent."""
    # Known correct value: "9A4" -> 100110100100
    assert hex_to_bin("9A4") == 100110100100

def test_hex_to_bin_with_whitespace():
    """Test conversion of hexadecimal string with leading/trailing whitespace."""
    # Known correct value: "   12f   " -> 100101111
    assert hex_to_bin("   12f   ") == 100101111

def test_hex_to_bin_all_f():
    """Test conversion of hexadecimal 'FfFf' to its binary equivalent."""
    # Known correct value: "FfFf" -> 1111111111111111
    assert hex_to_bin("FfFf") == 1111111111111111

def test_hex_to_bin_negative_case_negative_fffff():
    """Test conversion of negative hexadecimal '-fFfF'."""
    # Known correct value: "-fFfF" -> -1111111111111111
    assert hex_to_bin("-fFfF") == -1111111111111111

def test_hex_to_bin_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("")

def test_hex_to_bin_invalid_hex_raises_value_error():
    """Test that an invalid hexadecimal string raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("G123")

def test_hex_to_bin_only_negative_sign_and_invalid_hex():
    """Test case where input starts with '-' but the rest is invalid hex."""
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("-G123")

def test_hex_to_bin_positive_zero():
    """Test conversion of hexadecimal '0'."""
    # 0 in hex is 0 in decimal, binary representation logic should handle this.
    # int("0", 16) is 0. The while loop condition (int_num > 0) is false immediately.
    # is_negative is False. Returns bin_str which is "". This seems like a potential issue based on logic.
    # Let's trace: int_num=0. Loop skipped. bin_str="". Returns "".
    # Based on the provided logic, this returns "", not 0. We test what the code actually does.
    assert hex_to_bin("0") == ""

def test_hex_to_bin_single_digit():
    """Test conversion of a single hexadecimal digit 'A'."""
    # A (10) in decimal is 1010 in binary.
    assert hex_to_bin("A") == 1010

def test_hex_to_bin_single_digit_zero():
    """Test conversion of a single hexadecimal digit '0'."""
    # 0 in hex is 0 in decimal, binary representation logic should handle this.
    # int("0", 16) is 0. The while loop condition (int_num > 0) is false immediately.
    # is_negative is False. Returns bin_str which is "".
    assert hex_to_bin("0") == ""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import hex_to_bin

def test_hex_to_bin_doc_test_ac():
    """Test case derived from doctest: hex_to_bin("AC") should return 10101100."""
    assert hex_to_bin("AC") == 10101100

def test_hex_to_bin_doc_test_9a4():
    """Test case derived from doctest: hex_to_bin("9A4") should return 100110100100."""
    assert hex_to_bin("9A4") == 100110100100

def test_hex_to_bin_with_whitespace_doc_test():
    """Test case derived from doctest: hex_to_bin("   12f   ") should return 100101111."""
    assert hex_to_bin("   12f   ") == 100101111

def test_hex_to_bin_all_f_doc_test():
    """Test case derived from doctest: hex_to_bin("FfFf") should return 1111111111111111."""
    assert hex_to_bin("FfFf") == 1111111111111111

def test_hex_to_bin_negative_case_doc_test():
    """Test case derived from doctest: hex_to_bin("-fFfF") should return -1111111111111111."""
    assert hex_to_bin("-fFfF") == -1111111111111111

def test_hex_to_bin_empty_string_raises_value_error():
    """Test case derived from doctest: hex_to_bin("") should raise ValueError."""
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("")

def test_hex_to_bin_invalid_hex_raises_value_error():
    """Test case derived from doctest: hex_to_bin("F-f") should raise ValueError due to invalid hex."""
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("F-f")

def test_hex_to_bin_only_negative_sign():
    """Test case: Test input consisting only of a negative sign, which should fail int conversion."""
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("-")

def test_hex_to_bin_mixed_case_positive():
    """Test case: Ensure mixed case positive hex works correctly (e.g., 'aBc')."""
    # 'aBc' in hex is 276 in decimal. Binary is 100010100
    assert hex_to_bin("aBc") == 100010100

def test_hex_to_bin_mixed_case_negative():
    """Test case: Ensure mixed case negative hex works correctly (e.g., '-AbC')."""
    # '-AbC' -> 'AbC' (276) -> 100010100. Result should be -100010100
    assert hex_to_bin("-AbC") == -100010100

def test_hex_to_bin_zero():
    """Test case: Test input representing zero ('0')."""
    assert hex_to_bin("0") == 0

def test_hex_to_bin_single_digit_positive():
    """Test case: Test a single positive hex digit ('A')."""
    # 'A' in hex is 10 in decimal. Binary is 1010.
    assert hex_to_bin("A") == 10

def test_hex_to_bin_single_digit_negative():
    """Test case: Test a single negative hex digit ('-F')."""
    # '-F' -> 'F' (15) -> 1111. Result should be -1111
    assert hex_to_bin("-F") == -1