import pytest
from source_module import is_valid

def test_is_valid_empty_string():
    """Test case for an empty input string, which should be valid."""
    assert is_valid("") is True

def test_is_valid_simple_valid_pairs():
    """Test case for simple valid pairs like '()[]{}'."""
    assert is_valid("()[]{}") is True

def test_is_valid_correct_order_nested():
    """Test case for correctly nested brackets."""
    assert is_valid("([])") is True
    assert is_valid("{[()]}") is True

def test_is_valid_complex_valid_sequence():
    """Test case for a complex but valid sequence."""
    assert is_valid("({[()]} )") is True

def test_is_valid_simple_invalid_mismatched_closing():
    """Test case for mismatched closing brackets (e.g., starting with a closing bracket)."""
    assert is_valid("}") is False
    assert is_valid("]") is False

def test_is_valid_incorrect_order_mismatch():
    """Test case for incorrect order where a closing bracket doesn't match the top of the stack."""
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[}") is False

def test_is_valid_unclosed_opening_brackets():
    """Test case where opening brackets remain unclosed at the end."""
    assert is_valid("({[") is False
    assert is_valid("([") is False

def test_is_valid_unmatched_closing_brackets():
    """Test case where closing brackets appear without corresponding opening brackets."""
    assert is_valid("]}") is False
    assert is_valid("}{") is False

def test_is_valid_mixed_valid_and_invalid():
    """Test case mixing valid and invalid sequences."""
    assert is_valid("([)]}") is False
    assert is_valid("()][") is False
    assert is_valid("{[}]") is False