import pytest
from source_module import reverse_words


def test_reverse_words_normal_case():
    """Tests reversing words in a standard sentence."""
    input_str = "I love Python"
    expected_output = 'Python love I'
    assert reverse_words(input_str) == expected_output

def test_reverse_words_with_multiple_spaces():
    """Tests reversing words when there are multiple spaces between words."""
    input_str = "I     Love          Python"
    expected_output = 'Python Love I'
    assert reverse_words(input_str) == expected_output

def test_reverse_words_single_word():
    """Tests reversing a string containing only a single word."""
    input_str = "Hello"
    expected_output = "Hello"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_empty_string():
    """Tests reversing an empty input string."""
    input_str = ""
    expected_output = ""
    assert reverse_words(input_str) == expected_output

def test_reverse_words_leading_and_trailing_spaces():
    """Tests handling of leading and trailing spaces which result in empty strings after split."""
    input_str = "  Test case  "
    # input_str.split() will be ['Test', 'case']
    # [::-1] will be ['case', 'Test']
    # " ".join(...) will be 'case Test'
    expected_output = 'case Test'
    assert reverse_words(input_str) == expected_output

def test_reverse_words_only_spaces():
    """Tests reversing a string consisting only of spaces."""
    input_str = "   \t  "
    # input_str.split() on a string of only whitespace returns []
    # " ".join([]) returns ""
    expected_output = ""
    assert reverse_words(input_str) == expected_output

def test_reverse_words_mixed_case():
    """Tests reversing words while preserving case."""
    input_str = "Mixed Case Test"
    expected_output = "Test Case Mixed"
    assert reverse_words(input_str) == expected_output

def test_reverse_words_punctuation_attached_to_words():
    """Tests how punctuation attached to words is treated (treated as part of the word)."""
    input_str = "Hello, world!"
    # split() results in ['Hello,', 'world!']
    # reversed: ['world!', 'Hello,']
    # joined: 'world! Hello,'
    expected_output = 'world! Hello,'
    assert reverse_words(input_str) == expected_output