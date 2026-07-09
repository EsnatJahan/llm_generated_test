import pytest
from source_module import longest_common_subsequence

def test_lcs_programming_gaming():
    """Tests the LCS calculation for 'programming' and 'gaming'."""
    result_len, result_seq = longest_common_subsequence("programming", "gaming")
    assert (result_len, result_seq) == (6, 'gaming')

def test_lcs_physics_smartphone():
    """Tests the LCS calculation for 'physics' and 'smartphone'."""
    result_len, result_seq = longest_common_subsequence("physics", "smartphone")
    assert (result_len, result_seq) == (2, 'ph')

def test_lcs_computer_food():
    """Tests the LCS calculation for 'computer' and 'food'."""
    result_len, result_seq = longest_common_subsequence("computer", "food")
    assert (result_len, result_seq) == (1, 'o')

def test_lcs_empty_string_x_non_empty_y():
    """Tests LCS when the first string (x) is empty."""
    result_len, result_seq = longest_common_subsequence("", "abc")
    assert (result_len, result_seq) == (0, '')

def test_lcs_non_empty_x_empty_string_y():
    """Tests LCS when the second string (y) is empty."""
    result_len, result_seq = longest_common_subsequence("abc", "")
    assert (result_len, result_seq) == (0, '')

def test_lcs_both_empty_strings():
    """Tests LCS when both input strings are empty."""
    result_len, result_seq = longest_common_subsequence("", "")
    assert (result_len, result_seq) == (0, '')

def test_lcs_no_common_subsequence():
    """Tests LCS when there are no common characters between the strings."""
    result_len, result_seq = longest_common_subsequence("abc", "def")
    assert (result_len, result_seq) == (0, '')

def test_lcs_identical_strings():
    """Tests LCS when both input strings are identical."""
    result_len, result_seq = longest_common_subsequence("abc", "abc")
    assert (result_len, result_seq) == (3, 'abc')

def test_lcs_single_character_match():
    """Tests LCS for a single character match."""
    result_len, result_seq = longest_common_subsequence("a", "a")
    assert (result_len, result_seq) == (1, 'a')

def test_lcs_single_character_no_match():
    """Tests LCS for two different single characters."""
    result_len, result_seq = longest_common_subsequence("a", "b")
    assert (result_len, result_seq) == (0, '')

def test_lcs_interleaved_subsequence_1():
    """Tests LCS for an interleaved subsequence case: 'abcdef' and 'ace'."""
    result_len, result_seq = longest_common_subsequence("abcdef", "ace")
    assert (result_len, result_seq) == (3, 'ace')

def test_lcs_interleaved_subsequence_2():
    """Tests LCS for another interleaved case: 'ABCD' and 'ACBD'."""
    result_len, result_seq = longest_common_subsequence("ABCD", "ACBD")
    assert (result_len, result_seq) == (3, 'ABD')

def test_lcs_longer_example_case():
    """Tests a slightly longer case to ensure DP table logic holds."""
    # 'programming' (11 chars) vs 'gaming' (6 chars) -> LCS length 6, sequence 'gaming'
    result_len, result_seq = longest_common_subsequence("programming", "gaming")
    assert (result_len, result_seq) == (6, 'gaming')

def test_lcs_reverse_order_check():
    """Tests a case where the common subsequence is found in a non-trivial order."""
    # x="abac", y="baca"
    # LCS should be "bac" or "aac" (length 3)
    # 'abac', 'baca' -> common subsequences: 'bac' (from x[1,2,