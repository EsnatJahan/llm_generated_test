import pytest
from source_module import get_check_digit, is_valid, get_barcode

def test_get_check_digit_known_values():
    """Tests get_check_digit against known values from documentation."""
    assert get_check_digit(8718452538119) == 9
    assert get_check_digit(87184523) == 5
    assert get_check_digit(87193425381086) == 9

def test_get_check_digit_range_check():
    """Tests get_check_digit over a range of multiples of 10."""
    expected_values = [0, 7, 4, 1, 8, 5, 2, 9, 6, 3]
    actual_values = [get_check_digit(x) for x in range(0, 100, 10)]
    assert actual_values == expected_values

def test_get_check_digit_zero_input():
    """Tests get_check_digit with zero input."""
    # Based on the range test, 0 should yield 0
    assert get_check_digit(0) == 0

def test_get_check_digit_boundary_case():
    """Tests get_check_digit with a small number."""
    # Test a number where the logic path is simple
    # 12345 -> barcode=1234, checker=False
    # 1234 % 10 = 4. s = 1*4 = 4. barcode=123, checker=True
    # 123 % 10 = 3. s = 4 + 3*3 = 13. barcode=12, checker=False
    # 12 % 10 = 2. s = 13 + 1*2 = 15. barcode=1, checker=True
    # 1 % 10 = 1. s = 15 + 3*1 = 18. barcode=0, checker=False
    # return (10 - (18 % 10)) % 10 = (10 - 8) % 10 = 2
    assert get_check_digit(12345) == 2

def test_is_valid_true_case():
    """Tests is_valid for a known valid barcode."""
    assert is_valid(8718452538119) is True

def test_is_valid_false_cases():
    """Tests is_valid for known invalid barcodes."""
    # Test case where length is correct but check digit fails
    assert is_valid(87184525) is False
    # Test case where check digit fails (using a number that is 13 digits long)
    assert is_valid(87193425381089) is False
    # Test case for zero
    assert is_valid(0) is False

def test_is_valid_length_mismatch():
    """Tests is_valid when the length is incorrect."""
    # A 12-digit number
    assert is_valid(871845253811) is False

def test_get_barcode_valid_input():
    """Tests get_barcode with a valid integer string input."""
    barcode_str = "8718452538119"
    expected_int = 8718452538119
    assert get_barcode(barcode_str) == expected_int

def test_get_barcode_negative_input():
    """Tests get_barcode raises ValueError for negative integer strings."""
    with pytest.raises(ValueError, match="The entered barcode has a negative value"):
        get_barcode("-123")

def test_get_barcode_alphabetic_input():
    """Tests get_barcode raises ValueError for string containing alphabetic characters."""
    invalid_str = "dwefgiweuf"
    with pytest.raises(ValueError, match=f"Barcode '{invalid_str}' has alphabetic characters."):
        get_barcode(invalid_str)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_check_digit, is_valid, get_barcode

def test_get_check_digit_known_values():
    """Tests get_check_digit against known values from docstrings."""
    # FIX: Verifying known correct values provided in the prompt's documentation.
    assert get_check_digit(8718452538119) == 9
    assert get_check_digit(87184523) == 5
    assert get_check_digit(87193425381086) == 9

def test_get_check_digit_range_check():
    """Tests get_check_digit across a range of inputs (0, 10, 20, ..., 90)."""
    # FIX: Verifying the list comprehension test case from the docstring.
    expected = [0, 7, 4, 1, 8, 5, 2, 9, 6, 3]
    actual = [get_check_digit(x) for x in range(0, 100, 10)]
    assert actual == expected

def test_get_check_digit_zero_input():
    """Tests get_check_digit with zero as input."""
    # FIX: Verifying the behavior for input 0, which should result in 0 based on logic (0 // 10 = 0, loop doesn't run, returns (10 - 0 % 10) % 10 = 0).
    assert get_check_digit(0) == 0

def test_get_check_digit_boundary_case():
    """Tests get_check_digit with a number that is a multiple of 10 (e.g., 100)."""
    # FIX: Testing a boundary case where the initial division results in 0, ensuring the loop handles it correctly.
    # 100 // 10 = 10. Loop runs once: mult=1, s += 1 * (10 % 10) = 0. barcode = 1. checker=True.
    # Loop runs again: mult=3, s += 3 * (1 % 10) = 3. barcode = 0. checker=False.
    # Returns (10 - (3 % 10)) % 10 = 7.
    assert get_check_digit(100) == 7

def test_is_valid_true_case():
    """Tests is_valid with a known valid barcode."""
    # FIX: Verifying the known valid case from the docstring.
    assert is_valid(8718452538119) is True

def test_is_valid_false_cases():
    """Tests is_valid with known invalid barcodes."""
    # FIX: Verifying known invalid cases from the docstring.
    assert is_valid(87184525) is False
    assert is_valid(87193425381089) is False
    assert is_valid(0) is False

def test_is_valid_length_mismatch():
    """Tests is_valid when the length is incorrect (too short)."""
    # FIX: Testing the length check explicitly. A 12-digit number should fail the length check.
    assert is_valid(87184525) is False

def test_is_valid_length_mismatch_too_long():
    """Tests is_valid when the length is incorrect (too long)."""
    # FIX: Testing a number longer than 13 digits.
    assert is_valid(10000000000000) is False

def test_is_valid_non_integer_input():
    """Tests is_valid with a string input that cannot be converted to int (should fail length check if it's a string)."""
    # FIX: Although the type hint suggests int, the implementation uses str(barcode). Testing a non-numeric string.
    # len(str("abc")) is 3, which is not 13.
    assert is_valid("abc") is False

def test_is_valid_alphabetic_input_handling():
    """Tests is_valid behavior when the input is a string containing only letters (simulating the docstring error case)."""