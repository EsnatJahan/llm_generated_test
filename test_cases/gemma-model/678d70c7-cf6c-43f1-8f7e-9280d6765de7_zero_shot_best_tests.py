import pytest
from source_module import longest_common_subsequence

def test_lcs_example_case():
    """
    Tests the LCS calculation for the example provided in the docstring.
    Input: 'abcdgh', 'aedfhr'
    Expected Output: 3 ("adh")
    """
    s1 = 'abcdgh'
    s2 = 'aedfhr'
    # LCS is 'adh' or 'adh' (length 3)
    assert longest_common_subsequence(s1, s2) == 3

def test_lcs_empty_strings():
    """
    Tests the LCS calculation when one or both input strings are empty.
    """
    # Both empty
    assert longest_common_subsequence("", "") == 0
    # First empty
    assert longest_common_subsequence("", "abc") == 0
    # Second empty
    assert longest_common_subsequence("abc", "") == 0

def test_lcs_identical_strings():
    """
    Tests the LCS calculation when both strings are identical.
    The LCS length should be the length of the string.
    """
    s = "abcdef"
    assert longest_common_subsequence(s, s) == len(s)

def test_lcs_no_common_characters():
    """
    Tests the LCS calculation when there are no common characters.
    """
    s1 = "abc"
    s2 = "xyz"
    assert longest_common_subsequence(s1, s2) == 0

def test_lcs_simple_match():
    """
    Tests a simple case with a single common character.
    """
    s1 = "abcde"
    s2 = "axcye"
    # Common subsequence is "ace" or "aye" (length 3)
    assert longest_common_subsequence(s1, s2) == 3

def test_lcs_overlapping_characters():
    """
    Tests a case where characters overlap but the LCS logic must select the best path.
    """
    s1 = "aebc"
    s2 = "acbd"
    # Common subsequences: "abc" (length 3) or "abd" (length 3)
    assert longest_common_subsequence(s1, s2) == 3

def test_lcs_complex_case():
    """
    Tests a more complex scenario to ensure the dynamic programming logic holds.
    """
    s1 = "AGGTAB"
    s2 = "GXTXAYB"
    # Common subsequence is "GTAB" (length 4)
    assert longest_common_subsequence(s1, s2) == 4

def test_lcs_case_with_duplicates():
    """
    Tests a case involving duplicate characters.
    """
    s1 = "aabcb"
    s2 = "abcab"
    # Common subsequences: "aabc" (length 4) or "abcb" (length 4)
    assert longest_common_subsequence(s1, s2) == 4

def test_lcs_different_lengths():
    """
    Tests a case where the lengths of the strings are significantly different.
    """
    s1 = "aaaaaaaaa"  # Length 9
    s2 = "aaaaa"      # Length 5
    assert longest_common_subsequence(s1, s2) == 5

def test_lcs_case_with_non_alphabetic_if_allowed_by_logic():
    """
    Tests behavior with characters that might be considered different,
    though the problem specifies lowercase English alphabets.
    """
    s1 = "apple"
    s2 = "aple"
    # LCS is "aple" (length 4)
    assert longest_common_subsequence(s1, s2) == 4