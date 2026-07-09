import pytest
from source_module import lower


def test_lower_all_lowercase_input():
    """Tests a string that is already lowercase."""
    assert lower("wow") == 'wow'

def test_lower_mixed_case_input():
    """Tests a string with mixed upper and lower case letters."""
    assert lower("HellZo") == 'hellzo'

def test_lower_all_uppercase_input():
    """Tests a string that is entirely uppercase."""
    assert lower("WHAT") == 'what'

def test_lower_mixed_case_with_symbols():
    """Tests a string containing letters and non-alphabetic characters."""
    assert lower("wh[]32") == 'wh[]32'

def test_lower_mixed_case_boundary():
    """Tests a string with mixed case where only some letters are capitalized."""
    assert lower("whAT") == 'what'

def test_lower_empty_string():
    """Tests the behavior with an empty input string."""
    assert lower("") == ""

def test_lower_string_with_numbers_and_symbols():
    """Tests a string containing numbers and symbols that should remain unchanged."""
    assert lower("Test123!@#") == "test123!@#"

def test_lower_string_with_only_non_letters():
    """Tests a string containing only characters that are not uppercase letters."""
    assert lower("123!@#") == "123!@#"

def test_lower_string_with_only_uppercase_letters():
    """Tests a string containing only uppercase letters."""
    assert lower("ABCDEF") == "abcdef"

def test_lower_string_with_mixed_case_and_symbols():
    """Tests a complex mix of cases, symbols, and numbers."""
    assert lower("HeLlO WOrLd 123!") == "hello world 123!"