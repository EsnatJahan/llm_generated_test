import pytest
from source_module import is_contains_unique_chars

def test_is_contains_unique_chars_true_case_from_doctest():
    """
    Test case based on the first doctest example where characters are unique.
    """
    assert is_contains_unique_chars("I_love.py") is True

def test_is_contains_unique_chars_false_case_from_doctest():
    """
    Test case based on the second doctest example where characters are not unique.
    """
    assert is_contains_unique_chars("I don't love Python") is False

def test_is_contains_unique_chars_empty_string():
    """
    Test case for an empty string, which should contain unique characters (True).
    """
    assert is_contains_unique_chars("") is True

def test_is_contains_unique_chars_single_character():
    """
    Test case for a string with a single character (True).
    """
    assert is_contains_unique_chars("a") is True

def test_is_contains_unique_chars_all_same_character():
    """
    Test case where all characters are the same (should return False).
    """
    assert is_contains_unique_chars("aaaaa") is False

def test_is_contains_unique_chars_with_duplicates_at_start():
    """
    Test case with immediate duplicate characters.
    """
    assert is_contains_unique_chars("aa") is False

def test_is_contains_unique_chars_with_duplicates_in_middle():
    """
    Test case with duplicate characters in the middle of the string.
    """
    assert is_contains_unique_chars("abcba") is False

def test_is_contains_unique_chars_with_mixed_case_and_symbols():
    """
    Test case with mixed case, symbols, and numbers, ensuring uniqueness check works.
    """
    # Unique: A, b, c, 1, !, @
    assert is_contains_unique_chars("Abc1!@") is True

def test_is_contains_unique_chars_with_unicode_characters():
    """
    Test case involving characters outside the basic ASCII range to test unicode handling.
    """
    # Testing with characters that have different ordinals
    assert is_contains_unique_chars("αβγ") is True
    assert is_contains_unique_chars("αα") is False