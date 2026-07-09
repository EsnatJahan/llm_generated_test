import pytest
from source_module import min_distance, lcs, min_distance_dp

def test_lcs_empty_strings():
    """Test LCS calculation with empty strings."""
    assert lcs("", "abc", 0, 3) == 0
    assert lcs("abc", "", 3, 0) == 0
    assert lcs("", "", 0, 0) == 0

def test_lcs_identical_strings():
    """Test LCS calculation when strings are identical."""
    assert lcs("abc", "abc", 3, 3) == 3

def test_lcs_no_common_characters():
    """Test LCS calculation when strings share no common characters."""
    assert lcs("abc", "def", 3, 3) == 0

def test_lcs_standard_case_example():
    """Test LCS calculation with a standard case."""
    # word1="sea", word2="eat"
    # LCS is "ea", length 2
    assert lcs("sea", "eat", 3, 3) == 2

def test_lcs_substring_case():
    """Test LCS calculation where one string is a subsequence of the other."""
    # word1="aebc", word2="abc"
    # LCS is "abc", length 3
    assert lcs("aebc", "abc", 4, 3) == 3

def test_min_distance_lcs_example():
    """Test min_distance using the LCS formula with the example case."""
    # word1="sea" (len 3), word2="eat" (len 3). LCS("sea", "eat") = 2 ("ea")
    # Expected distance = 3 + 3 - 2 * 2 = 6 - 4 = 2
    assert min_distance("sea", "eat") == 2

def test_min_distance_lcs_different_lengths():
    """Test min_distance with different lengths and a known LCS."""
    # word1="abcde" (len 5), word2="ace" (len 3). LCS is "ace", length 3
    # Expected distance = 5 + 3 - 2 * 3 = 8 - 6 = 2
    assert min_distance("abcde", "ace") == 2

def test_min_distance_lcs_no_common_chars():
    """Test min_distance when there are no common characters."""
    # word1="abc", word2="xyz". LCS is 0
    # Expected distance = 3 + 3 - 2 * 0 = 6
    assert min_distance("abc", "xyz") == 6

def test_min_distance_lcs_identical_strings():
    """Test min_distance when strings are identical."""
    # word1="abc", word2="abc". LCS is 3
    # Expected distance = 3 + 3 - 2 * 3 = 0
    assert min_distance("abc", "abc") == 0

def test_min_distance_dp_example():
    """Test min_distance_dp with the example case."""
    # word1="sea", word2="eat"
    # Expected distance = 2
    assert min_distance_dp("sea", "eat") == 2

def test_min_distance_dp_different_lengths():
    """Test min_distance_dp with different lengths."""
    # word1="abcde" (len 5), word2="ace" (len 3). LCS is 3
    # Expected distance = 5 + 3 - 2 * 3 = 2
    assert min_distance_dp("abcde", "ace") == 2

def test_min_distance_dp_no_common_chars():
    """Test min_distance_dp when there are no common characters."""
    # word1="abc", word2="xyz". LCS is 0
    # Expected distance = 3 + 3 - 2 * 0 = 6
    assert min_distance_dp("abc", "xyz") == 6

def test_min_distance_dp_identical_strings():
    """Test min_distance_dp when strings are identical."""
    # word1="abc", word2="abc". LCS is 3
    # Expected distance = 0
    assert min_distance_dp("abc", "abc") == 0