import pytest
from source_module import longest_palindromic_subsequence

def test_longest_palindromic_subsequence_example_1():
    """Test case based on the first example provided in the docstring: 'bbbab'."""
    input_str = "bbbab"
    expected_output = 4
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_example_2():
    """Test case based on the second example provided in the docstring: 'bbabcbcab'."""
    input_str = "bbabcbcab"
    expected_output = 7
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_empty_string():
    """Test case for an empty input string (edge case)."""
    input_str = ""
    expected_output = 0
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_single_character():
    """Test case for a single character string (boundary condition)."""
    input_str = "a"
    expected_output = 1
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_all_same_characters():
    """Test case where all characters are the same (e.g., 'aaaaa')."""
    input_str = "aaaaa"
    expected_output = 5
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_already_palindrome():
    """Test case where the input string is already a palindrome."""
    input_str = "aba"
    expected_output = 3
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_no_common_chars():
    """Test case where no characters match (e.g., 'abcde')."""
    input_str = "abcde"
    expected_output = 1  # Any single character is a palindrome
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_mixed_case_insensitivity_check():
    """Test case to ensure case sensitivity is respected (assuming standard string comparison)."""
    # Since the implementation uses direct character comparison, 'a' != 'A'
    input_str = "aAbB"
    # Longest palindromic subsequence is 'a' or 'A' or 'b' or 'B', length 1
    expected_output = 1
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_complex_case():
    """Test case with a more complex string to verify DP logic."""
    # String: "agbcba" -> LPS is "abcba" (length 5)
    input_str = "agbcba"
    expected_output = 5
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_longer_string():
    """Test case with a moderately longer string."""
    # String: "racecar" -> LPS is "racecar" (length 7)
    input_str = "racecar"
    expected_output = 7
    assert longest_palindromic_subsequence(input_str) == expected_output

def test_longest_palindromic_subsequence_string_with_repeats():
    """Test case with repeated characters."""
    # String: "banana" -> LPS is "anana" (length 5)
    input_str = "banana"
    expected_output = 5
    assert longest_palindromic_subsequence(input_str) == expected_output