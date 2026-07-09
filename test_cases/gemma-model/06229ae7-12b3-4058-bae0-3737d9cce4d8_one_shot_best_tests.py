import pytest
from source_module import is_contains_unique_chars

def test_is_contains_unique_chars_example_true():
    """Test case based on the doctest example where characters are unique."""
    assert is_contains_unique_chars("I_love.py") == True

def test_is_contains_unique_chars_example_false():
    """Test case based on the doctest example where characters are not unique."""
    assert is_contains_unique_chars("I don't love Python") == False

def test_is_contains_unique_chars_empty_string():
    """Test case for an empty input string, which should have unique characters."""
    assert is_contains_unique_chars("") == True

def test_is_contains_unique_chars_single_character():
    """Test case for a string with a single character."""
    assert is_contains_unique_chars("a") == True

def test_is_contains_unique_chars_all_unique_lowercase():
    """Test case with all unique lowercase letters."""
    assert is_contains_unique_chars("abcdefg") == True

def test_is_contains_unique_chars_all_unique_uppercase():
    """Test case with all unique uppercase letters."""
    assert is_contains_unique_chars("ABCDEF") == True

def test_is_contains_unique_chars_with_repeated_char_start():
    """Test case where the first character repeats."""
    assert is_contains_unique_chars("aaba") == False

def test_is_contains_unique_chars_with_repeated_char_middle():
    """Test case where a character repeats in the middle."""
    assert is_contains_unique_chars("abca") == False

def test_is_contains_unique_chars_with_repeated_char_end():
    """Test case where a character repeats at the end."""
    assert is_contains_unique_chars("abcab") == False

def test_is_contains_unique_chars_with_special_characters():
    """Test case involving various special characters and numbers."""
    # Based on "I_love.py" being True, this should also be True
    assert is_contains_unique_chars("123!@#") == True

def test_is_contains_unique_chars_with_repeated_special_char():
    """Test case where a special character repeats."""
    assert is_contains_unique_chars("!@!abc") == False

def test_is_contains_unique_chars_with_unicode_characters():
    """Test case involving characters outside the basic ASCII range (testing ord() and bitwise logic)."""
    # Using characters that are likely to have distinct ord() values
    assert is_contains_unique_chars("😀😊🚀") == True
    assert is_contains_unique_chars("😀😀") == False