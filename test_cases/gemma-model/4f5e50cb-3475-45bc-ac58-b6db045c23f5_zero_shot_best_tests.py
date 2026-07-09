import pytest
from source_module import is_balanced

def test_is_balanced_empty_string():
    """Test case for an empty string, which should be balanced."""
    assert is_balanced("") is True

def test_is_balanced_simple_pairs():
    """Test cases for simple, correctly nested pairs."""
    assert is_balanced("()") is True
    assert is_balanced("[]") is True
    assert is_balanced("{}") is True

def test_is_balanced_multiple_pairs():
    """Test case for a sequence of multiple correctly nested pairs."""
    assert is_balanced("()[]{}") is True

def test_is_balanced_nested_pairs():
    """Test case for deeply nested pairs."""
    assert is_balanced("(())") is True
    assert is_balanced("[[()]]") is True
    assert is_balanced("(()(()))") is True

def test_is_balanced_complex_valid_nesting():
    """Test case for a complex, validly nested structure."""
    assert is_balanced("([{}])") is True

def test_is_balanced_invalid_unmatched_closing():
    """Test case where a closing bracket appears without a matching open bracket."""
    assert is_balanced("]") is False

def test_is_balanced_unmatched_opening():
    """Test case where the string ends with unclosed opening brackets."""
    assert is_balanced("[[") is False

def test_is_balanced_mismatched_order_inner():
    """Test case for mismatched order inside the sequence."""
    assert is_balanced("([)]") is False

def test_is_balanced_mismatched_order_outer():
    """Test case for mismatched order where outer structure is invalid."""
    assert is_balanced("(()[)]") is False

def test_is_balanced_invalid_sequence_start():
    """Test case for an invalid sequence starting with a closing bracket."""
    assert is_balanced("]()") is False

def test_is_balanced_complex_invalid_nesting():
    """Test case for a complex invalid structure."""
    assert is_balanced("(()[)]") is False

def test_is_balanced_non_bracket_string_valid():
    """Test case where the string contains non-bracket characters but is otherwise balanced (as per doctest)."""
    assert is_balanced("Life is a bowl of cherries.") is True

def test_is_balanced_non_bracket_string_with_valid_pair():
    """Test case where the string contains a valid pair embedded."""
    assert is_balanced("Life is a bowl of che{}ies.") is True

def test_is_balanced_non_bracket_string_with_invalid_pair():
    """Test case where the string contains a mismatched bracket sequence."""
    assert is_balanced("Life is a bowl of che}{ies.") is False

def test_is_balanced_complex_mixed_valid():
    """Test case combining various valid structures."""
    assert is_balanced("()()[()]") is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_balanced

def test_is_balanced_mismatched_opening_and_closing():
    """
    FIX: This test case is designed to explicitly test the logic where a closing bracket
    is encountered that does not match the top of the stack, ensuring the failure path
    in the loop is covered.
    """
    # Test case: "([)]" should be False
    assert is_balanced("([)]") is False

def test_is_balanced_unmatched_closing_bracket():
    """
    FIX: This test case tests the scenario where a closing bracket appears when the stack is empty,
    which should immediately return False.
    """
    # Test case: "]" should be False
    assert is_balanced("]") is False

def test_is_balanced_unmatched_opening_bracket():
    """
    FIX: This test case tests the scenario where the string ends with unclosed opening brackets,
    ensuring the final check `return not stack` correctly returns False.
    """
    # Test case: "[[ " should be False (based on docstring example "[[" -> False)
    assert is_balanced("[[") is False

def test_is_balanced_complex_mismatch_failure():
    """
    FIX: This test case tests a complex string that involves nesting and a mismatch,
    ensuring the stack logic correctly identifies the error mid-string.
    """
    # Test case: "(()[)]" should be False
    assert is_balanced("(()[)]") is False

def test_is_balanced_complex_valid_nesting_with_mixed_types():
    """
    FIX: This test case ensures complex valid nesting involving all bracket types works correctly.
    """
    # Test case: "([{}])" should be True
    assert is_balanced("([{}])") is True

def test_is_balanced_complex_valid_nesting_with_multiple_pairs():
    """
    FIX: This test case ensures a sequence of multiple valid, concatenated pairs works correctly.
    """
    # Test case: "()[]{} " should be True
    assert is_balanced("()[]{}") is True

def test_is_balanced_complex_valid_nesting_deep_nesting():
    """
    FIX: This test case tests deep nesting to ensure the stack handles depth correctly.
    """
    # Test case: "(()(()))" should be True
    assert is_balanced("(()(()))") is True

def test_is_balanced_life_is_a_bowl_of_cherries():
    """
    FIX: This test case verifies the handling of non-bracket characters, ensuring they are ignored
    and the structure remains balanced.
    """
    # Test case: "Life is a bowl of cherries." should be True
    assert is_balanced("Life is a bowl of cherries.") is True

def test_is_balanced_life_with_mismatched_closing_brace():
    """
    FIX: This test case specifically targets the failure condition involving mixed bracket types
    and non-bracket text, checking the specific failure case from the docstring.
    """
    # Test case: "Life is a bowl of che}{ies." should be False
    assert is_balanced("Life is a bowl of che}{ies.") is False

def test_is_balanced_empty_string():
    """
    FIX: Explicitly testing the base case for an empty string, which should return True.
    """
    # Test case: "" should be True
    assert is_balanced("") is True