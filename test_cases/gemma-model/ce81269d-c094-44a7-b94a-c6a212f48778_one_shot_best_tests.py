from collections import defaultdict
import pytest
from source_module import check_anagrams

def test_check_anagrams_case_insensitivity():
    """Test that anagrams are correctly identified regardless of case."""
    assert check_anagrams('Silent', 'Listen') is True

def test_check_anagrams_with_spaces_and_case():
    """Test anagrams with mixed case and spaces, relying on stripping and lowercasing."""
    # Based on doctest: check_anagrams('This is a string', 'Is this a string') -> True
    assert check_anagrams('This is a string', 'Is this a string') is True

def test_check_anagrams_with_excessive_whitespace():
    """Test anagrams with excessive internal and external whitespace."""
    # Based on doctest: check_anagrams('This is    a      string', 'Is     this a string') -> True
    assert check_anagrams('This is    a      string', 'Is     this a string') is True

def test_check_anagrams_not_anagrams():
    """Test that strings that are not anagrams return False."""
    # Based on doctest: check_anagrams('There', 'Their') -> False
    assert check_anagrams('There', 'Their') is False

def test_check_anagrams_different_lengths():
    """Test that strings of different lengths return False."""
    assert check_anagrams('abc', 'abcd') is False
    assert check_anagrams('a', 'ab') is False

def test_check_anagrams_empty_strings():
    """Test anagrams involving empty strings."""
    assert check_anagrams('', '') is True
    assert check_anagrams(' ', ' ') is True  # Stripped and replaced with empty string
    assert check_anagrams('a', '') is False
    assert check_anagrams('', 'a') is False

def test_check_anagrams_identical_strings():
    """Test that identical strings are considered anagrams."""
    assert check_anagrams('hello', 'hello') is True

def test_check_anagrams_with_repeated_characters():
    """Test anagrams involving repeated characters."""
    assert check_anagrams('aabbc', 'abcab') is True
    assert check_anagrams('aab', 'aba') is True
    assert check_anagrams('aab', 'abb') is False

def test_check_anagrams_with_non_alphabetic_characters():
    """Test behavior when strings contain non-alphabetic characters (they are treated as characters)."""
    # 'a1b' vs 'b1a' should be True
    assert check_anagrams('a1b', 'b1a') is True
    # 'a1b' vs 'a2b' should be False
    assert check_anagrams('a1b', 'a2b') is False