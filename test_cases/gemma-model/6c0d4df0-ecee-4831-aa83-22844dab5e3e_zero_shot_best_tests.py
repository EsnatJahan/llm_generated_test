import pytest
from source_module import reverse_words

def test_reverse_words_normal_case():
    """Tests reversing words in a standard sentence."""
    input_str = "I love Python"
    expected_output = "Python love I"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_with_multiple_spaces():
    """Tests reversing words when there are multiple spaces between words."""
    # Based on doctest: reverse_words("I     Love          Python") -> 'Python Love I'
    input_str = "I     Love          Python"
    expected_output = "Python Love I"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_leading_and_trailing_spaces():
    """Tests handling of leading and trailing whitespace."""
    # split() handles leading/trailing whitespace by ignoring them when splitting,
    # and " ".join() reconstructs with single spaces.
    input_str = "  Hello world  "
    expected_output = "world Hello"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_empty_string():
    """Tests behavior with an empty input string."""
    input_str = ""
    expected_output = ""
    assert reverse_words(input_str) == expected_output

def test_reverse_words_single_word():
    """Tests behavior with a string containing only a single word."""
    input_str = "Single"
    expected_output = "Single"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_string_with_only_spaces():
    """Tests behavior with a string consisting only of spaces."""
    input_str = "   \t  "
    # input_str.split() on a string of only whitespace returns [], 
    # and " ".join([]) returns "".
    expected_output = ""
    assert reverse_words(input_str) == expected_output

def test_reverse_words_with_punctuation():
    """Tests behavior when words contain punctuation (punctuation remains attached to words)."""
    input_str = "Hello, world!"
    expected_output = "world! Hello,"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_mixed_case():
    """Tests behavior with mixed-case words."""
    input_str = "PyThOn is Great"
    expected_output = "Great is PyThOn"
    assert reverse_words(input_str) == expected_output