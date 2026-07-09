import pytest
from source_module import upper

def test_upper_simple_lowercase():
    """Test converting a simple lowercase word to uppercase."""
    assert upper("wow") == 'WOW'

def test_upper_mixed_case():
    """Test converting a mixed-case string to uppercase."""
    assert upper("Hello") == 'HELLO'

def test_upper_already_uppercase():
    """Test that an already uppercase string remains unchanged."""
    assert upper("WHAT") == 'WHAT'

def test_upper_no_lowercase():
    """Test a string containing no lowercase letters remains unchanged."""
    assert upper("WHAT123!@#") == "WHAT123!@#"

def test_upper_with_symbols_and_numbers():
    """Test that symbols and numbers are preserved correctly."""
    assert upper("wh[]32") == 'WH[]32'

def test_upper_empty_string():
    """Test handling of an empty input string."""
    assert upper("") == ""

def test_upper_all_lowercase():
    """Test converting a string consisting only of lowercase letters."""
    assert upper("abcdefg") == "ABCDEFG"

def test_upper_boundary_lowercase_a_z():
    """Test the boundary condition for lowercase letters (a and z)."""
    assert upper("az") == "AZ"

def test_upper_boundary_uppercase_A_Z():
    """Test the boundary condition for uppercase letters (A and Z) which should be ignored."""
    assert upper("AZ") == "AZ"

def test_upper_with_unicode_like_symbols():
    """Test behavior with characters outside the basic ASCII range that are not lowercase letters."""
    # Testing a character that is not a lowercase ASCII letter
    assert upper("a!b@c") == "A!B@C"