import pytest
from source_module import longest_common_substring

def test_longest_common_substring_both_empty():
    """Tests the case where both input strings are empty."""
    assert longest_common_substring("", "") == ''

def test_longest_common_substring_first_empty():
    """Tests the case where the first string is empty."""
    assert longest_common_substring("", "a") == ''

def test_longest_common_substring_second_empty():
    """Tests the case where the second string is empty."""
    assert longest_common_substring("a", "") == ''

def test_longest_common_substring_both_non_empty_identical():
    """Tests when both strings are identical."""
    assert longest_common_substring("a", "a") == 'a'

def test_longest_common_substring_substring_in_middle():
    """Tests finding a common substring in the middle of the strings."""
    # Example: "abcdef" and "bcd" -> 'bcd'
    assert longest_common_substring("abcdef", "bcd") == 'bcd'

def test_longest_common_substring_substring_at_start():
    """Tests finding a common substring starting at the beginning."""
    # Example: "abcdxyz" and "xyzabcd" -> 'abcd'
    assert longest_common_substring("abcdxyz", "xyzabcd") == 'abcd'

def test_longest_common_substring_substring_at_end():
    """Tests finding a common substring ending at the end."""
    # Test case derived from the logic: "abcdef" and "bcd" (if we consider 'bcd' as the result)
    # Let's test a case where the common part is at the end of both.
    assert longest_common_substring("xyzabcd", "abcd") == 'abcd'

def test_longest_common_substring_partial_overlap():
    """Tests a case where the common substring is a prefix of one and suffix of the other."""
    # Example: "abcdef" and "xabded" -> 'ab'
    assert longest_common_substring("abcdef", "xabded") == 'ab'

def test_longest_common_substring_long_complex_case_1():
    """Tests a complex case from documentation."""
    # Example: "GeeksforGeeks", "GeeksQuiz" -> 'Geeks'
    assert longest_common_substring("GeeksforGeeks", "GeeksQuiz") == 'Geeks'

def test_longest_common_substring_long_complex_case_2():
    """Tests another complex case from documentation."""
    # Example: "zxabcdezy", "yzabcdezx" -> 'abcdez'
    assert longest_common_substring("zxabcdezy", "yzabcdezx") == 'abcdez'

def test_longest_common_substring_long_complex_case_3():
    """Tests a case with punctuation and longer strings."""
    # Example: "OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com" -> 'Site:Geeks'
    assert longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com") == 'Site:Geeks'

def test_longest_common_substring_no_common_substring():
    """Tests case where no common substring exists (should return '')."""
    assert longest_common_substring("abc", "xyz") == ''

def test_longest_common_substring_different_lengths_no_overlap():
    """Tests case where strings are different lengths and share no substring."""
    assert longest_common_substring("a", "b") == ''

def test_longest_common_substring_one_is_substring_of_other():
    """Tests case where one string is a substring of the other."""
    assert longest_common_substring("abcde", "bcd") == 'bcd'
    assert longest_common_substring("bcd", "abcde") == 'bcd'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import longest_common_substring

def test_longest_common_substring_type_error():
    """
    FIX: Test the explicit ValueError raised when non-string inputs are provided,
    as shown in the doctest example.
    """
    with pytest.raises(ValueError) as excinfo:
        longest_common_substring(1, 1)
    assert "takes two strings for inputs" in str(excinfo.value)

def test_longest_common_substring_both_empty():
    """
    Test case for the base case where both input strings are empty,
    expected to return ''. (Covered by existing tests, but good to confirm).
    """
    assert longest_common_substring("", "") == ''

def test_longest_common_substring_first_empty():
    """
    Test case where the first string is empty, expected to return ''.
    """
    assert longest_common_substring("", "a") == ''

def test_longest_common_substring_second_empty():
    """
    Test case where the second string is empty, expected to return ''.
    """
    assert longest_common_substring("a", "") == ''

def test_longest_common_substring_both_non_empty_identical():
    """
    Test case where both strings are identical, expecting the full string.
    """
    assert longest_common_substring("abc", "abc") == "abc"

def test_longest_common_substring_substring_in_middle():
    """
    Test case for a common substring located in the middle of both strings.
    Example: "abcdef" and "xabded" -> "ab" (or "de").
    We test for 'ab' based on the doctest.
    """
    assert longest_common_substring("abcdef", "xabded") == "ab"

def test_longest_common_substring_substring_at_start():
    """
    Test case where the longest common substring starts at the beginning of both strings.
    Example: "abcdxyz" and "xyzabcd" -> "abcd".
    """
    assert longest_common_substring("abcdxyz", "xyzabcd") == "abcd"

def test_longest_common_substring_substring_at_end():
    """
    Test case where the longest common substring ends at the end of both strings.
    """
    assert longest_common_substring("abcdef", "bcd") == "bcd"

def test_longest_common_substring_complex_case_1():
    """
    Test case derived from doctest: "GeeksforGeeks", "GeeksQuiz" -> "Geeks".
    """
    assert longest_common_substring("GeeksforGeeks", "GeeksQuiz") == "Geeks"

def test_longest_common_substring_complex_case_2():
    """
    Test case derived from doctest: "zxabcdezy", "yzabcdezx" -> "abcdez".
    """
    assert longest_common_substring("zxabcdezy", "yzabcdezx") == "abcdez"

def test_longest_common_substring_complex_case_3():
    """
    Test case derived from doctest: "OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com" -> "Site:Geeks".
    """
    assert longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com") == "Site:Geeks"

def test_longest_common_substring_single_char_match():
    """
    Test case for the simplest non-empty match: single character.
    """
    assert longest_common_substring("apple", "apply") == "appl"

def test_longest_common_substring_no_common_substring():
    """
    Test case where there is no common substring other than the empty string.
    """
    assert longest_common_substring("abc", "def") == ""

def test_longest_common_substring_one_longer_than_other():
    """
    Test case where one string is a substring of the other.
    """
    assert longest_common_substring("short", "longerstring") == "short"