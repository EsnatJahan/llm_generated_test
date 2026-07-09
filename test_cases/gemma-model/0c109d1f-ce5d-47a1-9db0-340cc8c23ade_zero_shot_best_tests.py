import pytest
from source_module import lower

def test_lower_already_lowercase():
    """Test case where the input string is already entirely lowercase."""
    assert lower("wow") == 'wow'

def test_lower_mixed_case_with_lowercase_and_symbols():
    """Test case with mixed case, lowercase letters, and symbols."""
    assert lower("HellZo") == 'hellzo'

def test_lower_all_uppercase():
    """Test case where the input string is entirely uppercase."""
    assert lower("WHAT") == 'what'

def test_lower_mixed_case_with_symbols_and_numbers():
    """Test case including symbols and numbers which should remain unchanged."""
    assert lower("wh[]32") == 'wh[]32'

def test_lower_mixed_case_with_mixed_characters():
    """Test case with mixed case letters and other characters."""
    assert lower("whAT") == 'what'

def test_lower_empty_string():
    """Test case for an empty input string."""
    assert lower("") == ""

def test_lower_string_with_only_symbols():
    """Test case for a string containing only non-alphabetic characters."""
    assert lower("!@#$%^&*()") == "!@#$%^&*()"

def test_lower_string_with_numbers_and_symbols():
    """Test case for a string containing numbers and symbols."""
    assert lower("Test123!@#") == "test123!@#"

def test_lower_string_with_boundary_uppercase():
    """Test case testing the conversion of a single uppercase letter."""
    assert lower("A") == "a"

def test_lower_string_with_boundary_lowercase():
    """Test case testing a single lowercase letter."""
    assert lower("a") == "a"

def test_lower_string_with_mixed_boundary_case():
    """Test case testing a string with mixed boundary cases."""
    assert lower("aB") == "ab"