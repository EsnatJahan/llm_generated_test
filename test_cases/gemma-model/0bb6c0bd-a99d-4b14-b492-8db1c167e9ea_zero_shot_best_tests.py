import pytest
from source_module import is_valid

def test_valid_simple_pairs():
    """Test case for simple valid pairs like '()[]{}'."""
    assert is_valid("()[]{}") is True

def test_valid_nested_pairs():
    """Test case for valid nested structures."""
    assert is_valid("([])") is True
    assert is_valid("{[()]}") is True

def test_valid_single_pair():
    """Test case for a single valid pair."""
    assert is_valid("()") is True
    assert is_valid("[") is False  # Should fail as it's unmatched

def test_invalid_unmatched_opening():
    """Test case for a string with unmatched opening brackets."""
    assert is_valid("(((") is False
    assert is_valid("{[") is False

def test_invalid_unmatched_closing():
    """Test case for a string with unmatched closing brackets."""
    assert is_valid("))}") is False
    assert is_valid("]}") is False

def test_invalid_incorrect_order_1():
    """Test case for incorrect closing order (e.g., '([)]')."""
    assert is_valid("([)]") is False

def test_invalid_incorrect_order_2():
    """Test case for incorrect closing order (e.g., '(]')."""
    assert is_valid("(]") is False

def test_invalid_mismatched_types():
    """Test case for mismatched types where a closing bracket doesn't match the last opened."""
    assert is_valid("{]") is False
    assert is_valid("([)]") is False

def test_invalid_complex_mismatch():
    """Test case for a complex invalid sequence."""
    assert is_valid("{[)]}") is False

def test_empty_string():
    """Test case for an empty input string, which should be valid."""
    assert is_valid("") is True

def test_string_with_mixed_valid_and_invalid():
    """Test case for a string containing both valid and invalid sequences."""
    assert is_valid("()([)]{}") is False
    assert is_valid("()[]{}[]") is True