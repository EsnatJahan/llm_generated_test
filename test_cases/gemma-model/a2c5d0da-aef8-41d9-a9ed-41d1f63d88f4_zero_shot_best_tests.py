import pytest
from source_module import min_distance, lcs, min_distance_dp

def test_lcs_basic_case():
    """Test lcs with simple overlapping strings."""
    word1 = "abcde"
    word2 = "ace"
    # LCS is "ace", length 3
    assert lcs(word1, word2, len(word1), len(word2)) == 3

def test_lcs_no_common_subsequence():
    """Test lcs when there is no common subsequence."""
    word1 = "abc"
    word2 = "def"
    # LCS is "", length 0
    assert lcs(word1, word2, len(word1), len(word2)) == 0

def test_lcs_empty_string_word1():
    """Test lcs when word1 is empty."""
    word1 = ""
    word2 = "abc"
    # LCS is "", length 0
    assert lcs(word1, word2, len(word1), len(word2)) == 0

def test_lcs_empty_string_word2():
    """Test lcs when word2 is empty."""
    word1 = "abc"
    word2 = ""
    # LCS is "", length 0
    assert lcs(word1, word2, len(word1), len(word2)) == 0

def test_lcs_identical_strings():
    """Test lcs when strings are identical."""
    word1 = "hello"
    word2 = "hello"
    # LCS is "hello", length 5
    assert lcs(word1, word2, len(word1), len(word2)) == 5

def test_lcs_substring_case():
    """Test lcs where one string is a subsequence of the other."""
    word1 = "aebc"
    word2 = "abc"
    # LCS is "abc", length 3
    assert lcs(word1, word2, len(word1), len(word2)) == 3

def test_min_distance_example_case():
    """Test min_distance with the example provided in the docstring."""
    word1 = "sea"
    word2 = "eat"
    # LCS("sea", "eat") is "ea", length 2
    # Expected distance: len(word1) + len(word2) - 2 * LCS = 3 + 3 - 2 * 2 = 6 - 4 = 2
    assert min_distance(word1, word2) == 2

def test_min_distance_no_common_subsequence():
    """Test min_distance when there is no common subsequence."""
    word1 = "abc"
    word2 = "xyz"
    # LCS is "", length 0
    # Expected distance: 3 + 3 - 2 * 0 = 6
    assert min_distance(word1, word2) == 6

def test_min_distance_identical_strings():
    """Test min_distance when strings are identical."""
    word1 = "test"
    word2 = "test"
    # LCS is "test", length 4
    # Expected distance: 4 + 4 - 2 * 4 = 8 - 8 = 0
    assert min_distance(word1, word2) == 0

def test_min_distance_one_is_substring_of_other():
    """Test min_distance where one word is a subsequence of the other."""
    word1 = "apple"
    word2 = "aple"
    # LCS is "aple", length 4
    # Expected distance: 5 + 4 - 2 * 4 = 9 - 8 = 1
    assert min_distance(word1, word2) == 1

def test_min_distance_different_lengths_partial_overlap():
    """Test min_distance with partial overlap."""
    word1 = "aab"
    word2 = "aba"
    # LCS is "ab" or "aa" (length 2)
    # If LCS is "ab" (from word1[0], word1[1] matching word2[0], word2[2])
    # Distance: 3 + 3 - 2 * 2 = 2
    assert min_distance(word1, word2) == 2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import min_distance, lcs, min_distance_dp

def test_min_distance_example_case():
    """
    Test the min_distance function with the example provided in the docstring: "sea", "eat" -> 2.
    This tests the relationship between min_distance and lcs.
    """
    # Expected: len("sea") + len("eat") - 2 * lcs("sea", "eat")
    # LCS("sea", "eat") is "ea", length 2.
    # Result: 3 + 3 - 2 * 2 = 6 - 4 = 2.
    assert min_distance("sea", "eat") == 2

def test_min_distance_simple_case():
    """
    Test a simple case where one string is a subsequence of the other.
    word1="abc", word2="abcde". LCS is 3.
    Expected distance: 3 + 5 - 2 * 3 = 8 - 6 = 2. (Delete 'd', 'e' from word2)
    """
    assert min_distance("abc", "abcde") == 2

def test_min_distance_no_common_subsequence():
    """
    Test case where there is no common subsequence. LCS should be 0.
    word1="abc", word2="xyz".
    Expected distance: 3 + 3 - 2 * 0 = 6.
    """
    assert min_distance("abc", "xyz") == 6

def test_min_distance_identical_strings():
    """
    Test case where both strings are identical. LCS should be len(word1).
    word1="abc", word2="abc".
    Expected distance: 3 + 3 - 2 * 3 = 0.
    """
    assert min_distance("abc", "abc") == 0

def test_lcs_basic_case():
    """
    Test the recursive lcs function with a standard case.
    word1="abcde", word2="ace". LCS should be "ace", length 3.
    """
    # i=5, j=3
    # word1[4]='e', word2[2]='e'. Match. Returns 1 + lcs(4, 2)
    # ... eventually returns 3
    assert lcs("abcde", "ace", 5, 3) == 3

def test_lcs_no_common_subsequence():
    """
    Test the recursive lcs function when no common subsequence exists.
    word1="abc", word2="xyz".
    """
    assert lcs("abc", "xyz", 3, 3) == 0

def test_lcs_empty_string_word1():
    """
    Test the recursive lcs function when word1 is empty.
    word1="", word2="abc". LCS should be 0.
    """
    assert lcs("", "abc", 0, 3) == 0

def test_lcs_empty_string_word2():
    """
    Test the recursive lcs function when word2 is empty.
    word1="abc", word2="". LCS should be 0.
    """
    assert lcs("abc", "", 3, 0) == 0

def test_lcs_identical_strings():
    """
    Test the recursive lcs function when strings are identical.
    word1="abc", word2="abc". LCS should be 3.
    """
    assert lcs("abc", "abc", 3, 3) == 3

def test_lcs_substring_case():
    """
    Test the recursive lcs function with a case where one is a substring of the other.
    word1="a", word2="aba". LCS should be 1.
    """
    assert lcs("a", "aba", 1, 3) == 1

def test_min_distance_dp_simple():
    """
    Test min_distance_dp with simple, non-identical strings.
    word1="a", word2="b". LCS=0. Distance = 1 + 1 - 0 = 2.
    """
    assert min_distance_dp("a", "b") == 2