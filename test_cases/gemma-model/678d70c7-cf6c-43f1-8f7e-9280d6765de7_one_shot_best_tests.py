import pytest
from source_module import longest_common_subsequence

def test_lcs_example_case():
    """Tests the LCS calculation with the example provided in the docstring."""
    s1 = 'abcdgh'
    s2 = 'aedfhr'
    # Expected LCS is "adh" which has length 3
    assert longest_common_subsequence(s1, s2) == 3

def test_lcs_identical_strings():
    """Tests the LCS when both strings are identical."""
    s1 = 'abcde'
    s2 = 'abcde'
    assert longest_common_subsequence(s1, s2) == 5

def test_lcs_no_common_subsequence():
    """Tests the LCS when there are no common characters."""
    s1 = 'abc'
    s2 = 'xyz'
    assert longest_common_subsequence(s1, s2) == 0

def test_lcs_empty_first_string():
    """Tests the LCS when the first string is empty."""
    s1 = ''
    s2 = 'abc'
    assert longest_common_subsequence(s1, s2) == 0

def test_lcs_empty_second_string():
    """Tests the LCS when the second string is empty."""
    s1 = 'abc'
    s2 = ''
    assert longest_common_subsequence(s1, s2) == 0

def test_lcs_one_empty_string():
    """Tests the LCS when one string is empty (boundary condition)."""
    assert longest_common_subsequence('', '') == 0

def test_lcs_simple_overlap():
    """Tests a simple case with partial overlap."""
    s1 = 'abcde'
    s2 = 'ace'
    # LCS is "ace", length 3
    assert longest_common_subsequence(s1, s2) == 3

def test_lcs_complex_case_with_repeats():
    """Tests a more complex case involving repeated characters."""
    s1 = 'aabcb'
    s2 = 'abcab'
    # Possible LCS: "aabc" (length 4) or "abab" (length 4)
    # Let's trace:
    # s1: a a b c b
    # s2: a b c a b
    # LCS could be "aabc" (s1[0], s1[1], s1[2], s1[3] -> a, a, b, c) - Wait, s2 doesn't have 'a' after 'c' if we use s1[3]
    # LCS: 'a', 'a', 'b', 'b' -> No, order matters.
    # LCS: 'a' (s1[0], s2[0]), 'b' (s1[2], s2[1]), 'c' (s1[3], s2[2]), 'b' (s1[4], s2[4]) -> "abcb" length 4
    # LCS: 'a' (s1[0], s2[0]), 'a' (s1[1] - impossible as s2[3] is 'a'), 'b' (s1[2], s2[1]), 'c' (s1[3], s2[2]) -> "abc" length 3
    # LCS: 'a' (s1[0], s2[0]), 'b' (s1[2], s2[1]), 'c' (s1[3], s2[2]), 'b' (s1[4], s2[4]) -> "abcb" length 4
    assert longest_common_subsequence(s1, s2) == 4

def test_lcs_different_lengths():
    """Tests LCS where string lengths are significantly different."""
    s1 = 'abcdefg'
    s2 = 'aceg'
    # LCS is "aceg", length 4
    assert longest_common_subsequence(s1, s2) == 4

def test_lcs_case_from_docstring_revisited():
    """Re-verifies the specific example from the docstring."""
    s1 = 'abcdgh'
    s2 = 'aedfhr'
    assert longest_common_subsequence(s1, s2) == 3