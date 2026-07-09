import pytest
from source_module import indian_phone_validator

def test_indian_phone_validator_true_cases():
    """Test cases that should return True based on documentation examples."""
    # Based on doctest: indian_phone_validator("+919876543210") == True
    assert indian_phone_validator("+919876543210") is True
    
    # Based on doctest: indian_phone_validator("919876543218") == True
    assert indian_phone_validator("919876543218") is True
    
    # Based on doctest: indian_phone_validator("+91-9876543218") == True
    assert indian_phone_validator("+91-9876543218") is True

def test_indian_phone_validator_false_cases():
    """Test cases that should return False based on documentation examples."""
    # Based on doctest: indian_phone_validator("+91123456789") == False
    assert indian_phone_validator("+91123456789") is False
    
    # Based on doctest: indian_phone_validator("01234567896") == False
    assert indian_phone_validator("01234567896") is False
    
    # Based on doctest: indian_phone_validator("+91-1234567899") == False
    assert indian_phone_validator("+91-1234567899") is False

def test_indian_phone_validator_edge_cases_prefixing():
    """Test cases involving optional '+' and optional '-' separators."""
    # Test case derived from doctest: +91 followed immediately by 10 digits
    assert indian_phone_validator("+91123456789") is False
    
    # Test case derived from doctest: +91 followed by a hyphen and 10 digits
    assert indian_phone_validator("+91-1234567899") is False
    
    # Test case derived from doctest: +91 followed by a hyphen and 10 digits (True case)
    assert indian_phone_validator("+91-9876543218") is True

    # Test case with space separator (allowed by regex: [\-\s]?)
    assert indian_phone_validator("+91 9876543210") is True
    
    # Test case with no prefix, starting with 91
    assert indian_phone_validator("919876543218") is True

def test_indian_phone_validator_invalid_lengths_and_formats():
    """Test cases that should fail due to incorrect length or structure."""
    # Too short
    assert indian_phone_validator("91987654321") is False
    
    # Too long (11 digits after 91 prefix)
    assert indian_phone_validator("+9198765432189") is False
    
    # Missing country code prefix entirely
    assert indian_phone_validator("1234567890") is False
    
    # Invalid characters
    assert indian_phone_validator("+9112345678A") is False
    assert indian_phone_validator("abc987654321") is False

def test_indian_phone_validator_zero_prefix():
    """Test cases starting with '0' which should generally fail based on regex structure."""
    # Based on doctest: indian_phone_validator("01234567896") == False
    assert indian_phone_validator("01234567896") is False
    
    # Test case with '0' prefix but valid structure otherwise (should fail due to regex structure)
    assert indian_phone_validator("09876543210") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import indian_phone_validator

def test_indian_phone_validator_zero_prefix():
    # FIX: The previous test failed. The regex `^(\+91[\-\s]?)?[0]?(91)?[789]\d{9}$` allows an optional leading '0' or '91'.
    # The docstring shows "01234567896" is False.
    assert indian_phone_validator("01234567896") is False

def test_indian_phone_validator_with_plus_and_no_separator():
    # This tests the positive case from the docstring: "+919876543210" -> True
    assert indian_phone_validator("+919876543210") is True

def test_indian_phone_validator_with_plus_and_hyphen():
    # This tests the positive case from the docstring: "+91-9876543218" -> True
    assert indian_phone_validator("+91-9876543218") is True

def test_indian_phone_validator_with_plus_and_space():
    # Test case for optional space separator: "+91 9876543210" should be True based on regex allowing [\-\s]?
    assert indian_phone_validator("+91 9876543210") is True

def test_indian_phone_validator_invalid_length_too_short():
    # Test case: Too short, should fail.
    assert indian_phone_validator("+9112345678") is False

def test_indian_phone_validator_invalid_length_too_long():
    # Test case: Too long, should fail.
    assert indian_phone_validator("+911234567890") is False

def test_indian_phone_validator_missing_country_code():
    # Test case: Missing country code entirely. Should fail.
    assert indian_phone_validator("1234567890") is False

def test_indian_phone_validator_wrong_country_code():
    # Test case: Wrong country code prefix. Should fail.
    assert indian_phone_validator("+888123456789") is False

def test_indian_phone_validator_with_extra_characters():
    # Test case: Contains extra characters that should invalidate the match.
    assert indian_phone_validator("+91123456789a") is False

def test_indian_phone_validator_only_digits_no_prefix():
    # Test case: Only 10 digits, no country code prefix. Should fail based on regex structure requiring 91 or 789.
    assert indian_phone_validator("1234567890") is False

def test_indian_phone_validator_with_only_91_prefix_and_wrong_length():
    # Test case: Starts with 91 but length is wrong (e.g., 10 digits after 91).
    assert indian_phone_validator("+911234567890") is False