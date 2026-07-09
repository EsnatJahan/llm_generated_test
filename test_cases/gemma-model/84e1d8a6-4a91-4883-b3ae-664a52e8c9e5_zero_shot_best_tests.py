import pytest
from source_module import is_spain_national_id

def test_is_spain_national_id_valid_case_sensitive():
    """Tests a valid ID with an uppercase letter."""
    assert is_spain_national_id("12345678Z") is True

def test_is_spain_national_id_valid_case_insensitive():
    """Tests a valid ID with a lowercase letter (case-insensitivity check)."""
    assert is_spain_national_id("12345678z") is True

def test_is_spain_national_id_valid_with_dash():
    """Tests a valid ID containing a dash, which should be stripped."""
    assert is_spain_national_id("12345678-Z") is True

def test_is_spain_national_id_valid_with_different_letter():
    """Tests a valid ID with a different letter that satisfies the lookup."""
    # Based on LOOKUP_LETTERS = "TRWAGMYFPDXBNJZSQVHLCKE"
    # For "12345678Z", number is 12345678. 12345678 % 23 = 17.
    # LOOKUP_LETTERS[17] is 'V'.
    assert is_spain_national_id("12345678V") is True

def test_is_spain_national_id_invalid_wrong_letter():
    """Tests an ID with correct numbers but an incorrect letter."""
    # Based on doctest: is_spain_national_id("12345678x") -> False
    assert is_spain_national_id("12345678x") is False

def test_is_spain_national_id_invalid_wrong_letter_uppercase():
    """Tests an ID with correct numbers but an incorrect uppercase letter."""
    # Based on doctest: is_spain_national_id("12345678I") -> False
    assert is_spain_national_id("12345678I") is False

def test_is_spain_national_id_invalid_too_few_digits():
    """Tests input that is too short (less than 8 digits + letter)."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("12345678")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_too_many_digits():
    """Tests input with too many digits (length > 9 after cleaning)."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456709")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_number_part():
    """Tests input containing non-digit characters in the first 8 positions."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456709") # This case is covered above, testing general failure
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_letter_position():
    """Tests input where the 9th character is a digit."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456789")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_string_input():
    """Tests that a non-string input raises a TypeError."""
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id(12345678)
    assert "Expected string as input, found int" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_is_spain_national_id_type_error():
    """
    Test case to ensure TypeError is raised when input is not a string,
    as per the doctest example: is_spain_national_id(12345678).
    """
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id(12345678)
    assert "Expected string as input, found int" in str(excinfo.value)

def test_is_spain_national_id_valid_case_sensitive():
    """
    Test case to verify the behavior for a valid ID with an uppercase letter,
    matching the doctest: is_spain_national_id("12345678Z") -> True.
    """
    assert is_spain_national_id("12345678Z") is True

def test_is_spain_national_id_valid_case_insensitive():
    """
    Test case to verify case-insensitivity for the letter, matching the doctest:
    is_spain_national_id("12345678z") -> True.
    """
    assert is_spain_national_id("12345678z") is True

def test_is_spain_national_id_valid_with_dash():
    """
    Test case to verify that the dash is correctly handled (removed) and the ID validates,
    matching the doctest: is_spain_national_id("12345678-Z") -> True.
    """
    assert is_spain_national_id("12345678-Z") is True

def test_is_spain_national_id_invalid_wrong_letter():
    """
    Test case to verify that an invalid letter results in False, matching the doctest:
    is_spain_national_id("12345678x") -> False.
    """
    assert is_spain_national_id("12345678x") is False

def test_is_spain_national_id_invalid_wrong_letter_uppercase():
    """
    Test case to verify that an invalid uppercase letter results in False, matching the doctest:
    is_spain_national_id("12345678I") -> False.
    """
    assert is_spain_national_id("12345678I") is False

def test_is_spain_national_id_invalid_too_few_digits():
    """
    Test case to verify that a string with fewer than 8 digits (after cleaning) raises ValueError,
    matching the doctest: is_spain_national_id("123456709") -> ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456709")
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)

def test_is_spain_national_id_invalid_too_many_digits():
    """
    Test case to verify that a string with more than 8 digits (after cleaning) raises ValueError,
    as the length check (len(spanish_id_clean) != 9) should catch this.
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456789Z")
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_number_part():
    """
    Test case to verify that if the first 8 characters (after cleaning) cannot be converted to an integer,
    it raises ValueError, matching the doctest for non-numeric input in the number part.
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("1234Z678Z") # 'Z' is in the first 8 positions
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)