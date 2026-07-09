import pytest
from source_module import validate_initial_digits, luhn_validation, validate_credit_card_number

def test_validate_initial_digits_valid_cases():
    """Tests validate_initial_digits with known valid starting digits."""
    valid_numbers = ["4111111111111111", "34", "35", "37", "412345", "523456", "634567"]
    for cc in valid_numbers:
        assert validate_initial_digits(cc) is True, f"Failed for valid number: {cc}"

def test_validate_initial_digits_invalid_cases():
    """Tests validate_initial_digits with known invalid starting digits."""
    invalid_numbers = ["14", "25", "76", "32323", "36111111111111"]
    for cc in invalid_numbers:
        assert validate_initial_digits(cc) is False, f"Failed for invalid number: {cc}"

def test_luhn_validation_true_cases():
    """Tests luhn_validation with numbers expected to pass the Luhn check."""
    # Known correct values from doctests
    assert luhn_validation('4111111111111111') is True
    assert luhn_validation('36111111111111') is True

def test_luhn_validation_false_cases():
    """Tests luhn_validation with numbers expected to fail the Luhn check."""
    # Known correct values from doctests
    assert luhn_validation('41111111111111') is False

def test_luhn_validation_edge_cases():
    """Tests luhn_validation with boundary conditions or other inputs."""
    # Test a number that might fail based on structure if it's not a standard valid one
    # Based on the logic, we test a short number that might pass or fail
    assert luhn_validation('123456789') is False # Should fail based on length/structure if not 13-16
    assert luhn_validation('4111111111111110') is False # Test length boundary (16 digits)

def test_validate_credit_card_number_valid():
    """Tests validate_credit_card_number with a fully valid card number."""
    cc_valid = '4111111111111111'
    # We check the return value based on doctest: True
    assert validate_credit_card_number(cc_valid) is True

def test_validate_credit_card_number_invalid_non_digit():
    """Tests validate_credit_card_number when input contains non-numerical characters."""
    cc_invalid = 'helloworld$'
    # Expected return value is False
    assert validate_credit_card_number(cc_invalid) is False

def test_validate_credit_card_number_invalid_length_too_short():
    """Tests validate_credit_card_number when length is less than 13."""
    cc_short = '123456789012'  # Length 12
    # Expected return value is False
    assert validate_credit_card_number(cc_short) is False

def test_validate_credit_card_number_invalid_length_too_long():
    """Tests validate_credit_card_number when length is greater than 16."""
    cc_long = '1' * 17
    # Expected return value is False
    assert validate_credit_card_number(cc_long) is False

def test_validate_credit_card_number_invalid_initial_digits():
    """Tests validate_credit_card_number when initial digits fail validation."""
    cc_fail_initial = '1111111111111111'  # Starts with '1'
    # Expected return value is False (due to validate_initial_digits failing)
    assert validate_credit_card_number(cc_fail_initial) is False

def test_validate_credit_card_number_invalid_luhn():
    """Tests validate_credit_card_number when the number fails the Luhn check."""
    cc_fail

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import validate_initial_digits, luhn_validation, validate_credit_card_number

def test_validate_initial_digits_boundary_cases():
    """
    FIX: Adding tests to cover boundary conditions for validate_initial_digits,
    specifically testing the start/end of valid prefixes and invalid prefixes.
    """
    # Test case for the start of valid prefixes ('4', '5', '6')
    assert validate_initial_digits("40000000000000") is True
    assert validate_initial_digits("51111111111111") is True
    assert validate_initial_digits("69999999999999") is True

    # Test case for invalid prefixes (e.g., starting with '1', '2', '3' but not '34', '35', '37')
    assert validate_initial_digits("11111111111111") is False
    assert validate_initial_digits("22222222222222") is False
    assert validate_initial_digits("31111111111111") is False # Should fail because it doesn't start with 34, 35, or 37

def test_luhn_validation_edge_cases_and_branch_coverage():
    """
    FIX: Adding tests to ensure full branch coverage in luhn_validation,
    specifically testing cases that trigger the digit doubling logic (digit > 9)
    and boundary conditions for the loop ranges.
    """
    # Test case derived from doctest: True case
    assert luhn_validation('4111111111111111') is True

    # Test case derived from doctest: False case
    assert luhn_validation('41111111111111') is False

    # Test case derived from doctest: True case
    assert luhn_validation('36111111111111') is True

    # Test case to test the digit doubling logic (e.g., 7*2=14 -> 1+4=5)
    # We need a number where the doubled digit exceeds 9.
    # Let's construct a simple case: 1234567890 (length 10)
    # Indices to double (from right, step 2): 8, 6, 4, 2, 0
    # Original: 1 2 3 4 5 6 7 8 9 0
    # i=8 (digit=9): 9*2=18 -> 1+8=9. New string: 1234567890 (9 replaced 9) -> 1234567890 (Wait, index handling is tricky)
    # Let's rely on the logic structure: half_len = 8. Loop i = 8, 6, 4, 2, 0.

    # Test case designed to trigger digit > 9 logic (e.g., ending in 7, 8, or 9)
    # Test case: '1234567897' (Length 10)
    # i=8 (digit=9): 9*2=18 -> 9. Total += 9. String becomes '1234567897' (9 replaced 9)
    # i=6 (digit=8): 8*2=16 -> 7. Total += 7. String becomes '1234567797' (8 replaced 8)
    # i=4 (digit=6): 6*2=12 -> 3. Total += 3. String becomes '1234537797' (6 replaced 6)
    # i=2 (digit=4): 4*2=8 -> 8. Total += 8. String becomes '1238537797' (4 replaced 4)
    # i=0 (digit=2): 2*2=4 -> 4. Total += 4. String becomes '1238537794' (2 replaced 2)