import pytest
from source_module import match_word_pattern

def test_match_word_pattern_example_1():
    """Test case based on the first doctest example."""
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_match_word_pattern_example_2():
    """Test case based on the second doctest example."""
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_match_word_pattern_example_3():
    """Test case based on the third doctest example."""
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_match_word_pattern_simple_match():
    """Test a simple case where the pattern matches exactly."""
    assert match_word_pattern("abc", "abc") is True

def test_match_word_pattern_no_match():
    """Test a case where the pattern does not match."""
    assert match_word_pattern("abc", "def") is False

def test_match_word_pattern_partial_match_success():
    """Test a case where the pattern matches a prefix of the string."""
    # Based on the logic, if the pattern is "a" and string is "abc", it should match.
    assert match_word_pattern("a", "abc") is True

def test_match_word_pattern_partial_match_failure():
    """Test a case where the pattern requires a specific sequence that isn't present."""
    assert match_word_pattern("ab", "ac") is False

def test_match_word_pattern_empty_pattern():
    """Test matching with an empty pattern (should ideally match if input is empty, or based on logic)."""
    # If pattern is "", backtrack(0, 0) -> pattern_index == len(pattern) (0==0) and str_index == len(input_string) (0==0) -> True
    assert match_word_pattern("", "") is True
    assert match_word_pattern("", "a") is False

def test_match_word_pattern_empty_input():
    """Test matching a non-empty pattern against an empty string."""
    assert match_word_pattern("a", "") is False
    assert match_word_pattern("", "") is True

def test_match_word_pattern_longer_pattern_shorter_string():
    """Test a case where the pattern is longer than the string."""
    assert match_word_pattern("abc", "ab") is False

def test_match_word_pattern_longer_string_shorter_pattern():
    """Test a case where the string is longer than the pattern, but the pattern matches a prefix."""
    assert match_word_pattern("ab", "abc") is True

def test_match_word_pattern_overlapping_potential():
    """Test a case that might involve overlapping matches (based on backtracking nature)."""
    # Pattern "a" in "aaa" should match
    assert match_word_pattern("a", "aaa") is True
    # Pattern "aa" in "aaa" should match
    assert match_word_pattern("aa", "aaa") is True
    # Pattern "aba" in "ababa" should match
    assert match_word_pattern("aba", "ababa") is True
    # Pattern "aba" in "abacaba" should match
    assert match_word_pattern("aba", "abacaba") is True
    # Pattern "aba" in "abac" should fail
    assert match_word_pattern("aba", "abac") is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import match_word_pattern

def test_match_word_pattern_doc_example_1():
    """
    Test case derived from doctest: match_word_pattern("aba", "GraphTreesGraph") should return True.
    """
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_match_word_pattern_doc_example_2():
    """
    Test case derived from doctest: match_word_pattern("xyx", "PythonRubyPython") should return True.
    """
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_match_word_pattern_doc_example_3():
    """
    Test case derived from doctest: match_word_pattern("GG", "PythonJavaPython") should return False.
    """
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_backtrack_doc_example_1():
    """
    Test case derived from backtrack doctest: backtrack(0, 0) should return True.
    Since backtrack is nested, we test the main function which calls it.
    """
    # This test relies on the internal logic being correct based on the docstring.
    assert match_word_pattern("aba", "GraphTreesGraph") is True

def test_backtrack_doc_example_2():
    """
    Test case derived from backtrack doctest: backtrack(0, 1) should return True.
    """
    # This test relies on the internal logic being correct based on the docstring.
    assert match_word_pattern("xyx", "PythonRubyPython") is True

def test_backtrack_doc_example_3():
    """
    Test case derived from backtrack doctest: backtrack(0, 4) should return False.
    """
    # This test relies on the internal logic being correct based on the docstring.
    assert match_word_pattern("GG", "PythonJavaPython") is False

def test_match_word_pattern_empty_input_string():
    """
    Test case for an edge case: matching against an empty input string.
    If pattern is non-empty, it should fail unless pattern is empty (which is not explicitly tested but implied).
    """
    # If pattern is "a", input is "", it should be False.
    assert match_word_pattern("a", "") is False
    # If pattern is "", input is "", it should be True (base case: pattern_index == len(pattern) and str_index == len(input_string))
    assert match_word_pattern("", "") is True

def test_match_word_pattern_no_match():
    """
    Test case for a scenario where no match is possible.
    Pattern "a" against "b".
    """
    assert match_word_pattern("a", "b") is False

def test_match_word_pattern_partial_match_success():
    """
    Test case for a successful partial match scenario not covered by docstrings.
    Pattern "aab", input "aaab".
    """
    assert match_word_pattern("aab", "aaab") is True

def test_match_word_pattern_partial_match_failure():
    """
    Test case for a partial match that should fail.
    Pattern "aba", input "abac".
    """
    assert match_word_pattern("aba", "abac") is False

def test_match_word_pattern_pattern_longer_than_string():
    """
    Test case where the pattern is longer than the input string, should fail immediately.
    """
    assert match_word_pattern("abc", "ab") is False