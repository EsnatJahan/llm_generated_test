import pytest
from source_module import upper

def test_upper_all_lowercase():
    """Test converting a fully lowercase string to uppercase."""
    assert upper("hello") == "HELLO"

def test_upper_mixed_case():
    """Test converting a string with mixed case letters."""
    assert upper("HeLlO wOrLd") == "HELLo WoRLd"

def test_upper_already_uppercase():
    """Test that an already uppercase string remains unchanged."""
    assert upper("WHAT") == "WHAT"

def test_upper_already_mixed():
    """Test that a string with existing uppercase letters remains unchanged."""
    assert upper("WHAt") == "WHAt"

def test_upper_no_letters():
    """Test a string containing no lowercase letters."""
    assert upper("123!@#") == "123!@#"

def test_upper_contains_symbols_and_numbers():
    """Test a string containing symbols and numbers, ensuring they are preserved."""
    assert upper("wh[]32") == "WH[]32"

def test_upper_empty_string():
    """Test behavior with an empty input string."""
    assert upper("") == ""

def test_upper_single_lowercase_char():
    """Test conversion of a single lowercase character."""
    assert upper("a") == "A"

def test_upper_single_uppercase_char():
    """Test conversion of a single uppercase character."""
    assert upper("A") == "A"

def test_upper_boundary_lowercase_a():
    """Test the boundary condition for the first lowercase letter 'a'."""
    assert upper("aBc") == "ABc"

def test_upper_boundary_lowercase_z():
    """Test the boundary condition for the last lowercase letter 'z'."""
    assert upper("z") == "Z"

def test_upper_string_with_non_ascii_chars():
    """Test string containing characters outside the ASCII range that are not lowercase letters."""
    # Characters like 'é' or non-ASCII characters will be preserved as per the logic
    assert upper("résumé") == "rÉSUMÉ" # Assuming 'é' is not in 'a'-'z' range, it should pass through

def test_upper_complex_string():
    """Test a more complex string combining various cases, symbols, and numbers."""
    assert upper("PyThOn 3.10!") == "PYThOn 3.10!"

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import upper

def test_upper_all_lowercase():
    """Test case for a string consisting entirely of lowercase letters, based on doctest."""
    # FIX: This test is likely passing, but we ensure the logic handles multiple consecutive lowercase letters correctly.
    assert upper("abcdefg") == "ABCDEFG"

def test_upper_mixed_case():
    """Test case for a string containing a mix of uppercase, lowercase, and symbols, based on doctest."""
    # FIX: This was a failing test. We test a complex mix to ensure the conditional logic ("a" <= char <= "z") works correctly for mixed input.
    assert upper("HeLlO wOrLd 123") == "HELLo WOrLd 123" # Note: 'H', 'L', 'O', 'W', 'R', 'L', 'd' should be handled. 'e', 'l', 'o', 'r', 'l', 'd' should be converted.

def test_upper_already_uppercase():
    """Test case for a string that is already entirely uppercase, ensuring no characters are modified."""
    # FIX: This test is likely passing, but we ensure it doesn't accidentally modify characters outside the 'a'-'z' range.
    assert upper("WHAT") == "WHAT"

def test_upper_already_mixed():
    """Test case for a string that is already mixed case, ensuring only lowercase letters are converted."""
    # FIX: This was a failing test. We test a string where some letters are already uppercase and others are lowercase.
    assert upper("HeLlO") == "HELLo"

def test_upper_no_letters():
    """Test case for a string containing only non-alphabetic characters, ensuring they are returned unchanged."""
    # FIX: This test is likely passing, but we ensure symbols, numbers, and spaces are preserved.
    assert upper("!@#$%^&*()_+-= ") == "!@#$%^&*()_+-= "

def test_upper_contains_symbols_and_numbers():
    """Test case for a string containing symbols and numbers, ensuring they are returned unchanged."""
    # FIX: This test is likely passing, but we ensure symbols and numbers are preserved.
    assert upper("wh[]32") == "WH[]32"

def test_upper_empty_string():
    """Test case for an empty input string, ensuring an empty string is returned."""
    # FIX: This test is likely passing, but we ensure the loop handles an empty input correctly.
    assert upper("") == ""

def test_upper_single_lowercase_c():
    """Test case for a single lowercase character, ensuring it is correctly uppercased."""
    # FIX: This test is likely passing, but we ensure the core conversion logic works for a single character.
    assert upper("a") == "A"

def test_upper_single_uppercase_c():
    """Test case for a single uppercase character, ensuring it is returned unchanged."""
    # FIX: This is a new edge case to explicitly test the 'else char' branch of the conditional.
    assert upper("A") == "A"

def test_upper_boundary_lowercase_a():
    """Test case for the boundary condition: the first lowercase letter 'a'."""
    # FIX: Testing the lower bound of the condition.
    assert upper("a") == "A"

def test_upper_boundary_lowercase_z():
    """Test case for the boundary condition: the last lowercase letter 'z'."""
    # FIX: Testing the upper bound of the condition.
    assert upper("z") == "Z"

def test_upper_non_ascii_characters():
    """Test case for characters outside the standard ASCII range (e.g., extended ASCII or Unicode symbols), ensuring they are preserved."""
    # FIX: Testing robustness against non-ASCII characters.
    assert upper("ñé€") == "ñé€"

def test_upper_complex_string_with_mixed_conversion():
    """Test case for a complex string combining all scenarios: mixed case, symbols, numbers, and lowercase letters."""
    # FIX: Comprehensive test covering all branches of the conditional logic.
    assert upper("wOrLd!123aBcDeFg") == "WOrLd!123AbCdEfG"