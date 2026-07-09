from collections import defaultdict
import pytest
from source_module import check_anagrams

def test_doc_test_silent_listen():
    """Test case derived from the first doctest: 'Silent' and 'Listen' are anagrams."""
    assert check_anagrams('Silent', 'Listen') is True

def test_doc_test_long_sentence_anagram():
    """Test case derived from the second doctest: 'This is a string' and 'Is this a string' are anagrams."""
    assert check_anagrams('This is a string', 'Is this a string') is True

def test_doc_test_whitespace_handling_anagram():
    """Test case derived from the third doctest: Handling of excessive whitespace."""
    assert check_anagrams('This is    a      string', 'Is     this a string') is True

def test_doc_test_not_anagram():
    """Test case derived from the fourth doctest: 'There' and 'Their' are not anagrams."""
    assert check_anagrams('There', 'Their') is False

def test_case_insensitivity():
    """Test that the function correctly handles case insensitivity."""
    assert check_anagrams('Race', 'care') is True
    assert check_anagrams('aBc', 'cBa') is True
    assert check_anagrams('Hello', 'olleh') is True
    assert check_anagrams('Hello', 'ollehx') is False

def test_different_lengths():
    """Test that strings of different lengths correctly return False."""
    assert check_anagrams('abc', 'abcd') is False
    assert check_anagrams('a', 'ab') is False
    assert check_anagrams('', 'a') is False
    assert check_anagrams('', '') is True  # Edge case: two empty strings are anagrams

def test_empty_strings():
    """Test case for two empty strings."""
    assert check_anagrams('', '') is True

def test_non_anagrams_different_letters():
    """Test case where strings have the same length but different characters."""
    assert check_anagrams('abc', 'abd') is False
    assert check_anagrams('aab', 'abb') is False

def test_anagrams_with_spaces_and_punctuation_ignored_by_logic():
    """Test that spaces are removed and only letters matter for anagram check."""
    # The implementation removes spaces, but implicitly treats all other characters as part of the character count.
    # Since the logic only counts characters present in the stripped strings, we test based on the implementation's behavior.
    # 'a b c' -> 'abc'
    # 'c b a' -> 'cba'
    assert check_anagrams('a b c', 'c b a') is True
    assert check_anagrams('a b c', 'a b d') is False

def test_anagrams_with_mixed_case_and_spaces():
    """Test a complex case combining case, spaces, and anagram property."""
    assert check_anagrams('A B C', 'cba') is True
    assert check_anagrams('a b c', 'CBA') is True
    assert check_anagrams('a b c', 'cba ') is True # Testing trailing space removal

def test_anagrams_with_duplicate_letters():
    """Test anagrams involving duplicate letters."""
    assert check_anagrams('aabb', 'baba') is True
    assert check_anagrams('hello', 'olleh') is True
    assert check_anagrams('aabbc', 'abcab') is True
    assert check_anagrams('aabbc', 'abcde') is False