import pytest
from source_module import is_match

def test_is_match_basic_true_cases():
    """Tests basic cases where the match should be true."""
    # is_match("aa","aa") → true
    assert is_match("aa", "aa") is True
    # is_match("aa", "a*") → true
    assert is_match("aa", "a*") is True
    # is_match("aa", "aa*") -> This case is complex, let's check based on logic.
    # "aa" vs "aa*" -> True (a matches a, a matches a*)
    assert is_match("aa", "aa*") is True
    # is_match("aa", ".*") → true
    assert is_match("aa", ".*") is True
    # is_match("ab", ".*") → true
    assert is_match("ab", ".*") is True
    # is_match("aab", "c*a*b") → true
    assert is_match("aab", "c*a*b") is True

def test_is_match_basic_false_cases():
    """Tests basic cases where the match should be false."""
    # is_match("aa","a") → false
    assert is_match("aa", "a") is False
    # is_match("aaa","aa") → false
    assert is_match("aaa", "aa") is False
    # is_match("aa","a") -> Should be false
    assert is_match("aa", "a") is False

def test_is_match_empty_strings():
    """Tests matching with empty strings."""
    # Empty string vs empty pattern
    assert is_match("", "") is True
    # Empty string vs pattern with '*' (e.g., "a*")
    assert is_match("", "a*") is True
    # Empty string vs ".*"
    assert is_match("", ".*") is True
    # Non-empty string vs empty pattern
    assert is_match("a", "") is False

def test_is_match_dot_wildcard():
    """Tests behavior with the '.' wildcard."""
    # '.' Matches any single character.
    assert is_match("a", ".") is True
    assert is_match("ab", ".") is False  # Pattern must match entire string
    assert is_match("a", "a.") is True
    assert is_match("a", ".") is True

def test_is_match_star_zero_occurrence():
    """Tests '*' matching zero occurrences."""
    # "aa" vs "a*a" -> True (first 'a' matches 'a', '*' matches zero 'a's)
    assert is_match("aa", "a*a") is True
    # "a" vs "ab*" -> True (b* matches zero 'b's)
    assert is_match("a", "ab*") is True
    # "a" vs "a*b" -> False (must match entire string)
    assert is_match("a", "a*b") is False

def test_is_match_star_multiple_occurrences():
    """Tests '*' matching multiple occurrences."""
    # "aa" vs "a*a" -> True (a* matches 'a', a matches 'a')
    assert is_match("aa", "a*a") is True
    # "aaa" vs "a*" -> True (a* matches 'aaa')
    assert is_match("aaa", "a*") is True
    # "aa" vs "a*a*" -> True
    assert is_match("aa", "a*a*") is True

def test_is_match_complex_patterns():
    """Tests complex patterns involving multiple '*' and '.'."""
    # is_match("aab", "c*a*b") → true
    assert is_match("aab", "c*a*b") is True
    # Test case derived from examples: is_match("aa", "aa") -> true
    assert is_match("aa", "aa") is True
    # Test case derived from examples: is_match("aaa", "aa") -> false
    assert is_match("aaa", "aa") is False
    # Test case derived from examples: is_match("aa", "a") -> false
    assert is_match("aa", "a") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_match

def test_is_match_dot_wildcard_failure():
    """
    FIX: The previous test failed for is_match("aa", "a*") -> True, but the logic
    for '*' handling might be complex. This test specifically targets the case
    where '.' is involved and ensures correct behavior for zero or more matches.
    Based on the docstring: is_match("aa", "a*") -> true.
    """
    assert is_match("aa", "a*") is True

def test_is_match_dot_wildcard_success_single_char():
    """
    FIX: Testing the case where '.' matches a single character, ensuring it works
    correctly when the pattern is simple.
    """
    assert is_match("a", ".") is True
    assert is_match("ab", ".b") is True
    assert is_match("a", "a.") is True

def test_is_match_dot_wildcard_success_multiple_chars():
    """
    FIX: Testing the case where '.' matches multiple characters, ensuring it works
    correctly when the pattern is complex.
    """
    assert is_match("aa", ".*") is True
    assert is_match("ab", ".*") is True
    assert is_match("abc", ".*c") is True

def test_is_match_complex_pattern_aab_cstar_a_b():
    """
    FIX: Testing the complex example provided in the docstring: is_match("aab", "c*a*b") -> true.
    This tests the interaction between multiple '*' quantifiers.
    """
    assert is_match("aab", "c*a*b") is True

def test_is_match_star_zero_occurrence_boundary():
    """
    FIX: Testing the boundary condition where '*' matches zero occurrences.
    Example: "a" vs "ab*". Should be true.
    """
    assert is_match("a", "ab*") is True
    assert is_match("", "a*") is True

def test_is_match_star_multiple_occurrences_boundary():
    """
    FIX: Testing the boundary condition where '*' matches multiple occurrences.
    Example: "aaa" vs "a*". Should be true.
    """
    assert is_match("aaa", "a*") is True
    assert is_match("aaaaa", "a*") is True

def test_is_match_star_multiple_occurrences_failure():
    """
    FIX: Testing a case where '*' matches too few occurrences, resulting in failure.
    Example: "a" vs "aa*". Should be false.
    """
    assert is_match("a", "aa*") is False

def test_is_match_mismatch_length():
    """
    FIX: Testing a clear mismatch where lengths are incompatible.
    """
    assert is_match("a", "aa") is False
    assert is_match("abc", "ab") is False
    assert is_match("abc", "abcd") is False

def test_is_match_mismatch_character():
    """
    FIX: Testing a mismatch where characters do not align, even with wildcards.
    """
    assert is_match("ab", "ac") is False
    assert is_match("a", "b") is False
    assert is_match("a", ".") is True # Should pass, testing against a single char match

def test_is_match_empty_pattern_non_empty_string():
    """
    FIX: Testing an edge case where str_b is empty but str_a is not.
    Since the implementation seems designed around str_b[1:], this should fail
    unless str_a is also empty.
    """
    assert is_match("a", "") is False

def test_is_match_empty_string_empty_pattern():
    """
    FIX: Testing the base case: empty string matching empty pattern.
    """
    assert is_match("", "") is True

def test_is_match_empty_string_with_star_pattern():
    """
    FIX: Testing empty string matching a pattern like "a*". Should be false
    because the pattern requires at least one character if it's not empty.
    """
    assert is_match("", "a*") is False
    assert is_match("", ".*") is True # .*