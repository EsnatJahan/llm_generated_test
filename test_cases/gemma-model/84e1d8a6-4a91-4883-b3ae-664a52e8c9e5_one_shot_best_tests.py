import pytest
from source_module import is_spain_national_id

def test_is_spain_national_id_valid_case_sensitive():
    """Tests a valid ID with an uppercase letter."""
    assert is_spain_national_id("12345678Z") is True

def test_is_spain_national_id_valid_case_insensitive():
    """Tests a valid ID with a lowercase letter (case-insensitive check)."""
    assert is_spain_national_id("12345678z") is True

def test_is_spain_national_id_valid_with_dash():
    """Tests a valid ID containing a dash."""
    assert is_spain_national_id("12345678-Z") is True

def test_is_spain_national_id_invalid_letter():
    """Tests an ID with a letter that is not in the lookup sequence."""
    # Based on the logic, if the letter is not in LOOKUP_LETTERS[number % 23], it should be False.
    # Using "12345678x" as per documentation.
    assert is_spain_national_id("12345678x") is False

def test_is_spain_national_id_invalid_letter_uppercase():
    """Tests an ID with an uppercase letter that is not in the lookup sequence."""
    # Using "12345678I" as per documentation.
    assert is_spain_national_id("12345678I") is False

def test_is_spain_national_id_invalid_length_too_short():
    """Tests input that is too short (only 8 digits)."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("12345678")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_length_too_long():
    """Tests input that is too long (more than 9 characters after cleaning)."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("12345678Z_extra")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_string_input_int():
    """Tests input when the type is an integer, expecting TypeError."""
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id(12345678)
    assert "Expected string as input, found int" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_string_input_list():
    """Tests input when the type is a list, expecting TypeError."""
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id([12345678, 'A'])
    assert "Expected string as input, found list" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_string_input_none():
    """Tests input when the type is None, expecting TypeError."""
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id(None)
    assert "Expected string as input, found NoneType" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_number_part():
    """Tests input where the first 8 characters are not all digits."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("1234567A Z")
    assert "Input must be a string of 8 numbers plus letter" in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_number_part_too_short():
    """Tests input where the number part is too short (e.g., 7 digits)."""
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("1234567")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_is_spain_national_id_type_error():
    """
    Test case to ensure TypeError is raised when input is not a string,
    as per the doctest example: is_spain_national_id(12345678)
    """
    with pytest.raises(TypeError) as excinfo:
        is_spain_national_id(12345678)
    assert "Expected string as input, found int" in str(excinfo.value)

def test_is_spain_national_id_valid_case_sensitive():
    """
    Test case to verify the behavior for a valid ID with an uppercase letter,
    matching the doctest: is_spain_national_id("12345678Z") -> True
    """
    assert is_spain_national_id("12345678Z") is True

def test_is_spain_national_id_valid_case_insensitive():
    """
    Test case to verify case-insensitivity for the letter, matching the doctest:
    is_spain_national_id("12345678z") -> True
    """
    assert is_spain_national_id("12345678z") is True

def test_is_spain_national_id_valid_with_dash():
    """
    Test case to verify that dashes are correctly stripped and the ID is validated,
    matching the doctest: is_spain_national_id("12345678-Z") -> True
    """
    assert is_spain_national_id("12345678-Z") is True

def test_is_spain_national_id_invalid_letter():
    """
    Test case to verify that an invalid letter results in False, matching the doctest:
    is_spain_national_id("12345678x") -> False
    """
    assert is_spain_national_id("12345678x") is False

def test_is_spain_national_id_invalid_letter_uppercase():
    """
    Test case to verify that an invalid uppercase letter results in False, matching the doctest:
    is_spain_national_id("12345678I") -> False
    """
    assert is_spain_national_id("12345678I") is False

def test_is_spain_national_id_invalid_length_too_short():
    """
    Test case to verify ValueError is raised if the cleaned string length is not 9,
    matching the doctest: is_spain_national_id("12345678") -> ValueError
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("12345678")
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)

def test_is_spain_national_id_invalid_length_too_long():
    """
    Test case to verify ValueError is raised if the cleaned string length is not 9,
    matching the doctest: is_spain_national_id("12345678Zz") -> ValueError
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("12345678Zz")
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)

def test_is_spain_national_id_invalid_non_digit_in_number_part():
    """
    Test case to verify ValueError is raised if the first 8 characters cannot be converted to an integer,
    matching the doctest: is_spain_national_id("123456709") -> ValueError
    """
    with pytest.raises(ValueError) as excinfo:
        is_spain_national_id("123456709")
    assert NUMBERS_PLUS_LETTER in str(excinfo.value)