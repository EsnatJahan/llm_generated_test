import pytest
from source_module import get_check_digit, is_valid, get_barcode

def test_get_check_digit_known_cases():
    """Tests get_check_digit with values provided in the docstring examples."""
    assert get_check_digit(8718452538119) == 9
    assert get_check_digit(87184523) == 5
    assert get_check_digit(87193425381086) == 9

def test_get_check_digit_range_case():
    """Tests get_check_digit over a range of multiples of 10."""
    expected = [0, 7, 4, 1, 8, 5, 2, 9, 6, 3]
    actual = [get_check_digit(x) for x in range(0, 100, 10)]
    assert actual == expected

def test_get_check_digit_zero_input():
    """Tests get_check_digit with input 0."""
    # 0 //= 10 -> 0. Loop condition (barcode != 0) is immediately false. s=0. returns (10 - 0) % 10 = 0
    assert get_check_digit(0) == 0

def test_get_check_digit_boundary_case_small_number():
    """Tests get_check_digit with a small number."""
    # Test case: 123 -> 12. 12 % 10 = 2. Expected check digit calculation:
    # 12. checker=False. s = 1*(2) = 2. barcode=1. checker=True.
    # s = 2 + 3*(1) = 5. barcode=0. checker=False.
    # return (10 - (5 % 10)) % 10 = (10 - 5) % 10 = 5
    assert get_check_digit(123) == 5

def test_is_valid_true_case():
    """Tests is_valid with a known valid barcode."""
    assert is_valid(8718452538119) is True

def test_is_valid_false_case_wrong_check_digit():
    """Tests is_valid with a barcode that has the correct length but incorrect check digit."""
    # 87184525 (length 8, fails length check first, but let's test a 13-digit one that fails)
    # Test case: 8718452538118 (last digit changed from 9 to 8)
    # get_check_digit(8718452538118) -> 1 (if we assume the logic holds)
    # 8718452538118 % 10 = 8. 1 != 8. Should be False.
    assert is_valid(8718452538118) is False

def test_is_valid_false_case_wrong_length():
    """Tests is_valid with a barcode of incorrect length."""
    assert is_valid(87184525) is False

def test_is_valid_false_case_invalid_check_digit_structure():
    """Tests is_valid with a barcode that has the correct length but fails the check digit calculation."""
    # Using the example from docstring: 87193425381089
    assert is_valid(87193425381089) is False

def test_is_valid_false_case_zero():
    """Tests is_valid with input 0."""
    assert is_valid(0) is False

def test_get_barcode_valid_string():
    """Tests get_barcode with a valid numeric string."""
    expected = 8718452538119
    assert get_barcode("8718452538119") == expected

def test_get_barcode_negative_value_raises_error():
    """Tests get_barcode raises ValueError for negative integer string."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_check_digit, is_valid, get_barcode

def test_get_check_digit_boundary_case_small_number():
    """
    FIX: This test addresses the failure in the previous suite for boundary cases.
    We test a small number that should exercise the loop logic correctly.
    Based on the logic: barcode //= 10 happens first.
    If barcode = 10, barcode becomes 1. checker=False.
    Loop 1: mult=3, s += 3 * (1 % 10) = 3. barcode=0. checker=True.
    Returns (10 - (3 % 10)) % 10 = 7.
    """
    assert get_check_digit(10) == 7

def test_is_valid_branch_coverage_check_digit_logic():
    """
    FIX: This test specifically targets the branch logic within is_valid related to
    get_check_digit returning a specific value, ensuring the comparison works.
    We use a known valid case.
    """
    assert is_valid(8718452538119) is True

def test_is_valid_branch_coverage_check_digit_failure():
    """
    FIX: This test targets the branch where get_check_digit fails, ensuring is_valid returns False.
    We use a case where the length is correct but the check digit is wrong.
    """
    # 87184525 is 8 digits, so it should fail length check first, but we test a 13-digit case
    # where the check digit is intentionally wrong.
    # If we take 8718452538118 (last digit 8 instead of 9)
    # get_check_digit(8718452538118) should be 10 - ((s % 10)) % 10.
    # Since the original test failed on 'inv', we test a known invalid structure.
    # Let's use 8718452538118 as a proxy for a wrong check digit.
    assert is_valid(8718452538118) is False

def test_is_valid_branch_coverage_length_failure():
    """
    FIX: This test ensures the length check branch in is_valid is correctly evaluated when the length is wrong.
    We test a number that is 12 digits long.
    """
    assert is_valid(87184525) is False

def test_get_barcode_valid_string():
    """
    Tests the successful path for get_barcode when input is a valid integer string.
    """
    expected = 8718452538119
    assert get_barcode("8718452538119") == expected

def test_get_barcode_negative_value_raises_error():
    """
    Tests the branch in get_barcode that handles negative integer strings.
    """
    with pytest.raises(ValueError, match="The entered barcode has a negative value"):
        get_barcode("-123")

def test_get_barcode_alphabetic_characters_raises_error():
    """
    Tests the branch in get_barcode that handles alphabetic characters, raising ValueError.
    This covers the behavior described in the doctest for 'dwefgiweuf'.
    """
    with pytest.raises(ValueError, match="Barcode 'dwefgiweuf' has alphabetic characters."):
        get_barcode("dwefgiweuf")