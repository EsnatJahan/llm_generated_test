import pytest
from source_module import longest_palindromic_subsequence

def test_longest_palindromic_subsequence_empty_string():
    """Test case for an empty input string."""
    assert longest_palindromic_subsequence("") == 0

def test_longest_palindromic_subsequence_single_character():
    """Test case for a single character string."""
    assert longest_palindromic_subsequence("a") == 1

def test_longest_palindromic_subsequence_palindrome():
    """Test case for a string that is already a palindrome."""
    assert longest_palindromic_subsequence("aba") == 3

def test_longest_palindromic_subsequence_simple_case():
    """Test case for a simple string with a clear LPS."""
    # s = "bbbab" -> LPS is "bbb", length 3
    assert longest_palindromic_subsequence("bbbab") == 3

def test_longest_palindromic_subsequence_complex_case_1():
    """Test case for a more complex string."""
    # s = "babad" -> LPS is "bab" or "aba", length 3
    assert longest_palindromic_subsequence("babad") == 3

def test_longest_palindromic_subsequence_complex_case_2():
    """Test case for a string requiring careful subsequence selection."""
    # s = "cbbd" -> LPS is "bb", length 2
    assert longest_palindromic_subsequence("cbbd") == 2

def test_longest_palindromic_subsequence_all_different():
    """Test case where all characters are different."""
    # s = "abcde" -> LPS is any single character, length 1
    assert longest_palindromic_subsequence("abcde") == 1

def test_longest_palindromic_subsequence_long_palindrome():
    """Test case for a longer palindrome."""
    # s = "racecar" -> LPS is "racecar", length 7
    assert longest_palindromic_subsequence("racecar") == 7

def test_longest_palindromic_subsequence_mixed_case_sensitivity():
    """Test case to check if the function is case-sensitive (assuming it is, based on implementation)."""
    # s = "aBbA" -> LPS is "aAa" (if case sensitive) or "aA" (if case sensitive)
    # Based on the code, it checks s[i] == s[j], so 'a' != 'A'.
    # Subsequences: "a", "b", "A", "b", "a", "B", "aB", "aA", "bA", "bB", "aBb", ...
    # LPS should be length 1 if no matching pairs exist.
    assert longest_palindromic_subsequence("aBbA") == 1

def test_longest_palindromic_subsequence_long_string_with_repeats():
    """Test case for a long string with repeating characters."""
    # s = "aabbaa" -> LPS is "aabbaa", length 6
    assert longest_palindromic_subsequence("aabbaa") == 6

def test_longest_palindromic_subsequence_string_with_internal_palindrome():
    """Test case where the longest palindrome is internal."""
    # s = "abacaba" -> LPS is "abacaba", length 7
    assert longest_palindromic_subsequence("abacaba") == 7

def test_longest_palindromic_subsequence_string_with_non_trivial_lps():
    """Test case for a string like "agbcba"."""
    # s = "agbcba" -> LPS is "abcba", length 5
    assert longest_palindromic_subsequence("agbcba") == 5