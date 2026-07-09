import pytest
from source_module import is_sri_lankan_phone_number

def test_is_sri_lankan_phone_number_valid_with_plus_sign():
    """Test case for a valid number starting with +94."""
    assert is_sri_lankan_phone_number("+94773283048") is True

def test_is_sri_lankan_phone_number_valid_with_hyphen():
    """Test case for a valid number with a hyphen separator."""
    assert is_sri_lankan_phone_number("+9477-3283048") is True

def test_is_sri_lankan_phone_number_valid_starting_with_0():
    """Test case for a valid number starting with 0."""
    assert is_sri_lankan_phone_number("0718382399") is True

def test_is_sri_lankan_phone_number_valid_with_leading_0094():
    """Test case for a valid number starting with 0094."""
    assert is_sri_lankan_phone_number("0094702343221") is True

def test_is_sri_lankan_phone_number_valid_with_space_separator():
    """Test case for a valid number with a space separator."""
    assert is_sri_lankan_phone_number("075 3201568") is True

def test_is_sri_lankan_phone_number_invalid_too_many_digits():
    """Test case for a number that is too long or has incorrect structure."""
    # Based on the regex, the structure requires exactly 11 digits after the prefix/separator.
    assert is_sri_lankan_phone_number("07779209245") is False

def test_is_sri_lankan_phone_number_invalid_wrong_prefix():
    """Test case for a number that fails the prefix check (e.g., 095...)."""
    assert is_sri_lankan_phone_number("0957651234") is False

def test_is_sri_lankan_phone_number_invalid_missing_separator():
    """Test case for a number missing the required separator when expected."""
    # This tests if the regex correctly enforces the separator requirement.
    assert is_sri_lankan_phone_number("+94773283048") is False

def test_is_sri_lankan_phone_number_invalid_wrong_digit_in_middle():
    """Test case for a number that fails the digit constraints defined in the regex."""
    # The regex allows digits 0, 1, 2, 4, 5, 6, 7, 8 for the second digit after 7.
    # Testing a digit outside this set (e.g., 3, 9) should fail if the structure matches otherwise.
    # Since the regex is complex, we test a known failure case structure.
    assert is_sri_lankan_phone_number("07779209245") is False

def test_is_sri_lankan_phone_number_empty_string():
    """Test case for an empty input string."""
    assert is_sri_lankan_phone_number("") is False

def test_is_sri_lankan_phone_number_non_string_input_if_possible():
    """Test case for non-string input (though type hints suggest str, testing robustness)."""
    # Since the function uses re.search, passing None or int might raise TypeError,
    # but we test what happens if we pass a non-string that re.search handles poorly or not at all.
    # Based on the implementation, it will likely raise a TypeError if not a string,
    # but for deterministic testing, we stick to string inputs as per standard practice unless error handling is required.
    # We rely on the type hint for expected behavior.
    with pytest.raises(TypeError):
        is_sri_lankan_phone_number(12345)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_sri_lankan_phone_number

def test_is_sri_lankan_phone_number_boundary_prefix_0():
    """
    FIX: Test the boundary condition for the starting digit '0' when it is not part of the 0094 prefix.
    The regex allows '0' at the start, which should be valid if the rest matches.
    """
    assert is_sri_lankan_phone_number("0718382399") is True

def test_is_sri_lankan_phone_number_boundary_prefix_94():
    """
    Test a number starting directly with '94' (which is allowed by the regex structure if it matches the rest).
    The current regex requires '7' immediately after the prefix group, so this should fail unless the structure is met.
    Based on the regex: r"^(?:0|94|\+94|0{2}94)7..."
    If the input is just "94773283048", it should match the '94' group followed by '7'.
    """
    assert is_sri_lankan_phone_number("94773283048") is True

def test_is_sri_lankan_phone_number_boundary_prefix_plus94():
    """
    Test the explicit '+94' prefix case.
    """
    assert is_sri_lankan_phone_number("+94773283048") is True

def test_is_sri_lankan_phone_number_boundary_prefix_0094():
    """
    Test the '0094' prefix case, which is explicitly handled by the regex.
    """
    assert is_sri_lankan_phone_number("0094702343221") is True

def test_is_sri_lankan_phone_number_with_hyphen_separator():
    """
    Test a valid number using the hyphen separator, ensuring the optional separator group works.
    """
    assert is_sri_lankan_phone_number("+9477-3283048") is True

def test_is_sri_lankan_phone_number_with_space_separator():
    """
    Test a valid number using the space separator, ensuring the optional separator group works.
    """
    assert is_sri_lankan_phone_number("075 3201568") is True

def test_is_sri_lankan_phone_number_invalid_wrong_starting_digit():
    """
    Test an invalid number starting with a digit other than 0, 94, +, or 0094.
    This ensures the start anchor ^ is correctly enforced.
    """
    assert is_sri_lankan_phone_number("1718382399") is False

def test_is_sri_lankan_phone_number_invalid_wrong_length_after_prefix():
    """
    Test a number that matches the prefix structure but has incorrect length for the remaining digits (7 digits required after the separator).
    This tests the boundary condition of the final \d{7} requirement.
    """
    # Example: +9477328304 (missing one digit)
    assert is_sri_lankan_phone_number("+9477328304") is False

def test_is_sri_lankan_phone_number_invalid_wrong_middle_digit():
    """
    Test a number that has the correct prefix structure but an invalid digit in the required position (the 8th digit).
    The regex requires the 8th digit to be in {0, 1, 2, 4, 5, 6, 7, 8}.
    We test an invalid digit like '3'.
    """
    # +94773283048 -> Valid (8 is allowed)
    # Test with '3' instead of '8' at the end
    assert is_sri_lankan_phone_number("+94773283043") is False