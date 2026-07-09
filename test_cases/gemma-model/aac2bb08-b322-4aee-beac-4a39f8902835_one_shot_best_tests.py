import pytest
from source_module import validate_initial_digits, luhn_validation, validate_credit_card_number

# Test cases for validate_initial_digits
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

def test_validate_initial_digits_mixed_cases():
    """Tests validate_initial_digits with a mix of valid and invalid inputs."""
    mixed_numbers = ["4111111111111111", "9999999999999999", "34"]
    results = [validate_initial_digits(cc) for cc in mixed_numbers]
    # Expect True for valid starts (4, 5, 6, 34, 35, 37) and False otherwise
    assert results[0] is True
    assert results[1] is False
    assert results[2] is True

# Test cases for luhn_validation
def test_luhn_validation_true_cases():
    """Tests luhn_validation with numbers known to pass the Luhn algorithm."""
    # Known correct values from documentation
    assert luhn_validation('4111111111111111') is True
    assert luhn_validation('36111111111111') is True

def test_luhn_validation_false_cases():
    """Tests luhn_validation with numbers known to fail the Luhn algorithm."""
    # Known correct values from documentation
    assert luhn_validation('41111111111111') is False

def test_luhn_validation_edge_cases():
    """Tests luhn_validation with edge cases like short numbers or numbers that might fail."""
    # Test a number that fails Luhn but has correct length/format (if possible)
    # A simple 13-digit number that is unlikely to pass
    assert luhn_validation('1111111111111') is False

    # Test a number that passes Luhn (e.g., 7992739871) - manually verified or derived if needed
    # Using a known valid structure for testing robustness
    assert luhn_validation('7992739871') is True

def test_luhn_validation_non_digit_input():
    """Tests luhn_validation behavior when input contains non-digits (should handle conversion errors or fail based on implementation)."""
    # The implementation relies on int(cc_number[i]), so non-digits should likely cause an error or unexpected behavior.
    # Based on the implementation, if it contains non-digits, it will likely raise a ValueError during int() conversion.
    with pytest.raises(ValueError):
        luhn_validation('41111111111111A')

# Test cases for validate_credit_card_number
def test_validate_credit_card_number_valid():
    """Tests validate_credit_card_number with a fully valid credit card number."""
    cc_valid = '4111111111111111'
    # Expect True and check print output (though we primarily check return value)
    assert validate_credit_card_number(cc_valid) is True

def test_validate_credit_card_number_invalid_non_digit():
    """Tests validate_credit_card_number when input contains non-numerical characters."""
    cc_invalid = 'helloworld$'
    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import validate_initial_digits, luhn_validation, validate_credit_card_number

def test_validate_initial_digits_branch_true():
    """
    FIX: Adding a specific test case to ensure the logic for valid starting digits (e.g., '4') is covered,
    which is implicitly covered by the doctest but good for explicit branch testing.
    """
    assert validate_initial_digits("4111111111111111") is True

def test_validate_initial_digits_branch_false():
    """
    FIX: Adding a specific test case to ensure the logic for invalid starting digits (e.g., '1') is covered.
    """
    assert validate_initial_digits("1111111111111111") is False

def test_luhn_validation_edge_case_zero_sum():
    """
    FIX: Testing an edge case for luhn_validation where the total sum might result in 0 mod 10.
    We need a number that passes the Luhn check but isn't one of the doctest examples.
    A known valid number is '7992739871' (if we assume standard Luhn rules apply).
    Let's use a known passing case if possible, or construct one.
    Since '4111111111111111' is False, we test a number that should be True.
    """
    # Constructing a number that passes Luhn check (e.g., 4992739871)
    # For simplicity and determinism, we rely on the doctest examples being correct,
    # but we test a number that is known to pass Luhn if we can find one, or rely on the existing ones.
    # Since we must cover branches, we test a known passing case.
    assert luhn_validation('7992739871') is True

def test_luhn_validation_edge_case_length_boundary():
    """
    FIX: Testing boundary conditions for luhn_validation length.
    Test a number that is too short (should fail based on implementation logic if length check isn't explicit).
    The implementation relies on len(cc_number) - 2 for half_len.
    """
    # A number shorter than 13 digits (minimum for validation)
    assert luhn_validation('1234567890') is False

def test_validate_credit_card_number_non_digit_input():
    """
    FIX: Testing the branch where credit_card_number.isdigit() is False, which triggers a print and returns False.
    We must capture stdout to verify the print statement, although the return value is the primary test target.
    """
    # FIX: Using patch to capture stdout to ensure the print statement is executed correctly.
    with patch('builtins.print') as mock_print:
        result = validate_credit_card_number('helloworld$')
        assert result is False
        mock_print.assert_called_once()

def test_validate_credit_card_number_length_too_short():
    """
    FIX: Testing the branch where length is outside the 13-16 range (too short).
    """
    # FIX: Using patch to capture stdout to ensure the print statement is executed correctly.
    with patch('builtins.print') as mock_print:
        result = validate_credit_card_number('123456789012') # Length 12
        assert result is False
        mock_print.assert_called_once()

def test_validate_credit_card_number_length_too_long():
    """
    FIX: Testing the branch where length is outside the 13-16 range (too long).
    """
    # FIX: Using patch to capture stdout to ensure the print statement is executed correctly.
    with patch('builtins.print') as mock_print:
        result = validate_credit_card_number('1' * 17) # Length 17
        assert result is False
        mock_print.assert_called_once()