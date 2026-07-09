import pytest
from source_module import is_balanced

def test_is_balanced_empty_string():
    """Tests the is_balanced function with an empty string, which should return True."""
    assert is_balanced("") is True

def test_is_balanced_simple_pairs():
    """Tests basic, correctly balanced bracket sequences."""
    assert is_balanced("()") is True
    assert is_balanced("[]") is True
    assert is_balanced("{}") is True

def test_is_balanced_mixed_simple_pairs():
    """Tests a sequence of different simple pairs."""
    assert is_balanced("()[]{}") is True

def test_is_balanced_nested_pairs():
    """Tests correctly nested structures."""
    assert is_balanced("(())") is True
    assert is_balanced("[[()]]") is True
    assert is_balanced("(()(()))") is True

def test_is_balanced_complex_nesting():
    """Tests a complex, valid sequence."""
    assert is_balanced("([{}])") is True

def test_is_balanced_unbalanced_opening():
    """Tests a sequence that starts with an unmatched closing bracket."""
    assert is_balanced("]") is False

def test_is_balanced_unbalanced_opening_sequence():
    """Tests a sequence with unmatched opening brackets."""
    assert is_balanced("[[") is False

def test_is_balanced_mismatched_order():
    """Tests sequences where brackets are closed in the wrong order."""
    assert is_balanced("([)]") is False
    assert is_balanced("(()[)]") is False

def test_is_balanced_mismatched_content():
    """Tests sequences where content is mixed with brackets, checking for correct pairing."""
    # Based on doctest: "Life is a bowl of cherries." -> True
    assert is_balanced("Life is a bowl of cherries.") is True
    # Based on doctest: "Life is a bowl of che{}ies." -> True
    assert is_balanced("Life is a bowl of che{}ies.") is True
    # Based on doctest: "Life is a bowl of che}{ies." -> False
    assert is_balanced("Life is a bowl of che}{ies.") is False

def test_is_balanced_non_bracket_string():
    """Tests a string containing only non-bracket characters, which should be considered balanced."""
    # Based on doctest: "Life is a bowl of cherries." -> True
    assert is_balanced("Life is a bowl of cherries.") is True

def test_is_balanced_complex_unbalanced():
    """Tests a complex sequence that is invalid."""
    assert is_balanced("(()[)]") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_balanced

def test_is_balanced_empty_string():
    """Test case for an empty string, expected to be True based on doctest."""
    assert is_balanced("") is True

def test_is_balanced_simple_pairs():
    """Test case for simple, correctly matched pairs like '()[]{}'."""
    assert is_balanced("()[]{}") is True

def test_is_balanced_nested_pairs():
    """Test case for deeply nested, correctly matched pairs like '(())'."""
    assert is_balanced("(())") is True

def test_is_balanced_unbalanced_opening():
    """Test case for an unbalanced string starting with an opening bracket, e.g., '[[', expected False."""
    assert is_balanced("[[") is False

def test_is_balanced_mismatched_closing():
    """Test case for a single closing bracket, e.g., ']', expected False."""
    assert is_balanced("]") is False

def test_is_balanced_complex_nesting_valid():
    """Test case for a complex, valid nesting structure like '([{}])'."""
    assert is_balanced("([{}])") is True

def test_is_balanced_complex_nesting_invalid_cross_mismatch():
    """Test case for a complex, invalid nesting structure where brackets cross, e.g., '(()[)]', expected False."""
    assert is_balanced("(()[)]") is False

def test_is_balanced_complex_nesting_invalid_cross_mismatch_2():
    """Test case for another invalid crossing structure, e.g., '([)]', expected False."""
    assert is_balanced("([)]") is False

def test_is_balanced_complex_nesting_valid_with_content():
    """Test case for a string containing non-bracket characters, expected True based on doctest."""
    assert is_balanced("Life is a bowl of cherries.") is True

def test_is_balanced_content_with_partial_match():
    """Test case for content where only part of the string matches a valid structure, e.g., 'Life is a bowl of che{}ies.', expected True."""
    assert is_balanced("Life is a bowl of che{}ies.") is True

def test_is_balanced_content_with_mismatch():
    """Test case for content where a closing brace is misplaced, e.g., 'Life is a bowl of che}{ies.', expected False."""
    assert is_balanced("Life is a bowl of che}{ies.") is False

def test_is_balanced_complex_valid_nested_structure():
    """Test case for a complex valid structure involving nested pairs and sequences, e.g., '[[()]]', expected True."""
    assert is_balanced("[[()]]") is True

def test_is_balanced_complex_valid_deep_nesting():
    """Test case for a deeply nested valid structure, e.g., '(()(()))', expected True."""
    assert is_balanced("(()(()))") is True

# FIX: This test specifically targets the logic path where an opening bracket is pushed to the stack,
# and then a closing bracket is encountered, but the popped opening bracket does not match the current closing symbol.
# This covers the condition: open_to_closed[stack.pop()] != symbol.
def test_is_balanced_mismatched_pair_failure():
    """Test case to explicitly test the failure condition when a closing bracket does not match the top of the stack."""
    # Input: '([)]' -> Stack: ['(', '[']. Next char: ')'. Expected match for ')' is '('. But stack top is '['. Should return False.
    assert is_balanced("([)]") is False

# FIX: This test specifically targets the logic path where the stack is not empty, and a closing bracket is encountered,
# but the stack is empty (which shouldn't happen if the logic is correct, but tests the 'not stack' check implicitly).
# More importantly, it tests the case where a closing bracket appears when the stack is empty, which should fail.
def test_is_balanced_closing_bracket_with_empty_stack():
    """Test case to ensure that encountering a closing bracket when the stack is empty correctly returns False (e.g., input ']')."""
    assert is_balanced("]") is False

# FIX: This test covers the logic path where the loop finishes, but the stack is not empty (unclosed opening brackets).