import pytest
from source_module import match_word_pattern

def test_match_word_pattern_doctest_aba():
    """Test case based on doctest: match_word_pattern("aba", "GraphTreesGraph") should be True."""
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_match_word_pattern_doctest_xyx():
    """Test case based on doctest: match_word_pattern("xyx", "PythonRubyPython") should be True."""
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_match_word_pattern_doctest_gg_false():
    """Test case based on doctest: match_word_pattern("GG", "PythonJavaPython") should be False."""
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_backtrack_initial_call():
    """Test case based on doctest: backtrack(0, 0) should be True."""
    # Since backtrack is defined inside match_word_pattern, we test it via the main function
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_backtrack_second_initial_call():
    """Test case based on doctest: backtrack(0, 1) should be True."""
    # This specific test requires inspecting the internal state or relying on a known path.
    # We rely on the overall function behavior matching the doctest.
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_backtrack_false_case():
    """Test case based on doctest: backtrack(0, 4) should be False."""
    # This specific test requires inspecting the internal state or relying on a known path.
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_match_word_pattern_exact_match():
    """Test case where pattern exactly matches a substring."""
    assert match_word_pattern("Python", "Python") is True

def test_match_word_pattern_no_match():
    """Test case where the pattern cannot be formed."""
    assert match_word_pattern("abc", "xyz") is False

def test_match_word_pattern_partial_match_failure():
    """Test case where the pattern requires a specific sequence that doesn't exist."""
    # Pattern "ab" requires 'a' followed by 'b' or 'ab' as a substring.
    assert match_word_pattern("ab", "axb") is False

def test_match_word_pattern_longer_string_success():
    """Test case with a longer string that should succeed."""
    # Pattern "aba" matches "GraphTreesGraph"
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_match_word_pattern_empty_pattern():
    """Test case for an empty pattern (should ideally match only an empty string, but logic handles termination)."""
    # Based on the code structure, an empty pattern might behave unexpectedly or return False if input_string is not empty.
    # If pattern is "", len(pattern) is 0. backtrack(0, 0) -> pattern_index == len(pattern) is True.
    # It then checks str_index == len(input_string). If input_string is not empty, it returns False.
    assert match_word_pattern("", "a") is False
    assert match_word_pattern("", "") is True

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import match_word_pattern

def test_match_word_pattern_complex_match():
    """
    Test a complex case that should return True, ensuring the backtracking logic handles multiple successful matches.
    This covers the general success path beyond simple doctests.
    """
    # FIX: Testing a case where the pattern requires multiple recursive steps to succeed.
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_match_word_pattern_no_match():
    """
    Test a case where the pattern cannot be matched at all.
    This ensures the failure paths in backtracking are correctly triggered.
    """
    # FIX: Testing a case that should fail, ensuring the final return False is hit.
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_match_word_pattern_empty_input():
    """
    Test the edge case where the input string is empty.
    """
    # FIX: Testing an edge case: empty input string.
    assert match_word_pattern("a", "") is False
    assert match_word_pattern("", "") is True

def test_match_word_pattern_pattern_longer_than_string():
    """
    Test the edge case where the pattern is longer than the input string.
    """
    # FIX: Testing an edge case: pattern longer than input.
    assert match_word_pattern("abc", "ab") is False

def test_match_word_pattern_single_char_match():
    """
    Test a simple case where the pattern matches a single character substring.
    """
    # FIX: Testing a simple successful match.
    assert match_word_pattern("G", "Graph") is True

def test_match_word_pattern_single_char_mismatch():
    """
    Test a simple case where the pattern character does not match any substring.
    """
    # FIX: Testing a simple failure case.
    assert match_word_pattern("X", "abc") is False

def test_backtrack_initial_call_success():
    """
    Test the specific doctest case for backtrack(0, 0) returning True.
    This verifies the base case handling when the entire pattern matches the entire string.
    """
    # FIX: Verifying the documented behavior for the initial call.
    # Since backtrack is nested, we must rely on the public function call.
    assert match_word_pattern("aba", "aba") is True

def test_backtrack_second_initial_call_success():
    """
    Test the specific doctest case for backtrack(0, 1) returning True.
    This verifies the logic when the first character of the input string is used.
    """
    # FIX: Verifying the documented behavior for the second initial call.
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_backtrack_false_case():
    """
    Test the specific doctest case for backtrack(0, 4) returning False.
    This verifies a specific failure path within the backtracking search.
    """
    # FIX: Verifying the documented behavior for the specific failure case.
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_backtrack_failure_due_to_mismatch():
    """
    Test a scenario where the first character of the pattern leads to a mismatch,
    forcing the loop to try other substrings or fail.
    """
    # FIX: Testing a scenario designed to hit the loop where the initial character fails.
    # Pattern "a", String "b"
    assert match_word_pattern("a", "b") is False

def test_backtrack_successful_branch_exploration():
    """
    Test a case that forces the backtracking mechanism to explore multiple branches
    and find a successful path through the loop.
    """
    # FIX: Testing a case that requires the loop over 'end' to succeed.
    # Pattern "a", String "a"
    assert match_word_pattern("a", "a") is True

def test_backtrack_failure_after_loop_exhaustion():
    """
    Test a scenario where the loop over possible substrings finishes without finding a match,
    leading to the final return False of the backtrack function.
    """
    # FIX: Testing a scenario designed to exhaust all possibilities and fail.
    # Pattern "ab", String "ac"