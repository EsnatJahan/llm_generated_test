import pytest
from source_module import reverse, reverse_words

def test_reverse_basic_case():
    """Test reversing a simple array with distinct elements."""
    arr = [1, 2, 3, 4, 5]
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == [5, 4, 3, 2, 1]

def test_reverse_already_reversed_array():
    """Test reversing an array that is already in reverse order."""
    arr = [5, 4, 3, 2, 1]
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == [1, 2, 3, 4, 5]

def test_reverse_array_with_duplicates():
    """Test reversing an array containing duplicate elements."""
    arr = [1, 2, 2, 3, 1]
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == [1, 3, 2, 2, 1]

def test_reverse_empty_array():
    """Test reversing an empty array."""
    arr = []
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == []

def test_reverse_single_element_array():
    """Test reversing an array with a single element."""
    arr = [42]
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == [42]

def test_reverse_with_negative_numbers():
    """Test reversing an array containing negative numbers."""
    arr = [-1, 0, 5, -10]
    i, j = 0, len(arr) - 1
    reverse(arr, i, j)
    assert arr == [-10, 5, 0, -1]

def test_reverse_words_normal_case():
    """Test reverse_words with a standard sentence."""
    input_string = "hello world"
    expected_output = "world hello"
    assert reverse_words(input_string) == expected_output

def test_reverse_words_with_leading_trailing_spaces():
    """Test reverse_words handling leading and trailing whitespace."""
    input_string = "  test case  "
    expected_output = "case test"
    assert reverse_words(input_string) == expected_output

def test_reverse_words_with_multiple_internal_spaces():
    """Test reverse_words handling multiple spaces between words."""
    input_string = "one   two   three"
    expected_output = "three two one"
    assert reverse_words(input_string) == expected_output

def test_reverse_words_empty_string():
    """Test reverse_words with an empty input string."""
    input_string = ""
    expected_output = ""
    assert reverse_words(input_string) == expected_output

def test_reverse_words_string_with_only_spaces():
    """Test reverse_words with a string containing only spaces."""
    input_string = "   \t "
    expected_output = ""
    assert reverse_words(input_string) == expected_output

def test_reverse_words_single_word():
    """Test reverse_words when the input contains only one word."""
    input_string = "single"
    expected_output = "single"
    assert reverse_words(input_string) == expected_output