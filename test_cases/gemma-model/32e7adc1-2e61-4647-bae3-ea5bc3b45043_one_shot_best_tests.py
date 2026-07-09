import pytest
from source_module import longest_palindromic_subsequence

def test_longest_palindromic_subsequence_example_1():
    """Tests the function with the example input 'bbbab' which should yield 4."""
    assert longest_palindromic_subsequence("bbbab") == 4

def test_longest_palindromic_subsequence_example_2():
    """Tests the function with the second example input 'bbabcbcab' which should yield 7."""
    assert longest_palindromic_subsequence("bbabcbcab") == 7

def test_longest_palindromic_subsequence_empty_string():
    """Tests the edge case where the input string is empty."""
    # An empty string has a LPS length of 0
    assert longest_palindromic_subsequence("") == 0

def test_longest_palindromic_subsequence_single_character():
    """Tests the edge case where the input string has only one character."""
    assert longest_palindromic_subsequence("a") == 1
    assert longest_palindromic_subsequence("z") == 1

def test_longest_palindromic_subsequence_all_same_characters():
    """Tests a case where all characters are the same."""
    assert longest_palindromic_subsequence("aaaaa") == 5

def test_longest_palindromic_subsequence_already_palindrome():
    """Tests a case where the input string is already a palindrome."""
    assert longest_palindromic_subsequence("aba") == 3
    assert longest_palindromic_subsequence("racecar") == 7

def test_longest_palindromic_subsequence_no_common_chars():
    """Tests a case where no characters match (should result in length 1 if non-empty)."""
    # For "abcde", the LPS is 1 (any single character)
    assert longest_palindromic_subsequence("abcde") == 1

def test_longest_palindromic_subsequence_mixed_case_sensitivity():
    """Tests that the function is case-sensitive (as it compares characters directly)."""
    # 'a' != 'A'
    assert longest_palindromic_subsequence("aA") == 1