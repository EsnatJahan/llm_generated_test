import pytest
from source_module import longest_common_substring

def test_longest_common_substring_both_empty():
    """Test case for when both input strings are empty."""
    assert longest_common_substring("", "") == ""

def test_longest_common_substring_text1_empty():
    """Test case for when the first string is empty."""
    assert longest_common_substring("", "a") == ""

def test_longest_common_substring_text2_empty():
    """Test case for when the second string is empty."""
    assert longest_common_substring("a", "") == ""

def test_longest_common_substring_both_empty_strings():
    """Test case for when both input strings are empty."""
    assert longest_common_substring("", "") == ""

def test_longest_common_substring_single_char_match():
    """Test case for when both strings are single characters and match."""
    assert longest_common_substring("a", "a") == "a"

def test_longest_common_substring_substring_in_middle():
    """Test case where the common substring is in the middle of text1."""
    assert longest_common_substring("abcdef", "bcd") == "bcd"

def test_longest_common_substring_substring_at_start():
    """Test case where the common substring starts at the beginning of text1."""
    assert longest_common_substring("abcdxyz", "xyzabcd") == "abcd"

def test_longest_common_substring_substring_at_end():
    """Test case where the common substring ends at the end of text1."""
    assert longest_common_substring("abcdef", "bcd") == "bcd"

def test_longest_common_substring_partial_overlap():
    """Test case for partial overlap where the common substring is shorter."""
    # "abcdef" and "xabded" -> common substrings are "ab" and "de". Expected: "ab" (or "de")
    # Based on doctest: longest_common_substring("abcdef", "xabded") == 'ab'
    assert longest_common_substring("abcdef", "xabded") == "ab"

def test_longest_common_substring_longer_match():
    """Test case for a longer common substring."""
    # "zxabcdezy" and "yzabcdezx" -> common substring is "abcdez"
    assert longest_common_substring("zxabcdezy", "yzabcdezx") == "abcdez"

def test_longest_common_substring_complex_case_1():
    """Test case for a complex string example from documentation."""
    # "GeeksforGeeks" and "GeeksQuiz" -> 'Geeks'
    assert longest_common_substring("GeeksforGeeks", "GeeksQuiz") == "Geeks"

def test_longest_common_substring_complex_case_2():
    """Test case for a complex string example involving punctuation/case."""
    # "OldSite:GeeksforGeeks.org" and "NewSite:GeeksQuiz.com" -> 'Site:Geeks'
    assert longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com") == "Site:Geeks"

def test_longest_common_substring_no_common_substring():
    """Test case where there is no common substring (should return '')."""
    assert longest_common_substring("abc", "xyz") == ""

def test_longest_common_substring_different_lengths():
    """Test case with significantly different lengths."""
    assert longest_common_substring("short", "longerstring") == ""

def test_longest_common_substring_identical_strings():
    """Test case where both strings are identical."""
    assert longest_common_substring("test", "test") == "test"

def test_longest_common_substring_one_string_is_substring_of_other():
    """Test case where one string is a substring of the other (should return the shorter one)."""
    assert longest_common_substring("abcde", "abc") == "abc"
    assert longest_common_substring("abc", "abcde") == "abc"

def test_longest_common_substring_case_sensitivity():
    """Test case to ensure case sensitivity is respected (only exact matches count)."""
    assert longest_common_substring("ABC", "abc") == ""
    assert longest_common_substring("aBc", "Abc") == "Bc" #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import longest_common_substring

def test_longest_common_substring_error_handling():
    """
    FIX: Test the ValueError raised when non-string inputs are provided,
    as indicated by the doctest example.
    """
    with pytest.raises(ValueError) as excinfo:
        longest_common_substring(1, 1)
    assert "takes two strings for inputs" in str(excinfo.value)

def test_longest_common_substring_empty_strings():
    """
    Test case for the base case where both input strings are empty,
    matching the doctest: longest_common_substring("", "") -> ''.
    """
    result = longest_common_substring("", "")
    assert result == ""

def test_longest_common_substring_text1_empty():
    """
    Test case for when the first string is empty, matching the doctest:
    longest_common_substring("a","") -> ''.
    """
    result = longest_common_substring("a", "")
    assert result == ""

def test_longest_common_substring_text2_empty():
    """
    Test case for when the second string is empty, matching the doctest:
    longest_common_substring("", "a") -> ''.
    """
    result = longest_common_substring("", "a")
    assert result == ""

def test_longest_common_substring_single_char_match():
    """
    Test case for a simple match of a single character, matching the doctest:
    longest_common_substring("a", "a") -> 'a'.
    """
    result = longest_common_substring("a", "a")
    assert result == "a"

def test_longest_common_substring_simple_substring():
    """
    Test case for a simple substring match, matching the doctest:
    longest_common_substring("abcdef", "bcd") -> 'bcd'.
    """
    result = longest_common_substring("abcdef", "bcd")
    assert result == "bcd"

def test_longest_common_substring_complex_overlap():
    """
    Test case for a case where the longest common substring is found in the middle,
    matching the doctest: longest_common_substring("abcdef", "xabded") -> 'ab'.
    """
    result = longest_common_substring("abcdef", "xabded")
    # The docstring mentions 'ab' or 'de'. The implementation finds 'ab' based on indices.
    assert result == "ab"

def test_longest_common_substring_long_string_match():
    """
    Test case for a longer string match, matching the doctest:
    longest_common_substring("GeeksforGeeks", "GeeksQuiz") -> 'Geeks'.
    """
    result = longest_common_substring("GeeksforGeeks", "GeeksQuiz")
    assert result == "Geeks"

def test_longest_common_substring_reversed_order():
    """
    Test case for strings where the common substring appears in reverse order
    relative to the input structure, matching the doctest:
    longest_common_substring("abcdxyz", "xyzabcd") -> 'abcd'.
    """
    result = longest_common_substring("abcdxyz", "xyzabcd")
    assert result == "abcd"

def test_longest_common_substring_complex_long_match():
    """
    Test case for a complex match involving longer strings, matching the doctest:
    longest_common_substring("zxabcdezy", "yzabcdezx") -> 'abcdez'.
    """
    result = longest_common_substring("zxabcdezy", "yzabcdezx")
    assert result == "abcdez"

def test_longest_common_substring_complex_phrase_match():
    """
    Test case for a complex phrase match, matching the doctest:
    longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com") -> 'Site:Geeks'.
    """
    result = longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com")
    assert result == "Site:Geeks"