import pytest
from source_module import indian_phone_validator

def test_indian_phone_validator_known_true_cases():
    """Test cases that are expected to return True based on documentation."""
    assert indian_phone_validator("+919876543210") is True
    assert indian_phone_validator("919876543218") is True
    assert indian_phone_validator("+91-9876543218") is True

def test_indian_phone_validator_known_false_cases():
    """Test cases that are expected to return False based on documentation."""
    assert indian_phone_validator("+91123456789") is False
    assert indian_phone_validator("01234567896") is False
    assert indian_phone_validator("+91-1234567899") is False

def test_indian_phone_validator_edge_case_prefix_plus91_no_separator():
    """Test case with +91 prefix and no separator."""
    # Based on regex: r"^(\+91[\-\s]?)?[0]?(91)?[789]\d{9}$"
    # "+919876543210" is True.
    assert indian_phone_validator("+919876543210") is True

def test_indian_phone_validator_edge_case_prefix_plus91_with_space():
    """Test case with +91 prefix and space separator."""
    # The regex allows [\-\s]? after +91
    assert indian_phone_validator("+91 9876543210") is True

def test_indian_phone_validator_edge_case_prefix_with_hyphen():
    """Test case with +91 prefix and hyphen separator."""
    # The regex allows [\-\s]? after +91
    assert indian_phone_validator("+91-9876543218") is True

def test_indian_phone_validator_invalid_length_too_short():
    """Test case with a string that is too short to match the pattern."""
    assert indian_phone_validator("91987654321") is False

def test_indian_phone_validator_invalid_prefix():
    """Test case with an invalid country code prefix."""
    assert indian_phone_validator("+929876543210") is False

def test_indian_phone_validator_invalid_characters():
    """Test case with invalid characters that should fail validation."""
    assert indian_phone_validator("+9112345678A") is False
    assert indian_phone_validator("abc123456789") is False

def test_indian_phone_validator_starts_with_zero_but_not_valid():
    """Test case starting with 0 that should fail (e.g., "01234567896")."""
    assert indian_phone_validator("01234567896") is False

def test_indian_phone_validator_only_digits_no_prefix():
    """Test case with only 10 digits without any country code prefix."""
    # The regex requires either (\+91...) or (91) or (789) at the start.
    assert indian_phone_validator("919876543218") is True
    assert indian_phone_validator("1234567890") is False